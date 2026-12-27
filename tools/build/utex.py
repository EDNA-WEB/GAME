# textúry novej ulice (CC0 Poly Haven / ambientCG z npm balíkov, listy a kôra ez-tree MIT + vlastné) -> rt/u_*
import cv2,numpy as np,math,os,sys
X='/tmp/npx/tx2/';A='/tmp/npx/en/package/asset/';O='/home/claude/g/rt/'
only=sys.argv[1:]
rng=np.random.default_rng(7)
def rd(p,n=None):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED);assert a is not None,p
    if n and a.shape[0]!=n:a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA if a.shape[0]>n else cv2.INTER_CUBIC)
    return a.astype(np.float32)
def wr(n,a,q=88):cv2.imwrite(O+n+'.jpg',np.clip(a,0,255).astype(np.uint8),[1,q]+([] if q<90 else [cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]));print(n,os.path.getsize(O+n+'.jpg')//1024,'kB')
def hx(h):return np.array([int(h[i:i+2],16) for i in(4,2,0)],np.float32)
def fbm(n,o=5,s=4,seed=1,g=.55):
    r=np.random.default_rng(seed);a=np.zeros((n,n),np.float32);w=1;W=0
    for i in range(o):
        k=s*2**i
        if k>n:break
        q=r.random((k,k)).astype(np.float32);q=np.pad(q,2,mode='wrap');b=cv2.resize(q,None,fx=n/k,fy=n/k,interpolation=cv2.INTER_CUBIC);p=2*n//k;a+=w*b[p:p+n,p:p+n];W+=w;w*=g
    return a/W
def bl(a,s): # periodické rozmazanie
    p=int(s*4)+1;b=cv2.GaussianBlur(np.pad(a,((p,p),(p,p))+((0,0),)*(a.ndim-2),mode='wrap'),(0,0),s);return b[p:-p,p:-p]
def nrm(h,k): # h v pixeloch výšky * k
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-gx,gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return (n[...,::-1]*.5+.5)*255
def nadd(a,b): # zloží dve normálové mapy (BGR)
    u=a/127.5-1;v=b/127.5-1;n=np.dstack([u[...,0]*v[...,0],u[...,1]+v[...,1],u[...,2]+v[...,2]]);n/=np.linalg.norm(n,axis=2,keepdims=True);return (n*.5+.5)*255
def rgh(n,r,q=84):z=np.zeros_like(r);wr(n,np.dstack([z,np.clip(r,.05,1)*255,z]),q)
def lum(a):return a[...,:3].mean(2)
def hp(l,s):return l/np.maximum(bl(l,s),1) # odstráni veľké škvrny
def want(n):return not only or n in only
N=1024;yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N
def stones(n,cnt,rmin,rmax,seed): # kamienky: výška a náhodný odtieň, periodicky
    r=np.random.default_rng(seed);h=np.zeros((n,n),np.float32);t=np.zeros((n,n),np.float32);e=np.zeros((n,n),np.float32)
    P=r.random((cnt,2))*n;Q=r.uniform(rmin,rmax,cnt)
    for (cx,cy),q in zip(P,Q):
        k=int(q*1.6)+2;a=r.uniform(0,3.14);s=r.uniform(.62,1);v=r.random()
        iy=np.arange(int(cy)-k,int(cy)+k+1);ix=np.arange(int(cx)-k,int(cx)+k+1);dx,dy=np.meshgrid(ix-cx,iy-cy)
        u=(dx*math.cos(a)+dy*math.sin(a))/q;w=(dy*math.cos(a)-dx*math.sin(a))/(q*s);d=(np.abs(u)**2.6+np.abs(w)**2.6)**(1/2.6);g=np.clip((1-d)*2.2,0,1)
        I=np.ix_(iy%n,ix%n);m=g>h[I];hh=h[I];hh[m]=g[m];h[I]=hh;tt=t[I];tt[m]=v;t[I]=tt
    return h,t
if want('asph'):
    h,t=stones(N,26000,2.2,6.2,3);h2,t2=stones(N,30000,1.2,2.6,4);f=fbm(N,6,3,5);fin=fbm(N,3,256,6)
    base=hx('3b3b3d');c=np.repeat(base[None,None],N,0).repeat(N,1).copy()
    st=np.stack([hx('5d5b58'),hx('767370'),hx('4a4b50'),hx('8b8378'),hx('55504a')]);T=st[(t*4.999).astype(int)]*(.82+.4*((t*37)%1))[...,None]
    worn=np.clip((h-.42)*3,0,1)[...,None]*(.55+.35*f[...,None]);c=c*(1-worn)+T*worn;w2=np.clip((h2-.5)*2,0,1)[...,None]*.35;c=c*(1-w2)+st[(t2*4.999).astype(int)]*w2
    c*=(.80+.38*f+.18*(fin-.5))[...,None];H=bl(np.maximum(h,h2*.55)*1.0+.25*fin,.7);c*=(.72+.42*np.clip(H,0,1))[...,None]
    wr('u_asph',c*1.06,86);wr('u_asph_n',nrm(H,1.55),88);rgh('u_asph_r',.93-.16*np.clip(h*1.2-.2,0,1)-.10*(f-.5))
    # popraskaný variant: siete trhlín zaliate asfaltom
    m=np.zeros((N,N),np.float32);r=np.random.default_rng(12)
    def crack(x,y,a,L,w,d=0):
        P=[(x,y)];a0=a
        for i in range(int(L/9)):
            a+=r.normal(0,.30)*(-1 if len(P)%7<3 else 1)-.02*math.sin(a-a0);x+=9*math.cos(a);y+=9*math.sin(a);P.append((x,y))
            if d<2 and r.random()<.05:crack(x,y,a+r.choice([-1,1])*r.uniform(.6,1.3),L*.4,max(1,w-1),d+1)
        Q=np.array(P)
        for ox in(-N,0,N):
            for oy in(-N,0,N):cv2.polylines(m,[np.round((Q+[ox,oy])*8).astype(np.int32)],False,1.,w,cv2.LINE_AA,3)
    for _ in range(3):crack(r.random()*N,r.random()*N,r.uniform(0,6.28),1250,2)
    g=bl(m,1.0);wide=np.clip(bl(m,5)*2.4,0,1);tar=np.clip(bl(m*(fbm(N,4,3,31)>.5),6)*4.2-.35,0,1)[...,None]
    c2=c*(1-.18*wide[...,None]);c2=c2*(1-tar*.9)+hx('1d1d1f')*(.9+.2*fin[...,None])*tar*.9;c2*=1-.72*np.clip(g*1.8,0,1)[...,None]*(1-tar)
    wr('u_asph2',c2*1.06,86);wr('u_asph2_n',nrm(H*(1-.7*tar[...,0])-g*2.6+tar[...,0]*.9,1.55),88)
if want('conc'):
    a=rd(X+'floor.concrete__diff.jpg.png',N);b=rd(X+'wall.stone__diff.jpg.png',N);l=lum(a);l=l/l.mean();fi=fbm(N,4,128,9);f=fbm(N,6,3,10);p=np.clip((fbm(N,3,170,14)-.72)*9,0,1)*.8
    g=(.62+.38*l)*(.93+.14*fi)*(.90+.2*f);c=hx('a9a59b')[None,None]*g[...,None];c*=(1-.38*p)[...,None];wr('u_conc',c,87)
    H=(l*2+fi*1.4-p*2.2);wr('u_conc_n',nrm(bl(H,.7),1.5),86);rgh('u_conc_r',.86+.1*(f-.5)+.05*p)
if want('pave'): # betónová dlažba 50x50 cm, dlaždica textúry 2 m
    a=lum(rd(X+'floor.concrete__diff.jpg.png',N));a/=a.mean();b=lum(rd(X+'wall.concrete__diff.jpg.png',N));b/=b.mean();r=np.random.default_rng(3);K=4;s=N//K
    C=np.zeros((N,N,3),np.float32);H=np.zeros((N,N),np.float32);J=np.zeros((N,N),np.float32);fi=fbm(N,3,200,2);pit=np.clip((fbm(N,3,190,8)-.71)*8,0,1)*.8;f=fbm(N,6,3,4);ed=fbm(N,4,48,19)
    for i in range(K):
        for j in range(K):
            oy,ox=r.integers(0,N,2);src=np.roll(a,(oy,ox),(0,1))[:s,:s];k=r.uniform(.86,1.08);tint=hx(r.choice(['b3aea2','aba79d','b9b1a1','a5a39c','b0a899']))
            y,x=np.mgrid[0:s,0:s].astype(np.float32);e=ed[i*s:(i+1)*s,j*s:(j+1)*s];d=np.minimum(np.minimum(x,s-1-x),np.minimum(y,s-1-y))-3.2-np.clip(e-.52,0,1)*13;cr=np.minimum(x,s-1-x)+np.minimum(y,s-1-y)
            d=np.minimum(d,cr-9-10*e*(r.random()<.25));m=np.clip(d/1.6,0,1);bv=np.clip(d/7,0,1);I=(slice(i*s,(i+1)*s),slice(j*s,(j+1)*s))
            C[I]=tint*(k*(.50+.5*src))[...,None];H[I]=bv**.6*5+r.uniform(-.6,.6)+(x/s-.5)*r.uniform(-1.6,1.6)+(y/s-.5)*r.uniform(-1.6,1.6);J[I]=1-m
            if r.random()<.16: # prasknutá
                q=np.zeros((s,s),np.float32);px,py=r.uniform(0,s),0;P=[(px,py)];an=1.57+r.uniform(-.5,.5)
                while 0<=py<s and 0<=px<s:an+=r.normal(0,.22);px+=7*math.cos(an);py+=7*math.sin(an);P.append((px,py))
                cv2.polylines(q,[np.round(np.array(P)*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3);J[I]=np.maximum(J[I],q*.8);H[I]-=q*2.5
    C*=((.92+.16*fi)*(.86+.28*f)*(1-.32*pit))[...,None];moss=np.clip((fbm(N,5,5,40)-.47)*6,0,1);dirt=hx('3a342b')*(1-moss[...,None])+hx('3c4a22')*moss[...,None]
    Jw=np.clip(bl(J,5)*1.0,0,1)[...,None];C=C*(1-.42*Jw)+dirt*.42*Jw;C=C*(1-J[...,None]*.93)+dirt*(.75+.5*fi[...,None])*J[...,None]*.93
    H=H*(1-J)+J*(fi*2);H+=fi*1.1-pit*1.4;wr('u_pave',C,88);wr('u_pave_n',nrm(bl(H,.65),1.25),88);rgh('u_pave_r',.84+.12*J+.08*(f-.5))
if want('grass'):
    a=rd(A+'forrest_ground_03_2k_jpg/forrest_ground_03_diff_2k.jpg',N);r=np.random.default_rng(5);f=fbm(N,5,3,3);f2=fbm(N,5,6,8)
    c=a*np.array([.50,.80,.62])*.62;H=np.zeros((N,N),np.float32);pal=[hx(q) for q in('4d6a26','5c7a2e','6d8a38','7f9446','43601f','8d9a52','a09a5c')]
    lay=c.copy()
    for k in range(3): # steblá vo vrstvách
        n=15000;P=r.random((n,2))*N;ang=r.uniform(0,6.283,n);L=r.uniform(12,34,n);cl=r.choice(len(pal),n,p=[.2,.24,.2,.13,.13,.06,.04])
        for (x,y),an,l,ci in zip(P,ang,L,cl):
            dens=f[int(y)%N,int(x)%N]
            if dens<.36 and r.random()<.45:continue
            b=an+r.normal(0,.5);p1=(x+l*.5*math.cos(an),y+l*.5*math.sin(an));p2=(p1[0]+l*.5*math.cos(b),p1[1]+l*.5*math.sin(b));col=pal[ci]*(.55+.22*k)*r.uniform(.8,1.2)
            Q=np.array([(x,y),p1,p2])
            ox=[0]+([N] if min(x,p2[0])<8 else [])+([-N] if max(x,p2[0])>N-8 else []);oy=[0]+([N] if min(y,p2[1])<8 else [])+([-N] if max(y,p2[1])>N-8 else [])
            for u in ox:
                for v in oy:
                    q=np.round((Q+[u,v])*8).astype(np.int32);cv2.polylines(lay,[q+8],False,tuple(float(t)*.45 for t in col),2,cv2.LINE_AA,3);cv2.polylines(lay,[q],False,tuple(float(t) for t in col),2 if r.random()<.5 else 1,cv2.LINE_AA,3);cv2.polylines(H,[q],False,float(k+r.random()),2,cv2.LINE_AA,3)
    lay*=(.88+.24*f2)[...,None];wr('u_grass',lay*1.02,86);wr('u_grass_n',nrm(bl(H,.9),.85),84)
if want('plas'): # neutrálna omietka, farba sa dáva materiálom
    p=lum(rd(X+'wall.plaster-white__diff.jpg.png',N));p=hp(p,80);n0=rd(X+'wall.plaster-white__nor_gl.jpg.png',N)[...,:3];h,t=stones(N,24000,2.0,4.4,21);f=fbm(N,6,3,22);fi=fbm(N,3,256,23)
    H=bl(h*.8+fi*.8,.8);g=(.55+.45*p)*(.90+.14*np.clip(H,0,1))*(.90+.2*f)*(.98+.06*fi);c=hx('ece9e4')[None,None]*g[...,None];d=np.clip((fbm(N,6,4,25)-.60)*7,0,1)[...,None]*.18;c=c*(1-d)+hx('8a7f70')*d
    wr('u_plas',c,88);wr('u_plas_n',nadd(nrm(H,.62),n0),86)
if want('brick'):
    for n,o in(('brick-red','u_brk'),('brick-white','u_brw')):
        a=rd(X+f'wall.{n}__diff.jpg.png',N)[...,:3];nn=rd(X+f'wall.{n}__nor_gl.jpg.png',N)[...,:3];ar=rd(X+f'wall.{n}__arm.jpg.png',N)[...,:3];fi=fbm(N,3,256,33);f=fbm(N,6,3,34)
        a=a+(a-bl(a,1.6))*.9;a*=((.93+.14*fi)*(.84+.32*f)*(.72+.28*ar[...,2]/255))[...,None]
        if o=='u_brk':a*=np.array([.92,.86,.84])
        wr(o,a,87);wr(o+'_n',nadd(nn,nrm(bl(fi,.8),1.0)),86)
if want('roof'): # bobrovka/vlnitá škridla: 8 stĺpcov, 6 radov na 2 m
    r=np.random.default_rng(8);cx,cy=8,6;fi=fbm(N,3,200,44);f=fbm(N,6,4,45);H=np.zeros((N,N),np.float32);C=np.zeros((N,N,3),np.float32);ao=np.ones((N,N),np.float32)
    clay=lum(rd(X+'floor.concrete__diff.jpg.png',N));clay/=clay.mean();u=(xx*cx);v=(yy*cy)
    ro=np.floor(v).astype(int);vi=v-ro;co=np.floor(u).astype(int);ui=u-co
    prof=np.where(ui<.62,np.sin(np.clip(ui/.62,0,1)*np.pi)**.8*1.0,-.28*np.sin(np.clip((ui-.62)/.38,0,1)*np.pi)) # vlna: hrebeň a žliabok
    tv=r.random((cy,cx));tk=r.random((cy,cx));sk=r.uniform(-1,1,(cy,cx));edge=vi-.985+.016*np.cos(ui*np.pi*2)
    H=prof*15+vi*16+(sk[ro%cy,co%cx])*1.2;pal=np.stack([hx(q) for q in('8f4a34','a0573d','7d3f2e','b0684a','6f3a2e','94523c')]);C=pal[(tv[ro%cy,co%cx]*5.999).astype(int)]*(.80+.30*tk[ro%cy,co%cx])[...,None]
    C*=((.62+.38*clay)*(.88+.24*fi)*(.82+.36*f))[...,None];low=np.clip(1-(vi/.13),0,1);C*=(1-.62*low**1.5)[...,None];C*=(.80+.24*np.clip(prof,0,1)-.30*np.clip(-prof*3,0,1))[...,None]
    li=np.clip((fbm(N,6,9,47)-.62)*7,0,1)[...,None]*.42*(1-.3*np.clip(prof,0,1))[...,None];C=C*(1-li)+(hx('7d8068')*(.7+.6*fi[...,None]))*li;ms=np.clip((fbm(N,5,7,48)-.58)*8,0,1)*np.clip(low*2+np.clip(-prof*3,0,1),0,1);C=C*(1-.7*ms[...,None])+hx('3e4a24')*.7*ms[...,None]
    wr('u_roof',C[::-1] if 0 else C,88);hh=bl(H+fi*1.6,.9);gx=(np.roll(hh,-1,1)-np.roll(hh,1,1));gy=(np.roll(hh,-1,0)-np.roll(hh,1,0));gy=np.clip(gy,-9,3);n=np.dstack([-gx*.34,gy*.34,np.ones_like(hh)]);n/=np.linalg.norm(n,axis=2,keepdims=True);wr('u_roof_n',(n[...,::-1]*.5+.5)*255,88)
if want('wood'):
    b=rd(A+'brown_planks_04_2k_jpg/brown_planks_04_diff_2k.jpg',N)[...,:3];l=lum(b);l/=l.mean();wr('u_sid',np.repeat((np.clip(.35+.65*l,0,1.35)*196)[...,None],3,2)*np.array([.95,.985,1.]),88);wr('u_sid_n',rd(A+'brown_planks_04_2k_jpg/brown_planks_04_nor_2k.jpg',N)[...,:3],86)
    w=rd(A+'Wood027_2K-JPG/Wood027_2K_Color.jpg',N)[...,:3];w=np.rot90(w).copy();g=lum(w);g=hp(g,60)
    # biely odlupujúci sa náter (vlákno zvislo)
    fi=cv2.resize(fbm(N,4,64,52),(N,N));gr=bl(np.repeat(rng.random((1,N)).astype(np.float32),N,0)*.0+cv2.resize(rng.random((24,N)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC),.8)
    m=np.clip((.55*fbm(N,6,5,53)+.45*gr-.68)*16,0,1);e=np.clip(bl(m,2.0)-m*.6,0,1)
    pa=hx('e4e1d8')*((.88+.12*g)*(.93+.10*fi)*(.93+.12*fbm(N,5,3,54)))[...,None];wd=hx('8b8175')*(.45+.6*g*(.75+.5*gr))[...,None];c=pa*(1-m[...,None])+wd*m[...,None];c*=(1-.35*e)[...,None]
    wr('u_fen',c,87);wr('u_fen_n',nrm(bl((1-m)*2.6+g*2.2+gr*1.1,.7),1.0),86)
    # natreté drevo – neutrálne (dvere, rámy)
    c=np.repeat((226*(.90+.10*g)*(.95+.07*fi)*(.94+.1*fbm(N,5,3,57)))[...,None],3,2);wr('u_pnt',c,86);wr('u_pnt_n',nrm(bl(g*1.6+gr*.7,.8),.8),84)
    c=b=rd(A+'Wood027_2K-JPG/Wood027_2K_Color.jpg',N)[...,:3];wr('u_wod',np.rot90(c)*1.7+8,86);wr('u_wod_n',np.rot90(rd(A+'Wood027_2K-JPG/Wood027_2K_Normal.jpg',N)[...,:3]),84)
if want('bark'):
    a=rd(A+'bark_brown_02_2k_jpg/bark_brown_02_diff_2k.jpg',N)[...,:3];wr('u_bark',a*.92,86);wr('u_bark_n',rd(A+'bark_brown_02_2k_jpg/bark_brown_02_nor_2k.jpg',N)[...,:3],86)
if want('met'):
    fi=fbm(N,4,120,60);f=fbm(N,6,4,61);sc=np.clip((fbm(N,5,20,62)-.74)*10,0,1);c=np.repeat((222*(.94+.08*fi)*(.90+.2*f))[...,None],3,2);c=c*(1-.55*sc[...,None])+hx('6b4a34')*.55*sc[...,None];wr('u_met',cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA),86);wr('u_met_n',cv2.resize(nrm(bl(fi*2.4-sc*2,.9),.7),(512,512),interpolation=cv2.INTER_AREA),84)
if want('leaf'):
    from PIL import Image
    for n,o,sz in(('ash','u_lf1',1024),('oak','u_lf2',1024)):
        im=Image.open(f'/tmp/npx/ez/package/src/lib/assets/leaves/{n}_color.png').convert('RGBA');a=np.array(im);print(n,a.shape)
        m=(a[...,3]>90).astype(np.uint8);_,lab=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);py,px=np.where(m>0);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[py,px]]=a[py,px,:3];c=lut[lab]
        Image.fromarray(np.dstack([c,a[...,3]])).resize((sz,sz),Image.LANCZOS).save(O+o+'.webp',quality=84,alpha_quality=88,exact=True);print(o,os.path.getsize(O+o+'.webp')//1024,'kB')
