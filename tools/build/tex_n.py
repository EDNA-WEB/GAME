import bpy,numpy as np,cv2,json,ctypes,math,os
WHO=os.environ.get('WHO','char');MOM=WHO=='mom';BU=WHO if WHO in('b1','b2','b3','f1','dad','g1','g2','k1','drv','kk','my','gr','co','by','pr','bb','hp') else None;PX='m_' if MOM else BU+'_' if BU else 't_';K0=.826 if MOM else 1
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
HAIRP=[[(0,0),(478,0),(478,80),(455,155),(405,212),(355,242),(315,266),(300,300),(306,330),(290,520),(0,520)],[(565,0),(856,0),(856,440),(715,440),(705,345),(668,300),(640,250),(624,195),(604,125),(585,60)]]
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
SKT={'hp':(238,196,170),'k1':(126,84,62),'g2':(226,186,152),'g1':(236,198,178),'drv':(214,166,142),'kk':(238,196,176),'my':(240,204,184),'gr':(226,190,170),'dad':(222,178,154),'bb':(242,204,184),'co':(226,156,128),'by':(214,176,158),'pr':(226,198,182)}.get(WHO,(230,189,167));col=np.ones((N,N,3),np.float32)*np.array(SKT,np.float32)
n1=noise3(p,60,1);n2=noise3(p,350,2,2);n3=noise3(p,18,3)
col+=((n1-.5)*16+(n2-.5)*14)[...,None]*np.array([.6,1,1])
col+=((n3-.5)*18)[...,None]*np.array([.2,-1,-.6])
red=np.array([-6,-42,-36],np.float32)*(.5 if WHO=='k1' else 1)
neckz_=C['neckz'];face=(zz>ez-.13)
cheek=G(.043,fr+.025,ez-.036,.026)*(.62 if not (MOM or BU) else .36)*.72+G(0,fr-.012,ez-.034,.014)*.45+G(.082,-.03,ez-.02,.022)*.6+G(0,fr,ez-.095,.018)*.2
col+=cheek[...,None]*red*(.7+.6*n1[...,None])*face[...,None]
# hands/feet: warm knuckles
hf=(~face)&((ax>.3)|(zz<.12));col+=(hf*(noise3(p,45,5)*.55))[...,None]*red
# eyelids / under eye
eye=np.array([.031,0,0]);under=np.exp(-(((ax-.031)/.017)**2+((zz-ez+.014)/.007)**2))*(y<fr+.05)
col+=under[...,None]*np.array([-10,-20,-12])*.8
col=col*(1-lid[...,None]*.25)+lid[...,None]*.25*np.array([205,140,125])
lc=np.array([176,74,76] if MOM else [150,38,54] if WHO=='hp' else [120,66,60] if WHO=='k1' else [208,122,118] if WHO in('g1','g2','my') else [206,130,120],np.float32)+((noise3(p*[1,1,.25],500,7,2)-.5)*40)[...,None]
LK_=.72 if WHO=='hp' else .68;col=col*(1-lips[...,None]*LK_)+lc*lips[...,None]*LK_
col=col*(1-inm[...,None])+np.array([120,45,45])*inm[...,None]
col=col*(1-nail[...,None]*.55)+np.array([240,200,188])*nail[...,None]*.55
# freckles
fm=np.exp(-((ax/.05)**2+((zz-ez+.028)/.018)**2))*(y<fr+.045)
f=noise3(p,430,9,1);col-=0 if (MOM or WHO in('k1','g2','drv','dad','gr','my','co','by','pr','bb','hp')) else (ss(.80,.92,f)*fm)[...,None]*np.array([28,38,38])
col0=col.copy()
# brows: planar strokes
BS=1600;im=Image.new('L',(BS,BS),0);d=ImageDraw.Draw(im) # x 0..0.08 , z ez..ez+.05
for i in range(750 if MOM else 1300):
    t=rng.random();bx=(.0125+.036*t if WHO=='hp' else .0135+.031*t);bz=(-.0008 if WHO=='hp' else 0)+.0150+.0050*math.sin(min(1,t/.68)*math.pi/2)-.006*max(0,(t-.68)/.32)**1.4;th=.0040*(1-.55*t)*(.6+.4*min(1,t/.12))
    bz+=rng.normal(0,.42)*th
    ang=math.radians(62-58*min(1,t*1.5)+rng.normal(0,11))*(1);L=.0052*(.6+.6*rng.random())
    x0,z0=bx/.08*BS,BS-bz/.05*BS*1; x1,z1=(bx+math.cos(ang)*L)/.08*BS,BS-(bz+math.sin(ang)*L*(.8 if t<.6 else -.1))/.05*BS
    d.line((x0,z0,x1,z1),fill=int(90+110*rng.random()),width=int(rng.integers(3,7)))
bi=cv2.GaussianBlur(np.array(im).astype(np.float32)/255,(0,0),3)
br=cv2.remap(bi,(ax/.08*BS).astype(np.float32),(BS-(zz-ez)/.05*BS).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*(y<fr+.05)*(nr[...,1]<.2)
hairc=np.array({'hp':(40,27,23),'k1':(26,18,14),'g2':(24,18,16),'g1':(150,112,66),'drv':(130,126,120),'kk':(176,136,74),'my':(96,58,34),'gr':(196,192,186),'co':(122,74,40),'by':(30,24,22),'pr':(168,166,160)}.get(WHO,(74,48,31)),np.float32)
col=col*(1-br[...,None]*.85)+hairc*br[...,None]*.85
# scalp shade
a=(y-fr)/(C['back']-fr);hx=ax/C['headw']
line=ez+np.where(a<.32,(.053 if MOM else .061)-.026*np.clip((hx-.45)/.55,0,None),np.where(a<.42,.03,np.where(a<.52,.012,-.006-.022*np.clip((a-.52)/.4,0,1))))
line=cv2.GaussianBlur(line.astype(np.float32),(0,0),9)
sc=(ss(-.004,.020,zz-line-.009+(noise3(p*[1,1,.3],600,8,1)-.5)*.008+(n1-.5)*.01)*.95 if WHO=='hp' else ss(-.004,.008,zz-line+(n1-.5)*.008))*face*(zz>ez-.05)
if WHO=='co':sc=sc*ss(ez+.045,ez+.028,zz)*ss(C['hcen'][1]-.005,C['hcen'][1]+.02,y)
col=col*(1-sc[...,None]*.85)+hairc*.8*sc[...,None]*.85
if WHO=='by': # tetovanie na krku a jazva cez obočie
    im=Image.new('L',(1200,700),0);d=ImageDraw.Draw(im)
    for i in range(9):
        cx=70+i*132;d.polygon([(cx,120),(cx+46,330),(cx+10,300),(cx-6,600),(cx-24,290),(cx-52,320)],fill=235);d.line([(cx+66,90),(cx+66,560)],fill=200,width=9);d.ellipse((cx+52,560,cx+80,588),fill=230)
    a4=cv2.GaussianBlur(np.array(im).astype(np.float32)/255,(0,0),2.5);an=np.arctan2(x,-(y-.01));tv=(neckz_+.045-zz)/.085;k=cv2.remap(a4,((an/math.pi*.5+.5)*1200).astype(np.float32),(tv*700).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*(zz>neckz_-.06)*(zz<neckz_+.045)
    col=col*(1-k[...,None]*.78)+np.array([38,48,58])*k[...,None]*.78
    sc_=np.exp(-((x-.030-(zz-ez)*.25)/.0022)**2)*ss(.030,.024,zz-ez)*ss(-.022,-.014,zz-ez)*(y<fr+.05);col=col*(1-sc_[...,None]*.7)+np.array([236,178,164])*sc_[...,None]*.7
if WHO=='co':
    rd_=np.exp(-((ax/.030)**2+((zz-ez+.030)/.020)**2))*(y<fr+.05)+.5*G(.045,fr+.03,ez-.036,.030);col+=rd_[...,None]*np.array([6,-34,-30])
if WHO=='pr':
    wr_=np.abs(np.sin((zz-ez)*520+noise3(p,30,77,2)*9))**10*ss(.018,.03,zz-ez)*(y<fr+.05);col*=(1-.16*wr_)[...,None];bg=np.exp(-(((ax-.031)/.018)**2+((zz-ez+.018)/.010)**2))*(y<fr+.05);col=col*(1-bg[...,None]*.35)+np.array([150,104,110])*bg[...,None]*.35
if WHO in('dad','drv','co','by'): # strnisko
    st=ss(-.030,-.052,zz-ez)*ss(neckz_-.03,neckz_+.01,zz)*(y<fr+.075)*(1-lips)*np.clip(1-G(.043,fr+.025,ez-.036,.030)*1.2,0,1);g_=.55+.9*(noise3(p,700,21,1)-.3)
    col=col*(1-(st*g_*.30)[...,None])+np.array([92,84,82] if WHO in('dad','co','by') else [170,166,160])*(st*g_*.30)[...,None]
if WHO=='hp':
    bl=G(.050,fr+.030,ez-.030,.024);col+=bl[...,None]*np.array([2,-20,-14]) # lícenka
    es=np.exp(-(((ax-.036)/.022)**2+((zz-ez-.009)/.0075)**2))*(y<fr+.06);col=col*(1-es[...,None]*.38)+np.array([150,92,80])*es[...,None]*.38
    from scipy.spatial import cKDTree
    R_=np.array(C['rim'],np.float32);q_=A[...,:3].reshape(-1,3);f_=np.nonzero((zz>ez-.03).ravel()&(zz<ez+.03).ravel()&(y<fr+.07).ravel()&(ax<.07).ravel())[0];dd=np.full(len(q_),1.,np.float32);di=np.zeros(len(q_),int);dd[f_],di[f_]=cKDTree(R_).query(q_[f_]);dd=dd.reshape(x.shape);up_=(zz>ez-.002+ (ax-.031)*.25)
    ln=ss(.0030,.0008,dd)*np.where(up_,.85,.30);ox_=np.abs(R_[:,0]).max();oz_=R_[np.argmax(np.abs(R_[:,0])),2];X_=np.abs(A[...,0]);t_=np.clip((X_-ox_+.003)/.008,0,1);wg=ss(.0016*1.3,.0004,np.abs(A[...,2]-oz_-.0010-(X_-ox_)*.55)/(1.05-t_*.8))*(X_>ox_-.003)*(X_<ox_+.0035)*(y<fr+.07)*.5
    ln=cv2.GaussianBlur(np.maximum(ln,wg).astype(np.float32),(0,0),1.2);col=col*(1-ln[...,None])+np.array([34,22,22])*ln[...,None]
    for mx_,mz_,mr_,mk_ in((.040,.0215,.0013,.8),(.026,.056,.0009,.6),(.014,.060,.0008,.5),(.036,.066,.0008,.5),(-.011,.008,.0009,.55),(-.040,-.046,.0009,.5)):
        k=np.exp(-(((x-mx_)**2+(zz-ez-mz_)**2)/mr_**2)**1.5)*(y<fr+.07)*mk_;col=col*(1-k[...,None])+np.array([74,46,40])*k[...,None]
    # tri bodky na zápästí
    hp_=C['dots']
    for q_ in hp_:k=np.exp(-((((A[...,0]-q_[0])**2+(A[...,1]-q_[1])**2+(A[...,2]-q_[2])**2))/q_[3]**2)**2)*.85;col=col*(1-k[...,None])+np.array([40,48,62])*k[...,None]
if WHO=='hp' and os.path.exists('hpfit_new.npz') and os.path.exists('hpfit.npz'): # pleť prenesená z fotky cez zmerané body
    from scipy.interpolate import RBFInterpolator
    from scipy.spatial import cKDTree
    Z_=np.load('hpfit_new.npz');X_=Z_['X'].copy();F_=Z_['p'];mi_=Z_['mi']
    ph=cv2.cvtColor(cv2.imread('/mnt/user-data/uploads/629f1f0b-image.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32);HH,WW=ph.shape[:2]
    # maska použiteľnej pleti vo fotke: ovál tváre mínus vlasy a ruka
    oval=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
    pm=np.zeros((HH,WW),np.uint8);cv2.fillPoly(pm,[F_[oval].round().astype(np.int32)],255)
    for q_ in HAIRP:cv2.fillPoly(pm,[np.array(q_,np.int32)],0)
    L0=ph@np.array([.3,.59,.11],np.float32);yy_,xx_=np.mgrid[0:HH,0:WW];b0,b1=F_[105],F_[334];above=(yy_<b0[1]+(xx_-b0[0])*(b1[1]-b0[1])/(b1[0]-b0[0])-16)&(pm>0);dk=(above&(L0<.88*np.percentile(L0[above],75))).astype(np.uint8);dk=cv2.dilate(cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((11,11))),np.ones((15,15)));pm[dk>0]=0;print('tmave celo',int(dk.sum()))
    pm=cv2.erode(pm,np.ones((31,31)));pm=cv2.GaussianBlur(pm.astype(np.float32)/255,(0,0),9)
    raw=A[...,:3].reshape(-1,3);_,u_=np.unique((X_[:,[0,2]]/.0009).round().astype(int),axis=0,return_index=True)
    X2=X_[:,[0,2]];f_=RBFInterpolator(X2[u_],F_[u_],kernel='thin_plate_spline',smoothing=1e-7,neighbors=48)
    sel_=np.nonzero((raw[:,1]<-.045)&(raw[:,2]>X_[:,2].min()-.006)&(raw[:,2]<X_[:,2].max()+.006)&(np.abs(raw[:,0])<.075)&(nr[...,1].ravel()<.15))[0]
    def proj(sgn):
        q=raw[sel_][:,[0,2]]*[sgn,1];uv_=np.zeros((len(q),2),np.float32)
        for a in range(0,len(q),200000):uv_[a:a+200000]=f_(q[a:a+200000])
        c_=np.zeros((N*N,3),np.float32);w_=np.zeros(N*N,np.float32);mx=uv_[:,0].reshape(-1,1);my=uv_[:,1].reshape(-1,1)
        def rm(im_):
            o_=[cv2.remap(im_,mx[a:a+30000],my[a:a+30000],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for a in range(0,len(mx),30000)];return np.concatenate(o_).reshape(len(mx),-1)
        c_[sel_]=rm(PH);w_[sel_]=rm(pm)[:,0];return c_.reshape(N,N,3),w_.reshape(N,N)
    # potlač svetlo z fotky: veľké tiene vyrovnaj k priemeru
    L_=ph@np.array([.3,.59,.11],np.float32);wb=cv2.GaussianBlur(pm,(0,0),38)+1e-3;sk=(L_>95).astype(np.float32)*pm;wb=cv2.GaussianBlur(sk,(0,0),38)+1e-3;lo=cv2.GaussianBlur(L_*sk,(0,0),38)/wb;ml=float((L_*sk).sum()/sk.sum());PH=ph*np.clip((ml/np.maximum(lo,30))**.60,.75,1.45)[...,None]
    a_,wa=proj(1);b_,wb_=proj(-1)
    fc=ss(.60,.20,nr[...,1]+1.0) # čelne otočené plochy
    fc=ss(-.18,-.50,nr[...,1]);ed=ss(.073,.060,ax)
    wa=np.clip(wa,0,1);wb_=np.clip(wb_,0,1)
    # mäkký prechod: kde chýba jedna strana, použije sa zrkadlo druhej
    wa2=ss(.15,.85,cv2.GaussianBlur(wa,(0,0),5));tot=np.maximum(wa2,ss(.15,.85,cv2.GaussianBlur(wb_,(0,0),5)))*fc
    ph_=a_*wa2[...,None]+b_*(1-wa2[...,None]);tot=cv2.GaussianBlur(tot.astype(np.float32),(0,0),14)
    good=(tot>.95)&(lips<.05)&(zz<ez-.02);tgt_=np.median(ph_[good],0);cur=np.median(col0[good],0);print('farba',tgt_,cur)
    lk=cv2.GaussianBlur(lips,(0,0),4)[...,None];ph_=ph_*(1-lk*np.array([.16,.34,.30]))
    HPC=tgt_/cur;base_=col0*HPC*np.array([1.0,1.0,1.0]);col=base_*(1-tot[...,None])+ph_*tot[...,None]
    for Lc in([107,66,105,63,70],[336,296,334,293,300]): # koniec obočia, ktorý na fotke zakrývajú vlasy
        c_=X_[Lc][:,[0,2]];q=A[...,[0,2]];best=np.full(x.shape,1.,np.float32);tt=np.zeros(x.shape,np.float32)
        for i_ in range(4):
            a1,b1=c_[i_],c_[i_+1];e_=b1-a1;t_=np.clip(((q-a1)@e_)/(e_@e_),0,1);dd_=np.linalg.norm(q-(a1+t_[...,None]*e_),axis=-1);k_=dd_<best;best=np.where(k_,dd_,best);tt=np.where(k_,(i_+t_)/4,tt)
        fb=noise3(np.stack([A[...,0]*.35+A[...,2]*.9*np.sign(c_[0,0])*-1,A[...,1]*0,A[...,2]*1.2],-1),900,91,2);k=ss(.0040,.0008,best+tt*.0014)*ss(.45,.75,tt)*(.45+.75*fb)*(y<fr+.06)*.75*(1-.85*tot);col=col*(1-k[...,None])+np.array([92,68,58])*k[...,None]
    hl=ss(.0,1.,sc)*ss(C['eyez']+.040,C['eyez']+.060,A[...,2]) if 0 else sc
    col=col*(1-hl[...,None]*.85*(1-tot[...,None]*.9))+hairc*.9*hl[...,None]*.85*(1-tot[...,None]*.9);PHT=tot
# jemné škvrnky a cievky, aby pleť nebola voskovo hladká
v3=noise3(p,150,31,2);v4=noise3(p,1100,32,1);col*=(1+.07*(v3-.5)+.10*(v4-.5))[...,None]
save('t_skin.jpg',col,91)
h=noise3(p,900,11,2)*.95+noise3(p,1500,14,1)*.8+noise3(p,260,12,2)*.6+lips*noise3(p*[1,1,.2],700,13,1)*1.2+br*.6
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
            arm=np.abs(p[...,0])>.175;sv=np.where(arm,np.abs(p[...,0])*1.0+ (1.1-p[...,2])*.75,p[...,2]);sv=np.where(arm,np.sqrt((np.abs(p[...,0])-.10)**2+(1.02-p[...,2])**2),p[...,2]);m2=ss(.44,.5,np.abs((sv/.052)%1-.5)*1.0+.25*0+.22);c=c*(1-m2[...,None])+np.array(style['stripe'])*m2[...,None]
        ax_=np.abs(p[...,0]);Z_=p[...,2];front=nr[...,1]<-.05
        if 'sleeve' in style: # raglán
            q=ax_-.115-(1.03-Z_)*.42;k=ss(-.0012,.0012,q)*ss(.70,.74,Z_+ax_*.9);c=c*(1-k[...,None])+np.array(style['sleeve'])*(.92+.16*n)[...,None]*k[...,None];sm=ss(.0022,.0008,np.abs(q))*ss(.70,.74,Z_+ax_*.9);c*=(1-.35*sm)[...,None]
        if 'plaid' in style:
            arm=ax_>.175;u_=np.where(arm,np.arctan2(p[...,1]+.01,Z_-.95+ax_*.75-.13)*.055,np.where(np.abs(nr[...,0])>.75,p[...,1]+p[...,0],p[...,0]));w_=np.where(arm,np.sqrt((ax_-.10)**2+(1.02-Z_)**2),Z_)
            c1,c2,c3=[np.array(q,np.float32) for q in style['plaid']];a_=ss(.24,.26,np.abs((u_/.072)%1-.5));b_=ss(.24,.26,np.abs((w_/.072)%1-.5));c=(c1*(1-(a_+b_)[...,None]/2)+c2*(a_+b_)[...,None]/2)*(.9+.2*n)[...,None]
            for q in(u_,w_):l_=ss(.045,.03,np.abs(((q/.072)+.25)%1-.5));c=c*(1-.75*l_[...,None])+c3*.75*l_[...,None]
            pl=(~arm)&front;k=ss(.0135,.0125,ax_)*pl;c*=(1+.10*k)[...,None];e_=ss(.0016,.0006,np.abs(ax_-.0132))*pl;c*=(1-.45*e_)[...,None]
            for i in range(7):bt=ss(.0052,.0044,np.sqrt(p[...,0]**2+(Z_-(.985-i*.052))**2))*pl;c=c*(1-bt[...,None])+np.array([232,226,212])*bt[...,None];ho=ss(.0012,.0007,np.sqrt((ax_-.0015)**2+(Z_-(.985-i*.052))**2))*pl;c=c*(1-ho[...,None])
        if 'print' in style: # potlač na hrudi
            im=Image.new('RGBA',(1200,1200),(0,0,0,0));d=ImageDraw.Draw(im)
            if style['print']=='rocket':rocket(d,600,560,330,(244,240,230),(196,58,34),(240,170,60),.45);[d.ellipse((x_-9,y_-9,x_+9,y_+9),fill=(224,161,63)) for x_,y_ in((250,300),(330,820),(900,250),(960,700),(210,620),(820,960))]
            elif style['print']=='star':
                for r_,cc in((420,(250,214,90)),(300,(255,240,190))):d.polygon([(600+r_*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),600-r_*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)],fill=cc)
            elif style['print']=='band':d.rectangle((0,470,1200,730),fill=style.get('pc',(232,232,230)));d.rectangle((0,560,1200,640),fill=(190,52,38))
            else:
                import glob;from PIL import ImageFont;F_=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Mono' not in f and 'Italic' not in f and 'Oblique' not in f][0];d.text((600,600),style['print'],font=ImageFont.truetype(F_,860),fill=style.get('pc',(240,238,230)),anchor='mm')
            a4=cv2.GaussianBlur(np.array(im).astype(np.float32),(0,0),1.2);W2=.19 if style['print']!='band' else .62;zc=.945;s=cv2.remap(a4,((p[...,0]/W2+.5)*1200).astype(np.float32),((.5-(Z_-zc)/ (W2 if style['print']!='band' else .19))*1200).astype(np.float32),cv2.INTER_LINEAR);al=s[...,3:]/255*(front|(style['print']=='band'))[...,None]*(ax_<(.115+(1.03-Z_)*.42 if style['print']!='band' else .20))[...,None]*.93;c=c*(1-al)+s[...,:3]*al*(.93+.14*n)[...,None]
        if 'pocket' in style: # klokanie vrecko a zips
            k=front&(ax_<.085)&(Z_<.80)&(Z_>.70);e_=ss(.0022,.0008,np.minimum(np.abs(ax_-.085+np.clip(Z_-.735,0,1)*.45),np.abs(Z_-.80)))*front*(ax_<.09)*(Z_<.802)*(Z_>.69);c*=(1-.40*e_)[...,None]
            for x_ in(-.018,.018):dr=ss(.0024,.0016,np.abs(p[...,0]-x_-.002*np.sin(Z_*90)))*front*(Z_>.90);c=c*(1-dr[...,None])+np.array([226,222,212])*dr[...,None]
        if style.get('track'): # teplákovka: zips, golier, dva biele pásy po rukávoch a cez ramená
            arm=ax_>.16;up=nr[...,2];W_=np.array([238,234,224])
            an=np.arctan2(p[...,1]-.0,Z_-(1.03-(ax_-.14)*.75));
            for o_ in(-.30,.30):k=ss(.10,.075,np.abs(an-o_))*ss(.115,.125,ax_);c=c*(1-k[...,None])+W_*k[...,None]
            z_=ss(.0042,.0030,ax_)*front*(~arm);c=c*(1-z_[...,None])+np.array([196,198,200])*z_[...,None];e_=ss(.0016,.0006,np.abs(ax_-.006))*front*(~arm);c*=(1-.5*e_)[...,None]
            im=Image.new('L',(1400,360),0);from PIL import ImageFont;ImageDraw.Draw(im).text((700,180),'COACH',font=ImageFont.truetype('/home/claude/g/fnt/anton.ttf',300),fill=255,anchor='mm');a5=np.array(im).astype(np.float32)/255
            k=cv2.remap(a5,((-p[...,0]/.25+.5)*1400).astype(np.float32),((.5-(Z_-.96)/.064)*360).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*(nr[...,1]>.05)*(~arm);c=c*(1-k[...,None])+W_*k[...,None]
            k=cv2.remap(a5,(((p[...,0]+.062)/.085+.5)*1400).astype(np.float32),((.5-(Z_-.965)/.022)*360).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*front*(~arm);c=c*(1-k[...,None])+W_*k[...,None]
        if style.get('side'): # pásy po bokoch nohavíc
            for o_ in(-.010,.010):k=ss(.0062,.0048,np.abs(p[...,1]-hd_y(Z_)-o_))*(np.abs(nr[...,0])>.55)*(p[...,0]*nr[...,0]>0);c=c*(1-k[...,None])+np.array([238,234,224])*k[...,None]
        if style.get('jacket'): # kožená bunda s klopami, pod ňou tričko
            arm=ax_>.165;L_=.018+np.clip(Z_-.80,0,1)*.30;tee=(ax_<np.minimum(L_,.052))*front*(~arm)*(Z_>.74);k=tee.astype(np.float32);k=cv2.GaussianBlur(k,(0,0),1.2);c=c*(1-k[...,None])+np.array([168,164,158])*(.9+.16*n)[...,None]*k[...,None]
            for o_,v_ in((0,.35),(.024,.55)):e_=ss(.0022,.0009,np.abs(ax_-np.minimum(L_,.052)-o_*np.clip((Z_-.84)*9,0,1)))*front*(~arm)*(Z_>.74);c=c*(1-e_[...,None]*v_)+np.array([8,8,8])*e_[...,None]*v_
            zp=ss(.0026,.0016,np.abs(ax_-np.minimum(L_,.052)-.004))*front*(~arm)*(Z_>.74)*(Z_<.90);c=c*(1-zp[...,None])+np.array([176,178,180])*zp[...,None]
            g_=noise3(p,260,51,3);c*=(.80+.45*g_)[...,None];w1=np.clip(noise3(p*[1,1,.6],60,52,2)-.62,0,1)*3;c+=w1[...,None]*np.array([26,24,22])
            for z0_ in(.79,):pk=ss(.0024,.0012,np.abs(Z_-z0_-(ax_-.10)*.9))*(ax_>.065)*(ax_<.125)*front*(~arm);c=c*(1-pk[...,None])+np.array([170,172,174])*pk[...,None]
        if style.get('suit'): # oblek: sako, biela košeľa, kravata
            arm=ax_>.16;L_=np.clip((Z_-.80)*.27,0,.060);op=(ax_<L_)*front*(~arm);k=cv2.GaussianBlur(op.astype(np.float32),(0,0),1.2);c=c*(1-k[...,None])+np.array([232,230,222])*(.94+.1*n)[...,None]*k[...,None]
            tw=.011+.006*np.clip((1.02-Z_)/.18,0,1);tw=np.where(Z_>1.005,.012-.3*(1.03-Z_)*0,tw);k=ss(.0012,-.0004,ax_-tw)*op;st_=(np.sin((Z_*1.+p[...,0]*.8)*420)>.55);tc=np.where(st_[...,None],np.array([196,160,92]),np.array([104,24,30]));c=c*(1-k[...,None])+tc*k[...,None]
            lp=(ax_>L_)*(ax_<L_+.030*np.clip((Z_-.80)*6,0,1))*front*(~arm);c*=(1+.16*lp)[...,None];e_=ss(.0020,.0008,np.minimum(np.abs(ax_-L_),np.abs(ax_-L_-.030*np.clip((Z_-.80)*6,0,1))))*front*(~arm)*(Z_>.70);c*=(1-.5*e_)[...,None]
            for z0_ in(.785,.735):b_=ss(.0060,.0048,np.sqrt((p[...,0]-.006)**2+(Z_-z0_)**2))*front;c=c*(1-b_[...,None])+np.array([20,20,22])*b_[...,None]
            k=(np.abs(ax_-.085)<.022)*(np.abs(Z_-.915)<.0045)*front*(p[...,0]>0);c=c*(1-k[...,None]*.9)+np.array([222,220,212])*k[...,None]*.9;c*=(1+.05*np.sign(np.sin(p[...,0]*900)))[...,None]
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
    if style and style.get('knit'):u_=np.where(np.abs(p[...,0])>.175,(p[...,0]*np.sign(p[...,0])+(1.02-p[...,2]))*.7,np.where(np.abs(nr[...,0])>.75,p[...,1],p[...,0]));h=h+np.sin(u_*760)*.9+np.sin(p[...,2]*760+1.57*(np.sin(u_*380)>0)*2)*.5
    if style and ('plaid' in style):h=h*.8
    h=np.where(trim,np.sin(np.arctan2(nr[...,1],nr[...,0])*60)*1.2+h*.3,h)
    save(f't_{name}_n.jpg',nmap(h+weave*.35,2.4,m),86)
if MOM:
    cloth('shirt',2048,dict(c=(156,66,68),t=(134,50,56),knit=1));cloth('pants',1024,dict(c=(70,72,80),t=(62,64,72)))
elif BU:
    _hy=float(C['ankle']);hd_y=lambda z_:np.interp(z_,[C['ankle'],C['hipz']],[.030,-.005]).astype(np.float32)
    s_,p_={'hp':(dict(c=(36,40,56),t=(30,33,46),knit=1),dict(c=(62,56,58),t=(54,49,51))),'bb':(dict(c=(150,178,196),t=(236,234,226),print='star',sleeve=(236,234,226)),dict(c=(226,222,210),t=(200,206,210))),'co':(dict(c=(178,38,32),t=(240,236,226),track=1),dict(c=(30,38,58),t=(26,32,50),side=1)),'by':(dict(c=(138,24,20),t=(34,14,13),jacket=1),dict(c=(44,46,52),t=(36,38,44),jean=1)),'pr':(dict(c=(52,56,68),t=(232,230,222),suit=1),dict(c=(50,54,64),t=(44,48,58))),'kk':(dict(c=(226,120,44),t=(240,236,226),stripe=(240,236,226)),dict(c=(96,104,84),t=(80,88,70))),'my':(dict(c=(240,168,192),t=(250,240,244),print='star',sleeve=(250,232,238)),dict(c=(214,120,156),t=(190,96,134))),'gr':(dict(c=(146,130,168),t=(120,104,144),knit=1),dict(c=(92,84,98),t=(80,72,86))),'g1':(dict(c=(196,176,214),t=(150,120,176),print='star',sleeve=(150,120,176)),dict(c=(72,92,130),t=(60,78,112),jean=1)),'g2':(dict(c=(226,176,66),t=(196,146,44),pocket=1),dict(c=(58,60,74),t=(48,50,62))),'k1':(dict(c=(178,54,44),t=(236,232,222),print='23'),dict(c=(74,80,92),t=(60,66,78),jean=1)),'drv':(dict(c=(158,182,206),t=(120,146,174),plaid=((158,182,206),(150,174,200),(128,152,182))),dict(c=(44,48,60),t=(38,42,54))),'dad':(dict(c=(74,98,88),t=(120,40,34),plaid=((172,60,48),(44,52,74),(222,206,172))),dict(c=(92,82,66),t=(72,64,52))),'f1':(dict(c=(38,44,62),t=(212,206,60),fire=1),dict(c=(38,44,62),t=(212,206,60),fire=2)),'b1':(dict(c=(44,46,54),t=(34,36,42),print='band',pocket=1),dict(c=(52,62,84),t=(44,52,72),jean=1)),'b2':(dict(c=(112,58,46),t=(92,46,38),stripe=(48,44,48)),dict(c=(104,106,110),t=(92,94,98))),'b3':(dict(c=(92,104,66),t=(74,84,52),sleeve=(58,62,50),print='7'),dict(c=(62,84,118),t=(50,70,102),jean=1))}[BU]
    cloth('shirt',2048,s_);cloth('pants',1024,p_)
else:
    cloth('shirt',1024);cloth('pants',1024);cloth('shirt',2048,dict(c=(226,221,208),t=(38,86,100),sleeve=(42,92,106),print='rocket'),'tee');cloth('pants',1024,dict(c=(62,84,118),t=(50,70,102),jean=1),'jeans')
if WHO=='hp': # vlasy s melírom a tmavé oči
    W,H=1024,512;im=np.zeros((H,W,3),np.float32);al=np.zeros((H,W),np.float32)
    for c in range(4):
        for i in range(54):
            x0=rng.uniform(.05,.95);x1=.5+(x0-.5)*rng.uniform(.3,.95)+rng.normal(0,.05);b=rng.normal(0,.10);L=rng.uniform(.62,1) if i>6 else 1;w0=rng.uniform(1.9,4.4);hl=rng.random()<(.03,.06,.10,.42)[c];cc=np.array([158,116,82] if hl else [70,45,32],np.float32)*rng.uniform(.6,1.25)
            pts=[(c*256+np.clip(x0+(x1-x0)*(k/25*L)**1.3+b*math.sin(k/25*L*3.1),.03,.97)*256,H-k/25*L*H) for k in range(26)]
            for k in range(25):
                f=.45+.75*min(1,k/12) if hl else .8+.25*k/25;w=int(round(max(1,w0*(1-(k/25)**2.2))));a=tuple(int(v*8) for v in pts[k]);q=tuple(int(v*8) for v in pts[k+1]);cv2.line(al,a,q,1.,w,cv2.LINE_AA,3);cv2.line(im,a,q,tuple(float(v) for v in cc*f),w,cv2.LINE_AA,3)
    im=np.where(al[...,None]>.02,im/np.maximum(al[...,None],.3),np.array([70,45,32]));l_=np.array(Image.open('t_lash.png')).astype(np.float32);l_[...,3]*=.38;Image.fromarray(l_.astype(np.uint8)).save('hp_lash.png');Image.fromarray(np.dstack([np.clip(im,0,255),np.clip(al*255,0,255)]).astype(np.uint8)).save('hp_hair.png')
    e=np.array(Image.open('brown_eye.png').convert('RGBA')).astype(np.float32);h_=cv2.cvtColor(e[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV);k=cv2.GaussianBlur((h_[...,1]>110).astype(np.float32),(0,0),3)[...,None];gr_=e[...,:3].mean(-1,keepdims=True);e[...,:3]=e[...,:3]*(1-k)+(gr_*np.array([1.10,.52,.25])*.62)*k;Image.fromarray(np.clip(e,0,255).astype(np.uint8)).save('hp_eye.png')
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
