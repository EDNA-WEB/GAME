# textúry letného kempu
import numpy as np,cv2,math,random,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
rng=np.random.default_rng(3);R=random.Random(3)
def fbm(N,o=5,s=4,M=None):
    M=M or N;a=np.zeros((N,M),np.float32)
    for i in range(o):
        k=s*2**i;kx=max(1,k*M//N);g=rng.random((k,kx)).astype(np.float32);g=np.pad(g,2,mode='wrap');ry,rx=N/k,M/kx
        b=cv2.resize(g,(int((kx+4)*rx),int((k+4)*ry)),interpolation=cv2.INTER_CUBIC);y0,x0=int(2*ry),int(2*rx);a+=b[y0:y0+N,x0:x0+M]*.5**i
    return (a-a.min())/(a.max()-a.min())
def nm(h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.stack([-gx,gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return (n*.5+.5)*255
def sv(n,a,q=90):
    for d in('web/a/','rt/'):Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(d+n+'.jpg',quality=q)
# guľatina: u pozdĺž kmeňa 1.6 m, v obvod
N=1024
g=np.zeros((N,N),np.float32)
for o,(sx,sy,w) in enumerate(((3,40,.5),(6,110,.3),(12,260,.2))):
    k=rng.random((sy,sx)).astype(np.float32);k=np.pad(k,2,mode='wrap');b=cv2.resize(k,(int((sx+4)*N/sx),int((sy+4)*N/sy)),interpolation=cv2.INTER_CUBIC);g+=w*b[int(2*N/sy):int(2*N/sy)+N,int(2*N/sx):int(2*N/sx)+N]
g=(g-g.min())/(g.max()-g.min());big=fbm(N,4,3);h=g*.5
c=np.array([112,72,42],np.float32)[None,None]*(1-g[...,None]*.0)+(g[...,None]-.5)*np.array([92,66,44]);c*=(.72+.55*big)[...,None]
im=Image.fromarray(np.clip(c,0,255).astype(np.uint8));d=ImageDraw.Draw(im);H=Image.new('L',(N,N),255);dh=ImageDraw.Draw(H)
for _ in range(34): # trhliny
    x,y=R.random()*N,R.random()*N;L=R.uniform(80,420);p=[(x+L*t,y+6*math.sin(t*5+x)+R.uniform(-1.5,1.5)) for t in np.linspace(0,1,14)];w=R.choice([2,2,3,4]);d.line(p,fill=(34,20,12),width=w);dh.line(p,fill=60,width=w)
for _ in range(16): # hrče
    x,y,r=R.random()*N,R.random()*N,R.uniform(9,24)
    for k in range(6,0,-1):q=r*k/6;v=30+k*9;d.ellipse((x-q*1.5,y-q,x+q*1.5,y+q),fill=(v+22,v,int(v*.62)))
sv('log',np.asarray(im,np.float32));sv('log_n',nm(cv2.GaussianBlur(h+np.asarray(H,np.float32)/255*.5,(0,0),1.1),5.),86)
# lesná zem 2.4 m: ihličie, kamienky, šišky
a=np.ones((N,N,3),np.float32)*np.array([116,88,60]);a*=(.62+.65*fbm(N,6,4))[...,None];a+=(fbm(N,3,64)[...,None]-.5)*40;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);hh=Image.new('L',(N,N),90);dh=ImageDraw.Draw(hh)
def wr(f,x,y):
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            if -60<x+ox<N+60 and -60<y+oy<N+60:f(x+ox,y+oy)
for _ in range(5200):
    x,y,t,L=R.random()*N,R.random()*N,R.random()*3.14,R.uniform(10,26);v=R.uniform(.6,1.25);cc=tuple(int(q*v) for q in R.choice([(140,92,48),(120,76,40),(92,66,40),(158,116,66)]))
    def f(X,Y):q=(X-L/2*math.cos(t),Y-L/2*math.sin(t),X+L/2*math.cos(t),Y+L/2*math.sin(t));d.line(q,fill=cc,width=2);dh.line(q,fill=130,width=2)
    wr(f,x,y)
for _ in range(150):
    x,y,r=R.random()*N,R.random()*N,R.choice([3,4,4,5,7,10]);v=R.uniform(.7,1.2);cc=tuple(int(q*v) for q in(134,128,118));p=[(math.cos(t)*r*R.uniform(.75,1.2),math.sin(t)*r*R.uniform(.7,1.1)) for t in np.linspace(0,5.6,8)]
    def f(X,Y):d.polygon([(X+q[0]+1,Y+q[1]+2) for q in p],fill=(50,38,28));d.polygon([(X+q[0],Y+q[1]) for q in p],fill=cc);dh.polygon([(X+q[0],Y+q[1]) for q in p],fill=210)
    wr(f,x,y)
sv('dirt',np.asarray(im,np.float32));sv('dirt_n',nm(cv2.GaussianBlur(np.asarray(hh,np.float32)/255,(0,0),1.3),3.2),84)
# stanové plátno
yy,xx=np.mgrid[0:512,0:512];a=np.array([196,178,132],np.float32)*(.93+.05*np.sin(xx*1.57)+.05*np.sin(yy*1.57))[...,None]*(.80+.3*fbm(512,5,3))[...,None];sv('canv',a)
# kameň na krb a základy 2x2 m
N2=1024;pts=[(R.random()*N2,R.random()*N2) for _ in range(120)]
S=np.array([(x+ox,y+oy,i) for i,(x,y) in enumerate(pts) for ox in(-N2,0,N2) for oy in(-N2,0,N2)],np.float32);S=S[(S[:,0]>-160)&(S[:,0]<N2+160)&(S[:,1]>-160)&(S[:,1]<N2+160)]
d1=np.full((N2,N2),1e9,np.float32);d2=d1.copy();idx=np.zeros((N2,N2),int);yy,xx=np.mgrid[0:N2,0:N2].astype(np.float32)
for x,y,i in S:
    q=np.hypot((xx-x),(yy-y)*1.35);m=q<d1;d2=np.where(m,d1,np.minimum(d2,q));idx=np.where(m,int(i),idx);d1=np.where(m,q,d1)
e=np.clip((d2-d1)/16,0,1);co=np.array([(R.uniform(.72,1.12)*np.array(R.choice([(142,134,122),(120,116,110),(156,140,118),(104,102,100)]))) for _ in pts],np.float32)[idx];co*=(.72+.5*fbm(N2,6,6))[...,None];co=co*np.clip(e*1.6,0,1)[...,None]+np.array([78,72,64])*(1-np.clip(e*1.6,0,1))[...,None];sv('ston',co);sv('ston_n',nm(cv2.GaussianBlur(np.sqrt(e),(0,0),2.),6.),86)
# ihličnatá vetva (karta) 512x512, koreň dole
def rgba(n,im):
    a=np.asarray(im).copy();A=a[...,3:4]/255.;b=cv2.blur(a[...,:3].astype(np.float32)*A,(41,41))/np.maximum(cv2.blur(np.repeat(A,3,2).astype(np.float32),(41,41)),1e-3);a[...,:3]=np.where(A>.02,a[...,:3],np.clip(b,0,255)).astype(np.uint8)
    for d in('web/a/','rt/'):Image.fromarray(a).save(d+n+'.png')
W=1024;im=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(im)
def twig(x,y,t,L,w,dep):
    n=int(L/5)
    for i in range(n):
        u=i/n;X,Y=x+L*u*math.cos(t),y+L*u*math.sin(t)
        for sg in(-1,1):
            for _ in range(2):
                a=t+sg*R.uniform(.45,1.0);l=R.uniform(24,42)*(1-.45*u);v=R.uniform(.55,1.25);cc=tuple(int(q*v) for q in R.choice([(52,82,42),(44,74,44),(66,94,46),(38,62,38)]));d.line((X,Y,X+l*math.cos(a),Y+l*math.sin(a)),fill=(*cc,255),width=3)
    d.line((x,y,x+L*math.cos(t),y+L*math.sin(t)),fill=(74,54,36,255),width=w)
for i in range(18):
    u=.04+i/18*.90
    for sg in(-1,1):twig(W/2,W-10-u*(W-40),-math.pi/2+sg*R.uniform(.75,1.05),(1-u*.82)*470,4,1)
twig(W/2,W-6,-math.pi/2,W-60,9,0);rgba('pineb',im.resize((512,512),Image.LANCZOS))
im=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(im) # papraď
for i in range(26):
    u=i/26
    for sg in(-1,1):
        L=430*math.sin(math.pi*min(1,.18+u*.84))*(1-.1*u);t=-math.pi/2+sg*(1.25-.35*u);x,y=W/2,W-20-u*(W-80);m=int(L/16)+1
        for k in range(m):
            q=k/m;X,Y=x+L*q*math.cos(t),y+L*q*math.sin(t);r=17*(1-q)+4;v=R.uniform(.75,1.2);d.polygon([(X-4,Y-2),(X+sg*8,Y-r*1.2),(X+sg*16,Y-2),(X+sg*8,Y+r*1.2)],fill=(int(72*v),int(110*v),int(40*v),255))
d.line((W/2,W-4,W/2,60),fill=(90,104,48,255),width=7);rgba('fern',im.resize((512,512),Image.LANCZOS))
