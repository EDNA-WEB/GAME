# prenos pohybov skutočných ľudí (CMU mocap, mocap.cs.cmu.edu) na naše postavy
import numpy as np,math,glob,re
from mathutils import Matrix as M,Vector as Ve
import anim
RO='/tmp/mc/cmu/';_c={}
def path(n):return glob.glob(RO+'**/'+n+'.bvh',recursive=True)[0]
def load(n):
    if n in _c:return _c[n]
    L=open(path(n)).read().split('\n');J=[];st=[];i=0;off=None
    while 'MOTION' not in L[i]:
        w=L[i].split()
        if w and w[0] in('ROOT','JOINT'):J.append(dict(n=w[1],p=st[-1] if st else -1,ch=[]));cur=len(J)-1
        elif w and w[0]=='End':cur=-9
        elif w and w[0]=='{':st.append(cur if cur!=-9 else st[-1])
        elif w and w[0]=='}':st.pop()
        elif w and w[0]=='OFFSET' and cur!=-9:J[cur]['o']=np.array(list(map(float,w[1:4])))
        elif w and w[0]=='CHANNELS':J[cur]['ch']=w[2:]
        i+=1
    nf=int(L[i+1].split()[1]);ft=float(L[i+2].split()[2]);D=np.array([list(map(float,l.split())) for l in L[i+3:i+3+nf] if l.strip()]);k=max(1,round(1/30/ft));D=D[1::k]
    def R(ax,a):
        c,s=np.cos(np.radians(a)),np.sin(np.radians(a));o=np.zeros((len(a),3,3));i={'X':0,'Y':1,'Z':2}[ax];j,l=(i+1)%3,(i+2)%3;o[:,i,i]=1;o[:,j,j]=c;o[:,l,l]=c;o[:,j,l]=-s;o[:,l,j]=s;return o
    G={};P={};c=0
    for q,j in enumerate(J):
        r=np.tile(np.eye(3),(len(D),1,1));t=np.tile(j['o'],(len(D),1))
        for h in j['ch']:
            v=D[:,c];c+=1
            if 'position' in h:t[:,'XYZ'.index(h[0])]=v if j['p']<0 else t[:,'XYZ'.index(h[0])]+v*0
            else:r=r@R(h[0],v)
        if j['p']<0:G[j['n']]=r;P[j['n']]=t
        else:
            pn=J[j['p']]['n'];G[j['n']]=G[pn]@r;P[j['n']]=P[pn]+np.einsum('nij,nj->ni',G[pn],t)
    C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float) # Y hore, tvár +Z -> Z hore, tvár -Y
    G={k:C@v@C.T for k,v in G.items()};P={k:v@C.T for k,v in P.items()};_c[n]=(G,P);return G,P
def clip(n,a,b,dur=None,loop=.25,face=None,move=False,k=1.,arms=1.,yaw0=None,lower=0.,calm=0):
    """okno a..b sekúnd -> funkcia t->parametre; loop = prelínanie konca do začiatku"""
    G,P=load(n);ia,ib=int(a*30),min(int(b*30),len(P['Hips'])-1);N=ib-ia;ov=int(loop*30) if not move else 0
    st={}
    def leg(s):return np.linalg.norm(P[s+'Leg'][ia]-P[s+'UpLeg'][ia])+np.linalg.norm(P[s+'Foot'][ia]-P[s+'Leg'][ia])
    ll=leg('Left');d=P['Hips'][ib]-P['Hips'][ia];h=P['LeftUpLeg']-P['RightUpLeg'];fy=np.stack([h[:,1],-h[:,0]],1)  # smer dopredu = ľavá os x hore
    fw=-np.stack([-h[:,1],h[:,0]],1);fw=np.stack([h[:,1],-h[:,0]],1);m=fw[ia:ib].mean(0) if not move else d[:2];yaw=math.atan2(m[0],-m[1]) if yaw0 is None else yaw0
    Rz=np.array([[math.cos(-yaw),-math.sin(-yaw),0],[math.sin(-yaw),math.cos(-yaw),0],[0,0,1]])
    fl=min(P['LeftToeBase'][ia:ib,2].min(),P['RightToeBase'][ia:ib,2].min())
    pit={}
    for s in('Left','Right'):
        t=P[s+'ToeBase'][ia:ib+1]-P[s+'Foot'][ia:ib+1];an=np.degrees(np.arctan2(t[:,2],np.hypot(t[:,0],t[:,1])));lo=P[s+'Foot'][ia:ib+1,2]+P[s+'ToeBase'][ia:ib+1,2];pit[s]=float(np.median(an[lo<=np.percentile(lo,35)]))
    F=[]
    for i in range(ia,ib+1):
        o=P['Hips'][ia:ib+1].mean(0) if not move else P['Hips'][ia]+d*(i-ia)/N;o=np.array([o[0],o[1],fl]);q={k_:Rz@(P[k_][i]-o) for k_ in('Hips','LeftUpLeg','RightUpLeg','LeftLeg','RightLeg','LeftFoot','RightFoot','LeftToeBase','RightToeBase','LeftArm','RightArm','LeftForeArm','RightForeArm','LeftHand','RightHand')};g={k_:Rz@G[k_][i] for k_ in('Hips','Spine1','Head')};F.append((q,g))
    R=anim.REST;L1=(R['shin.L'][0]-R['thigh.L'][0]).length+(R['foot.L'][0]-R['shin.L'][0]).length;sc=L1/ll*k;A1=(R['forearm.L'][0]-R['upperarm.L'][0]).length+(R['hand.L'][0]-R['forearm.L'][0]).length
    al=np.linalg.norm(P['LeftForeArm'][ia]-P['LeftArm'][ia])+np.linalg.norm(P['LeftHand'][ia]-P['LeftForeArm'][ia]);as_=A1/al*arms;ho=(R['thigh.L'][0]+R['thigh.R'][0])/2-R['hips'][0];deg=lambda e:[math.degrees(v) for v in e];fz=R['foot.L'][0].z
    out=[]
    for q,g in F:
        p=dict(anim.D0);H=M(g['Hips'].tolist());e=H.to_euler('YXZ');p['hr']=(math.degrees(e.x),math.degrees(e.y),math.degrees(e.z));mid=(q['LeftUpLeg']+q['RightUpLeg'])/2*sc;hp=Ve(mid.tolist())-H@ho;fz0=min(q['LeftFoot'][2],q['RightFoot'][2]);p['hp']=(hp.x,hp.y,hp.z-lower)
        S=H.transposed()@M(g['Spine1'].tolist());e=S.to_euler('ZYX');p['sp']=(math.degrees(e.x),math.degrees(e.y),math.degrees(e.z));K=M(g['Spine1'].tolist()).transposed()@M(g['Head'].tolist());e=K.to_euler('ZYX');p['nk']=(math.degrees(e.x),math.degrees(e.y),math.degrees(e.z))
        for s,c in(('Left','l'),('Right','r')):
            a_=q[s+'Foot']*sc;p[c+'a']=(a_[0],a_[1],max(.05,a_[2]));t=q[s+'ToeBase']-q[s+'Foot'];p[c+'fy']=(math.degrees(math.atan2(t[0],-t[1])),max(-35,min(60,-(math.degrees(math.atan2(t[2],np.hypot(t[0],t[1])))-pit[s]))));kn=q[s+'Leg']-(q[s+'UpLeg']+q[s+'Foot'])/2;p[c+'kp']=tuple(kn/max(1e-6,np.linalg.norm(kn))+np.array([0,-.25,0]))
            p['_'+c]=((q[s+'Hand']-q[s+'Arm'])*as_).tolist();el=q[s+'ForeArm']-(q[s+'Arm']+q[s+'Hand'])/2;el=el/max(1e-6,np.linalg.norm(el));ep=H.transposed()@Ve(el.tolist());p[c+'ep']=tuple(ep)
        O=anim.solve(p,{})
        for c,s in(('l','.L'),('r','.R')):
            w=O['upperarm'+s][0]+Ve(p.pop('_'+c));p[c+'m']=0.;p[c+'w']=tuple(w)
        out.append(p)
    ks=[k_ for k_ in out[0] if k_ in anim.D0 or k_ in('lkp','rkp')];A={k_:np.array([np.atleast_1d(np.array(p[k_],float)) for p in out]) for k_ in ks}
    for k_ in('hr','sp','nk','lfy','rfy'):A[k_]=np.degrees(np.unwrap(np.radians(A[k_]),axis=0))
    if calm:
        for k_ in('hr','nk'):c=np.median(A[k_],0);A[k_]=c*0+(A[k_]-c)*[.45,.45,.5] if k_=='nk' else np.stack([A[k_][:,0],A[k_][:,1],(A[k_][:,2]-c[2])*.4],1)
    from scipy.ndimage import gaussian_filter1d
    for k_ in A:A[k_]=gaussian_filter1d(A[k_],.8,axis=0,mode='nearest' if not move else 'wrap')
    if ov:
        n_=len(out)-ov;w=np.linspace(0,1,ov)[:,None];w=w*w*(3-2*w)
        for k_ in A:B=A[k_][:n_].copy();B[:ov]=A[k_][n_:n_+ov]*(1-w)+A[k_][:ov]*w;A[k_]=np.vstack([B,B[:1]])
    else:
        for k_ in A:
            e=A[k_][0]-A[k_][-1];u=np.linspace(-.5,.5,len(A[k_]))[:,None];A[k_]=A[k_]+e*u
    T=len(next(iter(A.values())))-1;end=dur or T/30
    def f(t):
        x=min(max(t/end,0),1)*T;i=min(int(x),T-1);u=x-i;r={}
        for k_ in A:
            v=A[k_][i]*(1-u)+A[k_][i+1]*u;r[k_]=float(v[0]) if k_ in anim.D0 and np.ndim(anim.D0[k_])==0 else tuple(float(q) for q in v)
        return r
    f.end=end;return f
REFP=None
def cycle(n,a=.3):
    """nájde jeden krokový cyklus: dva po sebe idúce dopady ľavej nohy"""
    G,P=load(n);d=P['Hips'][-1]-P['Hips'][0];u=d[:2]/np.linalg.norm(d[:2]);x=(P['LeftFoot'][:,:2]-P['Hips'][:,:2])@u;pk=[i for i in range(4,len(x)-4) if x[i]==x[max(0,i-9):i+10].max()];pk=[p for p in pk if p>a*30]
    v=np.linalg.norm(P['Hips'][pk[1]]-P['Hips'][pk[0]])/((pk[1]-pk[0])/30);return pk[0]/30,pk[1]/30,v

class Lz: # klip sa vypočíta až po načítaní konkrétnej kostry
    def __init__(s,*a,fk=None,**k):s.a=a;s.k=k;s.f=None;s.fk=fk or{}
    def get(s):
        if s.f is None:s.f=clip(*s.a,**s.k)
        return s.f
    @property
    def end(s):return s.get().end
    def __call__(s,t):
        p=s.get()(t)
        for q,v in s.fk.items():p[q]=v(t) if callable(v) else v
        return p
def walkc(n,**k):a,b,v=cycle(n);return Lz(n,a,b,dur=.98,move=True,**k)
