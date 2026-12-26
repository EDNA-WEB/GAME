exec(open('rtex.py').read().split("# floor: oak planks")[0])
import cv2
from PIL import ImageDraw,ImageFont
r=np.random.default_rng(8);H=W=1024;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
FN=[f for f in __import__('glob').glob('/usr/share/fonts/**/*.ttf',recursive=True)]
fb=next((f for f in FN if 'DejaVuSans-Bold.ttf' in f),FN[0]);fr=next((f for f in FN if f.endswith('DejaVuSans.ttf')),FN[0]);F=lambda s,b=1:ImageFont.truetype(fb if b else fr,s)
# asfalt 2.5 m
h=r.random((H,W)).astype(np.float32);h=cv2.GaussianBlur(np.pad(h,8,'wrap'),(0,0),1.3)[8:-8,8:-8];h=(h-h.mean())/h.std();f=fbm(H,W,4,4,5,3);v=.27+.045*h+.10*(f-.5);c=np.repeat(v[...,None],3,2)*np.array((1.,1.,1.03))*255
pts=[(0,300)]
for i in range(26):pts.append((pts[-1][0]+40,300+80*np.sin(i*.24)*np.sin(i*1.7+.4)*(1 if 0<i<25 else 0)))
save('asph.jpg',np.clip(c,0,255),84);save('asph_n.jpg',nm(h*.8,1.),80)
# betón 2 m
f=fbm(H,W,3,3,6,12);g=fbm(H,W,40,40,3,13);v=.60+.16*(f-.5)+.07*(g-.5);c=v[...,None]*np.array((1.,.985,.95))*255
for _ in range(420):cv2.circle(c,(int(r.integers(0,W)),int(r.integers(0,H))),int(r.integers(1,4)),tuple(float(q) for q in np.array((98,96,92))*r.uniform(.8,1.2)),-1,cv2.LINE_AA)
save('concr.jpg',np.clip(c,0,255),84);save('concr_n.jpg',nm(f*14+g*5,1.),80)
# tehla 1.92 x 1.28 m
bw,bh=128,64;row=(yy//bh).astype(int);x2=(xx+64*(row%2))%W;ci=(x2//bw).astype(int);e=np.minimum(np.minimum(x2%bw,bw-x2%bw),np.minimum(yy%bh,bh-yy%bh));m=np.clip((e-4)/3,0,1);k=r.uniform(.72,1.12,(16,8))[row,ci];t=fbm(H,W,50,50,3,5);c=np.array((158,88,66))[None,None]*(k*(.8+.4*t))[...,None]*m[...,None]+np.array((176,168,154))*(1-m)[...,None]*(.85+.3*t)[...,None];save('brick.jpg',np.clip(c,0,255),84);save('brick_n.jpg',nm(np.clip(e/8,0,1)*7+t*3,1.),80)
# detailná textúra: R tkanina, G škvrny/omietka, B drevené/brúsené vlákna
n=512;Y,X=np.mgrid[0:n,0:n].astype(np.float32);wv=np.where(((X//8)+(Y//8))%2==0,np.sin((Y%8)/8*np.pi),np.sin((X%8)/8*np.pi))*.75+.25*fbm(n,n,60,60,3,21);sp=fbm(n,n,6,6,6,22)*.6+.4*fbm(n,n,70,70,2,23);gr=.6*fbm(n,n,3,120,3,24)+.4*fbm(n,n,2,30,4,25)
N=lambda a:np.clip((a-a.mean())/a.std()*42+128,0,255);Image.fromarray(np.dstack([N(wv),N(sp),N(gr)]).astype(np.uint8)).save('web/a/det.jpg',quality=88)
# periodická tabuľka (skutočné značky)
EL="H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split()
def pos(z):
    if z==1:return 0,0
    if z==2:return 17,0
    for p,(a,b) in enumerate(((3,10),(11,18)),1):
        if a<=z<=b:k=z-a;return (k if k<2 else k+10),p
    for p,(a,b) in enumerate(((19,36),(37,54)),3):
        if a<=z<=b:return z-a,p
    for p,a in ((5,55),(6,87)):
        if a<=z<=a+31:
            k=z-a
            if k<2:return k,p
            if k<17:return k-2+3-1+.0,p+2.6
            return k-14,p
im=Image.new('RGB',(1536,1024),(238,234,222));d=ImageDraw.Draw(im);d.text((768,52),'PERIODIC TABLE OF ELEMENTS',font=F(50),fill=(36,42,50),anchor='mm')
CO={'H':(214,120,90),'g':(150,180,206),'m':(222,184,112),'x':(134,178,140),'n':(196,150,186)}
for z,e in enumerate(EL,1):
    x,y=pos(z);X0,Y0=48+x*80,112+y*84;g='H' if z==1 else 'g' if x==17 and y<7 else 'n' if y>7 else 'x' if x>=12 else 'm';d.rectangle((X0,Y0,X0+76,Y0+80),fill=CO[g],outline=(60,60,60));d.text((X0+6,Y0+4),str(z),font=F(17,0),fill=(30,30,30));d.text((X0+38,Y0+48),e,font=F(33),fill=(24,28,34),anchor='mm')
im.save('rt/ptab.jpg',quality=88);im.save('web/a/ptab.jpg',quality=84)
# tabuľa
im=Image.new('RGB',(1024,640),(38,62,52));a=np.array(im).astype(np.float32)*(1+.25*(fbm(640,1024,5,8,5,31)-.5))[...,None];im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);w=(226,230,220)
d.text((60,40),'Δv = vₑ · ln(m₀ / m₁)',font=F(58,0),fill=w);d.text((60,140),'NaHCO₃ + CH₃COOH →',font=F(44,0),fill=(240,214,130));d.text((60,200),'→ CO₂↑ + H₂O + CH₃COONa',font=F(44,0),fill=(240,214,130))
P=[(760,560),(760,360),(790,300),(820,360),(820,560)];d.line(P+[P[0]],fill=w,width=5);d.line([(760,500),(720,570),(760,560)],fill=w,width=5);d.line([(820,500),(860,570),(820,560)],fill=w,width=5);d.ellipse((776,390,804,418),outline=w,width=4)
for i in range(5):d.line([(770+i*10,570),(764+i*13,600+10*(i%2))],fill=(240,170,90),width=4)
d.line([(900,560),(900,300)],fill=w,width=3);d.text((915,410),'42 cm',font=F(30,0),fill=w);d.text((60,330),'1. goggles!',font=F(38,0),fill=w);d.text((60,390),'2. vinegar + soda = CO₂',font=F(38,0),fill=w);d.text((60,450),'3. cork → launch',font=F(38,0),fill=w);im.save('rt/chalk.jpg',quality=88);im.save('web/a/chalk.jpg',quality=84)
# nápis obchodu
im=Image.new('RGB',(1024,160),(170,46,36));d=ImageDraw.Draw(im);d.text((512,80),"EVA'S GROCERY",font=F(84),fill=(250,240,214),anchor='mm');im.save('rt/shop.jpg',quality=88);im.save('web/a/shop.jpg',quality=86)
# nočná obloha s hviezdami a mesiacom
H2,W2=640,2560;el=(1-(np.arange(H2)+.5)/H2)*70-8;k=np.clip(el/50,0,1)[:,None,None];s=np.array((34,44,66))*(1-k)+np.array((9,13,28))*k;s=np.repeat(s,W2,1).astype(np.float32);cl=np.clip((fbm(H2,W2,5,12,5,61)-.55)*2.7,0,1);
for _ in range(1500):
    x,y=int(r.integers(0,W2)),int(r.integers(0,int(H2*.86)));b=r.random()**5*235+40;s[y,x]=np.maximum(s[y,x],b*(.6+.4*np.array((1,.97,.92))));
    if b>170:s[y,(x+1)%W2]=s[y+1,x]=b*.5
s=s*(1-.8*cl[...,None])+np.array((30,38,56))*.8*cl[...,None];mk=np.zeros((H2,W2),np.uint8);cv2.circle(mk,(900,170),17,255,-1,cv2.LINE_AA);gl=cv2.GaussianBlur(mk.astype(np.float32),(0,0),34)*2.2;s+=gl[...,None]*np.array((.5,.56,.7));s=np.where((mk>40)[...,None],np.array((250,246,228)),s)
sk=np.array(Image.open('rt/sky.jpg')).astype(np.float32);q=(sk[...,1]>sk[...,2]+4)&(el[:,None]<9);s=np.where(q[...,None],sk*np.array((.055,.07,.11)),s);Image.fromarray(np.clip(s,0,255).astype(np.uint8)).resize((2048,512),Image.LANCZOS).save('web/a/skyn.jpg',quality=86)
for n,m in(('asph',768),('asph_n',512),('concr',768),('concr_n',512),('brick',768),('brick_n',512)):Image.open(f'rt/{n}.jpg').resize((m,m),Image.LANCZOS).save(f'web/a/{n}.jpg',quality=82)
