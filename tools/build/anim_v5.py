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
        kp=Ve(p['kp']);kp.x+=sg*p['ks'];pole=rot('Z',p['hr'][2])@kp;pole=(pole-d*pole.dot(d)).normalized()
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
