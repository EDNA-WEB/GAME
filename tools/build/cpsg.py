# tabule a obrázky kempu (atlas) + obloha
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,math,json,cv2
exec(open('cptex.py').read().split('# guľatina')[0])
F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'}[b],s)
W=2048;A=Image.new('RGB',(W,W),(90,70,50));U={};cur=[0,0,0]
log=Image.open('web/a/log.jpg')
def wood(w,h,b=1.1):
    a=np.asarray(log.resize((900,900)),np.float32);a=np.tile(a,(1+h//900,1+w//900,1))[:h,:w]*b;return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def put(n,im):
    w,h=im.size
    if cur[0]+w>W:cur[0]=0;cur[1]+=cur[2]+8;cur[2]=0
    assert cur[1]+h<=W,(n,cur);A.paste(im,(cur[0],cur[1]));x,y=cur[0],cur[1];U[n]=[(x+1.5)/W,1-(y+h-1.5)/W,(x+w-1.5)/W,1-(y+1.5)/W];cur[0]+=w+8;cur[2]=max(cur[2],h)
def ct(d,x,y,t,f,c):b=d.textbbox((0,0),t,font=f);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,fill=c)
def board(n,w,h,t,s,c=(240,226,190),sub=None,b=.95):
    im=wood(w,h,b);d=ImageDraw.Draw(im);d.rectangle((6,6,w-7,h-7),outline=(40,24,14),width=5);k=h*.5 if not sub else h*.40;ct(d,w/2+3,k+4,t,F(s),(26,15,8));ct(d,w/2,k,t,F(s),c)
    if sub:ct(d,w/2,h*.78,sub,F(int(s*.36)),c)
    put(n,im)
board('gate',1100,190,'CAMP BLACKPINE',122,sub='BUILDING CHARACTER SINCE 1961',b=1.05);board('lodge',420,120,'MAIN LODGE',70);board('office',300,100,'DIRECTOR',56)
for n,t in(('wolf','WOLVES'),('bear','BEARS'),('owl','OWLS'),('fox','FOXES'),('beav','BEAVERS'),('rat','RATS')):board(n,300,100,t,62)
board('inf',330,100,'INFIRMARY',56,(236,236,230));board('wash',330,100,'SHOWERS',60);board('craft',330,100,'CRAFT BARN',56);board('boat',330,100,'BOATHOUSE',56);board('arch',330,100,'ARCHERY',60)
for n,t in(('a1','LAKE'),('a2','CABINS'),('a3','LODGE'),('a4','ARCHERY'),('a5','HOME 214 km')):board(n,300,72,t,42,(244,214,120))
# mapa, rozvrh, pravidlá
im=Image.new('RGB',(420,420),(226,212,172));d=ImageDraw.Draw(im);d.rectangle((8,8,411,411),outline=(70,50,30),width=4);ct(d,210,36,'CAMP MAP',F(40),(70,40,24));d.ellipse((60,60,400,170),fill=(96,150,170),outline=(50,90,110),width=3);ct(d,230,112,'LAKE PINE',F(26),(230,240,240))
for x,y,t in((210,320,'LODGE'),(80,215,'WOLVES'),(80,255,'BEARS'),(80,295,'OWLS'),(345,215,'FOXES'),(345,255,'BEAVERS'),(345,295,'RATS'),(110,350,'OFFICE'),(320,350,'WC'),(215,225,'FIRE PIT')):d.rectangle((x-44,y-14,x+44,y+14),fill=(150,96,56),outline=(70,40,24),width=2);ct(d,x,y,t,F(17),(246,232,200))
for _ in range(90):
    x,y=R.uniform(16,404),R.choice([R.uniform(376,404),R.uniform(180,404)]);
    if 130<x<290 and y<370 or 30<x<130 or 295<x<395:continue
    d.polygon([(x-5,y+6),(x+5,y+6),(x,y-9)],fill=(66,100,56))
put('map',im)
def sheet(n,w,h,t,L,c=(244,238,222),h1=(150,34,24),s=24,tx=(40,36,32)):
    im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im);ct(d,w/2,36,t,F(42),h1)
    for i,l in enumerate(L):d.text((22,78+i*(s+13)),l,font=F(s),fill=tx)
    put(n,im)
sheet('sched',330,420,'DAILY PLAN',['06:00  WAKE UP. NOW.','06:15  COLD SHOWER','07:00  PORRIDGE','08:00  RUN AROUND LAKE','10:00  ARCHERY','12:00  PORRIDGE AGAIN','14:00  CANOES','18:00  WHAT IS LEFT','20:00  CAMPFIRE','22:00  SILENCE!'],s=20)
sheet('rules',330,420,'CAMP RULES',['1. No phones.','2. No running on dock.','3. No food in cabins.','   (Bears.)','4. No crying after 22:00.','5. No rockets.','   Not even small ones.','6. The lake is not','   that deep.'],s=25,c=(236,214,120),h1=(40,30,20))
sheet('menu',330,300,'TODAY',['Porridge','Porridge with raisin','Beans (surprise)','Yesterday\'s beans'],c=(42,58,48),h1=(240,220,150),s=28,tx=(232,232,222));
im=Image.new('RGB',(300,400),(240,240,234));d=ImageDraw.Draw(im);d.rectangle((0,0,300,70),fill=(40,120,90));ct(d,150,36,'TICKS',F(48),(255,255,255));d.ellipse((90,130,210,280),fill=(90,40,30))
for k in range(4):
    for sg in(-1,1):d.line((150+sg*50,160+k*28,150+sg*100,140+k*36),fill=(60,26,20),width=8)
d.ellipse((128,102,172,146),fill=(60,26,20));ct(d,150,330,'CHECK EVERYWHERE.',F(26),(40,40,40));ct(d,150,364,'YES, THERE TOO.',F(26),(170,40,30));put('tick',im)
im=Image.new('RGB',(300,400),(236,226,200));d=ImageDraw.Draw(im);ct(d,150,34,'KNOTS',F(44),(60,40,30))
for i,(x,y) in enumerate(((80,120),(220,120),(80,240),(220,240))):
    p=[(x+46*math.sin(t*(2+i%2))*1.,y+36*math.sin(t*(3-i%2)+i)) for t in np.linspace(0,6.28,90)];d.line(p,fill=(120,84,44),width=9);d.line(p,fill=(196,156,92),width=5)
for i,t in enumerate(('WORKS','WORKS','MAYBE','NO')):ct(d,(80,220)[i%2],(172,292)[i//2],t,F(20),(60,40,30))
ct(d,150,350,'IF IN DOUBT, TIE MORE',F(26),(150,40,30));put('knot',im)
N=360;im=Image.new('RGB',(N,N),(214,190,140));d=ImageDraw.Draw(im)
for r,c in((172,(238,236,228)),(138,(34,34,36)),(104,(56,110,170)),(70,(190,44,36)),(36,(236,200,60))):d.ellipse((N/2-r,N/2-r,N/2+r,N/2+r),fill=c,outline=(30,30,30),width=2)
for _ in range(26):x,y=R.gauss(N/2,60),R.gauss(N/2,60);d.ellipse((x-3,y-3,x+3,y+3),fill=(40,28,20))
put('targ',im)
for k,(n,c) in enumerate((('ph1',(150,130,96)),('ph2',(120,130,110)),('ph3',(150,120,100)))): # skupinové fotky
    im=Image.new('RGB',(300,220),tuple(int(q*1.3) for q in c));d=ImageDraw.Draw(im);d.rectangle((0,0,300,90),fill=tuple(int(q*1.5) for q in c))
    for i in range(12):x=i*27+R.uniform(-6,6);d.polygon([(x-16,110),(x+16,110),(x,18+R.uniform(0,20))],fill=tuple(int(q*.5) for q in c))
    for row in range(3):
        for i in range(9):x,y=30+i*30+(row%2)*8,110+row*30;s=tuple(int(q*R.uniform(.35,.9)) for q in c);d.rectangle((x-11,y+10,x+11,y+60),fill=s);d.ellipse((x-8,y-8,x+8,y+10),fill=tuple(int(q*1.45) for q in c))
    d.rectangle((0,196,300,220),fill=(236,228,206));ct(d,150,207,'SUMMER '+('1974','1988','2003')[k],F(18),(50,40,30));put(n,im.filter(ImageFilter.GaussianBlur(.6)))
im=Image.new('RGB',(400,250),(34,74,52));d=ImageDraw.Draw(im);d.rectangle((10,10,389,239),outline=(226,196,110),width=5);[d.polygon([(200+o-34,150),(200+o+34,150),(200+o,70)],fill=(226,196,110)) or d.polygon([(200+o-42,186),(200+o+42,186),(200+o,104)],fill=(226,196,110)) for o in(-92,0,92)];ct(d,200,214,'BLACKPINE',F(34),(240,226,180));put('flag',im)
im=Image.new('RGB',(420,300),(210,224,226));d=ImageDraw.Draw(im);d.rectangle((0,150,420,300),fill=(84,130,150))
for i in range(30):x=i*15;d.polygon([(x-14,156),(x+14,156),(x,90+R.uniform(0,40))],fill=(56,84,60))
d.polygon([(150,220),(270,220),(256,240),(164,240)],fill=(170,60,40));put('pain',im)
ex=Image.new('RGB',(220,300),(244,244,240));d=ImageDraw.Draw(ex)
for i,(t,s) in enumerate((('E',80),('R A',54),('T S Z',38),('Z E R O',28),('G O H O M E',20))):ct(d,110,(50,120,176,222,260)[i],t,F(s),(24,24,24))
put('eyec',ex)
A.save('web/a/cpsg.jpg',quality=90);A.save('rt/cpsg.jpg',quality=92);json.dump(U,open('cpsg.json','w'));print(cur,list(U))
# obloha: pás 360°, deň a noc; horizont v 38 % výšky
W,H=4096,1024
def ridge(b,a,s):
    x=np.zeros(W)
    for k in range(1,14):x+=np.sin(np.arange(W)/W*6.28318*k*s+rng.random()*6.28)*rng.random()/k**1.05
    return b+a*x
cl=np.clip((fbm(H,6,3,W)-.50)*2.6,0,1);v=np.linspace(1,0,H)[:,None]
for nt in(0,1):
    top,bot=((104,150,205),(222,230,228)) if not nt else((9,14,30),(30,42,66));t=np.clip((v-.30)/.7,0,1)**.7;a=(np.array(bot)*(1-t[...,None])+np.array(top)*t[...,None]).astype(np.float32)*np.ones((H,W,1),np.float32)
    fade=np.clip((v-.36)*5,0,1)*(1-.25*t);cc=np.array((250,248,242) if not nt else(44,54,76));a=a*(1-(cl*fade*(.85 if not nt else .55))[...,None])+cc*(cl*fade*(.85 if not nt else .55))[...,None]
    if nt:
        for _ in range(5200):x,y=rng.integers(0,W),int(rng.random()**1.3*H*.60);b=rng.random()**3*230+80;a[y,x]=np.maximum(a[y,x],b*(1-.8*cl[y,x]));
        mx,my=2900,190;yy,xx=np.mgrid[0:H,0:W];q=np.hypot(xx-mx,yy-my);a+=np.clip(1-q/300,0,1)[...,None]**2*np.array([46,54,70]);a=np.where((q<34)[...,None],np.array([236,238,228])*(1-.12*fbm(H,4,12,W))[...,None],a)
    y=np.arange(H)[:,None]
    for k,(b,am,s,c,tr) in enumerate(((.395,.035,1,(128,152,166),0),(.372,.024,2,(92,118,112),1),(.352,.014,3,(58,82,62),1),(.335,.006,4,(36,56,38),2))):
        r=ridge(b,am,s)
        if tr:
            sw=(14,7)[tr-1];ph=np.zeros(W);x=0
            while x<W:w=int(rng.integers(sw,sw*3));h=(.006 if tr==1 else .034)*rng.uniform(.45,1.2);X=np.arange(x,min(W,x+w));ph[X]=h*(1-np.abs((X-x)/w*2-1))**.75;x+=max(3,int(w*.55)) if 0 else w
            r=r+ph+np.roll(ph,sw)*.0
            r=np.maximum(r,np.roll(r,sw*3//2)-.001*0) if tr==2 else r
        m=(y>(1-r)*H);col=np.array(c,np.float32)*(1 if not nt else .16)*(.86+.28*fbm(H,5,10,W))[...,None];a=np.where(m[...,None],col,a)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7));im.save('web/a/cpsky'+('n' if nt else '')+'.jpg',quality=90)
