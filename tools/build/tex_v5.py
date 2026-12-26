import bpy,numpy as np,cv2,json,ctypes,math,os
WHO=os.environ.get('WHO','char');MOM=WHO=='mom';BU=WHO if WHO in('b1','b2','b3','f1','dad') else None;PX='m_' if MOM else BU+'_' if BU else 't_';K0=.826 if MOM else 1
from PIL import Image,ImageDraw
bpy.ops.wm.open_mainfile(filepath=WHO+'.blend');C=json.load(open(WHO+'.json'))
lib=ctypes.CDLL('./rast.so');fp=ctypes.POINTER(ctypes.c_float)
rng=np.random.default_rng(3)
def data(o,uvs):
    me=o.data;me.calc_loop_triangles();n=len(me.loop_triangles)
    li=np.zeros(n*3,int);me.loop_triangles.foreach_get('loops',li);vi=np.zeros(n*3,int);me.loop_triangles.foreach_get('vertices',vi)
    co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    no=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('normal',no);no=no.reshape(-1,3)
    out=[]
    for u in uvs:
        a=np.zeros(len(me.loops)*2,np.float32);me.uv_layers[u].data.foreach_get('uv',a);out.append(a.reshape(-1,2)[li])
    mi=np.zeros(len(me.polygons),int);me.polygons.foreach_get('material_index',mi)
    pi=np.array([t.polygon_index for t in me.loop_triangles]);m=np.repeat(mi[pi],3)[:,None].astype(np.float32)
    return out,co[vi],no[vi],m
def rast(uv,at,N):
    uv=np.ascontiguousarray(uv,np.float32);at=np.ascontiguousarray(at,np.float32);k=at.shape[1]
    o=np.zeros((N,N,k),np.float32);m=np.zeros((N,N),np.uint8)
    lib.rast(len(uv)//3,k,uv.ctypes.data_as(fp),at.ctypes.data_as(fp),N,N,o.ctypes.data_as(fp),m.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)))
    return o,m
def noise3(P,f,seed=0,oct=3):
    # value noise on 3D position
    r=np.random.default_rng(seed);T=r.random((32,32,32)).astype(np.float32);tot=0;amp=1;s=0
    for o in range(oct):
        q=P*f*(2**o)+seed*1.7+100;i=np.floor(q).astype(int);t=q-i;t=t*t*(3-2*t);v=0
        for a in 0,1:
            for b in 0,1:
                for c in 0,1:
                    v=v+T[(i[...,0]+a)&31,(i[...,1]+b)&31,(i[...,2]+c)&31]*(t[...,0] if a else 1-t[...,0])*(t[...,1] if b else 1-t[...,1])*(t[...,2] if c else 1-t[...,2])
        tot=tot+amp*v;s+=amp;amp*=.5
    return tot/s
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def dilate(img,m,n=12):
    img=img.copy();m=(m>0).astype(np.uint8)
    inv=1-m;_,lab=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.nonzero(m);lut=np.zeros(lab.max()+1,int);lut[lab[ys,xs]]=np.arange(len(ys));k=lut[lab];return img[ys[k],xs[k]]
def nmap(h,s,m):
    h=cv2.GaussianBlur(h.astype(np.float32),(0,0),.7);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
    n=np.stack([-gx*s,gy*s,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);n[m==0]=(0,0,1);return (n*.5+.5)*255
def save(p,a,q=90):
    if p[:2]=='t_':p=PX+p[2:]
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p,quality=q)
lin=lambda c:c
# ---------- skin
N=2048;o=bpy.data.objects['skin'];(u,uo),P,Nn,_=data(o,['UVMap','old'])
A,m=rast(u,np.hstack([P,Nn,uo]),N);A=dilate(A,m)
p=A[...,:3];nr=A[...,3:6];ou=A[...,6:8]
def mask(n):
    im=cv2.imread(f'mpfb_{n}.jpg',0).astype(np.float32)/255;return cv2.remap(im,(ou[...,0]*2048).astype(np.float32),((1-ou[...,1])*2048).astype(np.float32),cv2.INTER_LINEAR)
if BU:K0=C['headw']/.0842
if MOM or BU: # zmenši mierky tváre okolo očí
    _f=(p[...,2]>C['eyez']-.13*K0)[...,None];_c=np.array([0,C['front'],C['eyez']],np.float32);p=np.where(_f,(p-_c)/K0+_c,p).astype(np.float32);C['back']=C['front']+(C['back']-C['front'])/K0;C['headw']/=K0
lips=cv2.GaussianBlur(mask('lips'),(0,0),3);nail=np.maximum(mask('fingernails'),mask('toenails'));inm=mask('inside-mouth');lid=cv2.GaussianBlur(mask('eyelids'),(0,0),6)
x,y,zz=p[...,0],p[...,1],p[...,2];ax=np.abs(x);ez=C['eyez'];fr=C['front']
G=lambda cx,cy,cz,r:np.exp(-(((ax-cx)**2+(y-cy)**2+(zz-cz)**2)/r**2))
col=np.ones((N,N,3),np.float32)*np.array([228,184,160],np.float32)
n1=noise3(p,60,1);n2=noise3(p,350,2,2);n3=noise3(p,18,3)
col+=((n1-.5)*16+(n2-.5)*14)[...,None]*np.array([.6,1,1])
col+=((n3-.5)*18)[...,None]*np.array([.2,-1,-.6])
red=np.array([-6,-42,-36],np.float32)
face=(zz>ez-.13)
cheek=G(.043,fr+.025,ez-.036,.026)*.62+G(0,fr-.012,ez-.034,.014)*.45+G(.082,-.03,ez-.02,.022)*.6+G(0,fr,ez-.095,.018)*.2
col+=cheek[...,None]*red*(.7+.6*n1[...,None])*face[...,None]
# hands/feet: warm knuckles
hf=(~face)&((ax>.3)|(zz<.12));col+=(hf*(noise3(p,45,5)*.55))[...,None]*red
# eyelids / under eye
eye=np.array([.031,0,0]);under=np.exp(-(((ax-.031)/.017)**2+((zz-ez+.014)/.007)**2))*(y<fr+.05)
col+=under[...,None]*np.array([-10,-20,-12])*.8
col=col*(1-lid[...,None]*.25)+lid[...,None]*.25*np.array([205,140,125])
lc=np.array([176,74,76] if MOM else [206,130,120],np.float32)+((noise3(p*[1,1,.25],500,7,2)-.5)*40)[...,None]
col=col*(1-lips[...,None]*.68)+lc*lips[...,None]*.68
col=col*(1-inm[...,None])+np.array([120,45,45])*inm[...,None]
col=col*(1-nail[...,None]*.55)+np.array([240,200,188])*nail[...,None]*.55
# freckles
fm=np.exp(-((ax/.05)**2+((zz-ez+.028)/.018)**2))*(y<fr+.045)
f=noise3(p,430,9,1);col-=0 if MOM else (ss(.80,.92,f)*fm)[...,None]*np.array([28,38,38])
# brows: planar strokes
BS=1600;im=Image.new('L',(BS,BS),0);d=ImageDraw.Draw(im) # x 0..0.08 , z ez..ez+.05
for i in range(750 if MOM else 1300):
    t=rng.random();bx=.0135+.031*t;bz=.0150+.0050*math.sin(min(1,t/.68)*math.pi/2)-.006*max(0,(t-.68)/.32)**1.4;th=.0040*(1-.55*t)*(.6+.4*min(1,t/.12))
    bz+=rng.normal(0,.42)*th
    ang=math.radians(62-58*min(1,t*1.5)+rng.normal(0,11))*(1);L=.0052*(.6+.6*rng.random())
    x0,z0=bx/.08*BS,BS-bz/.05*BS*1; x1,z1=(bx+math.cos(ang)*L)/.08*BS,BS-(bz+math.sin(ang)*L*(.8 if t<.6 else -.1))/.05*BS
    d.line((x0,z0,x1,z1),fill=int(90+110*rng.random()),width=int(rng.integers(3,7)))
bi=cv2.GaussianBlur(np.array(im).astype(np.float32)/255,(0,0),3)
br=cv2.remap(bi,(ax/.08*BS).astype(np.float32),(BS-(zz-ez)/.05*BS).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*(y<fr+.05)*(nr[...,1]<.2)
hairc=np.array([74,48,31],np.float32)
col=col*(1-br[...,None]*.85)+hairc*br[...,None]*.85
# scalp shade
a=(y-fr)/(C['back']-fr);hx=ax/C['headw']
line=ez+np.where(a<.32,(.053 if MOM else .061)-.026*np.clip((hx-.45)/.55,0,None),np.where(a<.42,.03,np.where(a<.52,.012,-.006-.022*np.clip((a-.52)/.4,0,1))))
line=cv2.GaussianBlur(line.astype(np.float32),(0,0),9)
sc=ss(-.004,.008,zz-line+(n1-.5)*.008)*face*(zz>ez-.05)
col=col*(1-sc[...,None]*.85)+hairc*.8*sc[...,None]*.85
save('t_skin.jpg',col,91)
h=noise3(p,900,11,2)*.6+noise3(p,260,12,2)*.5+lips*noise3(p*[1,1,.2],700,13,1)*1.2+br*.6
save('t_skin_n.jpg',nmap(h,.9,m),88)
# ---------- pyjamas
def rocket(d,cx,cy,s,c1,c2,c3,ang=0):
    def R(pts):
        q=[]
        for a,b in pts:
            q.append((cx+s*(a*math.cos(ang)-b*math.sin(ang)),cy+s*(a*math.sin(ang)+b*math.cos(ang))))
        return q
    body=[(.0,-1)]+[(.27*math.sin(t*math.pi/2)**.8,-1+.75*t) for t in np.linspace(.05,1,12)]+[(.27,.45),(.2,.62)];body+= [(-a,b) for a,b in body[::-1]]
    d.polygon(R([(.2,.1),(.55,.55),(.5,.85),(.2,.55)]),fill=c2);d.polygon(R([(-.2,.1),(-.55,.55),(-.5,.85),(-.2,.55)]),fill=c2)
    d.polygon(R([(-.15,.6),(.15,.6),(.09,.95),(.0,1.25),(-.09,.95)]),fill=c3)
    d.polygon(R(body),fill=c1)
    nose=[(.0,-1)]+[(.27*math.sin(t*math.pi/2)**.8,-1+.75*t) for t in np.linspace(.05,.62,8)];nose+=[(-a,b) for a,b in nose[::-1]];d.polygon(R(nose),fill=c2)
    r=.12*s;c=R([(0,-.18)])[0];d.ellipse((c[0]-r*1.35,c[1]-r*1.35,c[0]+r*1.35,c[1]+r*1.35),fill=c2);d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),fill=(120,170,200))
def cloth(name,N,style=None,out=None):
    out=out or name
    o=bpy.data.objects[name];(u,),P,Nn,mi=data(o,['UVMap']);A,m=rast(u,np.hstack([P,Nn,mi]),N);A=dilate(A,m);p=A[...,:3];nr=A[...,3:6];trim=A[...,6]>.5
    c=np.ones((N,N,3),np.float32)*np.array([47,66,104],np.float32)
    n=noise3(p,25,1);c*=(.93+.14*n)[...,None]
    if style:c=np.ones((N,N,3),np.float32)*np.array(style['c'],np.float32)*(.90+.2*n)[...,None]
    # pattern plane: x,z for torso/legs ; scattered stars + little rockets
    K=1500;W=.9;im=Image.new('RGBA',(K,int(K*1.3/W)),(0,0,0,0));d=ImageDraw.Draw(im);sc=K/W
    if name=='pants' or 1:
        pts=[]
        for _ in range(6000):
            q=(rng.random()*W,rng.random()*1.3)
            if all((q[0]-a)**2+(q[1]-b)**2>.05**2 for a,b in pts):pts.append(q)
        for i,(a,b) in enumerate(pts):
            X,Y=a*sc,b*sc
            if name=='shirt' and abs(a-W/2)<.085 and .30<1.3-b-.55+.0<.60:continue
            if i%3==0:rocket(d,X,Y,.0135*sc,(214,217,222),(190,82,62),(226,160,72),rng.uniform(-.7,.7))
            else:
                r=.0046*sc*rng.uniform(.7,1.1);pt=[(X+r*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),Y-r*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)];d.polygon(pt,fill=(222,205,150))
    a4=np.array(im).astype(np.float32);a4=cv2.GaussianBlur(a4,(0,0),1)
    # arm axis unroll: use arc coords so prints wrap
    ang=np.arctan2(nr[...,0],-nr[...,1])
    sx=p[...,0]+ .0
    side=np.abs(nr[...,0])>.75
    U=np.where(side&(np.abs(p[...,0])<.2),p[...,1]*np.sign(p[...,0])+p[...,0],p[...,0])+np.where(nr[...,1]>0,.23,0)
    s=cv2.remap(a4,((U+W/2)%W*sc).astype(np.float32),((1.3-p[...,2])*sc).astype(np.float32),cv2.INTER_LINEAR)
    al=s[...,3:]/255*.88;c=c*(1-al)+s[...,:3]*(al>0)*al
    if style:
        c=np.ones((N,N,3),np.float32)*np.array(style['c'],np.float32)*(.90+.2*n)[...,None]
        if 'stripe' in style:
            arm=np.abs(p[...,0])>.175;sv=np.where(arm,np.abs(p[...,0])*1.0+ (1.1-p[...,2])*.75,p[...,2]);m2=ss(.44,.5,np.abs((sv/.052)%1-.5)*1.0+.25*0+.22);c=c*(1-m2[...,None])+np.array(style['stripe'])*m2[...,None]
        if style.get('fire'):
            zz=p[...,2];ax_=np.abs(p[...,0]);arm=ax_>.2
            def band(q,c0,w):
                m=ss(w,w-.002,np.abs(q-c0));y=ss(w*.55,w*.55-.002,np.abs(q-c0));return m,y
            L=[(zz,.985,.028),(zz,.80,.028)] if style['fire']==1 else [(zz,.30,.028)]
            for q,c0,w in L:
                m2,y2=band(q,c0,w);m2=m2*(~arm if style['fire']==1 else 1);y2=y2*(~arm if style['fire']==1 else 1);c=c*(1-m2[...,None])+np.array([206,214,40])*m2[...,None];c=c*(1-y2[...,None])+np.array([214,216,214])*y2[...,None]
            if style['fire']==1:
                q=ax_*.7+(1.1-zz)*.7;m2,y2=band(q,.41,.024);m2=m2*arm;y2=y2*arm;c=c*(1-m2[...,None])+np.array([206,214,40])*m2[...,None];c=c*(1-y2[...,None])+np.array([214,216,214])*y2[...,None]
                zp=ss(.006,.003,ax_)*(nr[...,1]<0);c=c*(1-zp[...,None]*.8)+np.array([150,150,150])*zp[...,None]*.8
        if style.get('jean'):
            f2=noise3(p*[1,1,.25],900,41,2);c*=(.82+.36*f2)[...,None];fade=np.exp(-((np.abs(np.abs(p[...,0])-.085))/.035)**2)*np.exp(-((p[...,2]-.42)/.16)**2)*(nr[...,1]<0);c+=fade[...,None]*np.array([34,38,40])
            seam=np.abs(np.abs(nr[...,0])-.985)<.006;c[seam]=c[seam]*.7+np.array([60,42,20])
    tr=style['t'] if style else (206,206,204)
    c[trim]=np.array(tr)*(.95+.08*n[trim])[:,None]
    yy,xx=np.mgrid[0:N,0:N];weave=(np.sin(xx*1.6)*np.sin(yy*1.6))*.5
    c*=(1+.05*weave+.05*(rng.random((N,N))-.5))[...,None]
    save(f't_{out}.jpg',c,88)
    if out!=name:return
    q=p.copy();h=noise3(q*[1,1.3,.55],38,5,2)*5+noise3(q*[.6,1,1.5],22,6,2)*7
    h=np.where(trim,np.sin(np.arctan2(nr[...,1],nr[...,0])*60)*1.2+h*.3,h)
    save(f't_{name}_n.jpg',nmap(h+weave*.35,2.4,m),86)
if MOM:
    cloth('shirt',1024,dict(c=(150,62,66),t=(132,50,56)));cloth('pants',1024,dict(c=(70,72,80),t=(62,64,72)))
elif BU:
    s_,p_={'dad':(dict(c=(74,98,88),t=(52,72,64),stripe=(172,164,140)),dict(c=(92,82,66),t=(72,64,52))),'f1':(dict(c=(38,44,62),t=(212,206,60),fire=1),dict(c=(38,44,62),t=(212,206,60),fire=2)),'b1':(dict(c=(44,46,54),t=(34,36,42)),dict(c=(52,62,84),t=(44,52,72),jean=1)),'b2':(dict(c=(112,58,46),t=(92,46,38),stripe=(48,44,48)),dict(c=(104,106,110),t=(92,94,98))),'b3':(dict(c=(92,104,66),t=(74,84,52)),dict(c=(62,84,118),t=(50,70,102),jean=1))}[BU]
    cloth('shirt',1024,s_);cloth('pants',1024,p_)
else:
    cloth('shirt',1024);cloth('pants',1024);cloth('shirt',1024,dict(c=(222,218,206),t=(44,92,104),stripe=(44,92,104)),'tee');cloth('pants',1024,dict(c=(62,84,118),t=(50,70,102),jean=1),'jeans')
if MOM or BU:raise SystemExit
# ---------- hair strands
W,H=1024,512;im=np.zeros((H,W),np.float32);co=np.zeros((H,W),np.float32)
for c in range(4):
    for i in range(30):
        x0=rng.uniform(.05,.95);x1=.5+(x0-.5)*rng.uniform(.25,.95)+rng.normal(0,.05);b=rng.normal(0,.10);L=rng.uniform(.62,1) if i>6 else 1;w0=rng.uniform(3,7);br=rng.uniform(.5,1)
        pts=[]
        for k in range(26):
            t=k/25*L;xx=(x0+(x1-x0)*t**1.3+b*math.sin(t*3.1));pts.append((c*256+np.clip(xx,.03,.97)*256,H-t*H))
        for k in range(25):
            w=max(1,w0*(1-(k/25)**2.2));cv2.line(im,tuple(int(v*8) for v in pts[k]),tuple(int(v*8) for v in pts[k+1]),1.0,int(round(w)),cv2.LINE_AA,3);cv2.line(co,tuple(int(v*8) for v in pts[k]),tuple(int(v*8) for v in pts[k+1]),float(br),int(round(w)),cv2.LINE_AA,3)
g=co*(.72+.28*np.linspace(1,0,H)[:,None]);g=np.where(im>.02,g/np.maximum(im,.02),.6)
rgb=(np.array([112,76,48])[None,None]*(.55+.65*g[...,None]))
Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(im*255,0,255)]).astype(np.uint8)).save('t_hair.png')
# ---------- eyes: blue-grey iris
e=np.array(Image.open('brown_eye.png').convert('RGBA'));r=e[...,:3].astype(np.float32)
hsv=cv2.cvtColor(e[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32)
iris=((hsv[...,1]>150)|(hsv[...,2]<95)).astype(np.uint8)
iris=cv2.morphologyEx(iris,cv2.MORPH_OPEN,np.ones((9,9)));iris=cv2.morphologyEx(iris,cv2.MORPH_CLOSE,np.ones((25,25)));iris=cv2.GaussianBlur(iris.astype(np.float32),(0,0),3)[...,None]
v=r.max(-1,keepdims=True)/255;v2=np.clip(v*1.75,0,1)
blue=np.array([112,146,166])*v2**1.0+np.array([40,30,0])*(hsv[...,1:2]<170)*v2
out=r*(1-iris)*1.02+blue*iris;e2=np.dstack([np.clip(out,0,255),e[...,3]]).astype(np.uint8);Image.fromarray(e2).save('t_eye.png');print('alpha',np.unique(e[...,3])[:10])
# lashes

W,H=1024,600;s=4;im=Image.new('L',(W,H),0);im=np.zeros((H,W),np.float32)
def P2(u,v):return ((u-.655)/.106*W,H-(v-.925)/.062*H)
for sg in 1,-1:
    for i in range(120):
        t=i/119;u=.7085+.032*t;u=.7098+.0475*t
        c=math.sin(math.pi*min(1,t*1.05))
        r=.9343+.0025*c;tip=r+(.0045+.0055*c)*rng.uniform(.6,1)
        du=(t-.35)*.006+rng.normal(0,.0008)
        for k in range(12):
            a,b=k/12,(k+1)/12;U=lambda q:.7082+sg*(u-.7082+du*q*q)
            p,q=P2(U(a),r-.001+(tip-r)*a),P2(U(b),r-.001+(tip-r)*b)
            cv2.line(im,tuple(int(z*8) for z in p),tuple(int(z*8) for z in q),float(.95-.45*a),max(1,int(round(5*(1-a)))),cv2.LINE_AA,3)
    for i in range(60):
        t=i/59;u=.7154+.036*t;r=.9775;tip=r-(.004+.002*math.sin(math.pi*t))*rng.uniform(.5,1)
        U=lambda q:.7082+sg*(u-.7082+(t-.4)*.004*q);p,q=P2(U(0),r),P2(U(1),tip)
        cv2.line(im,tuple(int(z*8) for z in p),tuple(int(z*8) for z in q),.42,1,cv2.LINE_AA,3)
Image.fromarray(np.dstack([np.full((H,W),38),np.full((H,W),26),np.full((H,W),20),im*255]).astype(np.uint8)).save('t_lash.png')
