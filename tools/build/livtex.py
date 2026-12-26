# textúry novej obývačky (CC0 Poly Haven / ambientCG + vlastné) -> rt/lv_*.jpg
import cv2,numpy as np,math,os
T='/tmp/npx/tx/';A='/tmp/npx/en/package/asset/';O='rt/'
rd=lambda p,n=None:(lambda a:a if n is None else cv2.resize(a,(n,n) if isinstance(n,int) else n,interpolation=cv2.INTER_AREA if a.shape[0]>(n if isinstance(n,int) else n[1]) else cv2.INTER_CUBIC))(cv2.imread(p,cv2.IMREAD_COLOR))
wr=lambda n,a,q=88:cv2.imwrite(O+n+'.jpg',np.clip(a,0,255).astype(np.uint8),[1,q])
rng=np.random.default_rng(4)
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(4,2,0)],np.float32)
def fbm(n,o=5,s=4,seed=1):
    r=np.random.default_rng(seed);a=np.zeros((n,n),np.float32);w=1;W=0
    for i in range(o):
        k=s*2**i;g=r.random((k,k)).astype(np.float32);g=np.pad(g,2,mode='wrap');b=cv2.resize(g,None,fx=n/k,fy=n/k,interpolation=cv2.INTER_CUBIC);q=2*n//k;a+=w*b[q:q+n,q:q+n];W+=w;w*=.55
    return a/W
def nrm(h,k): # normálová mapa (OpenGL)
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-gx,gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return (n[...,::-1]*.5+.5)*255
# podlaha
a=rd(A+'WoodFloor041_2K-JPG/WoodFloor041_2K_Color.jpg').astype(np.float32);l=a.mean(2,keepdims=True);a=l*.35+a*.65;a=a*np.array([.72,.96,1.22])*1.12+4;wr('lv_floor',a,87)
wr('lv_floor_n',rd(A+'WoodFloor041_2K-JPG/WoodFloor041_2K_Normal.jpg',1024) if 0 else rd(A+'WoodFloor041_2K-JPG/WoodFloor041_2K_Normal.jpg'),84)
r=rd(A+'WoodFloor041_2K-JPG/WoodFloor041_2K_Roughness.jpg',1024)[...,0].astype(np.float32);r=(r-r.mean())/r.std();f=fbm(1024,5,4,3);r=np.clip(.36+.09*r+.42*(f-.5),.14,.85)*255;z=np.zeros_like(r);wr('lv_floor_r',np.dstack([z,r,z]))
# tmavý orech
a=rd(A+'Wood027_2K-JPG/Wood027_2K_Color.jpg',1024).astype(np.float32);l=a.mean(2,keepdims=True);wr('lv_wal',(a*.72+l*.28*np.array([.55,.95,1.5]))*1.22+4);wr('lv_wal_n',rd(A+'Wood027_2K-JPG/Wood027_2K_Normal.jpg',1024));r=rd(A+'Wood027_2K-JPG/Wood027_2K_Roughness.jpg',1024)[...,1].astype(np.float32);r=np.clip(.40+.10*(r-r.mean())/r.std()+.22*(fbm(1024,4,3,8)-.5),.2,.8)*255;wr('lv_wal_r',np.dstack([0*r,r,0*r]))
# omietka
p=rd(T+'wall.plaster-white__diff.jpg.png',1024).astype(np.float32);l=p.mean(2);l=l/cv2.GaussianBlur(l,(0,0),90,borderType=cv2.BORDER_WRAP if 0 else cv2.BORDER_REFLECT);f=fbm(1024,6,3,5)
def plas(n,h,k,st):
    g=1+(l-1)*k+.16*st*(f-.5);c=hexc(h)[None,None]*g[...,None];d=np.clip((f-.56)*5,0,1)[...,None]*st*.5;c=c*(1-d)+c*np.array([.72,.84,.93])*d;wr(n,c)
plas('lv_plas','cdbda4',.55,1.);plas('lv_ceil','e2dccd',.45,.7);wr('lv_plas_n',rd(T+'wall.plaster-white__nor_gl.jpg.png',1024))
# tapeta: damašk, dlaždica 1024 = 0.52 m
N=1024;y,x=np.mgrid[0:N,0:N].astype(np.float32)/N
def motif(u,v): # stred 0,0; rozsah ±.5
    u=np.abs(u);r=np.hypot(u,v*.78);t=np.arctan2(u,v*.78);m=np.zeros_like(u)
    pet=lambda k,R,w,ph=0:np.clip((R*(.62+.38*np.cos(k*t+ph))-r)*w,0,1)
    m=np.maximum(m,pet(8,.115,140));m=np.minimum(m,1-pet(8,.075,140));m=np.maximum(m,pet(8,.045,140))
    e=np.abs(r-.165-.028*np.cos(4*t));m=np.maximum(m,np.clip((.010-e)*260,0,1))
    for cy,cx,ro,L,wd in((.245,.0,0,.10,.030),(-.245,.0,math.pi,.10,.030),(.17,.105,.75,.105,.026),(-.17,.105,math.pi-.75,.105,.026),(0,.205,1.571,.085,.026),(.33,.075,.45,.085,.020),(-.33,.075,math.pi-.45,.085,.020),(.08,.20,1.1,.09,.020),(-.08,.20,2.04,.09,.020)):
        q=(u-cx)*math.sin(ro)+(v-cy)*math.cos(ro);s=(u-cx)*math.cos(ro)-(v-cy)*math.sin(ro);w=wd*np.maximum(np.sin(np.clip((q+L/2)/L,0,1)*math.pi),0)**.75*(1+.16*np.cos(q*230));lf=np.clip((w-np.abs(s))*200,0,1)*(np.abs(q)<L/2);m=np.maximum(m,lf);m=np.minimum(m,1-np.clip((.0022-np.abs(s))*600,0,1)*(np.abs(q)<L*.4))
    return m
wr2=lambda q:(q+.5)%1-.5
m=np.maximum(motif(wr2(x-.5)*.5*1.9,wr2(y-.5)*1.0*.9),motif(wr2(x)*.5*1.9,wr2(y)*1.0*.9))
m=cv2.GaussianBlur(m,(0,0),1.1);lin=rd(T+'fabric.linen__diff.jpg.png',1024).astype(np.float32).mean(2);lin/=lin.mean()
c0,c1=hexc('33473b'),hexc('566a52');c=c0*(1-m[...,None])+c1*m[...,None];st=1+.05*np.sin(x*2*math.pi*64);f2=fbm(N,6,3,21);c=c*(st*(1+(lin-1)*1.3)*(.86+.28*f2))[...,None];wr('lv_wpp',c,86)
h=m*.6+(lin-1)*1.6;wr('lv_wpp_n',nrm(cv2.GaussianBlur(h,(0,0),.8),2.0),84);r=np.clip(.80-.34*m+.1*(f2-.5),.3,.95)*255;wr('lv_wpp_r',np.dstack([0*r,r,0*r]),84)
# koberec 1024x1408 (perzský)
W,H=1024,1408;y,x=np.mgrid[0:H,0:W].astype(np.float32);u=(x-W/2)/W;v=(y-H/2)/W;hv=H/W/2;au,av=np.abs(u),np.abs(v)
bd=np.minimum(.5-au,hv-av) # vzdialenosť od okraja
C={k:hexc(h) for k,h in dict(red='6a1c1a',nav='1c2436',crm='c9b48a',gold='9a6d32',dr='3f1110',grn='3c4a38',blu='41566a').items()}
im=np.zeros((H,W,3),np.float32)+C['red']
def put(mask,c):
    global im;k=np.clip(mask,0,1)[...,None];im=im*(1-k)+C[c]*k
def rose(cu,cv,R,k,c1,c2,c3,ph=0,mir=1):
    p,q=(au if mir else u)-cu,(av if mir else v)-cv;r=np.hypot(p,q);t=np.arctan2(p,q)
    put((R*(.74+.26*np.cos(k*t+ph))-r)*260,c1);put((R*.66*(.74+.26*np.cos(k*t+ph))-r)*260,c2);put((R*.28-r)*260,c3)
# pole: drobné kvety
r2=np.random.default_rng(9);pts=[]
for _ in range(900):
    a,b=r2.random()*.38,r2.random()*(hv-.12)
    if all((a-p)**2+(b-q)**2>.045**2 for p,q in pts):pts.append((a,b))
for i,(a,b) in enumerate(pts):
    for j in range(3):
        an=i*1.7+j*2.1;p,q=au-a-.018*math.cos(an),av-b-.018*math.sin(an);s=p*math.sin(an)+q*math.cos(an);w=p*math.cos(an)-q*math.sin(an);put((.0045-np.abs(s)*1.0)*600*(np.abs(w)<.011),'grn' if j else 'gold')
    rose(a,b,.0155 if i%3 else .021,5+i%3,('crm','blu','gold')[i%3],('nav','crm','red')[i%3],'gold',i)
r=np.hypot(u,v*.72);t=np.arctan2(u,v*.72)
for R,c in((.268,'gold'),(.258,'nav'),(.205,'crm'),(.198,'dr'),(.130,'gold'),(.123,'blu'),(.066,'crm'),(.058,'red')):put((R*(1+.055*np.cos(16*t)+.05*np.cos(8*t))-r)*300,c)
for k,(R,sz,c) in enumerate(((.232,.020,'gold'),(.164,.021,'crm'),(.096,.017,'gold'))):
    for i in range(16 if k<2 else 8):
        a=(i+.5)*math.pi*2/(16 if k<2 else 8);cu,cv=R*math.sin(a),R*math.cos(a)/.72;p,q=u-cu,v-cv;rr=np.hypot(p,q);tt=np.arctan2(p,q);put((sz*(.7+.3*np.cos(5*tt+i))-rr)*300,c);put((sz*.4-rr)*300,'red')
# rohy
qu,qv=.5-.118-au,hv-.118-av;rr=np.hypot(qu,qv*.85);tt=np.arctan2(qu,qv)
for R,c in((.170,'gold'),(.160,'nav'),(.105,'crm'),(.097,'dr'),(.045,'gold')):put((R*(1+.06*np.cos(12*tt))-rr)*300*(bd>.118),c)
# lemy
for a,b,c in((0,.120,'nav'),(.112,.120,'crm'),(.106,.112,'gold'),(.030,.036,'gold'),(.022,.030,'crm'),(0,.022,'dr')):put((np.minimum(bd-a,b-bd))*500,c)
bm=(bd>.036)&(bd<.106);im0=im.copy()
for side in(0,1):
    al,ac=(u,hv-av) if side==0 else(v,.5-au);n=11 if side==0 else 15;L=1. if side==0 else 2*hv;k=(al/L*n)%1-.5;p=k*L/n;q=ac-.071;rr=np.hypot(p,q);tt=np.arctan2(p,q);sel=((ac<np.where(side==0,.5-au,hv-av)))&bm
    for R,ph,c in((.034,0,'crm'),(.027,0,'red'),(.012,0,'gold')):
        w=np.clip((R*(.76+.24*np.cos(6*tt))-rr)*320,0,1)*sel;im=im*(1-w[...,None])+C[c]*w[...,None]
    k2=((al/L*n)+.5)%1-.5;p=k2*L/n
    for sg in(-1,1):
        d=np.abs(q-sg*.018*np.cos(p*L*0+p*90));w=np.clip((.0038-d)*600,0,1)*sel*(np.abs(p)<.026);im=im*(1-w[...,None])+C['blu']*w[...,None]
im=cv2.resize(cv2.resize(im,(512,704),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)*.6+im*.4
wl=rd(T+'floor.carpet-wool__diff.jpg.png',512).astype(np.float32).mean(2);wl/=wl.mean();wl=np.tile(cv2.resize(wl,(256,256),interpolation=cv2.INTER_AREA),(6,4))[:H,:W]
no=rng.normal(0,1,(H//2,W//2)).astype(np.float32);no=cv2.resize(cv2.GaussianBlur(no,(0,0),.7),(W,H))*1.6
fb=cv2.resize(fbm(1024,5,3,31),(W,H));ab=rng.normal(0,1,(H,1)).astype(np.float32);ab=cv2.GaussianBlur(ab,(1,0) if 0 else (0,0),1.6)*.10
wear=np.clip((fb-.5)*3.2,0,1);g=(1+(wl-1)*1.1+.075*no+ab)*(.80+.40*fb);im=im*g[...,None];gr=im.mean(2,keepdims=True)*.6+np.array([70,92,108])*.4;im=im*(1-.45*wear[...,None])+gr*.45*wear[...,None]
l=im.mean(2,keepdims=True);wr('lv_rug',(im*.78+l*.22*np.array([.9,1.,1.1]))*1.05,87);hh=cv2.GaussianBlur(no*.5+(wl-1)*3,(0,0),.9);wr('lv_rug_n',nrm(hh,.9),82)
# látky
ln=rd(T+'fabric.linen__diff.jpg.png',512).astype(np.float32).mean(2);ln/=ln.mean();wr('lv_curt',hexc('c9bda3')[None,None]*(1+(ln-1)*2.2)[...,None]);wr('lv_lin_n',rd(T+'fabric.linen__nor_gl.jpg.png',512));wr('lv_plaid',rd(T+'fabric.boucle__diff.jpg.png',512)*np.array([.62,.72,.92]));wr('lv_plaid_n',rd(T+'fabric.boucle__nor_gl.jpg.png',512))
# noviny
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif'+('-Bold' if b else '')+'.ttf',s)
im=Image.new('RGB',(768,1024),(214,203,176));d=ImageDraw.Draw(im);d.text((384,58),'The Gazette',font=F(84),fill=(28,25,22),anchor='mm');d.line((30,112,738,112),fill=(40,36,30),width=4);d.text((40,120),'MORNING EDITION',font=F(15),fill=(50,46,40));d.text((728,120),'50 CENTS',font=F(15),fill=(50,46,40),anchor='ra');d.line((30,146,738,146),fill=(40,36,30),width=2)
d.text((384,190),'STILL STANDING',font=F(54),fill=(24,21,18),anchor='mm');d.text((384,238),'Town Hall survives another budget',font=F(24,0),fill=(40,36,30),anchor='mm')
g=Image.open('rt/gazph.jpg').convert('L').resize((430,290)) if os.path.exists('rt/gazph.jpg') else Image.new('L',(430,290),120);im.paste(Image.merge('RGB',[g.point(lambda v,k=k:int(v*k)) for k in(.86,.81,.70)]),(40,272))
q=np.random.default_rng(3)
def col(x0,x1,y0,y1):
    y=y0
    while y<y1:
        x=x0;e=x1-(q.integers(20,120) if q.random()<.14 else 0)
        while x<e:
            w=q.integers(8,42);d.line((x,y,min(e,x+w),y),fill=(92,85,72),width=4);x+=w+6
        y+=11
col(490,728,280,560);col(40,254,600,990);col(276,490,600,800);col(512,728,600,990);d.text((276,815),'Mayor denies\neverything',font=F(27),fill=(30,26,22));col(276,490,890,990)
a=np.array(im,np.float32)[...,::-1]*(.86+.28*fbm(1024,5,3,77))[:, :768,None];wr('lv_news',a)
print('tex ok')
