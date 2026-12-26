import bpy,json,math,numpy as np
from mathutils import Vector as Ve,Matrix as M,Quaternion as Q,Euler
from scipy.interpolate import PchipInterpolator
FPS=30
rig=None;REST={};LOC={}
def init():
    global rig
    rig=bpy.data.objects['rig']
    for b in rig.data.bones:REST[b.name]=(b.head_local.copy(),b.tail_local.copy(),b.matrix_local.to_3x3().copy(),b.parent.name if b.parent else None)
R_=math.radians
def rot(ax,d):return M.Rotation(R_(d),3,ax)
def frame(d,n):
    d=d.normalized();n=(n-d*n.dot(d)).normalized();return M((d,n,d.cross(n))).transposed()
SP=['spine05','spine04','spine03','spine02','spine01'];SW=[.22,.22,.22,.2,.14];NK=['neck01','neck02','neck03','head'];NW=[.2,.2,.2,.4]
CH=Ve((0,-.009,1.138))
D0=dict(hp=(0,.053,.672),hr=(0,0,0),sp=(3,0,0),nk=(0,0,0),
 lw=(0,0,0),rw=(0,0,0),lc=(.215,-.075,.705),rc=(-.215,-.075,.705),lm=1.,rm=1.,   # m: 1 chest-local, 0 world
 lfd=(0,-.1,-1),lpd=(-1,0,0),rfd=(0,-.1,-1),rpd=(1,0,0),lo=0.,ro=0.,               # hand orientation override weight (world)
 lep=(.35,.8,-.2),rep=(-.35,.8,-.2),lf=.28,rf=.28,lsh=(0,0),rsh=(0,0),
 la=(.085,.0,.055),ra=(-.085,.0,.055),lfy=(8,0),rfy=(-8,0),kp=(0,-1,.15),ks=.12,toe=(0,0),
 ri=1.,ti=1.,blink=0.,smile=.12,yawn=0.,brow=0.,frown=0.,look=(0,0))
def solve(p,P):
    """p: params -> dict bone->(pos,D)"""
    O={}
    Hd=rot('Z',p['hr'][2])@rot('X',p['hr'][0])@rot('Y',p['hr'][1])
    O['hips']=(Ve(p['hp']),Hd)
    def child(b,Dn=None):
        h,t,r,par=REST[b];pp,pd=O[par];pos=pp+pd@(h-REST[par][0]);O[b]=(pos,Dn if Dn is not None else pd.copy());return pos
    f,s,t=p['sp']
    for b,w in zip(SP,SW):child(b,O[REST[b][3]][1]@rot('X',f*w)@rot('Y',s*w)@rot('Z',t*w))
    f,s,t=p['nk']
    for b,w in zip(NK,NW):child(b,O[REST[b][3]][1]@rot('X',f*w)@rot('Y',s*w)@rot('Z',t*w))
    child('jaw',O['head'][1]@rot('X',p['yawn']*17))
    for sd in '.L','.R':child('eye'+sd,O['head'][1]@rot('Z',p['look'][0])@rot('X',p['look'][1]))
    cp,cd=O['spine01'];cb=lambda q:cp+cd@(Ve(q)-REST['spine01'][0])
    for sd,sg,k in(('.L',1,'l'),('.R',-1,'r')):
        up,fw=p[k+'sh']
        child('clavicle'+sd,cd@rot('Y',-sg*up)@rot('Z',-sg*fw));child('shoulder'+sd,O['clavicle'+sd][1]@rot('Y',-sg*up*.6))
        sp=child('upperarm'+sd)
        w=p[k+'m'];tg=Ve(p[k+'w'])*(1-w)+cb(p[k+'c'])*w
        a,b,c=REST['upperarm'+sd][0],REST['forearm'+sd][0],REST['hand'+sd][0];l1=(b-a).length;l2=(c-b).length
        d=tg-sp;L=min(max(d.length,.06),(l1+l2)*.995);d.normalize();tg=sp+d*L
        pole=Hd@Ve(p[k+'ep']);pole=(pole-d*pole.dot(d)).normalized()
        x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));el=sp+d*x+pole*h
        n=(el-sp).cross(tg-el)
        rn=(b-a).cross(c-b)
        O['upperarm'+sd]=(sp,frame(el-sp,n)@frame(b-a,rn).transposed())
        Df=frame(tg-el,n)@frame(c-b,rn).transposed();O['forearm'+sd]=(el,Df)
        # rest palm/finger frame
        hw=REST['hand'+sd][0];k3=REST['finger3-1'+sd][0];fd0=(k3-hw).normalized();acr=(REST['finger2-1'+sd][0]-REST['finger5-1'+sd][0]);pn0=fd0.cross(acr).normalized()*sg
        # palm normal must point to palm: fingers curl toward it
        cu=REST['finger3-3'+sd][1]-REST['finger3-1'+sd][0];cu=cu-fd0*cu.dot(fd0)
        if cu.dot(pn0)<0:pn0=-pn0
        Dh=Df
        ow=p[k+'o']
        if ow>0:
            T=frame(Ve(p[k+'fd']),Ve(p[k+'pd']))@frame(fd0,pn0).transposed();Dh=Df.to_quaternion().slerp(T.to_quaternion(),ow).to_matrix()
        O['hand'+sd]=(tg,Dh)
        # twist bone: half the roll of hand about forearm axis
        ax=(tg-el).normalized();rel=(Dh@Df.transposed()).to_quaternion();tw=2*math.atan2(Ve((rel.x,rel.y,rel.z)).dot(ax),rel.w);tw=(tw+math.pi)%(2*math.pi)-math.pi
        O['twist'+sd]=(el+Df@(REST['twist'+sd][0]-b),M.Rotation(tw*.6,3,ax)@Df)
        cr=p[k+'f']
        for i in range(1,6):
            for j in 1,2,3:
                b_=f'finger{i}-{j}'+sd;fd=(REST[b_][1]-REST[b_][0]).normalized()
                axr=fd0.cross(pn0) if i>1 else (fd0*.75+pn0*.3).cross(pn0*.2-fd0.cross(pn0)*0+ (REST['finger5-1'+sd][0]-REST['finger2-1'+sd][0]).normalized())
                an=(cr*(70 if j==1 else 95 if j==2 else 62)-10*(j==1)) if i>1 else cr*(18 if j==1 else 38)
                if i>1:an*=1+.06*(i-2)
                if i==2 and sd=='.R':an*=p['ri']
                if i==1:an*=p['ti']
                child(b_,O[REST[b_][3]][1]@M.Rotation(R_(an),3,axr.normalized()))
    for sd,sg,k in(('.L',1,'l'),('.R',-1,'r')):
        hp=O['hips'][0]+Hd@(REST['thigh'+sd][0]-REST['hips'][0])
        a,b,c=REST['thigh'+sd][0],REST['shin'+sd][0],REST['foot'+sd][0];l1=(b-a).length;l2=(c-b).length
        tg=Ve(p[k+'a']);d=tg-hp;L=min(d.length,(l1+l2)*.997)
        if d.length>(l1+l2)*1.0:P['reach']=max(P.get('reach',0),d.length-(l1+l2))
        d.normalize();tg=hp+d*L
        kp=Ve(p['kp']);kp.x+=sg*p['ks'];pole=rot('Z',p['hr'][2])@kp if k+'kp' not in p else Ve(p[k+'kp']);pole=(pole-d*pole.dot(d)).normalized()
        x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));kn=hp+d*x+pole*h
        n=(kn-hp).cross(tg-kn);rn=(b-a).cross(c-b)
        if n.length<1e-7:n=d.cross(-pole)
        O['thigh'+sd]=(hp,frame(kn-hp,n)@frame(b-a,rn).transposed());O['shin'+sd]=(kn,frame(tg-kn,n)@frame(c-b,rn).transposed())
        y,pt=p[k+'fy'];Df=rot('Z',y)@rot('X',pt);O['foot'+sd]=(tg,Df);child('toes'+sd,Df@rot('X',-p['toe'][0 if sg>0 else 1]))
    return O
def keys(K):
    """K list of (t,dict) -> function t->params"""
    cur=dict(D0);T=[];S=[]
    allk=[]
    for t,d in K:
        cur=dict(cur);cur.update(d);allk.append((t,cur))
    ts=[t for t,_ in allk];fn={}
    for k in D0:
        a=np.array([np.atleast_1d(np.array(d[k],float)) for _,d in allk]);fn[k]=PchipInterpolator(ts,a,axis=0) if len(ts)>1 else (lambda t,a=a:a[0])
    def f(t):
        t=min(max(t,ts[0]),ts[-1]);r={}
        for k in D0:
            v=fn[k](t);r[k]=float(v[0]) if np.ndim(D0[k])==0 else tuple(float(x) for x in v)
        return r
    f.end=ts[-1];f.last=allk[-1][1];f.first=allk[0][1];return f
# =================== room constants
BZ=.36;BX=-1.60;LY=.19
A90=dict()
lie=dict(hp=(BX,LY+.684,BZ+.030),hr=(-90,0,0),sp=(4,0,0),nk=(16,0,-14),
  la=(BX+.10,LY+.075,BZ+.045),ra=(BX-.09,LY+.075,BZ+.045),lfy=(14,-78),rfy=(-14,-78),kp=(0,-.1,1),
  lm=0.,rm=0.,lw=(BX+.10,LY+.78,BZ+.205),lo=1.,lfd=(-.9,-.4,-.10),lpd=(-.1,0,-1),lep=(.9,.1,-.2),
  rw=(BX-.27,LY+1.14,BZ+.06),ro=1.,rfd=(.35,.9,.0),rpd=(.1,0,1),rep=(-1,.0,-.5),lf=.3,rf=.42,
  blink=1.,smile=.1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sleep(t):
    p=dict(D0);p.update(lie);b=.5-.5*math.cos(2*math.pi*t/4.2)
    p['sp']=(4-2.2*b,0,0);p['lsh']=(2.2*b,0);p['rsh']=(2.2*b,0);p['lw']=add(p['lw'],(0,.002*b,.007*b));p['nk']=(16-.9*b,0,-14);return p
sleep.end=4.2
# seated on bed edge, facing +x (yaw 90)
SY=.80
sitb=dict(hp=(-1.335,SY,BZ+.050),hr=(-4,0,90),sp=(20,0,0),nk=(6,0,0),kp=(0,-1,1.),ks=.10,
  la=(-.955,SY+.085,.055),ra=(-.945,SY-.085,.055),lfy=(97,0),rfy=(83,0),
  lm=0.,rm=0.,lw=(-1.235,SY+.215,BZ+.045),rw=(-1.235,SY-.215,BZ+.045),lo=1.,ro=1.,lfd=(.8,.25,-.55),lpd=(-.4,0,-1),rfd=(.8,-.25,-.55),rpd=(-.4,0,-1),
  lep=(.5,.85,-.0),rep=(-.5,.85,-.0),lf=.2,rf=.2)
AL=(-1.005,1.405,.515) # alarm button
wake=keys([
 (0,lie),
 (.5,dict(brow=.0,frown=.5,blink=1.,nk=(16,0,-8))),
 (.95,dict(blink=.55,frown=.75,nk=(17,0,4))),
 (1.2,dict(blink=.95,lw=(BX+.28,LY+.90,BZ+.13),lfd=(.5,-.6,.2))),
 (1.6,dict(blink=.45,nk=(19,0,24),look=(8,4),frown=.5,lw=(BX+.33,LY+1.00,BZ+.20),lfd=(.7,.6,.3),lep=(.9,.4,-.6),lf=.25)),
 (2.15,dict(lw=add(AL,(-.115,-.045,.085)),lfd=(.85,.35,-.15),lpd=(0,0,-1),lf=.12,hr=(-90,7,0),sp=(5,0,12),lsh=(6,16))),
 (2.38,dict(lw=add(AL,(-.115,-.045,.052)),lfd=(.86,.35,-.30),blink=.35)),
 (2.65,dict(lw=add(AL,(-.13,-.06,.10)))),
 # stretch + yawn
 (3.7,dict(hr=(-90,0,0),sp=(-6,0,0),lsh=(20,0),rsh=(20,0),nk=(6,0,0),look=(0,0),blink=1.,frown=.25,yawn=.95,brow=.4,smile=0.,
    lw=(BX+.17,LY+1.42,BZ+.27),rw=(BX-.17,LY+1.42,BZ+.26),lfd=(-.3,.9,.2),lpd=(.1,0,1),rfd=(.3,.9,.2),rpd=(-.1,0,1),lf=.75,rf=.75,lep=(1,0,.1),rep=(-1,0,.1))),
 (4.4,dict(yawn=.85,sp=(-9,0,0))),
 (5.05,dict(yawn=.05,blink=.35,frown=0.,brow=.1,smile=.12,sp=(8,0,0),lsh=(4,0),rsh=(4,0),nk=(22,0,0),
    lw=(BX+.27,LY+.93,BZ+.13),rw=(BX-.25,LY+.93,BZ+.13),lfd=(.1,-1,-.1),rfd=(-.1,-1,-.1),lpd=(0,0,-1),rpd=(0,0,-1),lf=.2,rf=.2,lep=(.7,.6,-.4),rep=(-.7,.6,-.4))),
 # push up to sitting
 (5.7,dict(hr=(-58,0,0),sp=(30,0,0),nk=(26,0,0),lw=(BX+.26,LY+.86,BZ+.045),rw=(BX-.24,LY+.86,BZ+.045),blink=.12,hp=(BX,LY+.67,BZ+.040),brow=.25)),
 (6.4,dict(hr=(-17,0,0),sp=(24,0,0),nk=(4,0,0),hp=(BX,LY+.655,BZ+.050),lw=(BX+.23,LY+.72,BZ+.045),rw=(BX-.22,LY+.72,BZ+.045),blink=.18,brow=.0)),
 # rub eyes
 (7.0,dict(rm=1.,rc=(-.075,-.205,1.205),rfd=(.75,.35,.45),rpd=(-.2,1,.2),rf=.95,rep=(-.8,.1,-.7),blink=1.,nk=(12,0,-6),frown=.5,sp=(28,0,0))),
 (7.25,dict(rc=(-.092,-.200,1.198))),(7.5,dict(rc=(-.070,-.205,1.207))),(7.75,dict(rc=(-.092,-.200,1.198))),
 (8.25,dict(rm=0.,ro=1.,rw=(BX-.02,LY+.44,BZ+.25),rfd=(.3,-1,-.2),rpd=(0,-.2,-1),rf=.5,rep=(-.8,.4,-.5),blink=.12,frown=0.,nk=(16,0,0),look=(0,6),sp=(32,0,0),
     lw=(BX+.17,LY+.44,BZ+.24),lfd=(-.1,-1,-.2),lpd=(0,-.2,-1),lf=.5)),
 # throw duvet to the foot / wall side
 (8.6,dict(rf=.95,lf=.95)),
 (9.25,dict(rw=(BX-.24,LY+.20,BZ+.34),lw=(BX-.08,LY+.18,BZ+.40),sp=(42,0,-10),nk=(4,0,0),hr=(-6,0,0))),
 (9.6,dict(rf=.2,lf=.2,rw=(BX-.26,LY+.24,BZ+.36),lw=(BX-.06,LY+.22,BZ+.40),sp=(30,0,0))),
 # pivot to the edge
 (10.15,dict(hr=(-12,0,20),sp=(20,0,8),nk=(8,0,14),rw=(BX-.12,LY+.80,BZ+.05),lw=(BX+.24,LY+.86,BZ+.05),rfd=(-.3,-1,-.2),lfd=(.6,-.6,-.2),rpd=(0,0,-1),lpd=(0,0,-1),
     la=(BX+.24,LY+.17,BZ+.10),ra=(BX+.02,LY+.12,BZ+.06),lfy=(30,-55),rfy=(8,-65),kp=(0,-.4,1),hp=(BX+.06,LY+.64,BZ+.052),look=(10,4))),
 (10.75,dict(hr=(-13,0,58),hp=(-1.44,LY+.63,BZ+.054),la=(-1.02,LY+.52,BZ+.02),ra=(-1.18,LY+.28,BZ+.12),lfy=(66,-20),rfy=(48,-38),kp=(0,-.7,1),
     rw=(-1.56,LY+.44,BZ+.05),rfd=(.2,-1,-.2),lw=(-1.36,LY+.88,BZ+.05),lfd=(.9,.3,-.3),nk=(12,0,10))),
 (11.35,dict(sitb,la=(-.955,SY+.085,.075),ra=(-.99,SY-.10,.18),rfy=(80,-8),hr=(-9,0,86),sp=(16,0,0))),
 (11.75,dict(sitb,blink=.1)),
 (12.4,dict(sp=(26,0,0),nk=(10,0,0),look=(0,8),smile=.12)),
 (13.2,dict(sp=(17,0,0),nk=(-6,0,16),look=(12,-2),smile=.28,brow=.25,blink=.06)),
])
def bedsit(t):
    p=dict(wake.last);b=.5-.5*math.cos(2*math.pi*t/4);p['sp']=(17-1.5*b,0,0);p['nk']=(-6+.8*b,0,16+1.2*math.sin(2*math.pi*t/4));p['lsh']=p['rsh']=(1.6*b,0);return p
bedsit.end=4.
def feet(x,y,yaw,sp=.085):
    r=rot('Z',yaw);l=r@Ve((sp,0,0));return dict(la=(x+l.x,y+l.y,.055),ra=(x-l.x,y-l.y,.055),lfy=(yaw+8,0),rfy=(yaw-8,0))
SX=-.95
def base(x,y,yaw):
    o=rot('Z',yaw)@Ve((0,.053,0));return dict(hp=(x+o.x,y+o.y,.674),hr=(0,0,yaw),**feet(x,y,yaw))
stand=keys([
 (0,wake.last),
 (.45,dict(hr=(6,0,90),sp=(38,0,0),nk=(-14,0,4),hp=(-1.30,SY,BZ+.055),la=(-.985,SY+.085,.055),ra=(-.975,SY-.085,.055),look=(0,0),smile=.2,blink=.15)),
 (.95,dict(hr=(26,0,90),sp=(34,0,0),hp=(-1.13,SY,BZ+.125),nk=(-22,0,0),lm=.5,rm=.5,lo=.3,ro=.3,lc=(.22,-.12,.70),rc=(-.22,-.12,.70))),
 (1.5,dict(hr=(12,0,90),sp=(14,0,0),hp=(-1.02,SY,.60),nk=(-8,0,0),lm=1.,rm=1.,lo=0.,ro=0.,lc=(.215,-.09,.71),rc=(-.215,-.09,.71),lep=D0['lep'],rep=D0['rep'])),
 (2.0,dict(base(SX,SY,90),la=(-.965,SY+.085,.055),ra=(-.955,SY-.085,.055),hp=(-1.003,SY,.674),sp=(3,0,0),nk=(0,0,0),kp=D0['kp'],ks=D0['ks'],lc=D0['lc'],rc=D0['rc'],lf=.28,rf=.28,smile=.2,brow=.1,blink=0.)),
 (2.4,dict(base(SX,SY,90))),
])
def idle(t):
    p=dict(D0);w=2*math.pi*t/5;b=.5-.5*math.cos(2*w)
    p['hp']=(.010*math.sin(w),.053,.674);p['hr']=(0,1.2*math.sin(w),0);p['sp']=(3-1.2*b,-1.4*math.sin(w),1.5*math.sin(w));p['nk']=(1,0,5*math.sin(w+.6));p['look']=(4*math.sin(w+1),0)
    p['lsh']=p['rsh']=(1.5*b,0);p['smile']=.12;p['blink']=max(.06,1-abs(t-1.7)/.09,1-abs(t-4.1)/.09);return p
idle.end=5.
SPD=.86;CYC=.98
def walk(t):
    p=dict(D0);u=t/CYC
    w=2*math.pi*u
    st=.60
    def foot(ph):
        ph%=1;half=SPD*CYC*st/2
        if ph<st:
            k=ph/st;y=-half+2*half*k   # body-forward is -y: foot starts front (-y) and slides back (+y)
            pit=-14*max(0,1-k/.16)+ 34*max(0,(k-.62)/.38)**1.6
            z=.055+ .058*max(0,(k-.62)/.38)**1.6+.012*max(0,1-k/.16)
            toe=30*max(0,(k-.62)/.38)**1.6
        else:
            k=(ph-st)/(1-st);e=k*k*(3-2*k);y=half-2*half*e
            z=.113*(1-k)**1.5+.067*(1-(1-k)**1.5)+.040*math.sin(math.pi*k)**1.0
            pit=34*(1-k)**1.3-14*k**2;toe=30*max(0,1-k*3)
        return y,z,pit,toe
    ly,lz,lp,lt=foot(u);ry,rz,rp,rt=foot(u+.5)
    off=-.02
    p['la']=(.055,ly+off,lz);p['ra']=(-.055,ry+off,rz);p['lfy']=(5,lp);p['rfy']=(-5,rp);p['toe']=(lt,rt)
    c=math.cos(2*math.pi*(u-.02)) # +1 at left heel strike
    p['hp']=(.014*math.sin(w-.25),.050,.652-.011*math.cos(2*w-.5));p['hr']=(3,2.0*math.sin(w-.3),-7*c)
    p['sp']=(3,-2.*math.sin(w-.3),11*c);p['nk']=(-3,0,-4*c)
    s=.105
    p['lc']=(.205,-.070+s*c*1.0,.712+.016*abs(c)+.02*max(0,-c));p['rc']=(-.205,-.070-s*c,.712+.016*abs(c)+.02*max(0,c))
    p['lf']=p['rf']=.36;p['smile']=.12;p['blink']=.06;return p
walk.end=CYC
# ---- sit at desk ; desk edge y=1.12, chair x=.55
CX=.55;Z0=.35
S0=(.17,.90);yy=180
def fr(x,y):return (x,y,.055)
st0=base(*S0,180)
sit=keys([
 (0,dict(st0)),
 (.35,dict(hp=(.20,.85,.670),hr=(2,0,180),nk=(14,0,-14),ra=(.34,.93,.12),rfy=(172,12),sp=(6,0,-6),look=(-6,8),rm=.35,rw=(.42,1.13,.68),lm=.35,lw=(.12,1.11,.68))),
 (.7,dict(hp=(.33,.86,.655),ra=fr(.52,.95),rfy=(172,0),rm=0.,rw=(.52,1.15,.625),ro=1.,rfd=(.1,1,.1),rpd=(0,0,-1),rf=.12,rep=(-.6,.7,.0),lep=(.6,.7,.0),lm=0.,lw=(.21,1.15,.625),lo=1.,lfd=(-.1,1,.1),lpd=(0,0,-1),lf=.12)),
 (1.05,dict(hp=(.45,.85,.655),la=(.36,.94,.12),lfy=(188,14))),
 (1.4,dict(hp=(.55,.84,.655),la=fr(.47,.95),lfy=(188,0),ra=fr(.63,.95),lw=(.36,1.15,.625))),
 (1.75,dict(hp=(.55,.81,.60),hr=(16,0,180),sp=(18,0,0),nk=(4,0,0),kp=(0,-1,.6),ks=.1)),
 (2.35,dict(hp=(.55,.665,Z0+.075),hr=(16,0,180),sp=(26,0,0),nk=(-4,0,0),kp=(0,-1,1),rm=0.,rw=(.67,1.11,.625),lw=(.43,1.11,.625))),
 (2.75,dict(hp=(.55,.63,Z0+.052),hr=(-3,0,180),sp=(20,0,0),nk=(4,0,0),lw=(.44,1.09,.622),rw=(.66,1.09,.622))),
 # grab the seat and scoot in
 (3.2,dict(lw=(.352,.72,Z0+.02),rw=(.748,.72,Z0+.02),lfd=(.25,.6,-.8),rfd=(-.25,.6,-.8),lpd=(1,0,-.1),rpd=(-1,0,-.1),lf=.6,rf=.6,lep=(.8,.6,0),rep=(-.8,.6,0),sp=(26,0,0))),
 (3.4,dict(hp=(.55,.64,Z0+.066),hr=(6,0,180),la=fr(.47,.97),ra=fr(.63,.97))),
 (3.95,dict(hp=(.55,.87,Z0+.060),lw=(.352,.95,Z0+.02),rw=(.748,.95,Z0+.02))),
 (4.1,dict(hp=(.55,.87,Z0+.050),hr=(-2,0,180),sp=(18,0,0))),
 (4.55,dict(la=(.46,1.10,.10),lfy=(185,0),lw=(.38,1.15,.70),lfd=(.4,1,0),lpd=(0,0,-1),rw=(.74,1.16,.70),rfd=(-.4,1,0),rpd=(0,0,-1),lf=.25,rf=.25)),
 (4.85,dict(la=fr(.46,1.16),ra=(.64,1.06,.10))),
 (5.2,dict(ra=fr(.64,1.14),lw=(.41,1.24,.628),rw=(.695,1.22,.632),lfd=(.55,.85,-.05),rfd=(-.45,.85,-.12),rpd=(.45,0,-1),lf=.14,rf=.5,sp=(27,0,0),nk=(16,0,0),look=(0,8),smile=.5,brow=.3,lep=(.75,.5,-.2),rep=(-.75,.5,-.2))),
 (5.8,dict(smile=.24,brow=.1)),
])
def chairY(t): # chair offset during sit clip
    a=min(1,max(0,(t-3.4)/.55));return .23*a*a*(3-2*a)
def desk(t):
    p=dict(sit.last);w=2*math.pi*t/6;b=.5-.5*math.cos(2*w)
    k=1 if t<3.4 else 0
    a=1-abs(t/1.0*1%1*2-1)
    d=(min(1,max(0,t/.4))*min(1,max(0,(3.4-t)/.4)))
    p['rw']=add(p['rw'],(d*(.014*math.sin(t*9)+.012*math.sin(w*2)),d*(.010*math.cos(t*13)),0))
    l=1-d if t>3 else 0
    p['nk']=(16-3*l,0,-10*l*math.sin(math.pi*min(1,max(0,(t-3.2)/2.6))));p['look']=(2*math.sin(t*3)*d,8)
    p['sp']=(27-1.4*b,0,0);p['blink']=max(0,1-abs(t-2)/.09,1-abs(t-4.9)/.09);return p
desk.end=6.

ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
# ================= nové činnosti
def door_ang(t): # stupne otvorenia dverí skrine v klipe wopen
    k=min(1,max(0,(t-.75)/1.0));a=60*k*k*(3-2*k)
    k=min(1,max(0,(t-1.6)/.8));return a+28*k*(2-k)
WX=-1.56
def _hand(t,sg): # sg +1: ľavá ruka/pravé krídlo (x=-1.065)
    th=R_(door_ang(t));hx=-1.065 if sg>0 else -2.055;r=.455
    n=(sg*math.sin(th),math.cos(th));x=hx-sg*r*math.cos(th);y=-1.222+r*math.sin(th);return (x+n[0]*.095,y+n[1]*.095,1.02),(-n[0],-n[1],.05)
def _wopen():
    K=[(0,dict(base(WX,-.86,0)))]
    def g(t,**k):
        l,lf=_hand(t,1);r,rf=_hand(t,-1);return (t,dict(lm=0.,rm=0.,lw=l,rw=r,lo=1.,ro=1.,lfd=lf,rfd=rf,lpd=(-1,0,0),rpd=(1,0,0),**k))
    K+=[g(.5,lf=.2,rf=.2,sp=(6,0,0),lep=(.6,.6,-.6),rep=(-.6,.6,-.6)),g(.75,lf=.8,rf=.8)]
    st=lambda y:(WX,y+.053)
    K+=[g(1.0,hp=(WX,-.76,.668),ra=(WX-.085,-.74,.10),rfy=(-8,10)),g(1.2,hp=(WX,-.70,.668),ra=(WX-.085,-.62,.055),rfy=(-8,0)),g(1.45,hp=(WX,-.60,.668),la=(WX+.085,-.72,.11),lfy=(8,10)),
        g(1.65,hp=(WX,-.54,.672),la=(WX+.085,-.58,.055),lfy=(8,0),lf=.3,rf=.3),
        (2.3,dict(base(WX,-.58,0),lm=1.,rm=1.,lo=0.,ro=0.,lf=.28,rf=.28,sp=(3,0,0),lep=D0['lep'],rep=D0['rep'],ra=(WX-.085,-.60,.055))),(2.6,dict(base(WX,-.58,0)))]
    return keys(K)
wopen=_wopen()
wreach=keys([(0,dict(base(WX,-.58,0))),(.35,dict(la=(WX+.085,-.72,.10),hp=(WX,-.62,.67))),(.6,dict(la=(WX+.085,-.86,.055),hp=(WX,-.74,.655),sp=(8,0,0),nk=(-8,0,0),lc=(.12,-.36,1.12),rc=(-.12,-.36,1.14),lf=.15,rf=.15,lep=(.6,.6,-.6),rep=(-.6,.6,-.6))),(1.0,dict(hp=(WX,-.80,.65),sp=(12,0,0),lc=(.10,-.42,1.16),rc=(-.10,-.42,1.18))),(1.3,dict(lf=.8,rf=.8))])
wdone=keys([(0,dict(base(WX,-.58,0),lc=(.07,-.17,.80),rc=(-.07,-.17,.80),lf=.7,rf=.7,nk=(26,0,0),look=(0,8),sp=(8,0,0),lep=(.8,.6,-.3),rep=(-.8,.6,-.3))),(.4,dict(lc=(.09,-.17,.72),rc=(-.09,-.17,.72))),(.7,dict(lc=(.08,-.17,.84),rc=(-.08,-.17,.84))),(1.0,dict(lc=(.10,-.16,.71),rc=(-.10,-.16,.71),smile=.35)),(1.7,dict(base(WX,-.58,0),lc=D0['lc'],rc=D0['rc'],lf=.28,rf=.28,nk=(0,0,0),look=(0,0),sp=(3,0,0),smile=.3,lep=D0['lep'],rep=D0['rep']))])
# ustlanie postele
BS=(-.76,-.42);BE=(-.80,.86);HY0,HY1=-.38,1.115
def bed_e(t):
    k=min(1,max(0,(t-1.0)/2.3));return k*k*(3-2*k)
def hemz(t):
    e=bed_e(t);k=min(1,max(0,(t-.45)/.55));k=k*k*(3-2*k);return .03+(.33*k)*(1-e)+(BZ+.03-.03)*e+.24*math.sin(math.pi*e)
def _mk():
    K=[(0,dict(base(*BS,-90)))]
    def h(t,**k):
        y=HY0+(HY1-HY0)*bed_e(t);z=hemz(t) if t>=1 else .36;b=y-.06+(.12 if t<1.2 else 0)*0
        return (t,dict(rw=(-1.13,y-.03,z+.02),lw=(-1.10,y-.27,z),lm=0.,rm=0.,lo=1.,ro=1.,lfd=(-.8,0,-.6),rfd=(-.8,0,-.6),lpd=(-.5,0,-.8),rpd=(-.5,0,-.8),lep=(.6,.6,.0),rep=(-.6,.6,.0),**k))
    K+=[h(.65,hp=(-.70,-.44,.50),hr=(38,0,-90),sp=(48,0,0),nk=(-6,0,0),lf=.15,rf=.15,kp=(0,-1,.4)),h(.95,lf=.85,rf=.85)]
    n=4;T0,T1=1.25,3.15;fy=BS[1]
    foot=lambda y,s:(BS[0]-.02,y+s*.085,.055)
    ry,ly=BS[1]+.085,BS[1]-.085
    for i in range(n):
        for j in 0,1:
            t=T0+(T1-T0)*(2*i+j+1)/(2*n);tm=t-(T1-T0)/(4*n)
            ty=BS[1]+(BE[1]-BS[1])*(i+1)/n;mid=dict()
            by=lambda q:BS[1]+(BE[1]-BS[1])*bed_e(q)
            c=dict(hp=(-.745,by(tm),.60),hr=(22,0,-90),sp=(26,0,0),nk=(4,0,-14))
            if j==0:
                K.append(h(tm,ra=(-.78,(ry+ty+.085)/2,.10),**c));ry=ty+.085;K.append(h(t,ra=(-.78,ry,.055),hp=(-.745,by(t),.605)))
            else:
                K.append(h(tm,la=(-.78,(ly+ty-.085)/2,.10),**c));ly=ty-.085;K.append(h(t,la=(-.78,ly,.055),hp=(-.745,by(t),.605)))
    K+=[(3.5,dict(hp=(-.77,.85,.60),hr=(34,0,-90),sp=(36,0,0),nk=(6,0,0),rw=(-1.20,1.03,.455),lw=(-1.18,.78,.455),lf=.3,rf=.3,lfd=(-1,0,-.1),rfd=(-1,0,-.1),lpd=(0,0,-1),rpd=(0,0,-1))),
        (3.95,dict(rw=(-1.33,1.00,.455),lw=(-1.31,.74,.455),lf=.08,rf=.08,hp=(-.80,.84,.60),hr=(40,0,-90),sp=(42,0,0))),(4.4,dict(rw=(-1.30,.80,.455),lw=(-1.28,.55,.455),sp=(42,0,14))),(4.8,dict(rw=(-1.16,.86,.445),lw=(-1.14,.62,.445),hr=(28,0,-90),sp=(32,0,0))),
        (5.5,dict(base(*BE,-90),ra=(-.78,.945,.055),la=(-.78,.775,.055),lm=1.,rm=1.,lo=0.,ro=0.,lf=.28,rf=.28,sp=(3,0,0),nk=(8,0,0),kp=D0['kp'],lep=D0['lep'],rep=D0['rep'],smile=.4)),(5.8,dict(base(*BE,-90),nk=(0,0,0)))]
    return keys(K)
mkbed=_mk()
# kop do lopty (lokálne: lopta pri (-.075,-.36), smer -y)
b0=base(0,0,0)
W1=dict(ra=(-.085,.34,.25),rfy=(-8,50),toe=(0,20),hp=(.018,.035,.650),hr=(6,0,14),sp=(6,0,-20),nk=(22,0,6),look=(0,10),lc=(.27,-.27,.82),rc=(-.32,.10,.78),lf=.4,rf=.4,frown=.35)
windup=keys([(0,dict(b0)),(1.,W1)])
strike=keys([(0,dict(b0,**W1)),(.10,dict(ra=(-.08,-.16,.075),rfy=(-8,22),toe=(0,0),hr=(2,0,2))),(.17,dict(ra=(-.072,-.36,.17),rfy=(-6,14),hr=(-4,0,-8),sp=(8,0,10))),(.30,dict(ra=(-.065,-.50,.40),rfy=(-6,-6),hr=(-9,0,-12),sp=(10,0,18),rc=(-.20,-.32,.86),lc=(.31,.10,.78),nk=(6,0,0))),(.62,dict(ra=(-.085,-.16,.10),rfy=(-8,6),hr=(0,0,-2),sp=(5,0,4),frown=0.)),(.80,dict(ra=(-.085,-.06,.055),rfy=(-8,0))),(1.15,dict(b0,lc=D0['lc'],rc=D0['rc'],lf=.28,rf=.28,sp=(3,0,0),nk=(0,0,0),look=(0,0)))])
scared=keys([(0,dict(b0)),(.18,dict(hp=(0,.07,.655),lsh=(16,8),rsh=(16,8),brow=1.,yawn=.45,nk=(-10,0,0),look=(0,-6),lc=(.17,-.26,.86),rc=(-.17,-.26,.86),lf=.1,rf=.1,smile=0.,lep=(.8,.6,-.3),rep=(-.8,.6,-.3))),(.6,dict(ra=(-.085,.05,.09),rfy=(-8,8))),(.85,dict(ra=(-.085,.12,.055),rfy=(-8,0),hp=(-.01,.115,.655))),(1.3,dict(yawn=.05,lc=(.045,-.17,.90),rc=(-.045,-.18,.89),lf=.55,rf=.55,nk=(-8,0,0))),(2.4,dict(nk=(16,0,4),look=(0,10),brow=.7,frown=.0)),(4.,dict(nk=(18,0,-4)))])
def scold(t):
    p=dict(D0);k=min(1,t/.45);k=k*k*(3-2*k);w=2*math.pi*t;L=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b))
    b=.5-.5*math.cos(w*2.0);sp_=max(0,math.sin(w*1.3))*max(0,math.sin(w*3.1+.6))
    p['lc']=L(D0['lc'],(.205,-.005,.775));p['lep']=L(D0['lep'],(1,.35,-.1));p['lf']=.28+.35*k
    p['rc']=L(D0['rc'],(-.17+.035*math.sin(w*2),-.335,1.03+.02*b));p['rep']=L(D0['rep'],(-.7,.3,-.9));p['rf']=.28+.62*k;p['ri']=1-.92*k
    p['hr']=(5*k,0,0);p['hp']=(.012*math.sin(w*.5),.053-.02*k,.674);p['sp']=(3+9*k,0,3*math.sin(w*.5)*k);p['nk']=(14*k+2*b,4*k*math.sin(w*.5),0);p['look']=(0,6*k);p['frown']=k;p['smile']=0.;p['yawn']=k*(.12+.55*sp_);return p
scold.end=6.
# ---- ďalekohľad: okulár lokálne pri (-.031,-.20,1.225)
peek=keys([(0,dict(b0)),(.5,dict(sp=(7,0,-4),nk=(-2,4,3),rc=(-.12,-.29,1.12),rf=.35,rep=(-.8,.4,-.6),lc=(.10,-.36,1.10),lf=.3,lep=(.7,.4,-.8))),(1.0,dict(hr=(4,0,0),hp=(.018,.045,.668),sp=(9,0,-6),nk=(-6,4,4),rc=(-.10,-.30,1.15),rf=.55,lc=(.09,-.38,1.12),lf=.55)),(1.6,dict(smile=.2,brow=.3))])
relief=keys([(0,dict(peek.last)),(.5,dict(b0,sp=(-2,0,0),hr=(-2,0,0),nk=(-4,0,0),brow=.7,frown=0.,smile=0.,lsh=(12,0),rsh=(12,0),yawn=.15,lc=(.20,-.12,.74),rc=(-.05,-.17,.98),rf=.12,lf=.3,rep=(-.8,.5,-.4),lep=D0['lep'])),(1.1,dict(lsh=(17,-4),rsh=(17,-4),sp=(-6,0,0),yawn=.22,blink=.2)),(1.5,dict(blink=.9)),(2.4,dict(lsh=(-4,4),rsh=(-4,4),sp=(9,0,0),nk=(10,0,0),yawn=.35,brow=.2,smile=.1)),(3.2,dict(yawn=.0,blink=.1,smile=.55,nk=(0,0,6),sp=(4,0,0),brow=.1)),(4.0,dict(smile=.5)),(4.6,dict(b0,lc=D0['lc'],rc=D0['rc'],lf=.28,rf=.28,lsh=(0,0),rsh=(0,0),nk=(0,0,0),sp=(3,0,0),rep=D0['rep'],smile=.3))])
# ---- partia pri ceste (slučky)
def _g(t):
    p=dict(D0);w=2*math.pi*t/4;p['hp']=(.014*math.sin(w),.053,.670);p['hr']=(0,1.5*math.sin(w),0);p['frown']=.75;p['smile']=.35;p['blink']=max(.08,1-abs(t-2.9)/.09);p['la']=(.11,.0,.055);p['ra']=(-.11,.02,.055);p['yawn']=.22*max(0,math.sin(w*3))**2;return p
def g_sign(t):
    p=_g(t);w=2*math.pi*t/4;u=.03*max(0,math.sin(w*2));p['lc']=(.175,-.27,1.04+u);p['rc']=(-.175,-.27,1.04+u);p['lep']=(.9,.3,-.7);p['rep']=(-.9,.3,-.7);p['lo']=p['ro']=1.;p['lfd']=(-.15,-.7,.55);p['rfd']=(.15,-.7,.55);p['lpd']=(-1,0,0);p['rpd']=(1,0,0);p['lf']=p['rf']=.62;p['sp']=(-2,0,0);return p
def g_fist(t):
    p=_g(t);w=2*math.pi*t/4;b=math.sin(w*4);p['rc']=(-.27+.02*b,-.27-.05*b,1.17+.035*b);p['rf']=1.;p['rep']=(-.9,-.1,-.8);p['lc']=(.205,-.005,.775);p['lep']=(1,.35,-.1);p['lf']=.6;p['sp']=(8+2*b,0,8);p['nk']=(-6,0,-6);p['frown']=1.;p['smile']=0.;p['yawn']=.35+.3*max(0,math.sin(w*3));return p
def g_down(t):
    p=_g(t);w=2*math.pi*t/4;d=.05*max(0,math.sin(w*2));k=1.
    for q,s in(('r',-1),('l',1)):p[q+'c']=(s*.17,-.33,1.02-d);p[q+'o']=1.;p[q+'fd']=(-s*.25,-1,0);p[q+'pd']=(s*1,0,0);p[q+'f']=.95;p[q+'ep']=(s*.9,.4,-.3)
    p['ti']=-.45;p['nk']=(4,6*math.sin(w),0);p['frown']=.9;p['smile']=.1;return p
def g_laugh(t):
    p=_g(t);w=2*math.pi*t/4;b=abs(math.sin(w*5));p['rc']=(-.12,-.42,1.10);p['rf']=.9;p['ri']=.05;p['rep']=(-.8,.2,-.7);p['lc']=(.07,-.15,.84);p['lep']=(.9,.5,0);p['lf']=.3;p['sp']=(10+5*math.sin(w)+3*b,0,0);p['nk']=(-10+4*b,0,0);p['lsh']=p['rsh']=(5*b,0);p['yawn']=.55+.3*b;p['smile']=.9;p['frown']=.2;p['blink']=.35;return p
for _f in(g_sign,g_fist,g_down,g_laugh):_f.end=4.
GC=dict(b1=dict(g_sign=g_sign),b2=dict(g_fist=g_fist),b3=dict(g_down=g_down,g_laugh=g_laugh))
# ================= chodba, kúpeľňa, spálňa
handle=keys([(0,dict(b0)),(.40,dict(rm=0.,rw=(-.02,-.31,1.02),ro=1.,rfd=(.12,-.98,-.05),rpd=(0,0,-1),rf=.25,rep=(-.7,.6,-.4),sp=(8,0,6),nk=(10,0,0))),(.55,dict(rf=.6)),(.70,dict(rw=(-.02,-.31,.965))),(1.05,dict(rw=(-.03,-.36,.98),sp=(13,0,8))),(1.25,dict(rf=.2,rw=(-.05,-.28,1.0))),(1.7,dict(b0,rm=1.,ro=0.,rc=D0['rc'],rf=.28,rep=D0['rep'],sp=(3,0,0),nk=(0,0,0)))])
_tip=dict(la=(.085,.0,.098),ra=(-.085,.0,.098),lfy=(8,30),rfy=(-8,30),toe=(30,30),hp=(0,.02,.712))
reach=keys([(0,dict(b0)),(.5,dict(nk=(-16,0,0),lm=0.,rm=0.,lw=(.10,-.22,1.25),rw=(-.10,-.22,1.25),lep=(.7,.3,-.6),rep=(-.7,.3,-.6),lf=.1,rf=.1)),(.95,dict(_tip,lw=(.075,-.27,1.475),rw=(-.075,-.27,1.475),lsh=(18,0),rsh=(18,0),lo=.7,ro=.7,lfd=(-.2,-.7,.6),rfd=(.2,-.7,.6),lpd=(-1,0,0),rpd=(1,0,0))),(1.2,dict(lf=.55,rf=.55)),(1.7,dict(b0,lw=(.07,-.25,1.05),rw=(-.07,-.25,1.05),lsh=(0,0),rsh=(0,0),toe=(0,0),nk=(14,0,0),smile=.5)),(2.2,dict(lm=1.,lc=D0['lc'],lo=0.,lf=.28,lep=D0['lep'],rw=(-.16,-.24,1.22),ro=0.,rep=(-.8,.4,-.5),rf=.75,nk=(-8,0,-8),smile=.6))])
RS,RC=1.95,.60
def _run(t,toy):
    p=dict(D0);u=t/RC;w=2*math.pi*u;st=.36
    def foot(ph):
        ph%=1;h=RS*RC*st/2
        if ph<st:
            k=ph/st;return -h+2*h*k,.058+.075*max(0,(k-.45)/.55)**1.5,-6*max(0,1-k/.2)+42*max(0,(k-.4)/.6)**1.4,28*max(0,(k-.5)/.5)
        k=(ph-st)/(1-st);e=k*k*(3-2*k);return h-2*h*e+.10*math.sin(math.pi*k)*(1-k),.133*(1-k)+.058*k+.20*math.sin(math.pi*min(1,k*1.08))*(1-.35*k),42+38*math.sin(math.pi*min(1,k*1.3))*(k<.77)-48*ss(.5,1,k),28*max(0,1-k*3)
    (ly,lz,lp,lt),(ry,rz,rp,rt)=foot(u),foot(u+.5);off=-.03
    p['la']=(.045,ly+off,lz);p['ra']=(-.045,ry+off,rz);p['lfy']=(4,lp);p['rfy']=(-4,rp);p['toe']=(lt,rt)
    c=math.cos(w);p['hp']=(.010*math.sin(w),.045,.640+.022*math.sin(2*w-1.2));p['hr']=(9,2*math.sin(w),-9*c);p['sp']=(5,0,15*c);p['nk']=(-12,0,-6*c)
    s=.17;p['lc']=(.17,-.12+s*c,.86-.06*c);p['rc']=(-.17,-.12-s*c,.86+.06*c);p['lep']=(.35,1,-.1);p['rep']=(-.35,1,-.1);p['lf']=p['rf']=.7;p['smile']=.35
    if toy:p['rc']=(-.17+.03*math.sin(w),-.14,1.32+.035*math.sin(2*w));p['rep']=(-.9,.2,-.4);p['rf']=.78;p['lc']=(.40,.02,1.00+.05*math.sin(w));p['lep']=(.3,.8,-.6);p['lf']=.05;p['smile']=.8;p['yawn']=.25;p['nk']=(-16,0,-10);p['sp']=(5,-6,8*c)
    p['blink']=.06;return p
run=lambda t:_run(t,0);runr=lambda t:_run(t,1);run.end=runr.end=RC
def idler(t):
    p=idle(t);w=2*math.pi*t/5;p['rc']=(-.15+.09*math.sin(w),-.26+.03*math.cos(w),1.20+.07*math.sin(2*w));p['rep']=(-.85,.4,-.5);p['rf']=.78;p['nk']=(-4-4*math.sin(2*w),0,-9+8*math.sin(w));p['look']=(-6+6*math.sin(w),-4);p['smile']=.55;return p
idler.end=5.
drawer=keys([(0,dict(b0)),(.55,dict(hp=(0,.10,.44),hr=(12,0,0),sp=(26,0,4),nk=(6,0,0),kp=(0,-1,.5),ks=.25,rm=0.,rw=(-.02,-.30,.44),ro=1.,rfd=(.05,-1,-.05),rpd=(0,0,-1),rf=.2,rep=(-.8,.5,.1),lc=(.16,-.20,.72),lf=.3)),(.72,dict(rf=.65)),(1.25,dict(rw=(-.02,-.06,.44),hp=(0,.14,.44),sp=(20,0,0),rep=(-.8,.7,.3))),(1.45,dict(rf=.2)),(1.6,dict(nk=(20,0,0),look=(0,8)))])
def wash(t):
    p=dict(D0);w=2*math.pi*t/1.6;p['sp']=(20,0,0);p['hr']=(3,0,0);p['nk']=(20,0,0);p['look']=(0,10);p['lm']=p['rm']=0.;p['lo']=p['ro']=1.
    p['lw']=(.050,-.285+.022*math.sin(w),.815+.008*math.cos(w));p['rw']=(-.050,-.285-.022*math.sin(w),.825-.008*math.cos(w));p['lfd']=(-.55,-.83,-.1);p['rfd']=(.55,-.83,-.1);p['lpd']=(-.75,.25,.35);p['rpd']=(.75,.0,-.45);p['lf']=.25;p['rf']=.3;p['lep']=(.7,.6,-.2);p['rep']=(-.7,.6,-.2);p['blink']=.1;return p
wash.end=1.6
def teeth(t):
    p=dict(D0);w=2*math.pi*t/.5;p['sp']=(8,0,0);p['nk']=(4,3*math.sin(2*math.pi*t/2),0);p['rc']=(-.150+.013*math.sin(w),-.235,1.135+.004*math.cos(w));p['rep']=(-1,.1,-.25);p['rf']=.85;p['ro']=.8;p['rfd']=(.75,-.45,.35);p['rpd']=(.2,1,.1);p['smile']=.9;p['yawn']=.16;p['lc']=(.17,-.24,.76);p['lf']=.3;p['blink']=.08;return p
teeth.end=2.
def combc(t):
    p=dict(D0);u=(t/1.5)%1;k=min(1,u/.62);k=k*k*(3-2*k);r=ss(.62,1,u);k=k*(1-r);a=-.55+2.0*k;up=.05*math.sin(math.pi*r)
    p['rc']=(-.10-.03*k,-.035-.185*math.cos(a+.0)*(1-.0),1.265+(.165+up)*max(.25,math.sin(a+.95)));p['rep']=(-1,.15,-.1);p['rf']=.7;p['rsh']=(10,0);p['nk']=(6+3*k,-4,4);p['smile']=.35;p['lc']=(.17,-.24,.76);p['blink']=.08;return p
combc.end=1.5
m_handle=keys([(0,dict(b0)),(.4,dict(rm=0.,rw=(-.02,-.33,.83),ro=1.,rfd=(.12,-.98,-.05),rpd=(0,0,-1),rf=.3,rep=(-.7,.6,-.2),sp=(8,0,6),nk=(12,0,0),frown=.8)),(.55,dict(rf=.65,rw=(-.02,-.33,.79))),(.75,dict(rw=(-.02,-.33,.83))),(.9,dict(rw=(-.02,-.33,.78),sp=(12,0,8))),(1.15,dict(rw=(-.02,-.32,.83))),(1.3,dict(rw=(-.02,-.33,.78))),(1.6,dict(rw=(-.02,-.30,.83),rf=.2)),(2.0,dict(b0,rm=1.,ro=0.,rc=D0['rc'],rf=.28,rep=D0['rep'],sp=(3,0,0)))])
def m_knock(t):
    p=dict(D0);w=2*math.pi*t/.42;b=max(0,math.sin(w)) if t<1.7 else 0;p['rc']=(-.08,-.27-.075*b,1.13);p['rep']=(-.8,.1,-.7);p['rf']=1.;p['sp']=(5,0,6);p['lc']=(.205,-.005,.775);p['lep']=(1,.35,-.1);p['lf']=.6;p['frown']=1.;p['yawn']=.3*max(0,math.sin(w*.7));p['smile']=0.;return p
m_knock.end=2.52
m_kick=keys([(0,dict(b0,frown=1.,smile=0.)),(.35,dict(hp=(.03,.10,.655),hr=(-4,0,0),lc=(.24,-.20,.90),rc=(-.24,-.20,.90),lf=.9,rf=.9,ra=(-.085,.14,.10),rfy=(-8,25))),(.62,dict(hp=(.045,.06,.665),hr=(-10,0,4),ra=(-.075,-.20,.52),rfy=(-6,-10),sp=(14,0,0))),(.74,dict(hr=(-20,0,0),ra=(-.055,-.56,.70),rfy=(-4,-62),sp=(16,0,0),hp=(.045,.02,.655),lc=(.32,-.05,.95),rc=(-.32,-.05,.92),yawn=.7)),(.90,dict(ra=(-.055,-.54,.66))),(1.15,dict(ra=(-.075,-.24,.34),rfy=(-6,-10),hr=(-4,0,0),yawn=.2)),(1.45,dict(ra=(-.085,-.10,.055),rfy=(-8,0),hp=(0,.0,.66))),(1.8,dict(b0,lc=D0['lc'],rc=D0['rc'],lf=.28,rf=.28,sp=(3,0,0),hr=(0,0,0)))])
def m_phone(t):
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.150,-.085,1.215);p['rep']=(-.9,-.1,-.7);p['rf']=.72;p['ro']=.7;p['rfd']=(.25,.15,1);p['rpd']=(1,0,-.1);p['lc']=(.205,-.005,.775);p['lep']=(1,.35,-.1);p['lf']=.6;p['nk']=(4,-6,8*math.sin(w));p['frown']=.6;p['brow']=.4;p['smile']=0.;p['yawn']=.15+.45*max(0,math.sin(w*4))*max(0,math.sin(w*1.5+.4));return p
m_phone.end=3.
def f_work(t):
    p=dict(D0);w=2*math.pi*t/1.2;b=math.sin(w);p['hp']=(.0,.06,.56);p['hr']=(10,0,0);p['sp']=(22,0,6*b);p['nk']=(4,0,0);p['kp']=(0,-1,.4);p['ks']=.25;p['la']=(.12,-.12,.055);p['ra']=(-.12,.14,.06);p['lc']=(.05,-.36,1.04);p['rc']=(-.06+.03*b,-.33,.98+.05*b);p['lep']=(.8,.5,-.3);p['rep']=(-.8,.5,-.3);p['lf']=p['rf']=.8;p['frown']=.4;return p
f_work.end=1.2
def f_wave(t):
    p=idle(t*5/2.4);w=2*math.pi*t/.8;p['rc']=(-.30+.05*math.sin(w),-.16,1.24);p['rep']=(-.9,.2,-.8);p['rf']=.05;p['ro']=.8;p['rfd']=(-.15+.25*math.sin(w),-.1,1);p['rpd']=(0,-1,0);p['smile']=.7;p['yawn']=.15;p['blink']=.06;return p
f_wave.end=2.4
def d_tv(t):
    p=dict(D0);w=2*math.pi*t/6;b=.5-.5*math.cos(2*w);p['hp']=(0,.02,.385);p['hr']=(-15,0,0);p['sp']=(7-1.3*b,0,1.2*math.sin(w));p['nk']=(9,2*math.sin(w),4*math.sin(w+.5));p['look']=(3*math.sin(w*2),0)
    p['la']=(.125,-.46,.055);p['ra']=(-.115,-.40,.055);p['lfy']=(12,0);p['rfy']=(-10,0);p['kp']=(0,-1,.9);p['ks']=.16
    p['lm']=p['rm']=0.;p['lw']=(.165,-.19,.485);p['rw']=(-.17,-.23,.50);p['lo']=p['ro']=.9;p['lfd']=(-.1,-1,-.12);p['lpd']=(0,.1,-1);p['rfd']=(.25,-1,.05);p['rpd']=(.75,.1,-.65);p['rf']=.75;p['lf']=.3;p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3)
    p['smile']=.2;p['blink']=max(.06,1-abs(t-1.4)/.09,1-abs(t-4.6)/.09);return p
d_tv.end=6.
def d_talk(t):
    p=d_tv(t*2);w=2*math.pi*t/3;p['yawn']=.10+.42*max(0,math.sin(w*5))*(.55+.45*math.sin(w*2));p['rw']=(-.22,-.30,.60+.05*math.sin(w*2));p['rpd']=(.9,.1,.2);p['rf']=.4;p['brow']=.45;p['nk']=(6+3*math.sin(w*2),0,0);return p
d_talk.end=3.
def d_angry(t):
    p=d_talk(t);w=2*math.pi*t/3;p['frown']=1.;p['brow']=0.;p['smile']=0.;p['hr']=(-4,0,0);p['sp']=(14,0,0);p['hp']=(0,.0,.385);p['rw']=(-.16,-.44,.80+.03*math.sin(w*4));p['rfd']=(.1,-1,.15);p['rpd']=(0,0,-1);p['rf']=.12;return p
d_angry.end=3.
def cuff(t):
    p=idle(t);p['lc']=(.088,-.225,.80);p['rc']=(-.088,-.225,.80);p['lep']=(.9,.6,-.3);p['rep']=(-.9,.6,-.3);p['lf']=p['rf']=.55;p['nk']=(16,0,3*math.sin(2*math.pi*t/5));p['sp']=(8,0,0);p['frown']=.3;p['brow']=.7;p['smile']=0.;return p
cuff.end=5.
def cuffw(t):
    p=walk(t)
    for k in('lc','rc','lep','rep','lf','rf','nk','frown','brow','smile'):p[k]=cuff(0)[k]
    return p
cuffw.end=CYC
DC=dict(d_tv=d_tv,d_talk=d_talk,d_angry=d_angry)
FC=dict(f_idle=idle,f_walk=walk,f_work=f_work,f_wave=f_wave)
CL=dict(handle=handle,reach=reach,run=run,runr=runr,idler=idler,drawer=drawer,wash=wash,teeth=teeth,combc=combc,peek=peek,relief=relief,sleep=sleep,wake=wake,bedsit=bedsit,stand=stand,idle=idle,walk=walk,sit=sit,desk=desk,wopen=wopen,wreach=wreach,wdone=wdone,mkbed=mkbed,cuff=cuff,cuffw=cuffw,windup=windup,strike=strike,scared=scared)
MC=dict(m_idle=idle,m_walk=walk,m_scold=scold,m_handle=m_handle,m_knock=m_knock,m_kick=m_kick,m_phone=m_phone)
FK=['blink','smile','yawn','brow','frown']
def apply(p,P={}):
    O=solve(p,P)
    for b in rig.pose.bones:
        pos,D=O[b.name];m=(D@REST[b.name][2]).to_4x4();m.translation=pos;LOC[b.name]=m
    for b in rig.pose.bones:
        r=b.bone.matrix_local;m=LOC[b.name]
        if b.parent:
            rp=b.parent.bone.matrix_local;l=(rp.inverted()@r).inverted()@(LOC[b.parent.name].inverted()@m)
        else:l=r.inverted()@m
        b.matrix_basis=l
    for o in rig.children:
        k=o.data.shape_keys
        if k:
            for n in FK:k.key_blocks[n].value=p[n]
def sample(name):
    f=CL.get(name) or MC.get(name) or [d[name] for d in [*GC.values(),FC,DC] if name in d][0];n=int(round(f.end*FPS));return n,[f(min(f.end,i/FPS)) for i in range(n+1)]
# ================= etapa 5: rebrík, práca, spánok, partia
RG=.25
def mkclimb(s):
    r=RG/s
    def f(t):
        p=dict(D0);u=t/1.3;w=2*math.pi*u
        def limb(ph,z0,yy,lift,st=.62):
            ph%=1
            if ph<st:return yy,z0-2*r*ph
            k=(ph-st)/(1-st);e=k*k*(3-2*k);return yy+lift*math.sin(math.pi*k),z0-2*r*st+2*r*st*e+.02*math.sin(math.pi*k)
        fz=r*round(.40/r);hz=r*round(1.24/r)
        ly,lz=limb(u,fz,-.19,.07);ry,rz=limb(u+.5,fz,-.19,.07);p['la']=(.075,ly,lz+.045);p['ra']=(-.075,ry,rz+.045);p['lfy']=(6,-4);p['rfy']=(-6,-4)
        a,b=limb(u+.5,hz,-.265,.06);c,d=limb(u,hz,-.265,.06);p['lm']=p['rm']=0.;p['lw']=(.10,a,b);p['rw']=(-.10,c,d);p['lo']=p['ro']=.8;p['lfd']=(-.1,-.55,.8);p['rfd']=(.1,-.55,.8);p['lpd']=(0,-.8,-.5);p['rpd']=(0,-.8,-.5);p['lf']=p['rf']=.72;p['lep']=(.8,.3,-.6);p['rep']=(-.8,.3,-.6)
        p['hp']=(.022*math.sin(w),.075,.672+.010*math.sin(2*w));p['hr']=(9,3*math.sin(w),4*math.sin(w));p['sp']=(5,-2*math.sin(w),0);p['nk']=(-17,0,3*math.sin(w));p['kp']=(0,-1,.35);p['ks']=.3;p['blink']=.06;return p
    f.end=1.3;return f
climb=mkclimb(1.);m_climb=mkclimb(1.235);d_climb=mkclimb(1.33)
def _sit(t,z,T=6):
    p=d_tv(t*6/T);p['hp']=(0,.02,z);return p
def m_sit(t):p=_sit(t,.415);p['lw']=(.11,-.20,.52);p['rw']=(-.05,-.24,.545);p['rfd']=(.8,-.6,0);p['rpd']=(0,0,-1);p['lfd']=(-.6,-.8,0);p['la']=(.06,-.42,.055);p['ra']=(-.06,-.40,.055);p['ks']=.04;p['rf']=.3;return p
m_sit.end=6.
def m_sleep(t,z=.335):
    p=dict(D0);w=2*math.pi*t/5;b=.5-.5*math.cos(w);p['hp']=(0,0,z);p['hr']=(-90,0,0);p['sp']=(3+1.2*b,0,0);p['nk']=(14,0,-10);p['la']=(.09,-.60,z+.015);p['ra']=(-.09,-.60,z+.015);p['lfy']=(12,-76);p['rfy']=(-12,-76);p['kp']=(0,-.1,1);p['lm']=p['rm']=0.
    p['lw']=(.10,.10,z+.155+.010*b);p['lo']=1.;p['lfd']=(-.9,-.3,-.10);p['lpd']=(-.1,0,-1);p['lep']=(.9,.1,-.2);p['rw']=(-.24,.16,z+.03);p['ro']=1.;p['rfd']=(-.2,-.9,0);p['rpd']=(0,0,-1);p['rep']=(-1,0,-.4);p['lf']=.3;p['rf']=.35;p['blink']=1.;p['smile']=.05;p['yawn']=.05;return p
m_sleep.end=5.
def d_sleep(t):p=m_sleep(t,.315);p['nk']=(12,0,14);p['yawn']=.10+.12*max(0,math.sin(2*math.pi*t/5));return p
d_sleep.end=5.
def m_cook(t):
    p=idle(t*5/2.4);w=2*math.pi*t/1.2;p['rc']=(-.13+.035*math.cos(w),-.30+.030*math.sin(w),.93);p['rep']=(-.9,.4,-.1);p['rf']=.8;p['ro']=.6;p['rfd']=(.2,-.7,-.6);p['rpd']=(.7,0,-.6);p['lc']=(.16,-.20,.83);p['lf']=.45;p['sp']=(8,0,2*math.sin(w));p['nk']=(20,0,0);p['look']=(0,8);p['blink']=max(.06,1-abs(t-1.3)/.09);return p
m_cook.end=2.4
def m_fold(t):
    p=idle(t*5/3);w=2*math.pi*t/3;a=.5-.5*math.cos(w);p['lc']=(.20-.13*a,-.28-.03*a,.86+.05*math.sin(w));p['rc']=(-.20+.13*a,-.28-.03*a,.86+.05*math.sin(w));p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3);p['lf']=p['rf']=.6;p['nk']=(18,0,3*math.sin(w));p['sp']=(10,0,0);p['look']=(0,8);return p
m_fold.end=3.
def m_talk(t):
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.20,-.25-.03*math.sin(2*w),.90+.05*math.sin(2*w+1));p['rep']=(-.8,.5,-.4);p['rf']=.25;p['ro']=.5;p['rfd']=(.3,-.8,.3);p['rpd']=(.6,0,.8);p['yawn']=.08+.40*max(0,math.sin(w*5))*(.55+.45*math.sin(w*2));p['brow']=.35;p['smile']=.35;p['nk']=(6+3*math.sin(2*w),2*math.sin(w),3*math.sin(w));return p
m_talk.end=3.
d_stalk=m_talk
def d_type(t):
    p=_sit(t,.315);w=2*math.pi*t/6;p['hr']=(-4,0,0);p['sp']=(14,0,0);p['nk']=(2,0,3*math.sin(w));p['la']=(.12,-.34,.055);p['ra']=(-.11,-.30,.055)
    p['lw']=(.11,-.42,.585+.008*max(0,math.sin(t*17)));p['rw']=(-.13,-.42,.585+.008*max(0,math.sin(t*19+1)));p['lfd']=(-.15,-1,-.08);p['rfd']=(.15,-1,-.08);p['lpd']=p['rpd']=(0,0,-1);p['lf']=.25+.1*max(0,math.sin(t*17));p['rf']=.25+.1*max(0,math.sin(t*19+1));return p
d_type.end=6.
def d_push(t):
    p=walk(t);p['lm']=p['rm']=0.;p['lw']=(.17,-.37,.70);p['rw']=(-.17,-.37,.70);p['lo']=p['ro']=.9;p['lfd']=(-.1,-.9,-.3);p['rfd']=(.1,-.9,-.3);p['lpd']=p['rpd']=(0,.2,-1);p['lf']=p['rf']=.85;p['lep']=(.8,.6,-.2);p['rep']=(-.8,.6,-.2);p['sp']=(12,p['sp'][1],p['sp'][2]*.25);p['nk']=(4,0,0);return p
d_push.end=CYC
def d_hammer(t):
    p=dict(D0);w=2*math.pi*t/.9;b=max(0,math.sin(w));p['hp']=(0,.05,.52);p['hr']=(10,0,0);p['kp']=(0,-1,.4);p['ks']=.25;p['la']=(.12,-.14,.055);p['ra']=(-.12,.14,.06);p['sp']=(20,0,-5*b);p['nk']=(8,0,0);p['look']=(0,6);p['rc']=(-.15,-.30,.86+.20*b);p['rep']=(-.9,.4,-.2);p['rf']=.95;p['lc']=(.06,-.36,.80);p['lep']=(.8,.5,-.3);p['lf']=.7;p['blink']=.06;return p
d_hammer.end=.9
def d_work(t):
    p=idle(t*5/3);w=2*math.pi*t/1.5;p['rc']=(-.12+.03*math.sin(w),-.31+.05*math.cos(w),.88);p['lc']=(.13,-.30,.87);p['rf']=.8;p['lf']=.6;p['rep']=(-.9,.4,-.2);p['lep']=(.9,.4,-.2);p['sp']=(14,0,3*math.sin(w));p['nk']=(20,0,0);p['look']=(0,8);return p
d_work.end=3.
def d_eat(t):
    p=idle(t*5/4);k=max(0,math.sin(2*math.pi*t/4));k=k*k*(3-2*k);p['rc']=(-.16+.06*k,-.24+.05*k,.86+.27*k);p['rep']=(-.9,.3,-.4);p['rf']=.75;p['yawn']=.12*k;p['nk']=(4-8*k,0,0);return p
d_eat.end=4.
def b_run(t):
    p=_run(t,0);p['frown']=.9;p['smile']=.3;p['yawn']=.25;return p
b_run.end=RC
def b_idle(t):return _g(t*4/4)
b_idle.end=4.
def b_walk(t):
    p=walk(t);p['frown']=.8;p['smile']=.3;return p
b_walk.end=CYC
def b_point(t):
    p=_g(t);w=2*math.pi*t/4;p['rc']=(-.17,-.47,1.08+.02*math.sin(w*3));p['rf']=.9;p['ri']=.05;p['rep']=(-.8,.3,-.6);p['ro']=.7;p['rfd']=(.1,-1,.05);p['rpd']=(0,0,-1);p['yawn']=.35+.3*max(0,math.sin(w*4));p['sp']=(9,0,6);return p
b_point.end=4.
def pour(t):
    p=idle(t*5/3);w=2*math.pi*t/3;k=.5-.5*math.cos(w);p['rc']=(-.10,-.30,.93+.05*k);p['lc']=(.09,-.30,.86);p['rep']=(-.9,.3,-.2);p['lep']=(.9,.3,-.3);p['rf']=.7;p['lf']=.7;p['nk']=(20,0,0);p['sp']=(10,0,0);p['look']=(0,8);p['smile']=.4;return p
pour.end=3.
def hug(t):
    p=idle(t*5/2);p['lc']=(.10,-.32,.98);p['rc']=(-.10,-.32,1.0);p['lep']=(.9,.2,-.3);p['rep']=(-.9,.2,-.3);p['smile']=.8;p['nk']=(-10,0,8);p['blink']=.6;return p
hug.end=2.
L5=dict(boy=dict(climb=climb,pour=pour,b_talk=m_talk),mom=dict(m_climb=m_climb,m_sit=m_sit,m_sleep=m_sleep,m_cook=m_cook,m_fold=m_fold,m_talk=m_talk,m_work=d_work),dad=dict(d_idle=idle,d_walk=walk,d_run=run,d_climb=d_climb,d_type=d_type,d_push=d_push,d_hammer=d_hammer,d_work=d_work,d_eat=d_eat,d_sleep=d_sleep,d_stalk=d_stalk),
 b1=dict(b1_run=b_run,b1_idle=b_idle,b1_walk=b_walk,b1_point=b_point),b2=dict(b2_run=b_run,b2_idle=b_idle,b2_walk=b_walk,b2_point=b_point),b3=dict(b3_run=b_run,b3_idle=b_idle,b3_walk=b_walk,b3_point=b_point))
for _d in L5.values():CL.update(_d)
# ================= etapa 6: autobus
def k_sit(t):
    p=d_tv(t);w=2*math.pi*t/6;p['hp']=(0,.0,.525);p['hr']=(-5,0,0);p['sp']=(9,0,1.2*math.sin(w));p['nk']=(4,1.5*math.sin(w),5*math.sin(w+.5));p['la']=(.085,-.40,.055);p['ra']=(-.085,-.39,.055);p['lfy']=(6,0);p['rfy']=(-6,0);p['ks']=.05
    p['lw']=(.095,-.27,.60);p['rw']=(-.095,-.26,.60);p['lfd']=(-.35,-.9,-.15);p['rfd']=(.35,-.9,-.15);p['lpd']=p['rpd']=(0,0,-1);p['lf']=p['rf']=.32;p['smile']=.12;p['lep']=(.8,.5,-.2);p['rep']=(-.8,.5,-.2);return p
k_sit.end=6.
def k_phone(t):
    p=k_sit(t);w=2*math.pi*t/6;p['lw']=(.045,-.27,.80);p['rw']=(-.045,-.27,.80);p['lfd']=(-.3,-.75,.55);p['rfd']=(.3,-.75,.55);p['lpd']=(-.4,.5,.6);p['rpd']=(.4,.5,.6);p['lf']=p['rf']=.6;p['nk']=(20+1.5*math.sin(w),0,2*math.sin(w));p['look']=(0,8);p['sp']=(15,0,0);return p
k_phone.end=6.
def k_win(t,s=1):
    p=k_sit(t);w=2*math.pi*t/6;p['nk']=(0,-5*s,s*(48+7*math.sin(w)));p['sp']=(8,0,s*10);p['look']=(s*(6+4*math.sin(2*w)),0);p['rw']=(-.05,-.22,.66);return p
k_win.end=6.
def k_talk(t):
    p=k_sit(t*2);w=2*math.pi*t/3;p['rw']=(-.17,-.32,.78+.05*math.sin(2*w));p['rfd']=(.1,-.8,.5);p['rpd']=(.7,0,.6);p['rf']=.25;p['brow']=.4;p['nk']=(4+3*math.sin(2*w),2*math.sin(w),4*math.sin(w));p['yawn']=.08+.4*max(0,math.sin(5*w));return p
k_talk.end=3.
_ks=k_sit(0)
k_put=keys([(0,dict(_ks)),(.35,dict(rw=(-.16,-.30,.70),rf=.6,sp=(16,0,-14),nk=(12,0,-22))),(.8,dict(rw=(-.40,-.16,.66),sp=(14,-7,-20),nk=(14,0,-34),rf=.7)),(1.1,dict(rw=(-.42,-.14,.62),rf=.35)),(1.7,dict(rw=(-.30,-.20,.68),sp=(9,0,-4),nk=(2,0,-26),frown=.6,smile=0.)),(2.4,dict(_ks,frown=.35,smile=0.,nk=(3,0,-22)))])
def dr_drive(t):
    p=d_tv(t);w=2*math.pi*t/6;a=.12*math.sin(w);p['hp']=(0,.02,.405);p['hr']=(-8,0,0);p['sp']=(12,0,0);p['nk']=(2,0,5*math.sin(w*2));p['la']=(.12,-.42,.055);p['ra']=(-.10,-.44,.06);p['rfy']=(-6,-12)
    for k,s,h in(('l',1,.35),('r',-1,.35)):
        an=h+s*a;p[k+'w']=(s*.150*math.cos(an),-.365+.05*math.sin(an),.735+.125*math.sin(an));p[k+'fd']=(-s*.25,-.55,.75);p[k+'pd']=(-s*.8,-.4,-.2);p[k+'f']=.82;p[k+'o']=.8;p[k+'ep']=(s*.8,.2,-.7)
    return p
dr_drive.end=6.
def dr_look(t):
    p=dr_drive(t*2);w=2*math.pi*t/3;p['rw']=(-.22,-.20,.72+.03*math.sin(2*w));p['rfd']=(-.2,-.7,.5);p['rpd']=(.6,0,.7);p['rf']=.25;p['nk']=(0,0,-58);p['sp']=(8,0,-22);p['yawn']=.08+.35*max(0,math.sin(5*w));p['smile']=.3;return p
dr_look.end=3.
def b_hold(t): # chlapec stojí a drží sa tyče
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.20,-.20,1.30);p['rep']=(-.9,.3,-.3);p['rf']=.92;p['ro']=.7;p['rfd']=(.2,-.5,.85);p['rpd']=(.5,-.8,0);p['hp']=(.020*math.sin(w),.053,.668);p['sp']=(4,-3*math.sin(w),0);p['ks']=.2;p['la']=(.12,.02,.055);p['ra']=(-.12,-.05,.055);return p
b_hold.end=3.
def b_sit(t):return k_sit(t)
b_sit.end=6.
b_sad=keys([(0,dict(_ks)),(.8,dict(nk=(20,0,0),look=(0,10),sp=(18,0,0),smile=0.,brow=.6,lsh=(4,0),rsh=(4,0))),(3.,dict(nk=(22,0,2)))])
def b_ask(t):
    p=idle(t*5/2.4);w=2*math.pi*t/2.4;p['rc']=(-.10,-.33,.92+.02*math.sin(w));p['rep']=(-.8,.4,-.5);p['rf']=.15;p['ro']=.8;p['rfd']=(.1,-1,.1);p['rpd']=(.3,0,1);p['brow']=.6;p['smile']=.3;p['nk']=(12,0,8);p['sp']=(8,0,4);return p
b_ask.end=2.4
_K6=dict(sit=k_sit,phone=k_phone,win=k_win,talk=k_talk,put=k_put)
L6={'char':dict(b_hold=b_hold,b_sit=b_sit,b_sad=b_sad,b_ask=b_ask),'drv':dict(dr_drive=dr_drive,dr_look=dr_look,dr_idle=idle)}
for _w in('g1','g2','k1','b3'):L6[_w]={('kb3' if _w=='b3' else _w)+'_'+n:f for n,f in _K6.items()}
for _d in L6.values():CL.update(_d)
# ================= etapa 7: bitky, prak, hádzanie
_FS=dict(la=(.10,-.13,.055),ra=(-.11,.13,.055),lfy=(4,0),rfy=(-38,0),hp=(.0,.035,.640),hr=(4,0,-16),sp=(9,0,8),nk=(-6,0,8),kp=(0,-1,.25),ks=.2,lc=(.13,-.25,.985),rc=(-.12,-.19,1.0),lep=(.6,.25,-.9),rep=(-.6,.25,-.9),lf=.92,rf=.92,frown=.7,smile=0.)
def f_st(t):
    p=dict(D0);p.update(_FS);w=2*math.pi*t/1.2;b=math.sin(w);b2=math.sin(2*w)
    p['hp']=(.014*b,.035,.638+.010*b2);p['lc']=(.13,-.25+.012*b,.985+.014*b2);p['rc']=(-.12,-.19-.012*b,1.0+.012*b2);p['la']=(.10,-.13,.055+.010*max(0,b));p['ra']=(-.11,.13,.055+.010*max(0,-b));p['blink']=.05;return p
f_st.end=1.2
_f0=f_st(0)
def _K(*L):return keys([(0,dict(_f0)),*L])
f_shove=_K((.13,dict(lc=(.13,-.12,.92),rc=(-.13,-.12,.92),sp=(2,0,0),hr=(-4,0,-8),lf=.1,rf=.1)),(.24,dict(lm=1.,lc=(.10,-.47,.96),rc=(-.10,-.47,.96),lo=.8,ro=.8,lfd=(0,-.4,1),rfd=(0,-.4,1),lpd=(0,-1,-.2),rpd=(0,-1,-.2),hr=(14,0,-4),sp=(16,0,0),hp=(0,-.05,.625),la=(.10,-.24,.055),yawn=.35)),(.33,dict(hr=(15,0,-4))),(.52,dict(_f0)))
f_trip=_K((.14,dict(hp=(.03,.06,.60),hr=(2,0,-34),sp=(10,0,-12),ra=(-.16,.17,.10),lc=(.24,-.18,.93),rc=(-.26,-.05,.90))),(.27,dict(hp=(.05,.03,.575),hr=(-12,0,20),ra=(-.02,-.50,.115),rfy=(30,-8),la=(.10,-.02,.055),lfy=(18,0),lc=(.28,-.06,.90),rc=(-.30,.02,.92),sp=(14,0,10))),(.38,dict(ra=(.16,-.42,.14),rfy=(48,-6))),(.66,dict(_f0)))
f_dodge=_K((.12,dict(hp=(.10,.06,.52),hr=(10,12,-20),sp=(26,14,0),nk=(-14,0,8),kp=(0,-1,.6))),(.26,dict(hp=(.13,.08,.49),hr=(12,16,-20),sp=(30,16,0),nk=(-18,0,8))),(.48,dict(_f0)))
def f_block(t):
    p=f_st(t*2 if t<.6 else 0);p['lc']=(.045,-.215,1.10);p['rc']=(-.045,-.205,1.13);p['lep']=(.9,-.2,-.9);p['rep']=(-.9,-.2,-.9);p['lf']=p['rf']=1.;p['sp']=(15,0,4);p['nk']=(8,0,4);p['hp']=(0,.05,.61);p['blink']=.35;return p
f_block.end=.6
f_hit=_K((.08,dict(hr=(-10,-6,-30),sp=(-8,-6,-22),nk=(6,0,-26),hp=(-.02,.12,.62),lc=(.25,-.16,.92),rc=(-.27,-.10,.90),blink=.9,yawn=.5,frown=.5,brow=.4)),(.22,dict(hp=(-.02,.17,.61),ra=(-.12,.27,.055),nk=(10,0,-14))),(.36,dict(la=(.10,.0,.055),blink=.3,yawn=.2)),(.55,dict(_f0)))
_seat=dict(hp=(0,.34,.115),hr=(-24,0,0),sp=(22,0,0),nk=(10,0,0),la=(.12,-.20,.055),ra=(-.13,-.12,.055),lfy=(10,-12),rfy=(-12,-8),kp=(0,-1,1),ks=.25,lm=0.,rm=0.,lw=(.27,.56,.045),rw=(-.27,.56,.045),lo=.9,ro=.9,lfd=(.4,.9,-.1),rfd=(-.4,.9,-.1),lpd=(0,0,-1),rpd=(0,0,-1),lep=(.7,.7,.2),rep=(-.7,.7,.2),lf=.1,rf=.1)
f_fall=_K((.12,dict(hr=(-14,0,0),hp=(0,.14,.58),sp=(4,0,0),lc=(.33,-.18,1.0),rc=(-.33,-.18,1.0),yawn=.6,brow=.8,frown=0.,la=(.10,-.20,.10),lf=.1,rf=.1)),(.32,dict(_seat,hr=(-34,0,0),hp=(0,.36,.27),sp=(24,0,0),la=(.11,-.28,.17),ra=(-.12,-.22,.14),lw=(.29,.60,.16),rw=(-.29,.60,.16))),(.44,dict(_seat,blink=.9)),(.52,dict(hp=(0,.35,.135))),(.70,dict(_seat,blink=.2,yawn=.2,frown=.4)))
def f_down(t):
    p=dict(f_fall.last);w=2*math.pi*t/2;b=.5-.5*math.cos(w);p['sp']=(22+3*b,0,2*math.sin(w));p['nk']=(14+5*b,0,8*math.sin(w));p['yawn']=.15+.2*b;p['blink']=max(.12,1-abs(t-.9)/.1);p['brow']=.5;return p
f_down.end=2.
f_up=keys([(0,dict(f_fall.last)),(.35,dict(hp=(.06,.22,.27),hr=(18,0,-20),sp=(26,0,0),la=(.12,-.10,.055),ra=(-.12,.20,.09),rfy=(-20,38),rm=1.,rc=(-.22,-.24,.72),ro=0.)),(.75,dict(hp=(.02,.08,.50),hr=(16,0,-16),sp=(20,0,4),lm=1.,lo=0.,lc=(.20,-.20,.80),ra=(-.11,.13,.055),rfy=(-38,0))),(1.05,dict(_f0))])
f_punch=_K((.36,dict(rc=(-.36,.10,1.06),rep=(-.8,.7,-.2),rf=1.,hr=(-2,0,-44),sp=(4,0,-24),nk=(-6,0,36),hp=(-.03,.08,.63),yawn=.35)),(.50,dict(rc=(-.38,.12,1.06))),(.60,dict(rc=(.02,-.50,1.0),rep=(-.8,.2,-.4),hr=(12,0,14),sp=(14,0,26),nk=(-8,0,-18),hp=(0,-.05,.625),la=(.10,-.22,.055),yawn=.55)),(.70,dict(rc=(.14,-.40,.96))),(.98,dict(_f0)))
f_miss=_K((.10,dict(rc=(.18,-.42,.90),hr=(26,0,34),sp=(26,0,28),hp=(.06,-.14,.60),la=(.12,-.30,.055),yawn=.4)),(.40,dict(hr=(20,0,26),nk=(-10,0,-10),brow=.6)),(.85,dict(_f0)))
def f_yield(t):
    p=idle(t*5/2);w=2*math.pi*t/2;p['lc']=(.22,-.25,1.06+.015*math.sin(2*w));p['rc']=(-.22,-.25,1.06-.015*math.sin(2*w));p['lep']=(.9,.4,-.7);p['rep']=(-.9,.4,-.7);p['lo']=p['ro']=.9;p['lfd']=(.1,-.1,1);p['rfd']=(-.1,-.1,1);p['lpd']=p['rpd']=(0,-1,0);p['lf']=p['rf']=.05;p['sp']=(-6,0,0);p['hr']=(-5,0,0);p['brow']=.8;p['smile']=0.;p['yawn']=.2+.25*max(0,math.sin(w*3));p['nk']=(-2,0,8*math.sin(w));return p
f_yield.end=2.
def f_cough(t):
    p=dict(D0);w=2*math.pi*t/1;b=max(0,math.sin(w*2));p['hp']=(0,.10,.63);p['hr']=(12,0,0);p['sp']=(24+9*b,0,0);p['nk']=(12+6*b,0,0);p['rc']=(-.03,-.17,1.08);p['rep']=(-.9,.2,-.6);p['rf']=.5;p['lc']=(.10,-.15,.80);p['lep']=(.9,.5,0);p['blink']=.9;p['yawn']=.5*b;p['frown']=.8;p['smile']=0.;return p
f_cough.end=1.
def f_cheer(t):
    p=_g(t*2);w=2*math.pi*t/2;b=abs(math.sin(w*2));p['rc']=(-.25,-.12,1.30+.09*b);p['rep']=(-.9,.2,-.4);p['rf']=1.;p['lc']=(.18,-.22,.95+.05*b);p['lf']=.9;p['hp']=(0,.053,.660+.018*b);p['yawn']=.35+.4*b;p['smile']=.5;return p
f_cheer.end=2.
_AIM=dict(_FS,hr=(2,0,-46),sp=(4,0,-10),nk=(-4,0,52),lm=1.,rm=1.,lf=.95,lep=(.7,.2,-.7),rep=(-.6,.9,.1),frown=.35,la=(.07,-.15,.055),ra=(-.08,.15,.055),lfy=(-12,0),rfy=(-52,0),kp=(0,-1,.15),ks=.1,hp=(0,.02,.655))
f_sling=keys([(0,dict(D0,**_AIM,lc=(.34,-.36,1.09),rc=(.18,-.36,1.06),rf=.7)),(1.,dict(rc=(-.05,-.20,1.13),rf=.75,rep=(-.8,.7,.35),blink=.1))]) if 0 else None
def f_sling(t):
    p=dict(D0);p.update(_AIM);u=min(1,t);p['lc']=(.36,-.33,1.10);p['rc']=(.20-.25*u,-.31+.10*u,1.075+.06*u);p['rf']=.72;p['blink']=.06;return p
f_sling.end=1.
def f_loose(t):
    p=f_sling(1);k=min(1,t/.06);r=max(0,(t-.12)/.28);r=min(1,r);a=p['rc'];b=(-.17,-.12,1.10);p['rc']=tuple(x+(y-x)*k for x,y in zip(a,b));p['rf']=.72*(1-k)+.1;q=f_sling(0)['rc'];p['rc']=tuple(x+(y-x)*r for x,y in zip(p['rc'],q));return p
f_loose.end=.42
f_throw=keys([(0,dict(D0,lc=D0['lc'])),(.30,dict(_FS,rc=(-.34,.08,1.20),rep=(-.8,.6,.1),rf=.8,hr=(-6,0,-40),sp=(-2,0,-20),nk=(-6,0,34),lc=(.26,-.32,1.0),lf=.3,frown=.3)),(.44,dict(rc=(-.12,-.48,1.16),rf=.1,hr=(12,0,16),sp=(14,0,22),nk=(-8,0,-10),hp=(0,-.03,.62))),(.62,dict(rc=(.10,-.32,.86))),(.95,dict(D0))])
_F7=dict(st=f_st,hit=f_hit,fall=f_fall,down=f_down,up=f_up,punch=f_punch,miss=f_miss,yield_=f_yield,cough=f_cough,cheer=f_cheer,shove=f_shove)
L7={'char':dict(f_st=f_st,f_shove=f_shove,f_trip=f_trip,f_dodge=f_dodge,f_block=f_block,f_hit=f_hit,f_fall=f_fall,f_down=f_down,f_up=f_up,f_sling=f_sling,f_loose=f_loose,f_throw=f_throw)}
for _w in('b1','b2','b3'):L7[_w]={_w+'_'+n.rstrip('_'):f for n,f in _F7.items()}
for _d in L7.values():CL.update(_d)
# ================= etapa 8: prepracované bitky, krik, úvod
def _step(dx,dy):
    def f(t):
        p=f_st(t*2.4%1.2);w=2*math.pi*t/.5;s=.085
        def ft(ph,x0,y0):
            ph%=1
            if ph<.5:k=ph/.5;return (x0+dx*s*(1-2*k),y0+dy*s*(1-2*k),.055)
            k=(ph-.5)/.5;e=k*k*(3-2*k);return (x0-dx*s+2*dx*s*e,y0-dy*s+2*dy*s*e,.055+.045*math.sin(math.pi*k))
        p['la']=ft(t/.5,.10,-.13);p['ra']=ft(t/.5+.5,-.11,.13);p['hp']=(.012*math.sin(w)+dx*.02,.035+dy*.03,.632+.010*math.cos(2*w));p['hr']=(4+dy*-4,dx*3,-16);p['sp']=(9,0,8+3*math.sin(w));return p
    f.end=.5;return f
f_sf=_step(0,-1);f_sb=_step(0,1);f_sl=_step(1,0);f_sr=_step(-1,0)
def _K8(*L):return keys([(0,dict(_f0)),*L])
_wr=dict(rm=1.,lm=1.)
f_jab=_K8((.07,dict(lc=(.18,-.17,.95),hr=(2,0,-24),sp=(8,0,0),hp=(-.01,.05,.63))),(.15,dict(lc=(.02,-.53,1.02),lep=(.8,.1,-.5),hr=(10,0,-34),sp=(12,0,-10),hp=(.01,-.03,.622),la=(.10,-.21,.055),nk=(-8,0,24),yawn=.25)),(.21,dict(lc=(.02,-.52,1.01))),(.36,dict(_f0)))
f_cross=_K8((.10,dict(rc=(-.24,-.05,.98),hr=(2,0,-30),sp=(6,0,-8),hp=(-.03,.06,.625))),(.20,dict(rc=(.03,-.56,.97),rep=(-.8,.1,-.5),hr=(13,0,26),sp=(16,0,22),hp=(.03,-.06,.615),ra=(-.09,.10,.075),rfy=(-10,24),la=(.10,-.20,.055),nk=(-10,0,-30),yawn=.45,lc=(.16,-.18,1.02))),(.27,dict(rc=(.05,-.53,.95))),(.50,dict(_f0)))
f_hook=_K8((.13,dict(lc=(.36,-.06,.95),lep=(.9,.5,0),hr=(2,0,24),sp=(6,0,20),hp=(.03,.05,.615))),(.25,dict(lc=(-.05,-.40,.98),lep=(1,-.1,.1),hr=(10,4,-34),sp=(14,0,-26),nk=(-8,0,34),hp=(-.02,-.05,.612),la=(.09,-.22,.055),lfy=(-20,0),yawn=.5)),(.33,dict(lc=(-.16,-.30,.97))),(.62,dict(_f0)))
f_kick=_K8((.14,dict(hp=(.04,.05,.64),hr=(-2,0,4),ra=(-.07,-.16,.42),rfy=(-6,-10),sp=(12,0,0),lc=(.20,-.22,.92),rc=(-.22,-.14,.92))),(.25,dict(hp=(.04,-.02,.645),hr=(-20,0,2),ra=(-.03,-.60,.62),rfy=(0,-70),sp=(18,0,0),lc=(.30,-.08,.92),rc=(-.32,-.04,.92),yawn=.55)),(.33,dict(ra=(-.03,-.57,.60))),(.50,dict(ra=(-.07,-.20,.30),rfy=(-6,-10),hr=(0,0,-4),hp=(.03,.02,.62))),(.72,dict(_f0)))
_gr=dict(lc=(.13,-.40,.96),rc=(-.13,-.40,.96),lep=(.8,.3,-.6),rep=(-.8,.3,-.6),lf=.8,rf=.8,hr=(12,0,0),sp=(14,0,0),hp=(0,-.03,.615),la=(.12,-.20,.055),ra=(-.12,.16,.055))
f_grab=_K8((.10,dict(lc=(.20,-.18,.98),rc=(-.20,-.18,.98),lf=.1,rf=.1)),(.24,dict(_gr,yawn=.3)),(.45,dict(_gr)))
def f_hold(t):
    p=dict(D0);p.update(_FS);p.update(_gr);w=2*math.pi*t/.8;b=math.sin(w);p['hp']=(.03*b,-.03,.612+.012*math.sin(2*w));p['sp']=(14+4*b,5*b,8*b);p['hr']=(12,4*b,10*b);p['frown']=1.;p['yawn']=.25+.2*max(0,b);p['nk']=(-6,0,-8*b);return p
f_hold.end=.8
def f_held(t):
    p=f_hold(t+.4);w=2*math.pi*t/.8;b=math.sin(w);p['sp']=(-4+6*b,-6*b,-10*b);p['hr']=(-6,-4*b,-10*b);p['hp']=(-.03*b,.08,.62);p['lc']=(.10,-.24,.99);p['rc']=(-.10,-.24,.99);p['nk']=(8,0,14*b);p['brow']=.6;p['frown']=.5;return p
f_held.end=.8
f_hurl=keys([(0,dict(_f0,**_gr)),(.16,dict(hr=(4,0,-34),sp=(2,0,-24),lc=(.16,-.24,.98),rc=(-.16,-.26,.98),hp=(-.02,.05,.61))),(.34,dict(hr=(16,0,40),sp=(20,0,34),lc=(.02,-.50,.86),rc=(-.24,-.46,.84),hp=(.03,-.08,.60),ra=(-.06,-.24,.055),rfy=(8,0),lf=.1,rf=.1,yawn=.7,nk=(-6,0,-20))),(.48,dict(sp=(18,0,28))),(.80,dict(_f0))])
f_parry=_K8((.07,dict(lc=(.02,-.34,1.10),lep=(.9,-.2,-.6),hr=(4,0,-34),sp=(8,0,-16),nk=(-4,0,24))),(.17,dict(lc=(-.12,-.30,1.06))),(.36,dict(_f0)))
f_hitl=_K8((.07,dict(hr=(-4,8,14),sp=(-4,14,26),nk=(8,16,38),hp=(-.05,.10,.615),lc=(.26,-.14,.90),rc=(-.22,-.12,.86),blink=1.,yawn=.45,brow=.3,la=(.07,-.03,.055))),(.20,dict(hp=(-.07,.15,.60),ra=(-.16,.24,.055),nk=(12,12,26))),(.36,dict(blink=.4,yawn=.2,la=(.08,.02,.055))),(.58,dict(_f0)))
f_hitr=_K8((.07,dict(hr=(-4,-8,-40),sp=(-4,-14,-28),nk=(8,-16,-38),hp=(.05,.10,.615),lc=(.22,-.12,.86),rc=(-.28,-.10,.90),blink=1.,yawn=.45,brow=.3,ra=(-.08,.18,.055))),(.20,dict(hp=(.07,.15,.60),la=(.16,.06,.055),nk=(12,-12,-26))),(.36,dict(blink=.4,yawn=.2)),(.58,dict(_f0)))
f_gut=_K8((.08,dict(hr=(22,0,-6),sp=(34,0,0),nk=(-16,0,0),hp=(0,.16,.565),lc=(.05,-.20,.80),rc=(-.05,-.20,.82),lep=(.9,.5,0),rep=(-.9,.5,0),yawn=.8,blink=.8,brow=.7,frown=.2,kp=(0,-1,.5))),(.30,dict(hp=(0,.20,.555),la=(.10,.03,.055),ra=(-.12,.26,.055),yawn=.5,blink=.5)),(.62,dict(sp=(28,0,0),yawn=.35)),(.90,dict(_f0)))
f_stum=_K8((.10,dict(hr=(-12,0,-10),sp=(-10,0,-8),nk=(16,0,0),hp=(0,.12,.62),lc=(.36,-.18,1.02),rc=(-.36,-.16,1.0),lf=.1,rf=.1,yawn=.5,brow=.7,frown=0.,la=(.10,.02,.12))),(.22,dict(la=(.11,.30,.055),hp=(.02,.20,.60),lc=(.40,-.06,1.08),rc=(-.32,-.22,.92))),(.34,dict(ra=(-.11,.22,.11),hp=(-.02,.24,.605))),(.46,dict(ra=(-.12,.44,.055),lfy=(0,0),hp=(.02,.27,.60),lc=(.32,-.20,.94),rc=(-.40,-.06,1.06),sp=(0,0,6),hr=(-4,0,0))),(.62,dict(sp=(16,0,8),hr=(8,0,-10),yawn=.2)),(.95,dict(_f0,hp=(0,.27,.64),la=(.10,.12,.055),ra=(-.11,.38,.055))))
def f_dizzy(t):
    p=f_st(0);w=2*math.pi*t/1.6;p['hp']=(.05*math.sin(w),.06+.02*math.cos(w),.62);p['sp']=(10+6*math.sin(w+1),8*math.sin(w),6*math.cos(w));p['nk']=(10,10*math.sin(w+.7),14*math.cos(w));p['lc']=(.20,-.14,.78);p['rc']=(-.20,-.12,.76);p['lf']=p['rf']=.3;p['blink']=.55+.3*math.sin(w);p['yawn']=.3;p['frown']=.1;p['brow']=.5;return p
f_dizzy.end=1.6
def f_taunt(t):
    p=f_st(t*2.4%1.2);w=2*math.pi*t/1.6;b=max(0,math.sin(2*w));p['lc']=(.30,-.26,.86);p['rc']=(-.30,-.26,.86);p['lep']=(.8,.4,-.5);p['rep']=(-.8,.4,-.5);p['lo']=p['ro']=.8;p['lfd']=(.2,-.7-.3*b,.4+.3*b);p['rfd']=(-.2,-.7-.3*b,.4+.3*b);p['lpd']=(-.2,.3,1);p['rpd']=(.2,.3,1);p['lf']=.15+.5*b;p['rf']=.15+.5*b;p['nk']=(-10,6*math.sin(w),0);p['sp']=(-2,0,0);p['smile']=.5;p['yawn']=.2+.35*max(0,math.sin(5*w));return p
f_taunt.end=1.6
def f_shout(t):
    p=dict(D0);k=min(1,t/.16);k=k*k*(3-2*k);e=1-max(0,min(1,(t-1.25)/.35));k*=e;w=2*math.pi*t;L=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b))
    p['hp']=L(D0['hp'],(0,-.03,.655));p['sp']=L((3,0,0),(20+3*math.sin(w*7),0,0));p['hr']=L((0,0,0),(8,0,0));p['nk']=L((0,0,0),(-26,0,2*math.sin(w*9)));p['lc']=L(D0['lc'],(.30,-.12,.72));p['rc']=L(D0['rc'],(-.30,-.12,.72));p['lep']=L(D0['lep'],(.8,.7,0));p['rep']=L(D0['rep'],(-.8,.7,0));p['lf']=p['rf']=.28+.72*k;p['frown']=k;p['smile']=0.;p['yawn']=k*(.85+.12*math.sin(w*8));p['blink']=.35*k;p['la']=L(D0['la'],(.11,-.08,.055));p['ra']=L(D0['ra'],(-.11,.08,.055));return p
f_shout.end=1.6
def f_shrug(t):
    p=idle(t);k=math.sin(math.pi*min(1,t/1.8))**.7 if t<1.8 else 0;L=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b))
    p['lc']=L(D0['lc'],(.31,-.22,.84));p['rc']=L(D0['rc'],(-.31,-.22,.84));p['lo']=p['ro']=.8*k;p['lfd']=(.5,-.8,.1);p['rfd']=(-.5,-.8,.1);p['lpd']=(0,0,1);p['rpd']=(0,0,1);p['lf']=p['rf']=.28-.2*k;p['lsh']=p['rsh']=(13*k,0);p['nk']=(-3*k,9*k,6*k);p['brow']=.7*k;p['smile']=.12+.2*k;p['look']=(0,-8*k);return p
f_shrug.end=1.8
def f_cower(t):
    p=dict(D0);w=2*math.pi*t/2;q=math.sin(2*math.pi*t*7)*.4;b=.5-.5*math.cos(w*3);p['hp']=(.004*q,.10,.625+.006*b);p['hr']=(6,0,3*math.sin(w));p['sp']=(17+2.5*b,0,q);p['nk']=(-7,3*math.sin(w),10*math.sin(w));p['lc']=(.09,-.20,.93+.006*q);p['rc']=(-.09,-.21,.95-.006*q);p['lep']=(.8,.5,-.3);p['rep']=(-.8,.5,-.3);p['lf']=p['rf']=.6;p['lsh']=p['rsh']=(12+2*b,-5);p['kp']=(.0,-1,.3);p['ks']=-.05;p['la']=(.06,-.02,.055);p['ra']=(-.06,.02,.055);p['lfy']=(-4,0);p['rfy']=(4,0);p['yawn']=.22+.22*b;p['brow']=.95;p['frown']=.15;p['smile']=0.;p['look']=(5*math.sin(w),0);p['blink']=max(.02,1-abs(t-.7)/.07);return p
f_cower.end=2.
def f_menace(t):
    p=walk(t);w=2*math.pi*t/CYC;p['nk']=(6,0,4*math.sin(w));p['look']=(0,-8);p['frown']=1.;p['smile']=.25;p['sp']=(8,p['sp'][1]*1.6,p['sp'][2]*1.2);p['lf']=p['rf']=.85;p['lsh']=p['rsh']=(4,-6);p['lc']=(p['lc'][0]+.05,p['lc'][1],p['lc'][2]);p['rc']=(p['rc'][0]-.05,p['rc'][1],p['rc'][2]);return p
f_menace.end=CYC
def f_laugh(t):
    p=g_laugh(t);return p
f_laugh.end=4.
def f_look(t): # beh s pohľadom dozadu
    p=_run(t,0);p['nk']=(-8,0,52);p['sp']=(5,0,p['sp'][2]+16);p['brow']=.9;p['smile']=0.;p['frown']=0.;p['yawn']=.35;p['look']=(10,0);return p
f_look.end=RC
def f_flee(t):
    p=_run(t,0);p['brow']=.8;p['smile']=0.;p['frown']=.2;p['yawn']=.30+.15*math.sin(4*math.pi*t/RC);p['hr']=(12,p['hr'][1],p['hr'][2]);return p
f_flee.end=RC
_C8=dict(sf=f_sf,sb=f_sb,sl=f_sl,sr=f_sr,jab=f_jab,cross=f_cross,hook=f_hook,kick=f_kick,grab=f_grab,hold=f_hold,held=f_held,hurl=f_hurl,parry=f_parry,hitl=f_hitl,hitr=f_hitr,gut=f_gut,stum=f_stum,dizzy=f_dizzy,taunt=f_taunt,shout=f_shout)
L7['char'].update({'f_'+k:v for k,v in _C8.items()});L7['char'].update(f_shrug=f_shrug,f_cower=f_cower,f_look=f_look,f_flee=f_flee,f_laugh=f_laugh)
for _w in('b1','b2','b3'):L7[_w].update({_w+'_'+k:v for k,v in _C8.items()});L7[_w].update({_w+'_block':f_block,_w+'_dodge':f_dodge,_w+'_menace':f_menace,_w+'_laugh':f_laugh,_w+'_trip':f_trip})
for _d in L7.values():CL.update(_d)
# ================= etapa 9: škola
def s_phone(t):
    p=idle(t*5/6);w=2*math.pi*t/6;p['lw']=p.get('lw',(.1,-.2,.9));p['lc']=(.05,-.25,1.02);p['rc']=(-.05,-.25,1.02);p['lep']=(.9,.4,-.5);p['rep']=(-.9,.4,-.5);p['lf']=p['rf']=.6;p['lo']=p['ro']=.5;p['lfd']=(-.3,-.6,.7);p['rfd']=(.3,-.6,.7);p['lpd']=(-.4,.6,.5);p['rpd']=(.4,.6,.5);p['nk']=(22+1.5*math.sin(w),0,2*math.sin(w));p['look']=(0,9);p['sp']=(8,0,0);return p
s_phone.end=6.
def s_lean(t):
    p=idle(t*5/6);w=2*math.pi*t/6;p['hp']=(0,.09,.655);p['hr']=(-9,0,0);p['sp']=(-2,0,2*math.sin(w));p['nk']=(10,0,9*math.sin(w));p['la']=(.11,-.16,.055);p['ra']=(-.10,-.10,.055);p['lc']=(-.04,-.19,.90);p['rc']=(.04,-.21,.93);p['lep']=(.9,.3,-.4);p['rep']=(-.9,.3,-.4);p['lf']=p['rf']=.5;p['smile']=.25;p['frown']=.3;return p
s_lean.end=6.
def s_write(t):
    p=k_sit(t);w=2*math.pi*t/6;p['sp']=(24,0,3);p['nk']=(22,0,6);p['look']=(0,8);p['rw']=(-.08+.03*math.sin(w*2),-.36,.775);p['lw']=(.13,-.36,.775);p['rfd']=(.25,-.9,-.2);p['lfd']=(-.5,-.85,-.05);p['rf']=.6;p['lf']=.15;p['lep']=(.9,.4,-.1);p['rep']=(-.9,.4,-.1);return p
s_write.end=6.
def s_bored(t):
    p=k_sit(t);w=2*math.pi*t/6;p['sp']=(20,0,8);p['nk']=(8,14,10+4*math.sin(w));p['rw']=(-.05,-.27,.97);p['rfd']=(.1,.1,1);p['rpd']=(.3,.9,0);p['rf']=.8;p['rep']=(-.8,-.4,-.6);p['lw']=(.14,-.36,.775);p['lfd']=(-.5,-.85,-.05);p['lf']=.1;p['blink']=max(.35,1-abs(t-2)/.2);p['smile']=0.;return p
s_bored.end=6.
def s_chalk(t):
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.12+.10*math.sin(w),-.33,1.22+.03*math.sin(4*w));p['rep']=(-.9,.2,-.4);p['rf']=.8;p['ro']=.5;p['nk']=(-10,0,6*math.sin(w));p['sp']=(4,0,3*math.sin(w));return p
s_chalk.end=3.
_S9=dict(idle=idle,walk=walk,run=f_flee,chat=m_talk,laugh=f_laugh,cheer=f_cheer,sph=s_phone,lean=s_lean,wrt=s_write,bor=s_bored,pnt=b_point,cow=f_cower)
L9={'char':dict(s_write=s_write,s_bored=s_bored,s_lean=s_lean),'drv':dict(dr_walk=walk,dr_talk=m_talk,dr_point=b_point,dr_run=f_flee),'mom':dict(m_chalk=s_chalk,m_point=b_point,m_run=f_flee),'dad':dict(d_chalk=s_chalk,d_point=b_point,d_lean=s_lean)}
for _w in('g1','g2','k1'):L9[_w]={_w+'_'+n:f for n,f in _S9.items()}
for _w in('b1','b2','b3'):L9[_w]={_w+'_'+n:f for n,f in dict(sit=k_sit,wrt=s_write,bor=s_bored,lean=s_lean,chat=m_talk,sph=s_phone,put=k_put).items()}
# ---- v0.10: sediace akcie v triede a pohyby skutočných ľudí
import mocap as _mc
def s_yell(t):
    p=k_sit(t*3);w=2*math.pi*t/2;u=abs(math.sin(w));p['sp']=(2,3*math.sin(w),0);p['nk']=(-6,0,14*math.sin(w));p['rw']=(-.24,-.12,1.06+.09*u);p['lw']=(.25,-.14,1.02+.10*(1-u));p['rfd']=(-.1,0,1);p['lfd']=(.1,0,1);p['rpd']=(0,-1,0);p['lpd']=(0,-1,0);p['rf']=p['lf']=.75;p['rep']=(-1,.1,-.4);p['lep']=(1,.1,-.4);p['yawn']=.5+.25*math.sin(5*w);p['smile']=.6;p['brow']=.5;return p
s_yell.end=2.
_y=k_sit(0);_yb=dict(rfd=(.0,-.1,1),rpd=(0,-1,0),rep=(-1,.3,-.3))
s_thr=keys([(0,dict(_y,smile=.5)),(.45,dict(_yb,rw=(-.22,.06,1.08),sp=(-2,0,-16),nk=(-4,0,4),rf=.8)),(.62,dict(rw=(-.22,.08,1.10))),(.80,dict(rw=(-.10,-.42,1.06),sp=(16,0,14),nk=(0,0,-6),rf=.2,rfd=(0,-1,.3),rpd=(0,0,-1),smile=.9)),(1.15,dict(rw=(-.12,-.34,.84),sp=(12,0,8))),(2.2,dict(_y,smile=.6))])
def s_lgh(t):
    p=k_sit(t*2);w=2*math.pi*t/3;q=math.sin(6*w);p['sp']=(17+3*q,3*math.sin(w),4*math.sin(w));p['nk']=(-7+4*q,5*math.sin(w),12*math.sin(w));p['lw']=(.05,-.20,.70);p['rw']=(-.13,-.36,.775);p['lsh']=p['rsh']=(6+4*q,0);p['yawn']=.42+.14*q;p['smile']=1.;p['blink']=.55;p['lf']=.5;p['rf']=.3;return p
s_lgh.end=3.
def s_pnt(t):
    p=s_lgh(t);p['rw']=(-.12,-.50,.98+.02*math.sin(8*math.pi*t/3));p['rfd']=(.02,-1,.06);p['rpd']=(1,0,-.2);p['rf']=.85;p['ri']=.0;p['rep']=(-.8,.3,-.6);return p
s_pnt.end=3.
def s_blow(t): # fúka cez pero
    p=k_sit(t);a=max(0,1-abs(t-1.1)/.35)+max(0,1-abs(t-2.5)/.35);p['sp']=(14-5*(1-a)+6*a,0,0);p['nk']=(2+3*a,0,0);p['rw']=(-.055,-.245,1.0-.012*a);p['rfd']=(.55,-.55,.62);p['rpd']=(.6,.5,-.3);p['rf']=.72;p['rep']=(-.9,-.1,-.5);p['lw']=(.14,-.36,.775);p['lfd']=(-.5,-.85,-.05);p['lf']=.1;p['yawn']=.10*a;p['frown']=.5;p['smile']=.35*(1-a);return p
s_blow.end=3.2
def s_show(t): # máva ukradnutým mobilom
    p=k_sit(t);w=2*math.pi*t/2;p['rw']=(-.21+.03*math.sin(w),-.25,1.05);p['rfd']=(.1+.25*math.sin(w),-.1,1);p['rpd']=(.15,-1,0);p['rf']=.42;p['rep']=(-1,.1,-.5);p['nk']=(-3,4,4*math.sin(w));p['smile']=.8;p['brow']=.5;p['sp']=(6,0,-4);p['lw']=(.14,-.36,.775);p['lfd']=(-.5,-.85,-.05);p['lf']=.1;return p
s_show.end=2.
_h=s_bored(0)
s_hitn=keys([(0,dict(_h,blink=0.)),(.10,dict(nk=(30,0,-6),sp=(26,0,0),lsh=(20,0),rsh=(20,0),blink=1.,frown=.8)),(.45,dict(nk=(10,0,-10),lsh=(8,0),rsh=(8,0),blink=.1)),(.9,dict(lw=(.07,.03,1.00),lfd=(-.8,.3,.4),lpd=(-.2,-1,0),lep=(1,-.2,.2),lf=.3,nk=(14,0,12),frown=.9)),(1.8,dict(nk=(6,0,40),sp=(14,0,16),look=(8,0))),(2.6,dict(nk=(5,0,42),frown=.9)),(3.4,dict(_h))])
_lf=dict(smile=1.,blink=.35,yawn=lambda t:.32+.16*math.sin(19*t))
_tf=dict(smile=.35,brow=.3)
_MC={'g1':dict(walk=_mc.walkc('35_01'),chat=_mc.Lz('18_08',8.3,14.3,fk=_tf),laugh=_mc.Lz('13_14',4.3,9.3,fk=_lf),idle=_mc.Lz('40_10',18.7,24.7)),
     'g2':dict(walk=_mc.walkc('16_15'),chat=_mc.Lz('19_08',3,9,fk=_tf),laugh=_mc.Lz('14_17',5.7,10.7,fk=_lf),idle=_mc.Lz('40_11',19,25)),
     'k1':dict(walk=_mc.walkc('08_01'),chat=_mc.Lz('18_08',2,8,fk=_tf),laugh=_mc.Lz('14_18',1,6,fk=_lf),idle=_mc.Lz('40_11',0,6),shy=_mc.Lz('40_10',.2,6.2,calm=1,fk=dict(frown=.35,brow=.4)))}
for _w in _MC:
    L9[_w].update({_w+'_'+n:f for n,f in _MC[_w].items()});L9[_w].update({_w+'_'+n:f for n,f in dict(yell=s_yell,thr=s_thr,lgs=s_lgh,pns=s_pnt).items()})
for _w in('b1','b2','b3'):L9[_w].update({_w+'_'+n:f for n,f in dict(blw=s_blow,shw=s_show,lgs=s_lgh,pns=s_pnt).items()});L9[_w][_w+'_talk2']=_mc.Lz('18_10' if _w=='b1' else '19_10',4,9,fk=dict(frown=.6))
L9['char'].update(s_hitn=s_hitn,s_lgh=s_lgh)
L9['mom'].update(m_walk2=_mc.walkc('07_01'),m_tk2=_mc.Lz('19_08',9,15,fk=_tf));L9['dad'].update(d_tk2=_mc.Lz('19_10',2,8,fk=dict(frown=.7)),d_walk2=_mc.walkc('07_12' if False else '82_12'))
for _d in L9.values():CL.update(_d)

# ================= kapitola 1
def c_sneak(t):
    p=walk(t);w=2*math.pi*t/CYC;p['hp']=(p['hp'][0],p['hp'][1]+.02,p['hp'][2]-.075);p['hr']=(12,p['hr'][1],p['hr'][2]*.6);p['sp']=(20,p['sp'][1],p['sp'][2]);p['nk']=(-16,0,8*math.sin(w));p['kp']=(0,-1,.35);p['lc']=(.17,-.24,.92+.02*math.sin(w));p['rc']=(-.17,-.24,.92-.02*math.sin(w));p['lep']=(.8,.5,-.4);p['rep']=(-.8,.5,-.4);p['lf']=p['rf']=.35;p['lo']=p['ro']=.5;p['lfd']=(.1,-.8,.4);p['rfd']=(-.1,-.8,.4);p['lpd']=(0,-.4,-1);p['rpd']=(0,-.4,-1);p['brow']=.4;return p
c_sneak.end=CYC
def c_sneaki(t):
    p=c_sneak(0);w=2*math.pi*t/4;p['la']=(.085,-.06,.055);p['ra']=(-.09,.09,.055);p['hp']=(.006*math.sin(w),.06,.59);p['nk']=(-14,0,16*math.sin(w));return p
c_sneaki.end=4.
def c_bag(t):
    p=walk(t);p['rc']=(-.21,-.16,.80);p['rep']=(-.9,.5,-.1);p['rf']=.9;p['sp']=(p['sp'][0]+3,p['sp'][1]-5,p['sp'][2]);return p
c_bag.end=CYC
def c_run(t):
    p=_run(t,0);p['brow']=.7;p['yawn']=.35;p['lm']=p['rm']=0.;p['lw']=(.17,-.40,.76);p['rw']=(-.17,-.40,.76);p['lo']=p['ro']=.9;p['lfd']=(-.1,-.9,-.3);p['rfd']=(.1,-.9,-.3);p['lpd']=p['rpd']=(0,.2,-1);p['lf']=p['rf']=.85;p['lep']=(.8,.6,-.2);p['rep']=(-.8,.6,-.2);p['sp']=(18,p['sp'][1],p['sp'][2]*.3);p['nk']=(-10,0,0);return p
c_run.end=RC
def c_hang(t): # visí dolu hlavou
    p=idle(t*5/1.6);w=2*math.pi*t/1.6;q=math.sin(2*w);p['la']=(.05,.02,.05);p['ra']=(-.10-.05*q,-.22-.06*q,.16);p['lc']=(.24+.05*q,-.16,1.30);p['rc']=(-.24+.05*q,-.18,1.32);p['lep']=(1,.2,0);p['rep']=(-1,.2,0);p['sp']=(6*q,5*math.sin(w),0);p['nk']=(-14,6*q,10*math.sin(w));p['yawn']=.55;p['brow']=.8;p['lf']=p['rf']=.1;return p
c_hang.end=1.6
def c_reach(t):
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.06,-.36,1.16+.01*math.sin(w));p['lc']=(.08,-.35,1.15);p['rep']=(-.9,.3,-.4);p['lep']=(.9,.3,-.4);p['rf']=p['lf']=.45;p['nk']=(-10,0,0);p['sp']=(-2,0,0);return p
c_reach.end=3.
def g_yell(t): # stará pani: hrozí a kričí
    p=idle(t*5/1.6);w=2*math.pi*t/1.6;q=math.sin(2*w);p['rc']=(-.20,-.26,1.20+.06*q);p['rep']=(-1,.2,-.4);p['rf']=.95;p['lc']=(.20,-.18,.84);p['lep']=(.9,.5,-.2);p['lf']=.8;p['sp']=(12+3*q,0,4*q);p['nk']=(-6,0,5*math.sin(w));p['yawn']=.45+.35*max(0,math.sin(5*w));p['frown']=1.;p['smile']=0.;return p
g_yell.end=1.6
g_throw=keys([(0,dict(rc=(-.20,.02,1.24),rep=(-1,.3,-.3),rf=.95,sp=(-4,0,-20),frown=1.,smile=0.,yawn=.3)),(.35,dict(rc=(-.20,.08,1.26),sp=(-7,0,-26))),(.55,dict(rc=(-.08,-.50,1.10),sp=(18,0,18),rf=.1,yawn=.8)),(.85,dict(rc=(-.02,-.34,.82),sp=(20,0,14))),(1.6,dict(rc=(-.20,-.20,.86),sp=(10,0,0),rf=.5))])
def d_yell(t):
    p=idle(t*5/2);w=2*math.pi*t/2;q=math.sin(2*w);p['rc']=(-.20,-.44,1.02+.05*q);p['rf']=.9;p['ri']=.05;p['ro']=.7;p['rfd']=(.1,-1,.1);p['rpd']=(0,0,-1);p['rep']=(-.8,.4,-.5);p['lc']=(.23,-.10,.78);p['lep']=(1,.4,-.1);p['lf']=.8;p['sp']=(12+3*q,0,5);p['nk']=(4,0,4*math.sin(w));p['yawn']=.40+.38*max(0,math.sin(6*w));p['frown']=1.;p['smile']=0.;return p
d_yell.end=2.
def d_lift(t): # drží chlapca za nohu vo vzduchu a trasie ním
    p=idle(t*5/.8);w=2*math.pi*t/.8;q=math.sin(w);p['rc']=(-.05,-.46,1.30+.045*q);p['lc']=(.07,-.45,1.27+.045*q);p['rep']=(-1,.3,-.4);p['lep']=(1,.3,-.4);p['rf']=p['lf']=.95;p['sp']=(-6+2*q,0,0);p['hr']=(-4,0,0);p['nk']=(-4,0,0);p['frown']=1.;p['smile']=0.;p['yawn']=.2;p['ks']=.2;p['la']=(.14,.0,.055);p['ra']=(-.14,.0,.055);return p
d_lift.end=.8
def m_yell(t):
    p=d_yell(t);p['lc']=(.21,-.08,.80);return p
m_yell.end=2.
def dr_hang(t): # stojí na stupačke auta, drží sa madla
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.10,-.33,1.14+.01*math.sin(2*w));p['rep']=(-.9,.4,-.4);p['rf']=.95;p['sp']=(2,3*math.sin(w),12);p['nk']=(0,0,26+8*math.sin(w));p['lc']=(.21,-.06,.72);return p
dr_hang.end=3.
def dr_shrg(t):
    p=f_shrug(t*1.8/3*1.0);p['yawn']=.1+.4*max(0,math.sin(9*t));return p
dr_shrg.end=3.
def d_big(t): # väzeň: opretý rukami o stôl
    p=idle(t*5/3);w=2*math.pi*t/3;p['sp']=(26,0,0);p['hr']=(10,0,0);p['nk']=(-22,0,4*math.sin(w));p['lm']=p['rm']=0.;p['lw']=(.22,-.42,.62);p['rw']=(-.22,-.42,.62);p['lo']=p['ro']=.9;p['lfd']=(-.2,-1,0);p['rfd']=(.2,-1,0);p['lpd']=p['rpd']=(0,0,-1);p['lep']=(1,.4,0);p['rep']=(-1,.4,0);p['frown']=1.;p['smile']=0.;p['yawn']=.05+.35*max(0,math.sin(5*w));return p
d_big.end=3.
def c_eat(t):
    p=k_sit(t);w=2*math.pi*t/6;p['sp']=(20,0,0);p['nk']=(12,0,3*math.sin(w));p['rw']=(-.08,-.30,.80+.07*max(0,math.sin(2*w)));p['rfd']=(.4,-.7,.3);p['rf']=.7;p['lw']=(.14,-.34,.775);p['lf']=.3;return p
c_eat.end=6.
def c_give(t): # posunie tácku
    p=k_sit(t*6/2);k=min(1,t/.9);k=k*k*(3-2*k);p['sp']=(16+10*k,0,0);p['rw']=(-.10,-.30-.20*k,.79);p['lw']=(.10,-.30-.20*k,.79);p['rfd']=(.1,-1,0);p['lfd']=(-.1,-1,0);p['rf']=p['lf']=.3;p['nk']=(-14,0,0);p['brow']=.9;p['blink']=.1;return p
c_give.end=2.
_kid10=dict(idle=idle,walk=walk,run=f_flee,chat=m_talk,laugh=f_laugh,pnt=b_point,sit=k_sit,lean=s_lean,sph=s_phone,wave=cheer if 'cheer' in globals() else f_cheer,yell=d_yell,work=d_work,cow=f_cower)
L10={'char':dict(c_push=d_push,c_sneak=c_sneak,c_sneaki=c_sneaki,c_bag=c_bag,c_run=c_run,c_hang=c_hang,c_reach=c_reach,c_eat=c_eat,c_give=c_give),
 'dad':dict(d_yell=d_yell,d_lift=d_lift,d_big=d_big,d_eat2=c_eat,d_run2=f_flee),'mom':dict(m_yell=m_yell),
 'drv':dict(dr_hang=dr_hang,dr_talk=m_talk,dr_shrg=dr_shrg,dr_push=d_push,dr_wrt=m_cook),
 'kk':{'kk_'+n:f for n,f in _kid10.items()},'my':{'my_'+n:f for n,f in _kid10.items()},
 'gr':dict(gr_idle=idle,gr_walk=walk,gr_chat=m_talk,gr_yell=g_yell,gr_throw=g_throw,gr_sleep=m_sleep,gr_sit=k_sit)}
import copy as _cp
L10['kk'].update(kk_walk=_mc.walkc('08_01'),kk_chat=_mc.Lz('18_08',2,8,fk=dict(frown=.6)),kk_laugh=_mc.Lz('14_18',1,6,fk=_lf),kk_idle=_mc.Lz('40_11',0,6,calm=1));L10['my'].update(my_walk=_mc.walkc('35_01'),my_chat=_mc.Lz('19_08',3,9,fk=_tf),my_idle=_mc.Lz('40_10',.2,6.2,calm=1,fk=dict(smile=.4)));L10['gr'].update(gr_chat=_mc.Lz('19_08',9,15,fk=dict(brow=.5)))
for _d in L10.values():CL.update(_d)
# ================= kapitola 2 (verzia 0.12)
def _tr(p,b=0.):
    p['lm']=p['rm']=1.;p['lc']=(.17,-.35,.86+b);p['rc']=(-.17,-.35,.86+b);p['lo']=p['ro']=.9;p['lfd']=(-.1,-1,.05);p['rfd']=(.1,-1,.05);p['lpd']=(-.3,0,1);p['rpd']=(.3,0,1);p['lep']=(.9,.5,-.3);p['rep']=(-.9,.5,-.3);p['lf']=p['rf']=.25;return p
def c_trayi(t):
    p=_tr(idle(t));p['nk']=(4,0,16*math.sin(2*math.pi*t/5));p['smile']=0.;p['brow']=.4;return p
c_trayi.end=5.
def c_trayw(t):p=_tr(walk(t));p['sp']=(1,0,3*math.cos(2*math.pi*t/CYC));p['smile']=0.;return p
c_trayw.end=CYC
_CT=_tr(walk(.2))
c_tripf=keys([(0,_CT),(.16,dict(_CT,hr=(20,0,0),sp=(16,0,0),ra=(-.055,.26,.17),rfy=(-5,30),yawn=.5,brow=1.,smile=0.)),(.42,dict(hp=(0,-.24,.44),hr=(52,0,4),sp=(6,0,0),nk=(-26,0,0),lc=(.24,-.52,1.05),rc=(-.24,-.52,1.05),lf=.05,rf=.05,la=(.08,.30,.09),ra=(-.08,.36,.12),lfy=(0,50),rfy=(0,50),yawn=.9)),(.66,dict(hp=(0,-.42,.20),hr=(80,0,2),sp=(-4,0,0),nk=(-30,0,0),lm=0.,rm=0.,lw=(.22,-.92,.05),rw=(-.22,-.94,.05),lfd=(0,-1,0),rfd=(0,-1,0),lpd=(0,0,-1),rpd=(0,0,-1),la=(.09,.28,.08),ra=(-.09,.30,.08),lfy=(0,80),rfy=(0,80),blink=1.)),(.80,dict(hp=(0,-.43,.155),nk=(-12,0,0))),(1.5,dict(hp=(0,-.43,.150),nk=(-26,0,10),blink=.2,yawn=.2,frown=.2))])
def c_lie(t):
    p=dict(c_tripf.last);w=2*math.pi*t/2;p['nk']=(-28+4*math.sin(w),0,14*math.sin(w));p['yawn']=.12;p['frown']=.6;p['brow']=0.;p['blink']=.1;return p
c_lie.end=2.
def _fist(t,T=1.2):
    p=idle(t*5/T);q=math.sin(4*math.pi*t/T);p['lc']=(.24,-.10,.78+.01*q);p['rc']=(-.24,-.10,.78-.01*q);p['lep']=(1,.4,0);p['rep']=(-1,.4,0);p['lf']=p['rf']=1.;p['lsh']=p['rsh']=(8+2*q,-4);p['sp']=(9,0,q);p['nk']=(-3,0,2*q);p['frown']=1.;p['smile']=0.;p['la']=(.11,-.10,.055);p['ra']=(-.11,.09,.055);return p
def c_rage(t):
    p=_fist(t);p['yawn']=.12+.1*max(0,math.sin(10*math.pi*t/1.2));return p
c_rage.end=1.2
def c_scream(t):
    p=_fist(t,1.);q=math.sin(4*math.pi*t);p['sp']=(16+2*q,0,0);p['nk']=(-10,0,3*q);p['yawn']=.75+.2*q;p['blink']=.3;p['rc']=(-.26,-.24,.92+.04*q);p['lc']=(.27,-.02,.80);return p
c_scream.end=1.
def _fl(p):
    p['hp']=(0,.02,.150);p['hr']=(-6,0,0);p['la']=(.075,-.33,.055);p['ra']=(-.075,-.32,.055);p['lfy']=(3,0);p['rfy']=(-3,0);p['kp']=(0,-.35,1);p['ks']=.03;p['smile']=0.;return p
def c_cry(t): # sedí pri stene, hlava v kolenách, trasú sa mu plecia
    p=_fl(dict(D0));w=2*math.pi*t/3;s=max(0,math.sin(3*w))*max(0,math.sin(w*1.0+.4));p['sp']=(33+3*s,0,1.2*math.sin(w));p['nk']=(30+5*s,0,2*math.sin(w));p['lsh']=p['rsh']=(6+9*s,-5);p['lm']=p['rm']=0.;p['lw']=(-.055,-.36,.36);p['rw']=(.055,-.38,.39);p['lep']=(1,.0,-.1);p['rep']=(-1,.0,-.1);p['lf']=p['rf']=.5;p['blink']=1.;p['brow']=1.;p['frown']=.4;p['yawn']=.12+.2*s;return p
c_cry.end=3.
def c_cryu(t): # zdvihne hlavu, utiera si oči vreckovkou
    p=_fl(dict(D0));w=2*math.pi*t/4;k=.5+.5*math.sin(w);p['sp']=(20,0,2*math.sin(w));p['nk']=(-10+14*k,0,16);p['lm']=0.;p['lw']=(.06,-.34,.37);p['rm']=1.;p['rc']=(-.045-.03*math.sin(2*w)*k,-.155,lerp_(1.02,1.225,k));p['rep']=(-1,.1,-.6);p['rf']=.7;p['ro']=.5;p['rfd']=(.3,.3,1);p['rpd']=(.3,1,-.1);p['lf']=.4;p['lep']=(1,0,-.1);p['blink']=.35+.5*k;p['brow']=1.;p['frown']=.2;p['look']=(14,-8);return p
def lerp_(a,b,k):return a+(b-a)*k
c_cryu.end=4.
def c_flsit(t): # sedí na zemi, pokojne počúva
    p=_fl(dict(D0));w=2*math.pi*t/5;p['sp']=(16+math.sin(w),0,0);p['nk']=(-10,0,20+4*math.sin(w));p['lm']=p['rm']=0.;p['lw']=(-.03,-.34,.36);p['rw']=(.03,-.36,.385);p['lep']=(1,0,-.1);p['rep']=(-1,0,-.1);p['lf']=p['rf']=.45;p['brow']=.6;p['blink']=max(.08,1-abs(t-1.7)/.09,1-abs(t-3.6)/.09);p['look']=(12,-10);p['smile']=.05;return p
c_flsit.end=5.
def c_phone(t):p=m_phone(t);p['frown']=.1;return p
c_phone.end=3.
_CK=dict(idle(0),lm=1.,rm=1.,lf=.45,rf=.45,smile=0.,frown=1.)
c_smash=keys([(0,dict(_CK,lc=(.09,-.30,.90),rc=(-.09,-.30,.90))),(.50,dict(hp=(0,.10,.64),hr=(-10,0,0),sp=(-12,0,0),nk=(-6,0,0),lc=(.09,-.05,1.50),rc=(-.09,-.05,1.50),lep=(.8,-.2,.6),rep=(-.8,-.2,.6),yawn=.7,ra=(-.09,.16,.055),la=(.09,-.12,.055))),(.62,dict(lc=(.09,-.02,1.50))),(.80,dict(hp=(0,-.06,.62),hr=(16,0,0),sp=(20,0,0),lc=(.08,-.52,1.12),rc=(-.08,-.52,1.12),lep=(.9,.2,-.2),rep=(-.9,.2,-.2),yawn=1.)),(.95,dict(lc=(.09,-.46,.92),rc=(-.09,-.46,.92),sp=(26,0,0))),(1.8,dict(idle(0),lm=1.,rm=1.,lc=(.20,-.16,.80),rc=(-.20,-.16,.80),lf=.8,rf=.8,frown=1.,smile=0.,yawn=.25,sp=(10,0,0)))])
def c_hold(t): # nesie hodiny v rukách
    p=idle(t);p['lc']=(.09,-.29,.92);p['rc']=(-.09,-.29,.92);p['lo']=p['ro']=.8;p['lfd']=(-.2,-1,.1);p['rfd']=(.2,-1,.1);p['lpd']=(-1,0,.2);p['rpd']=(1,0,.2);p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3);p['lf']=p['rf']=.4;p['smile']=0.;return p
c_hold.end=5.
def k_wch(t): # na vozíku
    p=k_sit(t);w=2*math.pi*t/6;p['hp']=(0,0,.545);p['la']=(.075,-.43,.16);p['ra']=(-.075,-.43,.16);p['lw']=(.235,-.06,.62);p['rw']=(-.235,-.06,.62);p['lfd']=(0,-1,-.3);p['rfd']=(0,-1,-.3);p['lpd']=(-.3,0,-1);p['rpd']=(.3,0,-1);p['lep']=(.9,.8,.1);p['rep']=(-.9,.8,.1);p['smile']=.35;p['sp']=(4,0,2*math.sin(w));return p
k_wch.end=6.
def k_wchc(t):p=k_wch(t);w=2*math.pi*t/1.2;p['lm']=p['rm']=1.;p['lc']=(.20,-.10,1.42+.05*math.sin(w*2));p['rc']=(-.20,-.10,1.42-.05*math.sin(w*2));p['lep']=(.9,0,0);p['rep']=(-.9,0,0);p['lf']=p['rf']=.9;p['smile']=1.;p['yawn']=.5;return p
k_wchc.end=1.2
_KW=k_wch(0)
k_wcht=keys([(0,dict(_KW)),(.30,dict(rm=1.,rc=(-.32,.08,1.22),rep=(-.8,.6,.1),rf=.8,sp=(-4,0,-22),nk=(-4,0,18))),(.44,dict(rc=(-.10,-.50,1.20),rf=.1,sp=(14,0,24),nk=(-6,0,-12))),(.95,dict(_KW))])
def k_dazed(t): # sedí omámený na zemi
    p=dict(f_down(t%2));w=2*math.pi*t/2;p['hp']=(.01*math.sin(w),0,.135);p['sp']=(16,6*math.sin(w),6*math.cos(w));p['nk']=(10,14*math.sin(w),14*math.cos(w));p['la']=(.12,-.62,.07);p['ra']=(-.13,-.60,.07);p['lw']=(.28,.16,.05);p['rm']=1.;p['rc']=(-.10,-.06,1.36);p['rep']=(-1,0,.2);p['rf']=.4;p['blink']=.45;p['yawn']=.25;return p
k_dazed.end=2.
def k_give(t):
    p=idle(t*5/3);w=2*math.pi*t/3;p['rc']=(-.10,-.42+.01*math.sin(w),.98);p['rep']=(-.9,.3,-.4);p['rf']=.75;p['ro']=.7;p['rfd']=(.1,-1,.1);p['rpd']=(1,0,.2);p['lc']=(.21,-.06,.74);p['lf']=.6;p['nk']=(2,4,6*math.sin(w));p['smile']=.7;p['yawn']=.05+.3*max(0,math.sin(5*w));return p
k_give.end=3.
def k_leg(t): # sedí a vystrčí nohu do uličky
    p=k_sit(t*6/2%6);k=min(1,max(0,(t-.25)/.35));k=k*k*(3-2*k);p['ra']=(-.10-.42*k,-.38+.20*k,.055+.05*k);p['rfy']=(-6-60*k,-10*k);p['nk']=(4,0,-50*k);p['smile']=.2+.6*k;p['frown']=.5;return p
k_leg.end=2.
def dr_give(t): # Frank sa skloní a podá vreckovku
    p=idle(t*5/4);k=min(1,t/.9);k=k*k*(3-2*k);w=2*math.pi*t/4;p['hp']=(0,.10*k,.674-.16*k);p['hr']=(22*k,0,0);p['sp']=(14*k,0,math.sin(w));p['nk']=(6*k,0,0);p['rc']=(-.10,-.20-.26*k,.86);p['rep']=(-.9,.4,-.4);p['rf']=.5;p['ro']=.7;p['rfd']=(.1,-1,.0);p['rpd']=(.3,0,1);p['lc']=(.18,-.16,.74);p['brow']=.7;p['smile']=.15;return p
dr_give.end=4.
def dr_flsit(t): # sedí na prevrátenom vedre
    p=k_sit(t%6);w=2*math.pi*t/6;p['hp']=(0,0,.40);p['la']=(.11,-.36,.055);p['ra']=(-.11,-.35,.055);p['lw']=(.09,-.26,.50);p['rw']=(-.09,-.25,.50);p['sp']=(16,0,2*math.sin(w));p['nk']=(4,0,-22+5*math.sin(w));p['yawn']=.0;p['brow']=.4;return p
dr_flsit.end=6.
def d_paper(t): # opravuje test
    p=idle(t*5/3);w=2*math.pi*t/3;p['lc']=(.08,-.32,1.02);p['lep']=(.9,.4,-.4);p['lf']=.5;p['rc']=(-.06+.03*math.sin(4*w),-.33,1.04+.015*math.sin(6*w));p['rep']=(-.9,.4,-.4);p['rf']=.8;p['nk']=(18,0,0);p['sp']=(6,0,0);p['frown']=.8;p['smile']=0.;p['yawn']=.05+.3*max(0,math.sin(5*w));return p
d_paper.end=3.
L11={'char':dict(c_trayi=c_trayi,c_trayw=c_trayw,c_tripf=c_tripf,c_lie=c_lie,c_rage=c_rage,c_scream=c_scream,c_cry=c_cry,c_cryu=c_cryu,c_flsit=c_flsit,c_phone=c_phone,c_smash=c_smash,c_hold=c_hold),
 'k1':dict(k1_wch=k_wch,k1_wchc=k_wchc,k1_wcht=k_wcht,k1_daz=k_dazed,k1_give=k_give,k1_tray=c_trayi,k1_ph=s_phone,k1_hold=c_hold,k1_thr2=f_throw,k1_fal=f_fall,k1_dwn=f_down,k1_st2=f_st),'b1':dict(b1_hold=c_hold,b1_daz=k_dazed,b1_cow=f_cower,b1_ph=m_phone,b1_thr2=f_throw),'b2':dict(b2_leg=k_leg,b2_thr2=f_throw),'b3':dict(b3_thr2=f_throw),
 'drv':dict(dr_give=dr_give,dr_flsit=dr_flsit),'mom':dict(m_paper=d_paper,m_yell2=m_yell),'g1':dict(g1_tray=c_trayi,g1_thr2=f_throw,g1_fal=f_fall,g1_dwn=f_down,g1_st2=f_st)}
for _d in L11.values():CL.update(_d)
# ================= verzia 0.13: nahrané pohyby pre hrdinu a partiu
NSP={} # prirodzená rýchlosť klipu (m/s pri prehrávaní 1:1) -> aby nohy nekĺzali
def _wc(name,file,a,b,stride,dur=.98,**k):NSP[name]=stride/dur;return _mc.Lz(file,a,b,dur=dur,move=True,**k)
def _wrap(f,g,end):
    def h(t):
        p=dict((f.get() if hasattr(f,'get') else f)(t));g(p,t);return p
    h.end=end;return h
def _toyr(p,t):
    w=2*math.pi*t/.6
    for k in('rkp','rwp'):p.pop(k,None)
    p['rm']=1.;p['rc']=(-.17+.02*math.sin(w),-.14,1.32+.03*math.sin(2*w));p['rep']=(-.9,.2,-.4);p['rf']=.78;p['smile']=.8;p['yawn']=.2;p['nk']=(p['nk'][0]-8,p['nk'][1],p['nk'][2]*.5-8)
def _bag(p,t):
    p['rm']=1.;p['rc']=(-.21,-.16,.80);p['rep']=(-.9,.5,-.1);p['rf']=.9;p['sp']=(p['sp'][0]+3,p['sp'][1]-5,p['sp'][2])
def _push(p,t):
    q=c_run(t)
    for k in('lm','rm','lw','rw','lo','ro','lfd','rfd','lpd','rpd','lf','rf','lep','rep','brow','yawn'):p[k]=q[k]
    p['sp']=(p['sp'][0]+8,p['sp'][1],p['sp'][2]*.3)
_hw=_wc('walk','07_02',.6,1.667,1.04);_hr=_wc('run','35_17',.233,.967,1.60,.60,fk=dict(smile=.1,brow=.15))
NSP['runr']=NSP['c_run']=NSP['run'];NSP['c_bag']=NSP['walk']
L12={'char':dict(walk=_hw,run=_hr,runr=_wrap(_hr,_toyr,.6),c_bag=_wrap(_hw,_bag,.98),c_run=_wrap(_hr,_push,.6),
  idle=_mc.Lz('77_02',.3,5.8,dur=5.,loop=.7,calm=1),idA=_mc.Lz('137_28',18.,23.,dur=5.,loop=.7),idB=_mc.Lz('137_19',15.3,20.3,dur=5.,loop=.6),idC=_mc.Lz('40_10',19.7,25.7,loop=.6),idD=_mc.Lz('137_41',34.,39.,loop=.6),
  b_talk=_mc.Lz('18_08',9.7,15.2,loop=.5),b_talkB=_mc.Lz('19_08',2.3,6.3,loop=.5),b_argue=_mc.Lz('19_10',2.,6.,loop=.5)),
 'b1':dict(b1_idle=_mc.Lz('137_41',19.3,23.9,dur=4.,loop=.6,fk=dict(frown=.7,smile=.2)),b1_walk=_wc('b1_walk','137_42',9.033,10.9,.84,fk=dict(frown=.7,smile=.15)),b1_run=_wc('b1_run','35_18',.2,.967,1.67,.60,fk=dict(frown=.9)),b1_chat=_mc.Lz('19_11',11.7,15.6,loop=.5,fk=dict(frown=.7)),b1_talk2=_mc.Lz('19_11',11.7,15.6,loop=.5,fk=dict(frown=.7))),
 'b2':dict(b2_idle=_mc.Lz('40_10',38.3,42.9,dur=4.,loop=.6,calm=1,fk=dict(frown=.4,smile=.3)),b2_walk=_wc('b2_walk','105_23',14.833,16.267,.95,fk=dict(frown=.3,smile=.45)),b2_run=_wc('b2_run','16_36',.667,1.433,1.47,.60,fk=dict(frown=.7)),b2_chat=_mc.Lz('18_08',9.7,15.2,loop=.5,fk=dict(smile=.3,frown=.3))),
 'b3':dict(b3_idle=_mc.Lz('137_19',35.3,39.9,dur=4.,loop=.6,fk=dict(frown=.5,smile=.2)),b3_walk=_wc('b3_walk','137_20',2.233,3.433,.84,fk=dict(frown=.4,smile=.3)),b3_run=_wc('b3_run','35_17',.233,.967,1.60,.60,fk=dict(frown=.8)),b3_chat=_mc.Lz('19_08',5.6,11.,loop=.5,fk=dict(frown=.4,smile=.3)))}
NSP.update(g1_walk=1.02/.98,g2_walk=1.05/.98,k1_walk=1.21/.98,kk_walk=1.21/.98,my_walk=1.02/.98)
# ================= verzia 0.15: policajná stanica, detektor pravdy
def _seat(t,z,T=6.): # sed pri stole; z = výška bedier v jednotkách postavy
    p=k_sit(t*6/T);p['hp']=(0,.02,z);p['hr']=(0,0,0);p['sp']=(10,0,1.2*math.sin(2*math.pi*t/T));p['la']=(.09,-.34,.055);p['ra']=(-.09,-.33,.055);return p
def _hands(p,x,y,z,f=.12,sp=0.):
    p['lm']=p['rm']=0.;p['lw']=(x,y,z);p['rw']=(-x,y,z);p['lo']=p['ro']=1.;p['lfd']=(-.18-sp,-1,-.02);p['rfd']=(.18+sp,-1,-.02);p['lpd']=p['rpd']=(0,0,-1);p['lf']=p['rf']=f;p['lep']=(.85,.5,-.2);p['rep']=(-.85,.5,-.2);return p
KH,KT=.53,.775 # chlapec: bedrá, dlane na stole
def pq_sit(t):
    p=_hands(_seat(t,KH),.13,-.40,KT);w=2*math.pi*t/6;p['nk']=(3+1.5*math.sin(w),1.5*math.sin(w),4*math.sin(w+.6));p['lsh']=p['rsh']=(1.5*math.sin(w*2),0);return p
pq_sit.end=6.
def pq_nerv(t): # trasie nohou, prsty klepkajú, uhýba pohľadom
    p=pq_sit(t*6/4);w=2*math.pi*t/4;k=abs(math.sin(w*9));p['ra']=(-.09,-.31,.055+.030*k);p['rfy']=(-6,16+14*k);p['rf']=.12+.22*max(0,math.sin(w*10));p['lf']=.22;p['lsh']=p['rsh']=(9+2*math.sin(w*5),6);p['nk']=(7,3*math.sin(w*2),16*math.sin(w)+5*math.sin(3*w));p['sp']=(14,1.6*math.sin(w*6),0);p['look']=(9*math.sin(2*w),4*math.sin(3*w));p['brow']=.8;p['smile']=0.;p['frown']=.25;p['yawn']=.05;return p
pq_nerv.end=4.
def pq_spk(t):
    p=pq_sit(t*6/3);w=2*math.pi*t/3;p['rw']=(-.17,-.36,KT+.10+.05*math.sin(2*w));p['rfd']=(.25,-.8,.45);p['rpd']=(.75,0,.55);p['rf']=.25;p['nk']=(2+4*math.sin(2*w),3*math.sin(w),5*math.sin(w));p['sp']=(13+2*math.sin(w),0,3*math.sin(w));p['brow']=.35;return p
pq_spk.end=3.
_q0=pq_sit(0)
pq_truth=keys([(0,dict(_q0)),(.45,dict(sp=(4,0,0),nk=(-9,0,0),lsh=(13,0),rsh=(13,0),brow=.7,yawn=.12,smile=.1,blink=.9)),(1.05,dict(sp=(1,0,0),nk=(3,0,0),lsh=(-2,-3),rsh=(-2,-3),yawn=.16,smile=.45,blink=.7,brow=.2)),(1.5,dict(nk=(12,0,6),smile=.95,blink=.1,yawn=0.,brow=.45,sp=(-1,0,4))),(1.85,dict(nk=(-3,0,8))),(2.2,dict(nk=(10,0,8),rm=0.,rw=(-.19,-.33,KT+.13),rfd=(.0,-.6,.8),rpd=(.2,-.8,.5),rf=.85,ti=1.)),(3.0,dict(nk=(0,-6,10),smile=1.,brow=.6,sp=(-2,-3,5))),(3.6,dict(nk=(2,-4,8)))])
pq_lie=keys([(0,dict(_q0)),(.12,dict(sp=(2,0,0),nk=(-10,0,0),lsh=(20,6),rsh=(20,6),brow=1.,smile=0.,yawn=.28,blink=0.,lf=.7,rf=.7,hp=(0,.05,KH+.015))),(.5,dict(nk=(-4,3,-14),look=(-14,0))),(.9,dict(nk=(-2,-3,16),look=(14,0),yawn=.08,frown=.3)),(1.5,dict(sp=(20,0,0),nk=(20,0,0),lsh=(8,10),rsh=(8,10),look=(0,8),blink=.5,brow=.9,yawn=.02)),(2.2,dict(nk=(24,0,-5),blink=.9)),(3.0,dict(nk=(14,0,4),blink=.15,frown=.5)),(3.6,dict(nk=(16,0,0)))])
def pq_breath(t): # riadené dýchanie: 0..1 nádych, 1..2 výdych (čas = hĺbka)
    p=pq_sit(0);u=min(1,max(0,t));p['sp']=(10-9*u,0,0);p['lsh']=p['rsh']=(-2+13*u,-2*u);p['nk']=(6-10*u,0,0);p['blink']=.55;p['smile']=.1;p['yawn']=.10*u*(1-u)*4;return p
pq_breath.end=1.
AH,AT_=.430,.590 # dospelý (mierka 1.33): bedrá, dlane
def po_sit(t):
    p=_hands(_seat(t,AH,6.),.15,-.40,AT_);p['la']=(.12,-.36,.055);p['ra']=(-.12,-.30,.055);w=2*math.pi*t/6;p['nk']=(5+2*math.sin(w),0,5*math.sin(w+.7));p['frown']=.5;p['smile']=0.;p['sp']=(13,0,2*math.sin(w));return p
po_sit.end=6.
def po_ask(t): # nakloní sa a ukazuje
    p=po_sit(t*2);w=2*math.pi*t/3;p['sp']=(24+3*math.sin(2*w),0,4*math.sin(w));p['rw']=(-.10,-.50,AT_+.13+.035*math.sin(3*w));p['rfd']=(.05,-1,.05);p['rpd']=(.25,0,-1);p['rf']=.9;p['ri']=.05;p['nk']=(-6+3*math.sin(2*w),2*math.sin(w),4*math.sin(w));p['brow']=.3;p['frown']=.8;return p
po_ask.end=3.
_a0=po_sit(0)
po_slam=keys([(0,dict(_a0)),(.28,dict(lw=(.17,-.30,1.02),rw=(-.17,-.30,1.02),sp=(-4,0,0),nk=(-10,0,0),frown=1.,yawn=.4,lf=.9,rf=.9)),(.42,dict(lw=(.16,-.46,AT_-.004),rw=(-.16,-.46,AT_-.004),sp=(30,0,0),nk=(-16,0,0),lf=.05,rf=.05,yawn=.85)),(.60,dict(hp=(0,.0,AH+.05))),(1.3,dict(hp=(0,-.03,AH+.07),sp=(34,0,4),nk=(-20,0,6),yawn=.5)),(2.2,dict(yawn=.2,sp=(30,0,0),nk=(-14,0,-4))),(3.2,dict(_a0,frown=1.))])
def po_note(t):
    p=po_sit(t*2);w=2*math.pi*t/3;p['rw']=(-.08+.05*(t/3)+.008*math.sin(w*9),-.42,AT_+.012);p['rf']=.75;p['nk']=(24,0,4);p['look']=(0,9);p['sp']=(20,0,0);return p
po_note.end=3.
def po_op(t): # stojí a obsluhuje prístroj na stole
    p=idle(t*5/4);w=2*math.pi*t/4;p['lm']=p['rm']=0.;p['lw']=(.13,-.36,.655);p['rw']=(-.10+.03*math.sin(w),-.37,.660+.01*max(0,math.sin(w*3)));p['lo']=p['ro']=.9;p['lfd']=(-.2,-1,-.2);p['rfd']=(.15,-1,-.3);p['lpd']=p['rpd']=(0,0,-1);p['lf']=.3;p['rf']=.6;p['lep']=(.8,.5,-.2);p['rep']=(-.8,.5,-.2);p['sp']=(17,0,2*math.sin(w));p['nk']=(20-8*max(0,math.sin(w)),0,5*math.sin(w));p['frown']=.3;p['smile']=0.;return p
po_op.end=4.
def po_nod(t):
    p=po_op(t*2);w=2*math.pi*t/2;p['nk']=(4+9*math.sin(w*2),0,0);p['smile']=.35;return p
po_nod.end=2.
def po_shake(t):
    p=po_op(t*2);w=2*math.pi*t/2;p['nk']=(2,0,16*math.sin(w*2));p['frown']=.8;return p
po_shake.end=2.
def po_belt(t): # ruky za opaskom
    p=idle(t*5/5);w=2*math.pi*t/5;p['lc']=(.17,-.13,.735);p['rc']=(-.17,-.13,.735);p['lep']=(1,.35,0);p['rep']=(-1,.35,0);p['lf']=p['rf']=.75;p['nk']=(0,0,16*math.sin(w));p['frown']=.35;p['smile']=.05;p['la']=(.12,.02,.055);p['ra']=(-.12,-.02,.055);p['ks']=.2;return p
po_belt.end=5.
def pr_bars(t):
    p=idle(t*5/4);w=2*math.pi*t/4;p['lm']=p['rm']=0.;p['lw']=(.17,-.25,1.02);p['rw']=(-.17,-.25,1.06);p['lo']=p['ro']=1.;p['lfd']=(-.9,-.3,.2);p['rfd']=(.9,-.3,.2);p['lpd']=p['rpd']=(0,-1,0);p['lf']=p['rf']=.92;p['lep']=(.6,.3,-.8);p['rep']=(-.6,.3,-.8);p['sp']=(10,2*math.sin(w),0);p['nk']=(4,3*math.sin(w),16*math.sin(w));p['hp']=(.012*math.sin(w),.03,.668);p['brow']=.4;return p
pr_bars.end=4.
def pr_low(t): # sedí na posteli, lakte na kolenách
    p=_seat(t,.40);w=2*math.pi*t/6;p['sp']=(32+1.5*math.sin(w),0,0);p['nk']=(10,0,5*math.sin(w));p['lm']=p['rm']=0.;p['lw']=(.05,-.30,.50);p['rw']=(-.05,-.31,.50);p['lo']=p['ro']=.7;p['lfd']=(-.6,-.7,-.3);p['rfd']=(.6,-.7,-.3);p['lpd']=(-.5,.3,-.6);p['rpd']=(.5,.3,-.6);p['lf']=p['rf']=.5;p['la']=(.12,-.30,.055);p['ra']=(-.12,-.28,.055);return p
pr_low.end=6.
_PQ=dict(sit=pq_sit,nerv=pq_nerv,spk=pq_spk,truth=pq_truth,lie=pq_lie)
L13={'char':dict({'pq_'+k:f for k,f in _PQ.items()},pq_breath=pq_breath,pr_bars=pr_bars,pr_low=pr_low),'b1':{'b1_q'+k:f for k,f in _PQ.items()},'b2':{'b2_q'+k:f for k,f in _PQ.items()},'b3':{'b3_q'+k:f for k,f in _PQ.items()},
 'dad':dict(po_sit=po_sit,po_ask=po_ask,po_slam=po_slam,po_note=po_note,po_op=po_op,po_nod=po_nod,po_shake=po_shake,po_belt=po_belt,po_tlk=_mc.Lz('18_08',9.7,15.2,loop=.5,fk=dict(frown=.3)),po_ty=lambda t:d_type(t)),
 'drv':dict(dr_bars=pr_bars,dr_low=pr_low,dr_lie2=lambda t:m_sleep(t,.40)),'mom':dict(mo_belt=po_belt,mo_tlk=_mc.Lz('19_08',2.3,6.3,loop=.5),mo_ty=lambda t:d_type(t))}
L13['dad']['po_ty'].end=6.;L13['mom']['mo_ty'].end=6.;L13['drv']['dr_lie2'].end=getattr(m_sleep,'end',5.)
# ================= verzia 0.17: záchody – prepadnutie v kabínke
def w_hide(t): # sedí na mise s nohami hore, drží dych
    p=dict(D0);w=2*math.pi*t/4;q=math.sin(2*math.pi*t*6)*.3;p['hp']=(.002*q,.02,.545);p['hr']=(-6,0,0);p['sp']=(30+1.5*math.sin(w),0,q);p['nk']=(-10,0,9*math.sin(w));p['la']=(.09,-.27,.50);p['ra']=(-.09,-.27,.50);p['kp']=(0,-1,1.2);p['ks']=.1;p['lm']=p['rm']=0.;p['lw']=(.10,-.40,.74);p['rw']=(-.10,-.40,.76);p['lfd']=(-1,-.1,-.1);p['rfd']=(1,-.1,-.1);p['lpd']=p['rpd']=(0,1,0);p['lo']=p['ro']=.8;p['lf']=p['rf']=.45;p['lep']=(.9,.3,-.3);p['rep']=(-.9,.3,-.3);p['lsh']=p['rsh']=(11,4);p['brow']=1.;p['smile']=0.;p['frown']=.2;p['look']=(10*math.sin(w),0);p['yawn']=0.;return p
w_hide.end=4.
_kn=dict(D0,hp=(0,.10,.385),hr=(28,0,0),sp=(26,0,0),nk=(-14,0,0),la=(.10,.52,.07),ra=(-.10,.52,.07),lfy=(0,62),rfy=(0,62),kp=(0,-1,-.35),ks=.05,lm=0.,rm=0.,lw=(.185,-.40,.43),rw=(-.185,-.40,.43),lo=.9,ro=.9,lfd=(-.1,-1,.1),rfd=(.1,-1,.1),lpd=(0,0,-1),rpd=(0,0,-1),lf=.55,rf=.55,lep=(.9,.5,.4),rep=(-.9,.5,.4),smile=0.,brow=.9)
def w_kneel(t): # kľačí pred misou, vzpiera sa
    p=dict(_kn);w=2*math.pi*t/1.2;b=math.sin(w);p['hr']=(26+2*b,3*b,5*b);p['sp']=(20+5*b,3*b,6*b);p['nk']=(-22-5*b,5*b,14*math.sin(w+.8));p['yawn']=.3+.3*max(0,math.sin(2*w));p['blink']=.2;return p
w_kneel.end=1.2
def w_dunk(t): # hlava v mise, nohy a ruky sa bránia
    p=dict(_kn);w=2*math.pi*t/1.;b=math.sin(w);p['hp']=(.012*b,.055,.43+.008*math.sin(2*w));p['hr']=(48+2*b,2*b,3*b);p['sp']=(48+3*math.sin(2*w),4*b,5*b);p['nk']=(24,4*b,8*b);p['la']=(.11,.50,.07+.10*max(0,b));p['ra']=(-.11,.50,.07+.10*max(0,-b));p['lw']=(.20,-.42,.43);p['rw']=(-.20,-.42,.43);p['blink']=1.;p['yawn']=0.;return p
w_dunk.end=1.
def w_uw(t): # tvár pod vodou
    p=w_dunk(t);p['nk']=(-30+3*math.sin(2*math.pi*t),4*math.sin(2*math.pi*t),9*math.sin(2*math.pi*t));p['sp']=(40,p['sp'][1],p['sp'][2]);p['brow']=.9;p['frown']=.6;return p
w_uw.end=1.
def w_gasp(t): # vytiahnutý, lapá po dychu
    k=min(1,t/.35);k=k*k*(3-2*k);a=w_dunk(0);b=w_kneel(t%1.2);p=dict(b);
    for q in('hp','hr','sp','nk','lw','rw','la','ra'):p[q]=tuple(x+(y-x)*k for x,y in zip(a[q],b[q]))
    c=max(0,math.sin(2*math.pi*t*1.6));p['sp']=add(p['sp'],(-8*k+7*c,0,0));p['nk']=add(p['nk'],(-10*k+8*c,0,0));p['yawn']=.9*k-.3*c;p['blink']=.75-.3*c;return p
w_gasp.end=2.6
def w_wet(t): # sedí na zemi premočený, opretý
    p=dict(D0);w=2*math.pi*t/5;p['hp']=(0,.12,.115);p['hr']=(-10,0,0);p['sp']=(18+2*math.sin(w),0,2*math.sin(w));p['nk']=(-6+3*math.sin(w),0,7*math.sin(w));p['la']=(.12,-.33,.055);p['ra']=(-.13,-.27,.055);p['kp']=(0,-1,1);p['ks']=.2;p['lfy']=(10,-6);p['rfy']=(-12,-4);p['lm']=p['rm']=0.;p['lw']=(.15,-.26,.40);p['rw']=(-.15,-.24,.41);p['lfd']=(-.4,-.9,-.3);p['rfd']=(.4,-.9,-.3);p['lpd']=p['rpd']=(0,0,-1);p['lo']=p['ro']=.8;p['lf']=p['rf']=.35;p['blink']=.35;p['brow']=.4;p['smile']=0.;p['frown']=.5;return p
w_wet.end=5.
def w_held(t): # dvaja ho držia za ruky, vešia sa a kope
    p=f_st(0);w=2*math.pi*t/1.;b=math.sin(w);p['hp']=(.03*b,.05,.625);p['hr']=(-6,4*b,8*b);p['sp']=(2+5*b,6*b,8*b);p['nk']=(4,4*b,18*math.sin(w+.6));p['lm']=p['rm']=1.;p['lc']=(.40,.02,.99);p['rc']=(-.40,.02,.99);p['lep']=(.4,.8,-.4);p['rep']=(-.4,.8,-.4);p['lf']=p['rf']=.9;p['la']=(.09,-.16-.10*max(0,b),.055+.12*max(0,b));p['ra']=(-.09,-.10-.10*max(0,-b),.055+.12*max(0,-b));p['yawn']=.3+.35*max(0,math.sin(2*w));p['brow']=.7;p['frown']=.5;p['smile']=0.;return p
w_held.end=1.
def _push(t): # vodca tlačí hlavu dole (stojí za ním)
    p=dict(D0);w=2*math.pi*t/1.;b=math.sin(w);p['hp']=(0,.10,.575+.008*b);p['hr']=(26,0,0);p['sp']=(36+2*b,0,2*b);p['nk']=(-6,0,0);p['la']=(.17,-.10,.055);p['ra']=(-.17,.10,.055);p['ks']=.3;p['kp']=(0,-1,.2);p['lm']=p['rm']=0.;p['lw']=(.05,-.60,.50+.012*b);p['rw']=(-.05,-.56,.52+.012*b);p['lo']=p['ro']=1.;p['lfd']=(-.1,-1,-.2);p['rfd']=(.1,-1,-.2);p['lpd']=p['rpd']=(0,-.1,-1);p['lf']=p['rf']=.5;p['frown']=1.;p['smile']=.35;p['yawn']=.12+.12*max(0,b);return p
_push.end=1.
def _lean(t): # skláňa sa nad ním a hrozí prstom
    p=dict(D0);w=2*math.pi*t/3;p['hp']=(0,.08,.60);p['hr']=(18,0,0);p['sp']=(26+3*math.sin(2*w),0,3*math.sin(w));p['nk']=(4+3*math.sin(2*w),2*math.sin(w),4*math.sin(w));p['la']=(.13,-.10,.055);p['ra']=(-.13,.08,.055);p['lm']=0.;p['lw']=(.14,-.28,.47);p['lo']=.8;p['lfd']=(-.3,-.8,-.4);p['lpd']=(0,.2,-1);p['rm']=0.;p['rw']=(-.08,-.50,.80+.04*math.sin(4*w));p['ro']=1.;p['rfd']=(.05,-1,-.25);p['rpd']=(.3,0,-1);p['rf']=.92;p['ri']=.04;p['frown']=1.;p['smile']=.2;return p
_lean.end=3.
def _grabarm(s): # drží za ruku vedľa seba; s=+1 obeť je po jeho ľavici
    def f(t):
        p=dict(D0);w=2*math.pi*t/1.;b=math.sin(w);p['hp']=(.02*b,.05,.65);p['sp']=(9,4*s*b,0);p['hr']=(3,0,16*s);p['nk']=(4,0,20*s);p['la']=(.11,-.08,.055);p['ra']=(-.11,.08,.055)
        a,c=('l','r') if s>0 else('r','l');p[a+'m']=p[c+'m']=0.;p[a+'w']=(.34*s,-.14+.02*b,.82);p[c+'w']=(.24*s,-.22+.02*b,.78);p[a+'f']=p[c+'f']=.85;p['frown']=.6;p['smile']=.4;p['yawn']=.1;return p
    f.end=1.;return f
_washk=lambda t:wash(t)
_washk.end=getattr(wash,'end',1.6)
def _scare(t): # otočí sa, mokré ruky hore
    p=idle(t);w=2*math.pi*t/2;q=math.sin(2*math.pi*t*7)*.4;p['lc']=(.17,-.24,1.02+.006*q);p['rc']=(-.17,-.24,1.03-.006*q);p['lep']=(.9,.4,-.7);p['rep']=(-.9,.4,-.7);p['lo']=p['ro']=.9;p['lfd']=(.1,-.1,1);p['rfd']=(-.1,-.1,1);p['lpd']=p['rpd']=(0,-1,0);p['lf']=p['rf']=.12;p['sp']=(-6+q,0,0);p['nk']=(2,0,13*math.sin(w*2));p['brow']=1.;p['smile']=0.;p['lsh']=p['rsh']=(9,0);p['yawn']=.12;return p
_scare.end=2.
L15={'char':dict(w_hide=w_hide,w_kneel=w_kneel,w_dunk=w_dunk,w_uw=w_uw,w_gasp=w_gasp,w_wet=w_wet,w_held=w_held),'k1':dict(k1_wash=_washk,k1_scr=_scare),'b1':dict(b1_push=_push,b1_lean2=_lean),'b2':dict(b2_gra=_grabarm(1)),'b3':dict(b3_gra=_grabarm(-1))}
# ================= kapitola 3: Ronova pivnica
def _eb(z,t,T): # sed na hrane postele/debny
    p=_seat(t,z,T);p['sp']=(14+1.2*math.sin(2*math.pi*t/T),0,0);p['lm']=p['rm']=0.;p['lw']=(.20,.02,z-.03);p['rw']=(-.20,.02,z-.03);p['lo']=p['ro']=.9;p['lfd']=(.1,-1,-.1);p['rfd']=(-.1,-1,-.1);p['lpd']=p['rpd']=(0,0,-1);p['lf']=p['rf']=.25;p['lep']=(.8,.6,0);p['rep']=(-.8,.6,0);p['la']=(.09,-.27,.075);p['ra']=(-.09,-.25,.075);p['toe']=(0,0);return p
def e_sit(t):
    p=_eb(.46,t,5.);w=2*math.pi*t/5;p['nk']=(6+2*math.sin(w),0,10*math.sin(w));p['brow']=.5;p['smile']=0.;return p
e_sit.end=5.
def e_sitk(t):
    p=_eb(.46,t,3.);w=2*math.pi*t/3;p['rw']=(-.17,-.22,.74+.05*math.sin(2*w));p['rfd']=(.2,-.7,.5);p['rpd']=(.6,0,.7);p['rf']=.25;p['nk']=(-6+4*math.sin(2*w),3*math.sin(w),5*math.sin(w));p['brow']=.3;p['smile']=0.;return p
e_sitk.end=3.
_lx,_ly=BX,LY+.684
def e_lie(t):
    p=sleep(t)
    for k in('hp','la','ra','lw','rw'):p[k]=(p[k][0]-_lx,p[k][1]-_ly,p[k][2]-BZ+.02)
    return p
e_lie.end=4.2
_kw=dict(D0,hp=(0,.10,.385),hr=(12,0,0),sp=(18,0,0),nk=(4,0,0),la=(.10,.50,.07),ra=(-.10,.50,.07),lfy=(0,62),rfy=(0,62),kp=(0,-1,-.35),ks=.05,lm=0.,rm=0.,lo=.9,ro=.9,smile=0.)
def e_scr(t):
    p=dict(_kw);w=2*math.pi*t/.5;p['lw']=(.13,-.36,.52);p['lfd']=(0,-.3,1);p['lpd']=(0,-1,0);p['lf']=.1;p['rw']=(-.04+.045*math.sin(w),-.34,.42+.012*math.cos(w));p['rfd']=(.1,-1,.1);p['rpd']=(0,0,-1);p['rf']=.85;p['rep']=(-.9,.3,.1);p['lep']=(.9,.3,-.2);p['sp']=(20,2*math.sin(w),0);p['nk']=(10,0,0);p['frown']=.6;return p
e_scr.end=.5
def e_kn(t): # kľačí a pozerá na niečo v rukách
    p=dict(_kw);w=2*math.pi*t/4;p['lw']=(.07,-.24,.56);p['rw']=(-.07,-.24,.56);p['lfd']=(-.4,-.8,.2);p['rfd']=(.4,-.8,.2);p['lpd']=(-.4,0,.9);p['rpd']=(.4,0,.9);p['lf']=p['rf']=.35;p['nk']=(24+3*math.sin(w),0,3*math.sin(w));p['look']=(0,8);p['brow']=.4;return p
e_kn.end=4.
def e_eat(t): # tanier v ľavej, lyžica v pravej, sedí na debne/posteli
    p=_eb(.46,t,3.);u=t/3%1;k=.5-.5*math.cos(2*math.pi*u);p['lw']=(.05,-.26,.66);p['lfd']=(-.9,-.4,0);p['lpd']=(0,0,1);p['lf']=.3;p['lep']=(.9,.4,-.3);p['rw']=(-.10+.05*k,-.27+.08*k,.72+.30*k);p['rfd']=(.7,-.4+.5*k,-.2+.4*k);p['rpd']=(.2,.4,-.8);p['rf']=.75;p['rep']=(-.9,.3,-.2);p['nk']=(20-10*k,0,0);p['sp']=(20,0,0);p['yawn']=.55*max(0,k-.6)/.4;p['look']=(0,8);return p
e_eat.end=3.
def e_drk(t):
    p=idle(t);k=.5-.5*math.cos(2*math.pi*min(1,t/3));p['rm']=1.;p['rc']=(-.14+.10*k,-.24+.09*k,.86+.36*k);p['ro']=.9;p['rfd']=(.6,-.6+.6*k,.3);p['rpd']=(.7,.3,0);p['rf']=.6;p['rep']=(-.9,.2,-.4);p['nk']=(4-26*k,0,0);p['yawn']=.2*k;p['blink']=.6*k;return p
e_drk.end=3.
def e_fish(t): # ruka cez okienko, v nej šnúrka
    p=idle(t*5/4);w=2*math.pi*t/4;p['hp']=(0,.0,.665);p['lm']=p['rm']=0.;p['rw']=(-.03,-.46,1.10);p['lw']=(.16,-.30,.98);p['rfd']=(0,-1,-.15);p['rpd']=(.2,0,-1);p['lfd']=(0,-.2,1);p['lpd']=(0,-1,0);p['lo']=p['ro']=.95;p['rf']=.8;p['lf']=.15;p['rep']=(-.9,.2,-.5);p['lep']=(.9,.2,-.5);p['sp']=(13,0,3);p['nk']=(-2,0,4*math.sin(w));p['frown']=.5;p['smile']=0.;return p
e_fish.end=4.
def e_dial(t):
    p=idle(t*5/2);w=2*math.pi*t/2;p['lm']=p['rm']=0.;p['lw']=(.06,-.33,1.02);p['rw']=(-.05,-.33,1.03+.008*math.sin(2*w));p['lfd']=(-.3,-1,.1);p['rfd']=(.3,-1,.1);p['lpd']=(-.8,0,-.2);p['rpd']=(.8,0,-.2);p['lo']=p['ro']=.95;p['lf']=.5;p['rf']=.6;p['lep']=(.9,.4,-.5);p['rep']=(-.9,.4,-.5);p['sp']=(9,0,0);p['nk']=(8,0,0);p['frown']=.5;p['smile']=0.;return p
e_dial.end=2.
def e_clm(t): # lezie po bruchu hore
    p=dict(D0);w=2*math.pi*t/1.2;b=math.sin(w);p['hp']=(.012*b,.10,.20);p['hr']=(72,0,5*b);p['sp']=(4,3*b,8*b);p['nk']=(-46,0,-6*b);p['lm']=p['rm']=0.;p['lw']=(.17,-.62-.10*b,.07+.05*max(0,b));p['rw']=(-.17,-.62+.10*b,.07+.05*max(0,-b));p['lfd']=(0,-1,0);p['rfd']=(0,-1,0);p['lpd']=p['rpd']=(0,0,-1);p['lo']=p['ro']=1.;p['lf']=p['rf']=.4;p['lep']=(1,.2,.3);p['rep']=(-1,.2,.3);p['la']=(.13,.52+.12*b,.06);p['ra']=(-.13,.52-.12*b,.06);p['lfy']=(20,60);p['rfy']=(-20,60);p['kp']=(0,-1,-.1);p['ks']=.7;p['frown']=.6;p['yawn']=.2+.15*b;p['smile']=0.;return p
e_clm.end=1.2
def e_hug(t): # objíma sa od zimy
    p=idle(t*5/4);q=math.sin(2*math.pi*t*8)*.4;p['lc']=(-.05,-.17,.93+.004*q);p['rc']=(.05,-.19,.90+.004*q);p['lep']=(.9,-.1,-.6);p['rep']=(-.9,-.1,-.6);p['lf']=p['rf']=.5;p['lsh']=p['rsh']=(12,4);p['sp']=(12,0,q);p['nk']=(6,0,10*math.sin(2*math.pi*t/4));p['brow']=.7;p['smile']=0.;return p
e_hug.end=4.
# ---- Walter Grey
def _lw(t): # kríva na ľavú nohu
    p=walk(t);w=2*math.pi*t/CYC;b=max(0,math.sin(w+.6));p['sp']=(15,7*b-1.5,p['sp'][2]*.6);p['hr']=(p['hr'][0],-3.5*b,p['hr'][2]);p['hp']=(p['hp'][0]+.014*b,p['hp'][1],p['hp'][2]-.020*b);p['nk']=(4,-4*b,0);p['frown']=.25;p['smile']=0.;p['brow']=.45;return p
def gy_walk(t):return _lw(t)
gy_walk.end=CYC
def _tr(p,t):
    p['lm']=p['rm']=1.;p['lc']=(.155,-.30,.86);p['rc']=(-.155,-.30,.86);p['lo']=p['ro']=1.;p['lfd']=(-.15,-1,.05);p['rfd']=(.15,-1,.05);p['lpd']=p['rpd']=(0,0,1);p['lf']=p['rf']=.35;p['lep']=(.8,.7,-.1);p['rep']=(-.8,.7,-.1);return p
def gy_tray(t):return _tr(_lw(t),t)
gy_tray.end=CYC
def gy_idle(t):
    p=idle(t);w=2*math.pi*t/5;p['sp']=(14+math.sin(w),2,0);p['nk']=(3,-3,8*math.sin(w));p['brow']=.6;p['frown']=.2;p['smile']=.05;p['rc']=(-.06,-.20,.80);p['lc']=(.07,-.21,.79);p['lep']=(.9,.5,0);p['rep']=(-.9,.5,0);p['lf']=p['rf']=.55;return p
gy_idle.end=5.
def gy_trayi(t):return _tr(gy_idle(t),t)
gy_trayi.end=5.
def gy_sit(t):
    p=_seat(t,.335);w=2*math.pi*t/6;p['sp']=(26+1.5*math.sin(w),0,0);p['nk']=(2,0,6*math.sin(w));p['lm']=p['rm']=0.;p['lw']=(.05,-.30,.46);p['rw']=(-.05,-.31,.46);p['lo']=p['ro']=.7;p['lfd']=(-.6,-.7,-.3);p['rfd']=(.6,-.7,-.3);p['lpd']=(-.5,.3,-.6);p['rpd']=(.5,.3,-.6);p['lf']=p['rf']=.5;p['la']=(.12,-.30,.055);p['ra']=(-.12,-.28,.055);p['brow']=.7;p['smile']=.12;return p
gy_sit.end=6.
def gy_sitk(t):
    p=gy_sit(t*2);w=2*math.pi*t/3;p['rw']=(-.17,-.36,.62+.05*math.sin(2*w));p['rfd']=(.2,-.8,.3);p['rpd']=(.6,0,.7);p['rf']=.2;p['nk']=(-2+4*math.sin(2*w),3*math.sin(w),5*math.sin(w));p['smile']=.25;return p
gy_sitk.end=3.
def gy_cry(t):
    p=gy_sit(t*2);w=2*math.pi*t/3;q=abs(math.sin(w*4));p['sp']=(38+2*q,0,0);p['nk']=(26+3*q,0,0);p['lw']=(.05,-.34,.60);p['rw']=(-.05,-.34,.60);p['lfd']=(-.2,-.1,1);p['rfd']=(.2,-.1,1);p['lpd']=p['rpd']=(0,1,.1);p['lo']=p['ro']=1.;p['lf']=p['rf']=.2;p['lep']=(.8,.2,-.6);p['rep']=(-.8,.2,-.6);p['lsh']=p['rsh']=(4+3*q,4);p['blink']=1.;p['smile']=0.;return p
gy_cry.end=3.
def gy_slp(t): # spí v kresle
    p=_seat(t,.335);w=2*math.pi*t/6;b=math.sin(w);p['hp']=(0,-.02,.335);p['hr']=(-14,0,0);p['sp']=(4+2*b,3,0);p['nk']=(26+3*b,10,8);p['lm']=p['rm']=0.;p['lw']=(.31,-.22,.50);p['rw']=(-.31,-.22,.50);p['lo']=p['ro']=.9;p['lfd']=(0,-1,-.3);p['rfd']=(0,-1,-.3);p['lpd']=p['rpd']=(0,0,-1);p['lf']=p['rf']=.35;p['lep']=(.9,.6,0);p['rep']=(-.9,.6,0);p['la']=(.13,-.44,.055);p['ra']=(-.12,-.36,.055);p['blink']=1.;p['yawn']=.22+.10*b;p['smile']=0.;return p
gy_slp.end=6.
def gy_wk(t): # v kresle zdvihne hlavu a počúva
    p=gy_slp(t*2);w=2*math.pi*t/3;p['nk']=(-4,0,26*math.sin(w));p['hr']=(-4,0,0);p['sp']=(10,0,0);p['blink']=.1;p['brow']=.6;p['yawn']=0.;return p
gy_wk.end=3.
def gy_lamp(t):
    p=_lw(t);p['rm']=1.;p['rc']=(-.20,-.36,1.02);p['rep']=(-.8,.5,-.4);p['ro']=.8;p['rfd']=(0,-1,.1);p['rpd']=(1,0,0);p['rf']=.9;p['nk']=(0,0,12*math.sin(2*math.pi*t/CYC));p['yawn']=.2;p['brow']=.9;return p
gy_lamp.end=CYC
def gy_lampi(t):
    p=gy_idle(t*5/4);w=2*math.pi*t/4;p['rm']=1.;p['rc']=(-.20,-.36,1.04);p['rep']=(-.8,.5,-.4);p['ro']=.8;p['rfd']=(0,-1,.1);p['rpd']=(1,0,0);p['rf']=.9;p['lc']=(.20,-.10,.74);p['hr']=(0,0,26*math.sin(w));p['nk']=(0,0,22*math.sin(w));p['brow']=.9;p['yawn']=.15;return p
gy_lampi.end=4.
L16={'char':dict(e_sit=e_sit,e_sitk=e_sitk,e_lie=e_lie,e_scr=e_scr,e_kn=e_kn,e_eat=e_eat,e_drk=e_drk,e_fish=e_fish,e_dial=e_dial,e_clm=e_clm,e_hug=e_hug),
 'dad':dict(gy_walk=gy_walk,gy_tray=gy_tray,gy_idle=gy_idle,gy_trayi=gy_trayi,gy_sit=gy_sit,gy_sitk=gy_sitk,gy_cry=gy_cry,gy_slp=gy_slp,gy_wk=gy_wk,gy_lamp=gy_lamp,gy_lampi=gy_lampi,gy_chat=_mc.Lz('18_08',9.7,15.2,loop=.5,fk=dict(frown=.1,brow=.5)))}

# v0.19 supermarket
def s_scan(t): # pokladníčka posúva tovar cez skener
    p=idle(t*5/1.6);w=2*math.pi*t/1.6;a=math.sin(w);p['rc']=(-.10+.14*a,-.36,.93+.035*max(0,math.cos(w)));p['lc']=(.17-.05*a,-.33,.92);p['rep']=(-.9,.4,-.2);p['lep']=(.9,.4,-.2);p['rf']=.55+.3*max(0,a);p['lf']=.4;p['ro']=p['lo']=.7;p['rfd']=(.35,-.9,-.2);p['rpd']=(.6,0,-.8);p['nk']=(20,0,7*a);p['sp']=(9,0,5*a);p['look']=(4*a,8);return p
s_scan.end=1.6
def s_look(t): # zdvihne hlavu a obzerá sa
    p=idle(t*5/3);w=2*math.pi*t/3;p['lc']=(.20,-.30,.90);p['rc']=(-.20,-.30,.90);p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3);p['lf']=p['rf']=.4;p['nk']=(-4,0,14*math.sin(w));p['brow']=.7;return p
s_look.end=3.
def s_brw(t): # zákazník číta etiketu
    p=idle(t*5/4);w=2*math.pi*t/4;p['rc']=(-.10,-.27,1.02+.012*math.sin(w));p['ro']=.7;p['rep']=(-.9,.3,-.4);p['rf']=.6;p['rfd']=(.6,-.6,.4);p['rpd']=(.3,.7,.3);p['nk']=(20+4*math.sin(w),0,6*math.sin(w));p['look']=(0,8);p['frown']=.3;return p
s_brw.end=4.
def s_hid(t): # chlapec strčí vec pod bundu
    k=min(1,t/.55);q=max(0,min(1,(t-.55)/.45));p=dict(idle(t));a=k*(1-q);p['rm']=1.;p['rc']=(-.16+.05*k+.10*q,-.30*a-.12*q-.10*(1-k),.86+.16*a+.06*q);p['ro']=.8;p['rfd']=(.3+.6*q,-1+.8*q,.1);p['rpd']=(.6,.6*q,-.4);p['rep']=(-.9,.4,-.3);p['rf']=.6;p['lc']=(.10,-.20,.86+.05*q);p['lep']=(.9,.4,-.3);p['lf']=.7;p['nk']=(8*q,0,26*math.sin(3.4*t));p['sp']=(10*q,0,0);p['frown']=.3;return p
s_hid.end=1.5
def s_snk(t): # plíženie popri rade
    p=c_sneak(t);p['nk']=(p['nk'][0],p['nk'][1],p['nk'][2]+6);return p
s_snk.end=getattr(c_sneak,'end',1.2)
L17={'char':dict(s_hid=s_hid,s_snk=s_snk,e_sit=e_sit,e_sitk=e_sitk),'mom':dict(s_scan=s_scan,s_look=s_look,s_brw=s_brw),'dad':dict(s_db=s_brw,po_belt=po_belt,po_ask=po_ask,po_sit=po_sit,po_slam=po_slam,gy_walk=gy_walk,gy_idle=gy_idle)}

# v0.20 bicykel a kolobežka
RBB,RCR=(.02,.255),.105
def r_bike(t): # šliape; t 0..1 = jedna otáčka
    p=dict(D0);w=2*math.pi*t
    p['hp']=(.012*math.sin(w),.175,.705);p['hr']=(10,2.5*math.sin(w),0);p['sp']=(20,-1.5*math.sin(w),1.5*math.sin(w));p['nk']=(-16,0,0);p['kp']=(0,-1,.35);p['ks']=.10
    f=lambda a:(RBB[0]-RCR*math.sin(a),RBB[1]+RCR*math.cos(a))
    y,z=f(w);p['la']=(.085,y+.055,z+.075);y,z=f(w+math.pi);p['ra']=(-.085,y+.055,z+.075);p['lfy']=(3,8+8*math.sin(w));p['rfy']=(-3,8-8*math.sin(w))
    p['lm']=p['rm']=0.;p['lw']=(.205,-.27,.845);p['rw']=(-.205,-.27,.845);p['lo']=p['ro']=1.;p['lfd']=(-.1,-1,-.25);p['rfd']=(.1,-1,-.25);p['lpd']=p['rpd']=(0,.15,-1);p['lf']=p['rf']=.72;p['lep']=(.9,.4,-.25);p['rep']=(-.9,.4,-.25);p['smile']=.35;p['blink']=.06;return p
r_bike.end=1.
def r_sco(t):
    p=dict(D0);w=2*math.pi*t/3
    p['hp']=(.0,.045+.004*math.sin(w),.755);p['hr']=(4,0,-10);p['sp']=(7+1.*math.sin(w),0,6);p['nk']=(-4,0,5+4*math.sin(w));p['la']=(.050,-.13,.190);p['ra']=(-.050,.15,.190);p['lfy']=(6,0);p['rfy']=(-14,0);p['kp']=(0,-1,.2);p['ks']=.08
    p['lm']=p['rm']=0.;p['lw']=(.185,-.245,.945);p['rw']=(-.185,-.245,.945);p['lo']=p['ro']=1.;p['lfd']=(-.1,-1,-.1);p['rfd']=(.1,-1,-.1);p['lpd']=p['rpd']=(0,.1,-1);p['lf']=p['rf']=.72;p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3);p['smile']=.3;return p
r_sco.end=3.
L18={'char':dict(r_bike=r_bike,r_sco=r_sco)}

# v0.22 kaviareň Tipsy Bean
def _cf(H_,T_,sit=1):
    def sip(t): # zdvihne šálku, napije sa, položí
        u=t/7;k=s1_((u-.18)/.16)-s1_((u-.52)/.16);w=2*math.pi*u
        p=_hands(_seat(t,H_,7.),.13,-.38,T_+.015);p['la']=(.10,-.36,.055);p['ra']=(-.10,-.30,.055);p['rw']=(-.10+.055*k,-.36+.135*k,T_+.075+(H_+.505-T_-.075)*k);p['rfd']=(.55,-.75+.35*k,.12+.1*k);p['rpd']=(.75,.55,-.05);p['rf']=.62;p['rep']=(-.9,.25,-.35);p['nk']=(6-14*k,0,(1-k)*9*math.sin(w+1));p['blink']=.55*k;p['smile']=.22*(1-k);p['sp']=(9-2*k,0,1.5*math.sin(w));return p
    def talk(t):
        w=2*math.pi*t/5;p=_hands(_seat(t,H_,5.),.14,-.38,T_+.015);p['la']=(.11,-.35,.055);p['ra']=(-.12,-.31,.055);p['rw']=(-.17+.03*math.sin(w),-.34,T_+.14+.045*math.sin(2*w));p['rfd']=(.25,-.85,.40);p['rpd']=(.75,.1,.5);p['rf']=.28;p['lw']=(.15,-.34,T_+.06+.05*max(0,math.sin(3*w+1)));p['lfd']=(-.3,-.9,.25);p['lpd']=(-.7,.1,-.1);p['nk']=(-1+4*math.sin(2*w),3*math.sin(w),6*math.sin(w));p['sp']=(11+2*math.sin(w),0,3*math.sin(w));p['yawn']=.10+.09*math.sin(5*w);p['brow']=.35+.2*math.sin(2*w);p['smile']=.18;return p
    def lis(t):
        w=2*math.pi*t/6;p=_hands(_seat(t,H_,6.),.055,-.38,T_+.06);p['la']=(.09,-.38,.055);p['ra']=(-.13,-.30,.055);p['lfd']=(-.55,-.8,0);p['rfd']=(.55,-.8,0);p['lpd']=(-.7,.5,0);p['rpd']=(.7,.5,0);p['lf']=p['rf']=.55;p['nk']=(2+5*max(0,math.sin(3*w))*max(0,math.sin(w)),6*math.sin(w),3*math.sin(w+1));p['smile']=.25+.2*math.sin(w);p['brow']=.25;return p
    def lap(t):
        w=2*math.pi*t/4;p=_hands(_seat(t,H_,4.),.075,-.37,T_+.045);p['la']=(.09,-.36,.055);p['ra']=(-.09,-.33,.055);p['lf']=.30+.14*math.sin(9*w);p['rf']=.30+.14*math.sin(11*w+1);p['nk']=(15+2*math.sin(w),0,5*math.sin(w));p['look']=(3*math.sin(2*w),3);p['frown']=.3;p['sp']=(14,0,0);return p
    def rd(t): # číta telefón / list
        w=2*math.pi*t/6;p=_hands(_seat(t,H_,6.),.05,-.30,T_+.13);p['la']=(.13,-.36,.055);p['ra']=(-.09,-.38,.055);p['lfd']=(-.3,-.75,.55);p['rfd']=(.3,-.75,.55);p['lpd']=(-.4,.5,.6);p['rpd']=(.4,.5,.6);p['lf']=p['rf']=.55;p['nk']=(20+2*math.sin(w),0,3*math.sin(w));p['look']=(4*math.sin(2*w),6);p['frown']=.15;return p
    sip.end,talk.end,lis.end,lap.end,rd.end=7.,5.,6.,4.,6.;return sip,talk,lis,lap,rd
def s1_(u):u=min(1,max(0,u));return u*u*(3-2*u)
MSH,MST=.468,.628
ma_sip,ma_tlk,ma_lis,ma_lap,ma_rd=_cf(MSH,MST);da_sip,da_tlk,da_lis,da_lap,da_rd=_cf(AH,.575);ch_sip,ch_tlk,ch_lis,ch_lap,ch_rd=_cf(KH,KT-.01)
def ma_brew(t): # pri kávovare: páka, mlieko, šálka
    p=idle(t*5/4);w=2*math.pi*t/4;a=math.sin(w);p['rc']=(-.14+.05*a,-.35,.98+.05*max(0,a));p['lc']=(.16+.06*math.cos(w),-.33,.95+.03*math.cos(2*w));p['rep']=(-.9,.4,-.2);p['lep']=(.9,.4,-.2);p['rf']=.65;p['lf']=.55;p['ro']=p['lo']=.7;p['rfd']=(.4,-.9,-.1);p['rpd']=(.7,0,-.5);p['nk']=(20,0,6*a);p['sp']=(9,0,4*a);return p
ma_brew.end=4.
def ma_wipe(t):
    p=idle(t*5/2);w=2*math.pi*t/2;p['rc']=(-.06+.16*math.sin(w),-.38+.05*math.cos(w),.90);p['ro']=1.;p['rfd']=(.2,-1,-.1);p['rpd']=(0,0,-1);p['rf']=.15;p['rep']=(-.9,.4,-.2);p['lc']=(.20,-.32,.90);p['lo']=1.;p['lfd']=(-.1,-1,-.1);p['lpd']=(0,0,-1);p['lf']=.15;p['lep']=(.9,.4,-.2);p['nk']=(20,0,5*math.sin(w));p['sp']=(15,0,5*math.sin(w));return p
ma_wipe.end=2.
def ma_hi(t): # Ann za pokladňou: ruky na pulte, úsmev, prikývne
    p=idle(t*5/4);w=2*math.pi*t/4;p['lc']=(.19,-.31,.90);p['rc']=(-.19,-.31,.90);p['lep']=(.9,.4,-.3);p['rep']=(-.9,.4,-.3);p['lf']=p['rf']=.25;p['nk']=(3+4*max(0,math.sin(2*w)),4*math.sin(w),7*math.sin(w));p['smile']=.55;p['brow']=.35;return p
ma_hi.end=4.
def ma_give(t): # podá hrnček cez pult
    k=s1_(t/.8);p=idle(t);p['rm']=1.;p['rc']=(-.12,-.24-.20*k,.92+.06*k);p['ro']=.9;p['rfd']=(.3,-.9,.1);p['rpd']=(.8,.2,.1);p['rf']=.6;p['rep']=(-.9,.3,-.4);p['lc']=(.19,-.30,.90);p['lep']=(.9,.4,-.3);p['lf']=.3;p['sp']=(3+9*k,0,3*k);p['nk']=(4,0,0);p['smile']=.6;return p
ma_give.end=2.4
def ch_wash(t): # umýva hrnčeky pri dreze (chlapec na debničke)
    p=idle(t*5/1.4);w=2*math.pi*t/1.4;p['rc']=(-.07+.05*math.sin(w),-.31+.04*math.cos(w),.80);p['lc']=(.09,-.31,.79+.01*math.sin(w));p['rep']=(-.9,.4,-.2);p['lep']=(.9,.4,-.2);p['rf']=.6;p['lf']=.65;p['ro']=p['lo']=.7;p['rfd']=(.6,-.7,-.4);p['lfd']=(-.6,-.7,-.3);p['rpd']=(.5,.3,-.7);p['lpd']=(-.6,.5,.3);p['nk']=(22,0,4*math.sin(w));p['sp']=(12,0,3*math.sin(w));p['frown']=.3;return p
ch_wash.end=1.4
_m=dict(ma_sip=ma_sip,ma_tlk=ma_tlk,ma_lis=ma_lis,ma_lap=ma_lap,ma_rd=ma_rd,ma_brew=ma_brew,ma_wipe=ma_wipe,ma_hi=ma_hi,ma_give=ma_give,s_scan=s_scan,s_look=s_look)
L19={'mom':_m,'dad':dict(da_sip=da_sip,da_tlk=da_tlk,da_lis=da_lis,da_lap=da_lap,da_rd=da_rd),'char':dict(ch_sip=ch_sip,ch_tlk=ch_tlk,ch_lis=ch_lis,ch_wash=ch_wash),'g1':dict(g1_cfs=ch_lis,g1_cft=ch_tlk),'k1':dict(k1_cfs=ch_sip),'g2':dict(g2_cfs=ch_tlk)}

# ---- v0.26: kostol a múzeum
def _pw(H_):
    _,_,lis,lap,_=_cf(H_,H_+.045)
    talk=_cf(H_,H_+.045)[1]
    def pry(t):
        w=2*math.pi*t/6;p=_hands(_seat(t,H_,6.),.03,-.26,H_+.40);p['la']=(.09,-.36,.055);p['ra']=(-.09,-.36,.055);p['lw']=(.022,-.27,H_+.36);p['rw']=(-.022,-.27,H_+.36);p['lfd']=(0,-.35,.95);p['rfd']=(0,-.35,.95);p['lpd']=(-1,0,0);p['rpd']=(1,0,0);p['lf']=p['rf']=.08;p['nk']=(26+2*math.sin(w),0,2*math.sin(w));p['sp']=(15,0,0);p['blink']=.85;p['yawn']=.05+.05*max(0,math.sin(5*w));p['frown']=.15;return p
    pry.end=6.;return lis,talk,lap,pry
ma_pew,ma_pwt,_x,ma_pry=_pw(MSH);da_pew,da_pwt,_x,da_pry=_pw(AH);ch_pew,ch_pwt,ch_sim,ch_pry=_pw(KH)
L20={'mom':dict(ma_pew=ma_pew,ma_pwt=ma_pwt,ma_pry=ma_pry),'dad':dict(da_pew=da_pew,da_pwt=da_pwt,da_pry=da_pry),'char':dict(ch_pew=ch_pew,ch_sim=ch_sim,ch_pry=ch_pry),'g1':dict(g1_pew=ch_pew),'k1':dict(k1_pew=ch_pew)}

# ---- v0.28: radnica
def _off(H_,T_):
    _,talk,lis,lap,rd=_cf(H_,T_)
    def wrt(t):
        w=2*math.pi*t/4;p=_hands(_seat(t,H_,4.),.12,-.36,T_+.012);p['la']=(.10,-.36,.055);p['ra']=(-.11,-.32,.055);p['rw']=(-.07+.045*math.sin(w),-.35,T_+.05+.006*math.sin(9*w));p['rfd']=(.45,-.8,-.35);p['rpd']=(.6,.2,-.6);p['rf']=.75;p['lfd']=(-.5,-.85,0);p['lpd']=(0,0,-1);p['lf']=.2;p['nk']=(24+2*math.sin(w),0,3*math.sin(w));p['look']=(2*math.sin(2*w),6);p['sp']=(15,0,0);p['frown']=.45;return p
    def cold(t):
        w=2*math.pi*t/5;p=_hands(_seat(t,H_,5.),.07,-.38,T_+.03);p['la']=(.11,-.36,.055);p['ra']=(-.11,-.33,.055);p['lfd']=(-.6,-.75,0);p['rfd']=(.6,-.75,0);p['lpd']=(-.3,.2,-.9);p['rpd']=(.3,.2,-.9);p['lf']=p['rf']=.45;p['nk']=(4+2*math.sin(w),0,2*math.sin(w+1));p['sp']=(9,0,0);p['frown']=.7;return p
    def shk(t): # zmeravie, ústa sa otvoria, ruka k ústam
        a=s1_(t/1.2);b=s1_((t-2.6)/1.4);tr=math.sin(t*31)*.0035*(a+b);p=_hands(_seat(t%5,H_,5.),.13,-.36,T_+.02);p['la']=(.11,-.36,.055);p['ra']=(-.11,-.33,.055);p['lw']=(.17,-.36+tr,T_+.03);p['lfd']=(-.2,-.95,-.05);p['lpd']=(0,0,-1);p['lf']=.15+.55*b;p['rw']=(-.15+.095*b,-.35+.075*b+tr,T_+.03+(H_+.375-T_-.03)*b);p['rfd']=(.2+.55*b,-.95+.8*b,-.05+.45*b);p['rpd']=(0+.2*b,.75*b,-1+1.1*b);p['rf']=.15+.25*b;p['rep']=(-.9,.2,-.45)
        p['sp']=(9-13*a+4*b,0,0);p['nk']=(2-6*a+7*b,0,0);p['brow']=1.*a;p['yawn']=.42*a*(1-.45*b);p['frown']=.25*(1-a);p['blink']=0.;return p
    def fin(t): # hlava v dlaniach
        w=2*math.pi*t/5;p=_hands(_seat(t,H_,5.),.05,-.30,H_+.40);p['la']=(.11,-.36,.055);p['ra']=(-.11,-.33,.055);p['lw']=(.075,-.33,H_+.415);p['rw']=(-.075,-.33,H_+.415);p['lfd']=(-.15,.05,.98);p['rfd']=(.15,.05,.98);p['lpd']=(-.45,.88,0);p['rpd']=(.45,.88,0);p['lf']=p['rf']=.18;p['lep']=(.8,-.2,-.6);p['rep']=(-.8,-.2,-.6);p['nk']=(26+1.5*math.sin(w),0,0);p['sp']=(20+1.*math.sin(w),0,0);p['blink']=.9;p['frown']=.8;return p
    def sgn(t): # podpis, potom pečiatka (úder v 3.55 s)
        w=2*math.pi*t;p=_hands(_seat(t%5,H_,5.),.12,-.36,T_+.012);p['la']=(.10,-.36,.055);p['ra']=(-.11,-.32,.055);p['lfd']=(-.5,-.85,0);p['lpd']=(0,0,-1);p['lf']=.2;s=s1_(t/.5)*(1-s1_((t-2.2)/.3));g=s1_((t-2.4)/.45);h=s1_((t-3.0)/.35);d=s1_((t-3.45)/.10)
        x=-.10+.05*s*math.sin(w*1.4)+.06*s*(t/2.2)-.13*g*(1-h);z=T_+.045+.004*math.sin(w*3)*s+.05*g*(1-h)+.24*h*(1-d)+.045*h*d;p['rw']=(x,-.36-.02*h,z);p['rfd']=(.45,-.8,-.35);p['rpd']=(.6,.2,-.6);p['rf']=.75;p['nk']=(22,0,0);p['look']=(0,6);p['sp']=(15-4*h*(1-d)+3*d,0,0);p['frown']=.8;p['brow']=.0;return p
    wrt.end,cold.end,shk.end,fin.end,sgn.end=4.,5.,6.,5.,4.6;return talk,lis,lap,rd,wrt,cold,shk,fin,sgn
da_otk,da_ols,da_olp,da_ord,da_wrt,da_cld,da_shk,da_fin,da_sgn=_off(AH,.560);ma_otk,ma_ols,_x,ma_ord,ma_wrt,ma_cld,_x,_x,_x=_off(MSH,.625)
def _ch(t,k,r,z,bend=6,l=0):
    p=idle(t);p['rm']=1.;p['rc']=(-.13+.05*k,-.16-r*k,.66+(z-.66)*k);p['ro']=.95*k;p['rfd']=(.15,-1,-.1);p['rpd']=(.5,.1,-.8);p['rf']=.55;p['rep']=(-.9,.3,-.4);p['sp']=(2+bend*k,0,3*k);p['nk']=(6+6*k,0,0);p['frown']=.45;return p
def ch_put(t):return _ch(t,s1_(t/.7)*(1-s1_((t-1.5)/.7)),.24,.80)
def ch_ins(t):
    k=s1_(t/.7)*(1-s1_((t-1.7)/.6));u=s1_((t-.9)/.35);return _ch(t,k,.17+.06*u,.60,16)
def ch_opn(t):
    k=s1_(t/.55)*(1-s1_((t-1.75)/.55));o=s1_((t-.65)/.9);p=_ch(t,k,.22,.98,3);p['rc']=(-.05-.27*o*k,-.16-.22*k+.10*o*k,.70+.28*k);p['lm']=1.;p['lc']=(.05+.27*o*k,-.16-.22*k+.10*o*k,.70+.28*k);p['lo']=.95*k;p['lfd']=(-.15,-1,-.1);p['lpd']=(-.5,.1,-.8);p['lf']=.55;p['lep']=(.9,.3,-.4);return p
def ch_cld(t):
    p=idle(t);w=2*math.pi*t/5;p['nk']=(7+1.5*math.sin(w),0,3*math.sin(w));p['frown']=.7;p['smile']=.12;p['sp']=(2,0,0);return p
ch_put.end,ch_ins.end,ch_opn.end,ch_cld.end=2.2,2.3,2.3,5.
L21={'mom':dict(ma_otk=ma_otk,ma_ols=ma_ols,ma_ord=ma_ord,ma_wrt=ma_wrt,ma_cld=ma_cld),'dad':dict(da_otk=da_otk,da_ols=da_ols,da_olp=da_olp,da_ord=da_ord,da_wrt=da_wrt,da_cld=da_cld,da_shk=da_shk,da_fin=da_fin,da_sgn=da_sgn),'char':dict(ch_put=ch_put,ch_ins=ch_ins,ch_opn=ch_opn,ch_cld=ch_cld)}
# ---- v0.29: skok, držanie zbrane
def ch_jmp(t): # odraz .12 s, let do .74 s, dopad
    p=dict(D0);c=s1_(t/.12)*(1-s1_((t-.10)/.08));a=s1_((t-.10)/.16)*(1-s1_((t-.62)/.14));l=s1_((t-.72)/.08)*(1-s1_((t-.82)/.24));k=c+l
    p['hp']=(0,.053+.05*k,.674-.13*c-.15*l+.01*a);p['sp']=(4+20*k-3*a,0,0);p['nk']=(2-8*k+3*a,0,0)
    p['la']=(.075,-.02-.07*a,.055+.17*a);p['ra']=(-.075,-.02+.10*a,.055+.12*a)
    p['lc']=(.17+.10*a+.03*k,-.02-.10*a+.16*c-.12*l,.70+.27*a);p['rc']=(-.17-.10*a-.03*k,-.02-.06*a+.16*c-.12*l,.70+.24*a);p['lf']=p['rf']=.35
    p['brow']=.5*a;p['smile']=.12+.3*a;p['blink']=.06;return p
ch_jmp.end=1.06
def ch_hld(t):
    p=idle(t);w=2*math.pi*t/5;p['rm']=1.;p['rc']=(-.17,-.20,.845+.006*math.sin(w));p['ro']=.9;p['rfd']=(.10,-1,.05);p['rpd']=(1,.1,-.1);p['rf']=.72;p['rep']=(-.6,.7,-.5);return p
ch_hld.end=5.
L22={'char':dict(ch_jmp=ch_jmp,ch_hld=ch_hld)}
