# jedlo do jedálne: cf0 prázdny podnos, cf1 hamburger, cf2 špagety, cf3 guláš, cf4 a cf5 rozjedené, cp* nádoby na pulte
# UVMap = vzorka v cf_fd, LM.x = zatienenie (0 tma, 1 plné svetlo), LM.y = 0 (v hre sa posunie na riadok svetla daného miesta)
import sys
exec(open('/home/claude/g/room.py').read().split("class Mb")[0] if "class Mb" in open('/home/claude/g/room.py').read() else open('/home/claude/g/room.py').read()[:open('/home/claude/g/room.py').read().index("def fin(")])
from mathutils.bvhtree import BVHTree
from mathutils import noise as NO
import bpy,math,random,numpy as np
from mathutils import Vector as V,Matrix
hxl=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
MT={}
def m_(n,c=None,r=.5,tex=None,nrm=None):
    mt(n,hxl(c) if c else(1,1,1),r,tex=tex,nrm=nrm);MT[n]=bpy.data.materials[n]
m_('cf_fd',None,.55,'cf_fd.jpg','cf_fd_n.jpg');m_('cf_fg',None,.17,'cf_fd.jpg','cf_fd_n.jpg');m_('cf_sg2',None,.5,'cf_sgn.jpg')
for n,c,r in(('cf_por','e6e0d0',.16),('cf_ta','2f6b60',.38),('cf_tb','9a4a26',.38),('cf_tc','34506a',.38),('cf_stl','a2a4a4',.25),('cf_stk','8a8c8c',.35),('cf_ppr','efe6d2',.9),('cf_prd','a33424',.6),('cf_jui','c8641e',.10),('cf_cup','cfd8d6',.14),('cf_ses','efdcae',.5),('cf_org','d9822a',.6)):m_(n,c,r)
CRU,PAT,LET,TOM,CHE,FRY,PAS,SAU,STW,POT,CAR,PEA,MAS,CHI,BRE,JEL=range(16)
TAU=2*math.pi;sn,cs=math.sin,math.cos
def SWT(i,u,v):u=.05+.9*min(1,max(0,u));v=.05+.9*min(1,max(0,v));r,c=divmod(i,4);return((c+u)/4,1-(r+1-v)/4)
class G_:
    def __init__(s,name):s.n=name;s.v=[];s.f=[];s.uv=[];s.m=[];s.ms=[];s.M=Matrix()
    def mi(s,m):
        if m not in s.ms:s.ms.append(m)
        return s.ms.index(m)
    def add(s,P,F,U,m): # U = uv na roh alebo na vrchol
        o=len(s.v);s.v+=[tuple(s.M@V(p)) for p in P];k=s.mi(m)
        for f in F:s.f.append(tuple(i+o for i in f));s.uv+=[U[i] for i in f];s.m.append(k)
    def grid(s,fn,nu,nv,sw,m='cf_fd',wu=False,uvf=None,flip=False):
        P=[];U=[]
        for j in range(nv+1):
            for i in range(nu+1):P.append(fn(i/nu,j/nv));u,v=uvf(i/nu,j/nv) if uvf else(i/nu,j/nv);U.append(SWT(sw,u,v) if sw is not None else(u,v))
        W=nu+1;o=len(s.v);s.v+=[tuple(s.M@V(p)) for p in P];k=s.mi(m);ix=lambda i,j:o+j*W+(0 if wu and i==nu else i)
        for j in range(nv):
            for i in range(nu):
                q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
                if flip:q=q[::-1]
                f=[];uu=[]
                for a,b in q:
                    p=ix(a,b)
                    if p not in f and not any((V(s.v[p])-V(s.v[t])).length<1e-7 for t in f):f.append(p);uu.append(U[b*W+a])
                if len(f)>2:s.f.append(tuple(f));s.uv+=uu;s.m.append(k)
    def rev(s,pr,c,sw,m='cf_fd',n=24,wob=0,disc=False,seed=0,sx=1,sy=1): # rotačné teleso (r,z) zdola nahor
        L=len(pr)-1;R0=max(p[0] for p in pr) or 1
        def fn(u,v):
            i=round(v*L);r,z=pr[i];a=u*TAU;k=1+wob*NO.noise(V((cs(a)*2+seed,sn(a)*2,z*40+seed)));return(c[0]+r*k*cs(a)*sx,c[1]+r*k*sn(a)*sy,c[2]+z)
        s.grid(fn,n,L,sw,m,True,(lambda u,v:(.5+.5*pr[round(v*L)][0]/R0*cs(u*TAU),.5+.5*pr[round(v*L)][0]/R0*sn(u*TAU))) if disc else None)
    def blob(s,c,r,sw,m='cf_fd',nu=10,nv=6,rg=.18,seed=0,sz=(1,1,1),rot=None):
        M=rot or Matrix.Identity(3)
        def fn(u,v):
            a=u*TAU;b=-math.pi/2+v*math.pi;d=V((cs(a)*cs(b),sn(a)*cs(b),sn(b)));k=r*(1+rg*NO.noise(d*1.7+V((seed*3.1,seed,0))));q=M@V((d.x*k*sz[0],d.y*k*sz[1],d.z*k*sz[2]));return(c[0]+q.x,c[1]+q.y,c[2]+q.z)
        s.grid(fn,nu,nv,sw,m,True)
    def box(s,c,d,sw,m='cf_fd',rot=None,bv=.12): # kúsok so zrazenými hranami
        M=rot or Matrix.Identity(3);P=[];F=[];U=[];b=min(d)*bv
        for ax in range(3):
            for sg in(1,-1):
                a1,a2=(ax+1)%3,(ax+2)%3;o=len(P)
                for p,q in((-1,-1),(1,-1),(1,1),(-1,1)):
                    x=[0,0,0];x[ax]=sg*d[ax]/2;x[a1]=p*(d[a1]/2-b);x[a2]=q*(d[a2]/2-b);P.append(tuple(V(c)+M@V(x)))
                    L=max(d);U.append(SWT(sw,.5+x[a1]/L*.9,.5+x[a2]/L*.9) if sw is not None else(0,0))
                F.append((o,o+1,o+2,o+3) if sg>0 else(o+3,o+2,o+1,o))
        # zrazené hrany: pospájať najbližšie rohy
        key=lambda i:(i//4)
        for ax in range(3):
            a1,a2=(ax+1)%3,(ax+2)%3
            for s1 in(0,1):
                for s2 in(0,1):
                    fa,fb=a1*2+s1,a2*2+s2;g1,g2=(1-2*s1),(1-2*s2);A=[i for i in range(fa*4,fa*4+4)];B=[i for i in range(fb*4,fb*4+4)]
                    Mi=M.transposed();loc=lambda i:Mi@(V(P[i])-V(c));A=sorted([i for i in A if loc(i)[a2]*g2>0],key=lambda i:loc(i)[ax]);B=sorted([i for i in B if loc(i)[a1]*g1>0],key=lambda i:loc(i)[ax]);f=(A[0],A[1],B[1],B[0]);nn=(V(P[f[1]])-V(P[f[0]])).cross(V(P[f[2]])-V(P[f[1]]));e=V((0,0,0));e[a1]=g1;e[a2]=g2
                    F.append(f if nn.dot(M@e)>0 else f[::-1])
        for sx in(1,-1):
            for sy in(1,-1):
                for sz_ in(1,-1):
                    g3=(sx,sy,sz_);f=[max(range(ax*2*4+(0 if g3[ax]>0 else 4),ax*2*4+(0 if g3[ax]>0 else 4)+4),key=lambda i:sum((M.transposed()@(V(P[i])-V(c)))[k]*g3[k] for k in range(3))) for ax in range(3)]
                    nn=(V(P[f[1]])-V(P[f[0]])).cross(V(P[f[2]])-V(P[f[1]]));F.append(tuple(f) if nn.dot(M@V(g3))>0 else tuple(f[::-1]))
        s.add(P,F,U,m)
    def tube(s,pts,r,sw,m='cf_fd',n=5,cap=False):
        P=[V(p) for p in pts];k=len(P);R_=[];up=V((0,0,1))
        for i in range(k):
            t=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized();a=t.cross(up)
            a=a.normalized() if a.length>1e-4 else V((1,0,0));b=t.cross(a);R_.append((a,b))
        rr=r if callable(r) else(lambda v:r)
        s.grid(lambda u,v:tuple(P[round(v*(k-1))]+(R_[round(v*(k-1))][0]*cs(u*TAU)+R_[round(v*(k-1))][1]*sn(u*TAU))*rr(v)),n,k-1,sw,m,True,lambda u,v:(u,(v*3)%1 if 0 else v))
    def at(s,x=0,y=0,z=0,rz=0,tx=0,sc=1):s.M=Matrix.Translation(V((x,y,z)))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(tx,4,'X')@Matrix.Scale(sc,4);return s
    def end(s,rays=28,dist=.16,floor=0.,amb=.0):
        me=bpy.data.meshes.new(s.n);me.from_pydata(s.v,[],s.f);me.update()
        for m in s.ms:me.materials.append(MT[m])
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',[True]*len(s.f));u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',[q for p in s.uv for q in p])
        # ostré hrany
        import bmesh as BM
        b=BM.new();b.from_mesh(me)
        for e in b.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(58):e.smooth=False
        b.to_mesh(me);b.free();o=bpy.data.objects.new(s.n,me);S.collection.objects.link(o)
        # zatienenie lúčmi: na roh plochy
        VV=[v.co.copy() for v in me.vertices];T=BVHTree.FromPolygons(VV,[tuple(p.vertices) for p in me.polygons]);me.update();N_=[v.normal.copy() for v in me.vertices];rg=random.Random(3);D_=[]
        for i in range(rays):z=1-(i+.5)/rays;a=i*2.39996;r=math.sqrt(1-z*z);D_.append(V((r*cs(a),r*sn(a),z)))
        ao=[]
        for p,n in zip(VV,N_):
            n=n if n.length>.5 else V((0,0,1));q=n.to_track_quat('Z','Y') ;k=0;w=0
            for d in D_:
                e=q@d;g=d.z
                w+=g
                if e.z<-.02 and p.z+e.z*dist<floor:continue
                h=T.ray_cast(p+n*.0012,e,dist)
                k+=g*(1 if h[0] is None else .55*min(1,h[3]/dist))
            f=k/w;ao.append(amb+(1-amb)*min(1,max(.02,(.10+.90*f**1.15)*(.70+.24*max(0,n.z)+.12*max(0,-n.y)))))
        l=me.uv_layers.new(name='LM');l.data.foreach_set('uv',[q for lp in me.loops for q in(ao[lp.vertex_index],0.)]);o['tri']=sum(len(f)-2 for f in s.f);print(s.n,o['tri'],flush=True);return o
RG=random.Random(11);U_=RG.uniform
Ry=lambda a,ax='Z':Matrix.Rotation(a,3,ax)
# ================= riad
def tray(g,m,w=.21,h=.15):
    def rr(w,h,r,n=5):
        o=[]
        for i,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for k in range(n+1):t=(i+k/n)*math.pi/2;o.append((a*(w-r)+r*cs(t),b*(h-r)+r*sn(t)))
        return o
    L=[(w-.016,h-.016,.025,0),(w-.002,h-.002,.034,.020),(w+.004,h+.004,.036,.021),(w+.004,h+.004,.036,.0175),(w-.003,h-.003,.034,.016),(w-.017,h-.017,.026,-.0)];L=[L[4],L[3],L[2],L[1],L[0]];Q=[rr(a,b,c) for a,b,c,_ in L];n=len(Q[0]);zs=[.014,.018,.0215,.020,.006]
    P=[(x,y,zs[i]) for i,q in enumerate(Q) for x,y in q];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(L)-1) for k in range(n)];g.add(P,F,[(0,0)]*len(P),m);B=rr(w-.016,h-.016,.025);g.add([(x,y,.006) for x,y in B],[tuple(range(n))],[(0,0)]*n,m)
    O=rr(w-.003,h-.003,.034);I_=rr(w-.02,h-.02,.028);g.add([(x,y,.016) for x,y in O]+[(x,y,0.) for x,y in I_],[(k+n,(k+1)%n+n,(k+1)%n,k) for k in range(n)],[(0,0)]*2*n,m)
def plate(g,r=.108,n=28):g.rev([(r*.55,0),(r*.62,.002),(r,.017),(r*1.005,.0195),(r*.985,.0205),(r*.68,.0075),(r*.60,.0055),(0,.0055)],(0,0,0),None,'cf_por',n)
def bowl(g,r=.088,n=28):g.rev([(r*.50,0),(r*.52,.006),(r*.84,.026),(r,.056),(r*.995,.0585),(r*.965,.058),(r*.80,.030),(r*.5,.014),(0,.012)],(0,0,0),None,'cf_por',n)
def fork(g,x,y,z,rz,sp=False):
    g.M=Matrix.Translation(V((x,y,z)))@Matrix.Rotation(rz,4,'Z')
    g.grid(lambda u,v:((.0035+.0035*abs(v-.3)+(.004*max(0,.2-v)))*(u*2-1),-.085+.115*v,.0035+.006*max(0,v-.55)+.0016*(1-(2*u-1)**2)),4,8,None,'cf_stl')
    if sp:g.grid(lambda u,v:((.0165*math.sin(math.pi*(.06+.94*v)**.8)+.002)*(u*2-1),.028+.055*v,.008-.0055*math.sin(math.pi*v)*(1-(2*u-1)**2)),8,8,None,'cf_stl')
    else:
        g.grid(lambda u,v:((.004+.008*min(1,v*1.6))*(u*2-1),.029+.022*v,.0068-.002*v),4,4,None,'cf_stl')
        for i in range(4):g.box((-.0098+i*.0065,.067,.0052),(.0030,.034,.0018),None,'cf_stl')
def milk(g):
    w=.031;h=.082;bt=[(-w,-w),(w,-w),(w,w),(-w,w)];cp=lambda a,b:((600+160*a)/2048,1-(1140-200*b)/2048)
    for i in range(4):a,b=bt[i],bt[(i+1)%4];g.add([(*a,0),(*b,0),(*b,h),(*a,h)],[(0,1,2,3)],[cp(.02,.01),cp(.98,.01),cp(.98,.99),cp(.02,.99)],'cf_sg2')
    for sg in(1,-1):g.add([(-w*sg,-w*sg,h),(w*sg,-w*sg,h),(w*sg*.96,-.002*sg,h+.027),(-w*sg*.96,-.002*sg,h+.027)],[(0,1,2,3)],[cp(.03,.94),cp(.06,.94),cp(.06,.97),cp(.03,.97)],'cf_sg2')
    for sg in(1,-1):g.add([(w*sg,-w*sg,h),(w*sg,w*sg,h),(w*.9*sg,0,h+.026)],[(0,1,2)],[cp(.03,.94),cp(.06,.94),cp(.06,.97)],'cf_sg2')
    g.box((0,0,h+.033),(.060,.0035,.016),None,'cf_ppr')
def cup(g,juice=True):g.rev([(.023,0),(.024,.003),(.032,.080),(.0325,.0815),(.0305,.081),(.0285,.060)],(0,0,0),None,'cf_cup',20);g.rev([(.0287,.060),(.0287,.0605),(0,.0607)],(0,0,0),None,'cf_jui' if juice else 'cf_por',20)
def napkin(g,w=.06):g.grid(lambda u,v:((u-.5)*w,(v-.5)*w*1.3,.002+.0035*abs(math.sin(u*5+v*2))+.001*v),6,6,None,'cf_ppr')
def apple(g,r=.035,sd=0):g.rev([(0,-.030),(.010,-.0335),(.022,-.030),(.033,-.012),(.0365,.008),(.031,.026),(.019,.0335),(.008,.030),(0,.022)],(0,0,.0335),JEL,'cf_fg',18,.03,seed=sd);g.tube([(0,0,.055),(.002,.001,.064),(.006,.002,.073)],.0014,PAT,n=4)
# ================= hamburger
def burger(g,lod=1,bite=False,sd=0):
    n=int(28*lod);r=.052;q=random.Random(sd+5)
    g.rev([(r*.86,0),(r*.97,.004),(r*1.02,.011),(r*.99,.019),(r*.90,.0215),(0,.0215)],(0,0,0),CRU,'cf_fd',n,.05,True,sd)
    nl=int(56*lod)
    for k in range(1 if lod<.9 else 2): # šalát so zvlneným okrajom
        g.grid(lambda u,v:((.022+(.040+.006*sn(u*TAU*3+k*2+sd))*v)*cs(u*TAU+k),(.022+(.040+.006*sn(u*TAU*3+k*2+sd))*v)*sn(u*TAU+k),.0235+k*.003+(.0065*sn(u*TAU*11+k*1.3+sd)+.004*sn(u*TAU*5+sd))*v*v-.004*v*v),nl,3,LET,'cf_fd',True,lambda u,v:(.5+.48*(.3+.7*v)*cs(u*TAU),.5+.48*(.3+.7*v)*sn(u*TAU)))
    g.rev([(r*.80,0),(r*1.0,.002),(r*1.05,.008),(r*1.02,.0145),(r*.90,.017),(0,.0175)],(0,0,.028),PAT,'cf_fd',n,.08,True,sd+2)
    M0=g.M.copy();g.M=M0@Matrix.Rotation(.5+sd,4,'Z') # syr: štvorec s ohnutými rohmi
    def ch(u,v):
        x,y=(u*2-1)*.053,(v*2-1)*.053;d=max(0,math.hypot(x,y)-.050);return(x*(1-d*3),y*(1-d*3),.0468-d*.85)
    g.grid(ch,int(12*lod),int(12*lod),CHE,'cf_fg');g.M=M0
    for a,b in((.021,.4),(.021,2.5),(.021,4.6)):
        g.rev([(.0275,0),(.0285,.0028),(.0275,.0056),(0,.0058)],(a*cs(b+sd),a*sn(b+sd),.0475),TOM,'cf_fg',int(18*lod),.02,True)
    pr=[(r*.92,0),(r*1.03,.004),(r*1.06,.011),(r*1.02,.020),(r*.90,.029),(r*.70,.0365),(r*.42,.0415),(r*.2,.043),(0,.0435)];g.rev(pr,(0,0,.053),CRU,'cf_fg' if 0 else 'cf_fd',n,.05,True,sd+4)
    for i in range(int(46*lod)): # sezam
        t=i*2.39996+q.uniform(-.2,.2);d=math.sqrt((i+.5)/int(46*lod))*.88;rr=d*r;z=next(pr[k][1]+(pr[k-1][1]-pr[k][1])*(rr-pr[k][0])/(pr[k-1][0]-pr[k][0]) for k in range(3,len(pr)) if pr[k][0]<=rr);nn=V((cs(t)*d*.75,sn(t)*d*.75,1.1-d*.5)).normalized();R_=nn.to_track_quat('Z','Y').to_matrix()@Ry(q.uniform(0,6));g.blob((rr*cs(t),rr*sn(t),.053+z+.0006),.0026,None,'cf_ses',5,3,0,0,(.62,1.05,.42),R_)
def fries(g,n=30,sc=1,sd=0,box=True):
    q=random.Random(sd+2)
    if box: # papierová krabička
        a,b,h=.034,.020,.050;c,d=.043,.026
        B_=[(-a,-b),(a,-b),(a,b),(-a,b)];T=[(-c,-d),(c,-d),(c,d),(-c,d)];H_=[h,h,h+.022,h+.022]
        for i in range(4):j=(i+1)%4;f=[(*B_[i],0),(*B_[j],0),(*T[j],H_[j]),(*T[i],H_[i])];g.add(f,[(0,1,2,3)],[(0,0)]*4,'cf_prd');g.add([(x*.985,y*.97,z) for x,y,z in f],[(3,2,1,0)],[(0,0)]*4,'cf_ppr')
        for i in range(n):x=q.uniform(-.033,.033);y=q.uniform(-.016,.017);L=q.uniform(.052,.084);R_=Ry(x*5+q.uniform(-.16,.16),'Y')@Ry(q.uniform(-.20,.12),'X')@Ry(q.uniform(0,3));g.box((x,y,.030+L*.42),(.0072,.0072,L),FRY,'cf_fd',R_,.16)
    else:
        for i in range(n):a=q.uniform(0,TAU);d=.034*math.sqrt(q.random())*sc;g.box((d*cs(a),d*sn(a),.006+.020*(1-d/.036/sc)*q.random()+.003*(i%3)),(q.uniform(.045,.070),.0072,.0072),FRY,'cf_fd',Ry(q.uniform(0,6))@Ry(q.uniform(-.3,.3),'Y'),.16)
def ketchup(g,r=.016):g.rev([(r,0),(r*.98,.003),(r*.6,.007),(r*.25,.0095),(0,.0125)],(0,0,0),SAU,'cf_fg',14,.10,True)
def leaf(g,c,L,rz,sw=LET,tl=.25):
    M0=g.M.copy();g.M=M0@Matrix.Translation(V(c))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-tl,4,'Y')
    for k in(0,1):g.grid(lambda u,v:(L*v,(u-.5)*L*.62*sn(math.pi*(.04+.92*v)),.10*L*sn(v*3)-.22*L*abs(u-.5)*-1-(.0003*k)),4,6,sw,'cf_fd',False,lambda u,v:(.5+.45*v*cs((u-.5)*1.3),.5+.45*v*sn((u-.5)*1.3)),flip=bool(k))
    g.M=M0
# ================= špagety
def strands(g,n,rx,ry,h,sd=0,rs=.0021,seg=18,k=4,z0=.008,sq=0):
    q=random.Random(sd+9)
    for i in range(n): # každý rezanec je oblúk položený na kopček
        a0=i*2.39996;f=math.sqrt((i+.5)/n)*(.98 if i%3 else .5);cx,cy=f*cs(a0)*.62,f*sn(a0)*.62;R0=q.uniform(.20,.50);w=q.choice((1,-1))*q.uniform(2.6,5.2);a1=q.uniform(0,TAU);P=[];ph=q.uniform(0,6);top=q.uniform(-.004,.005)
        for j in range(seg+1):
            t=j/seg;r_=R0*(1+.30*sn(t*5+ph));x=cx+r_*cs(a1+w*t);y=cy+r_*sn(a1+w*t);d=math.hypot(x,y)
            if d>.97:x,y=x/d*.97,y/d*.97;d=.97
            e=(1/max(abs(x)/d,abs(y)/d)**sq) if d>.01 else 1
            P.append((x*rx*e,y*ry*e,z0+h*(1-d*d)**.75*(.93+.07*sn(t*7+ph))+top+.0015*sn(t*19+ph)))
        g.tube(P,rs,PAS,'cf_fg' if i%3==0 else 'cf_fd',k)
def dome(g,rx,ry,h,sw,m,z0=.006,n=24,l=6,seed=0,am=.06):
    def fn(u,v):a=u*TAU;r=1-v;q=1+am*NO.noise(V((cs(a)*r*3+seed,sn(a)*r*3,seed)))*2;e=1+(.10*NO.noise(V((cs(a)*1.6+seed,sn(a)*1.6,3)))*2 if r>.2 else 0);return(rx*r*cs(a)*e,ry*r*sn(a)*e,z0+h*(1-r*r)**.7*q)
    g.grid(fn,n,l,sw,m,True,lambda u,v:(.5+.48*(1-v)*cs(u*TAU),.5+.48*(1-v)*sn(u*TAU)))
def meatball(g,x,y,z,r=.0155,sd=0):g.blob((x,y,z),r,PAT,'cf_fd',14,9,.13,sd);M0=g.M.copy();g.M=M0@Matrix.Translation(V((x,y,z)));g.grid(lambda u,v:tuple((V((cs(u*TAU)*sn(v*1.35),sn(u*TAU)*sn(v*1.35),cs(v*1.35)))*r*(1.11+.05*NO.noise(V((cs(u*TAU)*2,sn(u*TAU)*2,sd))))*(1-.10*v*v))),12,4,SAU,'cf_fg',True,flip=True);g.M=M0
def spagh(g,sd=0,half=False):
    n=18 if half else 46;dome(g,.064,.060,.013 if half else .024,PAS,'cf_fd',.004);strands(g,n,.078,.074,.020 if half else .033,sd,seg=14)
    g.at(g.M.translation.x,g.M.translation.y,g.M.translation.z) if 0 else None
    M0=g.M.copy();g.M=M0@Matrix.Translation(V((.002,0,.021 if not half else .010)));dome(g,.050,.047,.023,SAU,'cf_fg',0,28,7,sd+1.5,.12);g.M=M0
    for i,(x,y,z) in enumerate(((.018,.010,.046),(-.016,.014,.047),(.002,-.020,.046)) if not half else((.018,.006,.032),)):meatball(g,x,y,z,sd=i+sd)
    if not half:[leaf(g,(.0,.0,.054),.022,a,PEA,.35) for a in(.4,2.3,4.2)]
# ================= guláš
def stew(g,r=.080,z=.047,sd=0,n=22,rect=None):
    q=random.Random(sd+1)
    if rect:w,h=rect;g.grid(lambda u,v:((u-.5)*w,(v-.5)*h,z+.0025*NO.noise(V((u*9+sd,v*9,0)))),26,26,STW,'cf_fg')
    else:g.grid(lambda u,v:(r*(1-v)*cs(u*TAU),r*(1-v)*sn(u*TAU),z+.0015*NO.noise(V((cs(u*TAU)*(1-v)*5+sd,sn(u*TAU)*(1-v)*5,0)))),28,6,STW,'cf_fg',True,lambda u,v:(.5+.48*(1-v)*cs(u*TAU),.5+.48*(1-v)*sn(u*TAU)))
    for i in range(n):
        if rect:x,y=q.uniform(-.46,.46)*w,q.uniform(-.46,.46)*h
        else:a=i*2.39996;d=math.sqrt((i+.4)/n)*r*.86;x,y=d*cs(a),d*sn(a)
        k=i%5;R_=Ry(q.uniform(0,6))@Ry(q.uniform(-.5,.5),'X')@Ry(q.uniform(-.5,.5),'Y')
        if k in(0,3):g.blob((x,y,z+.006),.0145,PAT,'cf_fg',9,6,.45,i,(1.15,.9,.8),R_)
        elif k==1:g.box((x,y,z+.005),(.021,.019,.017),POT,'cf_fg',R_,.2)
        elif k==2:M0=g.M.copy();g.M=M0@Matrix.Translation(V((x,y,z+.0045)))@R_.to_4x4();g.rev([(.0095,-.003),(.0105,0),(.0095,.003),(0,.0032)],(0,0,0),CAR,'cf_fg',12,0,True);g.M=M0
        else:[g.blob((x+q.uniform(-.008,.008),y+q.uniform(-.008,.008),z+.0045),.0048,PEA,'cf_fg',7,5,.05,i) for _ in range(2)]
def roll(g,sd=0):
    g.grid(lambda u,v:((lambda a,b:(.046*sn(b)*cs(a)*(1+.04*sn(a*3)),.031*sn(b)*sn(a),.020+.023*cs(b)*(1 if cs(b)>0 else .8)+(.0035*max(0,sn((.046*sn(b)*cs(a))*190))*max(0,cs(b)))))(u*TAU,math.pi*(1-v))),26,12,CRU,'cf_fd',True,lambda u,v:(.5+.48*sn(math.pi*(1-v))*cs(u*TAU),.5+.48*sn(math.pi*(1-v))*sn(u*TAU)))
OBJ={}
def side(g,z=.006,ap=True,mk=True,fk=True,cu=True):
    if mk:g.at(.150,.082,z,.25);milk(g)
    if cu:g.at(.152,.0,z);cup(g)
    if ap:g.at(.143,-.088,z,1.);apple(g,sd=2)
    if fk:g.at(-.176,.0,z);napkin(g,.05);fork(g,-.176,.005,z+.006,.04)
def mk(n,tc,fn,**k):g=G_(n);tray(g,tc);fn(g);OBJ[n]=g.end(**k)
def f0(g):g.at(-.03,0,.006);plate(g);side(g,ap=False,mk=False)
def f1(g):g.at(-.035,.005,.006);plate(g,.112);g.at(-.065,.018,.0125,.3);burger(g);g.at(.020,-.030,.0125,.5);fries(g,24,sd=1,box=False);g.at(.012,.045,.012);ketchup(g);side(g,ap=True)
def f2(g):g.at(-.035,.0,.006);plate(g,.116);g.at(-.035,0,.011);spagh(g);side(g,ap=True)
def f3(g):g.at(-.055,.022,.006);bowl(g,.092);g.at(-.055,.022,.006);stew(g,.0845,.047);g.at(.060,-.085,.008,.3);roll(g);side(g,ap=False);
def f4(g): # rozjedený hamburger a krabička hranoliek
    g.at(-.055,.03,.006);plate(g,.100);g.at(-.055,.030,.0125,1.2);burger(g,1.,sd=3);g.at(.062,-.045,.006,-.25);fries(g,24,sd=4);g.at(-.085,-.080,.006);ketchup(g,.014);side(g,ap=True,mk=True)
def f5(g):g.at(-.035,.0,.006);plate(g,.116);g.at(-.028,.006,.011);spagh(g,6,True);g.at(.070,.095,.008,1.1);roll(g,2);side(g,ap=False)
if 'nofood' not in sys.argv:
    mk('cf0','cf_tb',f0);mk('cf1','cf_ta',f1);mk('cf2','cf_tb',f2);mk('cf3','cf_tc',f3);mk('cf4','cf_tb',f4);mk('cf5','cf_ta',f5)
# ================= nádoby na pulte .55 x .62, hĺbka .07 (dno z=-.05, okraj z=.022)
PW,PH_=.5635,.612
def pan(g,dp=.055,m='cf_stl'):
    w,h=PW/2,PH_/2;q=lambda a,z:[(-w+a,-h+a,z),(w-a,-h+a,z),(w-a,h-a,z),(-w+a,h-a,z)]
    L=[(q(0,.004)),(q(0,.0105)),(q(.018,.0105)),(q(.026,0)),(q(.040,-dp))]
    for i in range(4):
        for k in range(4):g.add([L[i][k],L[i][(k+1)%4],L[i+1][(k+1)%4],L[i+1][k]],[(0,1,2,3)],[(0,0)]*4,m)
    g.add(L[4],[(0,1,2,3)],[(0,0)]*4,'cf_stk')
def hump(w,h,z0,ht,am,f,sd):return lambda u,v:((u-.5)*w,(v-.5)*h,z0+ht*(sn(math.pi*min(1,max(0,u)))*sn(math.pi*min(1,max(0,v))))**.5+am*NO.noise(V((u*f+sd,v*f,sd))))
def spoon(g,x,y,z,rz,L=.30,m='cf_stl'):
    g.M=Matrix.Translation(V((x,y,z)))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(.50,4,'X');g.tube([(0,0,0),(0,.10,.0),(0,.2,.0),(0,L,.004)],lambda v:.0042+.002*v,None,m,7);g.grid(lambda u,v:((.034*math.sqrt(max(0,1-(2*v-1)**2))+.0005)*(2*u-1),-.085+.09*v,-.016*(1-(2*v-1)**2)*(1-(2*u-1)**2)+.002),8,8,None,m);g.grid(lambda u,v:((.034*math.sqrt(max(0,1-(2*v-1)**2))+.0005)*(2*u-1),-.085+.09*v,-.016*(1-(2*v-1)**2)*(1-(2*u-1)**2)+.0005),8,8,None,m,flip=True)
def P(n,fn,**k):g=G_(n);pan(g);fn(g);OBJ[n]=g.end(dist=.10,floor=-.3,amb=.38,**k)
def c_bur(g):
    k=0
    for i in range(4):
        for j in range(4):g.at(-.190+i*.127+U_(-.004,.004),-.205+j*.137+U_(-.005,.005),-.035,U_(0,6));g.M=g.M@Matrix.Scale(1.02,4);burger(g,.72,sd=k);k+=1
def c_fry(g):
    g.at(0,0,0);g.grid(hump(.47,.52,-.035,.05,.02,6,2),18,18,FRY)
    for i in range(330):x,y=U_(-.22,.22),U_(-.25,.25);e=(sn(math.pi*(x/.5+.5))*sn(math.pi*(y/.56+.5)));g.box((x,y,-.026+.056*max(0,e)**.5+U_(-.002,.016)),(U_(.05,.08),.0082,.0082),FRY,'cf_fd',Ry(U_(0,6))@Ry(U_(-.45,.45),'Y'),.15)
def c_chi(g):
    for i in range(4):
        for j in range(4):
            g.M=Matrix.Translation(V((-.180+i*.120+U_(-.008,.008),-.195+j*.130+U_(-.008,.008),.0+.012*((i+j)%2))))@Matrix.Rotation(U_(-.4,.4)+(math.pi if (i+j)%2 else 0),4,'Z')@Matrix.Rotation(U_(-.1,.1),4,'Y')@Matrix.Scale(1.36,4)
            pr=[(0,.0),(.016,.006),(.030,.022),(.034,.045),(.029,.068),(.018,.090),(.0105,.105),(.0085,.112)];sd=i*7+j
            g.grid(lambda u,v:(lambda k,a:(lambda r,l:((r*(1+.13*NO.noise(V((cs(a)*2.2+sd,sn(a)*2.2,l*50)))))*cs(a),l-.06,(r*(1+.13*NO.noise(V((cs(a)*2.2+sd,sn(a)*2.2,l*50)))))*sn(a)))(*pr[k]))(round(v*7),-u*TAU),14,7,CHI,'cf_fd',True)
            g.tube([(0,.05,0),(0,.062,0),(0,.074,0),(0,.080,0)],lambda v:.0062+(.004 if .4<v<1 else 0),None,'cf_ses',8)
def c_spg(g):
    g.at();g.grid(hump(.48,.53,-.048,.050,.01,5,3),20,20,PAS);strands(g,200,.226,.250,.062,4,.0032,15,4,-.026,1.)
def c_mbl(g):
    g.at();g.grid(lambda u,v:((u-.5)*.49,(v-.5)*.54,-.004+.006*NO.noise(V((u*8,v*8,1)))),28,28,SAU,'cf_fg')
    for i in range(26):g.at();a=i*2.39996;d=math.sqrt((i+.5)/26);meatball(g,.205*d*cs(a)*1.05,.235*d*sn(a)*1.05,.006+U_(-.003,.004),.0235,i)
    for i in range(9):g.at();leaf(g,(U_(-.18,.18),U_(-.2,.2),.018),.030,U_(0,6),PEA,.2)
def c_stw(g):g.at();stew(g,z=-.002,rect=(.49,.54),n=190,sd=3)
def c_msh(g):
    g.at()
    def fn(u,v):x,y=u-.5,v-.5;r=math.hypot(x,y)*2;a=math.atan2(y,x);b=sn(math.pi*u)*sn(math.pi*v);return(x*.49,y*.54,-.030+.072*max(0,b)**.5+.009*sn(r*26-a*2)*b+.006*NO.noise(V((u*14,v*14,2))))
    g.grid(fn,46,46,MAS);g.box((.01,.0,.050),(.050,.042,.018),CHE,'cf_fg',Ry(.5)@Ry(.08,'X'),.2);dome(g,.055,.048,.005,CHE,'cf_fg',.040,20,4,3)
    for i in range(50):x,y=U_(-.15,.15),U_(-.17,.17);u,v=x/.49+.5,y/.54+.5;g.box((x,y,fn(u,v)[2]+.001),(.006,.0025,.0012),PEA,'cf_fd',Ry(U_(0,6)),.1)
def c_pea(g):
    g.at();g.grid(hump(.48,.53,-.032,.038,.004,9,5),16,16,PEA)
    for i in range(640):
        x,y=U_(-.225,.225),U_(-.25,.25);e=max(0,sn(math.pi*(x/.48+.5))*sn(math.pi*(y/.53+.5)))**.5;z=-.021+.040*e+U_(0,.010)
        if i%4==0:g.box((x,y,z+.002),(.0125,.0125,.0125),CAR,'cf_fg',Ry(U_(0,6))@Ry(U_(0,1),'X'),.14)
        else:g.blob((x,y,z),.0078,PEA,'cf_fg',6,4,.05,i)
def c_sal(g):
    g.at();g.grid(hump(.48,.53,-.035,.050,.02,7,6),14,14,LET)
    for i in range(210):x,y=U_(-.21,.21),U_(-.235,.235);e=max(0,sn(math.pi*(x/.5+.5))*sn(math.pi*(y/.56+.5)))**.5;leaf(g,(x,y,-.022+.056*e+U_(-.004,.010)),U_(.045,.075),U_(0,6),LET,U_(.0,.7))
    for i in range(20):
        x,y=U_(-.19,.19),U_(-.21,.21);e=max(0,sn(math.pi*(x/.5+.5))*sn(math.pi*(y/.56+.5)))**.5;g.M=Matrix.Translation(V((x,y,.012+.056*e)))@Matrix.Rotation(U_(0,6),4,'Z')@Matrix.Rotation(U_(-.6,.6),4,'X')
        if i%2:g.rev([(.0245,-.0025),(.0255,0),(.0245,.0025),(0,.003)],(0,0,0),TOM,'cf_fg',16,.02,True)
        else:g.rev([(.0205,-.002),(.0215,0),(.0205,.002),(.017,.0024)],(0,0,0),PEA,'cf_fg',16);g.rev([(.0172,.0022),(0,.0026)],(0,0,0),MAS,'cf_fg',16)
def c_jel(g):
    for i in range(4):
        for j in range(4):
            g.at(-.180+i*.120,-.200+j*.133,-.050);g.rev([(.026,0),(.028,.003),(.040,.060),(.041,.0615),(.039,.061),(.0365,.050)],(0,0,0),None,'cf_cup',18);o=(i+j)%3==0;g.rev([(.0367,.050),(.030,.0545),(0,.0565)],(0,0,0),None if o else JEL,'cf_jui' if o else 'cf_fg',18,0,not o);g.rev([(.016,.054),(.017,.060),(.012,.064),(.013,.068),(.008,.072),(.003,.079),(0,.080)],(0,0,0),None,'cf_por',14,.15);g.blob((0,0,.083),.0062,JEL,'cf_fg',8,6,0)
def c_pie(g): # dva okrúhle koláče s mriežkou, jeden nakrojený
    for k,(y,cut) in enumerate(((-.145,0),(.145,1))):
        g.at(0,y,-.020);r=.125;A0,A1=(0,TAU) if not cut else(.55,TAU-.30);g.rev([(r*.8,-.004),(r*1.02,.020),(r*1.05,.022),(r*.79,-.001),(0,-.001)],(0,0,0),None,'cf_stl',30)
        an=lambda u:A0+(A1-A0)*u
        g.grid(lambda u,v:((r*.90)*(1-v)*cs(an(u)),(r*.90)*(1-v)*sn(an(u)),.022+.004*NO.noise(V((cs(an(u))*(1-v)*6,sn(an(u))*(1-v)*6,k)))),40,7,JEL,'cf_fg',not cut)
        g.grid(lambda u,v:(lambda b,w:((r*(.96+.075*cs(b)))*cs(an(u)),(r*(.96+.075*cs(b)))*sn(an(u)),.026+.0095*sn(b)*(1+.35*sn(an(u)*26))))(-v*TAU*.5+math.pi if 0 else math.pi-v*math.pi*1.2,0),110 if not cut else 96,6,CRU,'cf_fd',not cut)
        for q in range(-3,4):
            for ax in(0,1):
                o=q*.033;L=math.sqrt(max(0,(r*.93)**2-o*o));m_s=18;pts=[]
                for s_ in range(m_s+1):
                    t=-L+2*L*s_/m_s;x,y_=(t,o) if ax==0 else(o,t);pts.append((x,y_,.029+.0035*(1 if (round(t/.033)+q+ax)%2 else -1)*.8))
                run=[]
                for p in pts+[None]:
                    a=(math.atan2(p[1],p[0])%TAU) if p else 0
                    if p and(not cut or A0+.03<a<A1-.03):run.append(p)
                    else:
                        if len(run)>2:g.tube(run,.0056,CRU,'cf_fd',6)
                        run=[]
        if cut:
            for a in(A0,A1):d=(cs(a),sn(a));g.add([(0,0,.0),(d[0]*r,d[1]*r,.0),(d[0]*r,d[1]*r,.026),(0,0,.024)],[(0,1,2,3),(3,2,1,0)],[SWT(JEL,.1,.1),SWT(JEL,.9,.1),SWT(JEL,.9,.4),SWT(JEL,.1,.4)],'cf_fg')
if 'nofood' not in sys.argv:
    for n,f in(('cp_bur',c_bur),('cp_fry',c_fry),('cp_chi',c_chi),('cp_spg',c_spg),('cp_mbl',c_mbl),('cp_stw',c_stw),('cp_msh',c_msh),('cp_pea',c_pea),('cp_sal',c_sal),('cp_jel',c_jel),('cp_pie',c_pie)):P(n,f,rays=20)
    bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/cafood.blend')
