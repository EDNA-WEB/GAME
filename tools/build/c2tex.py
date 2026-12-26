# textúry kapitoly 2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,json,math,cv2
R=random.Random(7);rng=np.random.default_rng(7)
F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'}[b],s)
def sv(n,a,q=86):
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));im.save(f'web/a/{n}.jpg',quality=q);im.save(f'rt/{n}.jpg',quality=q)
def nm(h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(gx*gx+gy*gy+1);return np.dstack([(-gx/l*.5+.5)*255,(gy/l*.5+.5)*255,(1/l*.5+.5)*255])
def fbm(N,o=5,s=4):
    a=np.zeros((N,N),np.float32)
    for i in range(o):
        k=s*2**i;g=rng.random((k,k)).astype(np.float32);g=np.pad(g,1,mode='wrap');b=cv2.resize(g,(N+2*N//k,N+2*N//k),interpolation=cv2.INTER_CUBIC)[N//k:N//k+N,N//k:N//k+N];a+=b*.5**i
    return (a-a.min())/(a.max()-a.min())
# terazzo 2x2 m, 4 dosky
N=1024;a=np.ones((N,N,3),np.float32)*np.array([206,199,184]);a+=(fbm(N)[...,None]-.5)*16;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
for i in range(5200):
    x,y,r=R.random()*N,R.random()*N,R.choice([2,2,3,3,4,5,7]);c=R.choice([(120,112,100),(82,96,96),(176,116,86),(236,230,216),(236,230,216),(64,66,66),(150,140,122)]);p=[(x+r*math.cos(t)*R.uniform(.6,1.2),y+r*math.sin(t)*R.uniform(.6,1.2)) for t in np.linspace(0,5.4,6)];d.polygon(p,fill=c)
for k in(0,N//2):d.line((0,k,N,k),fill=(150,128,82),width=4);d.line((k,0,k,N),fill=(150,128,82),width=4)
a=np.asarray(im,np.float32);a*=(.90+.16*fbm(N,4,3))[...,None];sv('terr',a)
# obklad: 1.2 x 1.2 m, dlaždice 15 x 7.5 cm na väzbu
c=np.zeros((N,N,3),np.float32);h=np.ones((N,N),np.float32);th=N//16;tw=N//8
for j in range(16):
    for i in range(-1,9):
        x0=i*tw+(j%2)*tw//2;t=np.array([226,226,214])+rng.normal(0,5)+rng.normal(0,1.5,3)
        for xs in(x0,):
            a0,a1=max(0,xs),min(N,xs+tw);
            if a1>a0:c[j*th:(j+1)*th,a0:a1]=t
yy,xx=np.mgrid[0:N,0:N];ex=((xx+((yy//th)%2)*tw//2)%tw);ey=yy%th;e=np.minimum(np.minimum(ex,tw-ex),np.minimum(ey,th-ey)).astype(np.float32)
g=e<2.5;c[g]=(150,146,134);h=np.clip((e-1.5)/6,0,1);c*=(.93+.1*fbm(N,4,4))[...,None];sv('wtl',c);sv('wtl_n',nm(cv2.GaussianBlur(h,(0,0),1.2),2.2),84)
# laminát stola
N2=512;u=np.linspace(0,1,N2);w=fbm(N2,5,2);st=np.sin((np.mgrid[0:N2,0:N2][0]/N2*22+w*5)*6.28)*.5+.5;c=np.array([196,150,98])[None,None]*(.84+.22*st[...,None])*(.95+.1*rng.random((N2,1,1)));sv('lam',c)
# omietka suterén: špinavá, mokré fľaky, opadaná
f=fbm(N,6,3);g=fbm(N,5,5);c=np.ones((N,N,3),np.float32)*np.array([150,148,136]);c*=(.72+.5*f)[...,None];mk=np.clip((g-.60)*9,0,1)[...,None];c=c*(1-mk)+np.array([112,82,62])*(.7+.6*f[...,None])*mk;ed=np.exp(-((g-.60)/.012)**2)[...,None];c*=1-.45*ed;v=np.clip(np.linspace(-.6,1.3,N),0,1)[:,None,None];c*=1-.35*v*(.4+.8*g[...,None]);sv('grim',c);sv('grim_n',nm(cv2.GaussianBlur(1-mk[...,0]+.25*f,(0,0),1.4),3.),84)
# hrdza/potrubie
f=fbm(N2,6,4);g=fbm(N2,5,7);c=np.array([112,120,116])[None,None]*(.75+.4*f[...,None]);k=np.clip((g-.5)*7,0,1)[...,None];c=c*(1-k)+np.array([124,66,34])*(.6+.8*f[...,None])*k;sv('rust',c)
# brúsený nerez
s_=rng.normal(0,1,(N2,N2)).astype(np.float32);s_=cv2.blur(np.tile(s_,(1,3)),(121,1))[:,N2:2*N2];sv('brst',np.ones((N2,N2,3))*np.array([178,182,184])*(1+s_[...,None]*.55)*(.94+.1*fbm(N2,4,3)[...,None]))
# ---- atlas
N=2048;im=Image.new('RGB',(N,N),(230,226,214));d=ImageDraw.Draw(im);A={}
def slot(n,x,y,w,h):A[n]=[(x+2)/N,1-(y+h-2)/N,(x+w-2)/N,1-(y+2)/N];return x,y,w,h
def tx(x,y,s,f,c,a='mm'):d.text((x,y),s,font=f,fill=c,anchor=a)
for k,(n,t,p,s_) in enumerate((('mn1','BURGER','FRIES INCLUDED','LOOKS LIKE MEAT'),('mn2','SPAGHETTI','WITH RED SAUCE','PROBABLY TOMATO'),('mn3','STEW','CHEF\'S SECRET','DO NOT ASK'))):
    x,y,w,h=slot(n,k*512,0,512,384);d.rectangle((x,y,x+w,y+h),fill=(24,30,30));d.rectangle((x+12,y+12,x+w-12,y+h-12),outline=(214,160,60),width=5);tx(x+256,y+120,t,F(112),(255,206,84));tx(x+256,y+222,p,F(44),(238,234,220));tx(x+256,y+300,s_,F(34),(150,170,164))
x,y,w,h=slot('mural',0,384,2048,512)
for i in range(512):q=i/512;d.line((0,384+i,2048,384+i),fill=(int(24+190*q**2.2),int(58+100*q**1.6),int(92+30*q)))
R2=random.Random(4)
for i in range(150):q=R2.random()*2048;z=384+R2.random()*230;r=R2.choice([1,1,2,3]);d.ellipse((q-r,z-r,q+r,z+r),fill=(250,240,210))
for hh,cc in((300,(58,70,84)),(380,(40,52,60)),(440,(26,36,42))):
    p=[(0,896)]+[(q,384+hh+26*math.sin(q*.006+hh)+14*math.sin(q*.017+hh*2)) for q in range(0,2060,16)]+[(2048,896)];d.polygon(p,fill=cc)
d.ellipse((1640,440,1780,580),fill=(248,226,170));tx(1024,600,'BLACKWOOD',F(230),(250,240,214));tx(1024,765,'EAT. LEARN. SURVIVE.',F(64),(255,196,60))
def post(n,x,bg,L):
    x,y,w,h=slot(n,x,896,384,512);d.rectangle((x,y,x+w,y+h),fill=bg)
    for (yy,t,s_,c) in L:tx(x+192,y+yy,t,F(s_),c)
post('ps1',0,(196,62,44),[(90,'WASH',110,(255,240,214)),(210,'YOUR',110,(255,240,214)),(330,'HANDS',110,(255,214,90)),(450,'THEN WASH THEM AGAIN',34,(255,240,214))]);post('ps2',384,(44,92,96),[(110,'NO FOOD',84,(255,240,214)),(210,'FIGHTS',104,(255,206,84)),(340,'THE STEW',50,(255,240,214)),(400,'STAINS FOREVER',50,(255,240,214))]);post('ps3',768,(226,186,72),[(110,'ONE TRAY',84,(40,34,24)),(220,'PER PERSON',72,(40,34,24)),(360,'YES, KEVIN,',52,(150,40,30)),(420,'YOU TOO',72,(150,40,30))]);post('ps4',1152,(34,40,44),[(100,'P.E. RULES',72,(255,206,84)),(200,'1. RUN',56,(238,234,220)),(270,'2. SWEAT',56,(238,234,220)),(340,'3. SHOWER',56,(238,234,220)),(430,'RULE 3 IS NOT A JOKE',34,(230,110,80))])
x,y,w,h=slot('boil',1536,896,512,256);d.rectangle((x,y,x+w,y+h),fill=(214,178,50));[d.polygon([(x+i*64,y+h),(x+i*64+32,y+h),(x+i*64+64,y+h-40),(x+i*64+32,y+h-40)],fill=(24,22,18)) for i in range(8)];tx(x+256,y+80,'BOILER ROOM',F(84),(24,22,18));tx(x+256,y+160,'STAFF ONLY',F(56),(150,34,24))
x,y,w,h=slot('phot',1536,1152,256,256);d.rectangle((x,y,x+w,y+h),fill=(236,226,200));d.rectangle((x+16,y+16,x+240,y+200),fill=(120,150,170));d.rectangle((x+16,y+150,x+240,y+200),fill=(110,96,66));d.polygon([(x+128,y+36),(x+146,y+76),(x+146,y+160),(x+110,y+160),(x+110,y+76)],fill=(236,232,220));d.ellipse((x+60,y+92,x+88,y+122),fill=(222,180,150));d.rectangle((x+56,y+120,x+92,y+170),fill=(70,90,130));tx(x+128,y+226,'1971',F(34),(90,70,50))
x,y,w,h=slot('clk2',1792,1152,256,256);d.rectangle((x,y,x+w,y+h),fill=(200,196,184));d.ellipse((x+8,y+8,x+248,y+248),fill=(244,242,234),outline=(30,32,34),width=9)
for i in range(12):t=i*math.pi/6;d.line((x+128+92*math.sin(t),y+128-92*math.cos(t),x+128+108*math.sin(t),y+128-108*math.cos(t)),fill=(30,32,34),width=6)
for t,l,q in((.2,60,9),(2.9,88,6)):d.line((x+128,y+128,x+128+l*math.sin(t),y+128-l*math.cos(t)),fill=(30,32,34),width=q)
# jedlo zhora
def disc(n,x,y,f):
    x,y,w,h=slot(n,x,y,256,256);f(x,y)
def bun(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(196,124,54))
    for i in range(1500):a,b=R.random()*256,R.random()*256;d.point((x+a,y+b),fill=(178,104,42))
    for i in range(70):a,b=R.random()*240+8,R.random()*240+8;t=R.random()*3;d.line((x+a,y+b,x+a+9*math.cos(t),y+b+9*math.sin(t)),fill=(250,232,186),width=5)
def spag(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(214,170,84))
    for i in range(170):
        a,b,r,t=x+min(230,max(26,128+R.gauss(0,50))),y+min(230,max(26,128+R.gauss(0,50))),R.uniform(20,80),R.random()*360;c=R.choice([(240,206,122),(226,184,96),(250,220,142),(198,148,66)]);d.arc((max(x,a-r),max(y,b-r),min(x+255,a+r),min(y+255,b+r)),t,t+R.uniform(90,220),fill=c,width=6)
    for i in range(90):a,b,r=x+128+R.gauss(0,32),y+128+R.gauss(0,32),R.uniform(5,17);d.ellipse((a-r,b-r,a+r,b+r),fill=R.choice([(172,38,20),(196,54,26),(140,28,16)]))
    for i in range(14):a,b=x+128+R.gauss(0,34),y+128+R.gauss(0,34);d.ellipse((a-4,b-6,a+6,b+4),fill=(74,122,44))
def stew(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(112,62,28))
    for i in range(400):a,b,r=x+R.random()*256,y+R.random()*256,R.uniform(1,5);d.ellipse((a-r,b-r,a+r,b+r),fill=R.choice([(132,78,36),(150,92,42),(92,48,20)]))
    for i in range(26):a,b,r=x+20+R.random()*216,y+20+R.random()*216,R.uniform(10,22);c=R.choice([(204,102,34),(206,176,108),(84,44,24),(72,36,20),(96,128,58)]);d.rounded_rectangle((a-r,b-r*.8,a+r,b+r*.8),5,fill=c);d.arc((a-r,b-r*.8,a+r,b+r*.8),180,300,fill=tuple(min(255,q+46) for q in c),width=3)
def sala(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(74,112,40))
    for i in range(230):a,b,r=x+R.random()*256,y+R.random()*256,R.uniform(10,28);t=R.random()*360;c=R.choice([(104,152,54),(132,178,72),(84,130,44),(170,204,104)]);d.pieslice((a-r,b-r,a+r,b+r),t,t+130,fill=c)
    for i in range(16):a,b,r=x+R.random()*256,y+R.random()*256,R.uniform(9,15);d.ellipse((a-r,b-r,a+r,b+r),fill=(206,48,34));d.ellipse((a-r*.5,b-r*.5,a+r*.2,b+r*.2),fill=(236,96,74))
def frie(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(196,146,56))
    for i in range(130):a,b,t=x+R.random()*256,y+R.random()*256,R.random()*3.14;d.line((a-34*math.cos(t),b-34*math.sin(t),a+34*math.cos(t),b+34*math.sin(t)),fill=R.choice([(242,202,96),(228,180,72),(250,216,124),(204,150,54)]),width=11)
def mash(x,y):
    d.rectangle((x,y,x+256,y+256),fill=(238,220,164))
    for i in range(500):a,b,r=x+R.random()*256,y+R.random()*256,R.uniform(3,10);d.arc((a-r,b-r,a+r,b+r),0,R.random()*300,fill=R.choice([(250,236,190),(220,198,136)]),width=3)
for i,(n,f) in enumerate(dict(bun=bun,spag=spag,stew=stew,sala=sala,frie=frie,mash=mash).items()):disc(n,i*256,1408,f)
x,y,w,h=slot('test',1536,1408,256,384);d.rectangle((x,y,x+w,y+h),fill=(246,244,236));[d.line((x+14,y+60+i*22,x+242-R.random()*70,y+60+i*22),fill=(70,76,96),width=3) for i in range(13)];tx(x+128,y+30,'MATH TEST',F(30),(30,34,44))
x,y,w,h=slot('testf',1792,1408,256,384);im.paste(im.crop((1536,1408,1792,1792)),(1792,1408));d.ellipse((1830,1500,2020,1690),outline=(206,24,20),width=11);tx(1925,1594,'F-',F(130),(206,24,20))
x,y,w,h=slot('vend',0,1664,512,384);d.rectangle((x,y,x+w,y+h),fill=(150,34,30));tx(x+256,y+60,'CRUNCHO',F(76),(255,226,150))
d.rectangle((x+24,y+110,x+488,y+370),fill=(28,30,34))
for j in range(4):
    for i in range(8):d.rounded_rectangle((x+38+i*56,y+120+j*62,x+80+i*56,y+168+j*62),6,fill=R.choice([(224,170,50),(60,130,150),(200,70,50),(110,160,70),(230,226,210)]))
im=im.filter(ImageFilter.UnsharpMask(1.2,60,2));im.save('web/a/c2sg.jpg',quality=90);im.save('rt/c2sg.jpg',quality=90);json.dump(A,open('c2sg.json','w'));print('TEX OK')
