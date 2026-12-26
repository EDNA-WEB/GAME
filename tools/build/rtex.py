import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
R=np.random.default_rng(11);O='rt/'
def save(n,a,q=88):Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n,quality=q)
def fbm(h,w,fy,fx,oc=4,seed=0):
    r=np.random.default_rng(seed);t=np.zeros((h,w),np.float32);a=1;s=0
    for o in range(oc):
        gy,gx=max(2,int(fy*2**o)),max(2,int(fx*2**o));g=r.random((gy,gx)).astype(np.float32);g=np.pad(g,((2,2),(2,2)),'wrap')
        yy=(np.arange(h)+.5)/h*gy+1.5;xx=(np.arange(w)+.5)/w*gx+1.5
        mx,my=np.meshgrid(xx.astype(np.float32),yy.astype(np.float32));t+=a*cv2.remap(g,mx,my,cv2.INTER_CUBIC);s+=a;a*=.5
    return t/s
def nm(h,s):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*s;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*s
    n=np.stack([-gx,gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return (n*.5+.5)*255
def wood(h,w,seed,c1,c2,rings=9,vert=False):
    # grain along x
    warp=fbm(h,w,3,1.5,3,seed)*.9+fbm(h,w,8,2,2,seed+1)*.12
    y=np.linspace(0,1,h)[:,None]
    v=(y*1.0+warp*.42)*rings;g=np.abs((v%1)-.5)*2;g=g**1.6
    fine=fbm(h,w,h/5,5,2,seed+2);po=fbm(h,w,h/3,14,1,seed+3)
    t=np.clip(.42*g+.42*fine+.22*fbm(h,w,3,2,2,seed+4),0,1)
    col=np.array(c1,np.float32)*(1-t[...,None])+np.array(c2,np.float32)*t[...,None]
    pore=np.clip((po-.62)*4,0,1);col*=(1-.12*pore)[...,None]
    return col,g*.25+fine*.5-pore*.6
# floor: oak planks 2.4m x 1.44m tile, plank width .12 (12 rows), len 1.2
H,W=1536,2560;col=np.zeros((H,W,3),np.float32);hh=np.zeros((H,W),np.float32);ro=np.zeros((H,W),np.float32)
ph=H//12
for r in range(12):
    off=int(R.integers(0,W));cuts=sorted([(off+k*W//2+int(R.integers(-150,150)))%W for k in range(2)]);segs=[(cuts[0],cuts[1]),(cuts[1],cuts[0]+W)]
    for a,b in segs:
        L=b-a;c,h=wood(ph,L,int(R.integers(1e6)),(176,134,92),(128,88,54),R.uniform(1.2,3));k=R.uniform(.84,1.10);c=c*k*np.array([1,R.uniform(.97,1.02),R.uniform(.92,1.03)])
        e=np.minimum(np.minimum(np.arange(ph),ph-1-np.arange(ph))[:,None],np.minimum(np.arange(L),L-1-np.arange(L))[None])
        g=np.clip(e/3.0,0,1);c*=(.35+.65*g)[...,None];h=h*.35+g*2.2
        ix=(np.arange(L)+a)%W;col[r*ph:(r+1)*ph,ix]=c;hh[r*ph:(r+1)*ph,ix]=h
save('floor.jpg',col,86);save('floor_n.jpg',nm(hh,1.0),84)
rr=.42+.22*fbm(H,W,8,12,4,5)+.10*(1-np.clip(hh/2.2,0,1));save('floor_r.jpg',np.dstack([rr*0+1,rr,rr*0])*255,80)
c,h=wood(768,1536,77,(214,178,132),(176,132,86),4);save('birch.jpg',c,86);save('birch_n.jpg',nm(h,.7),82)
c,h=wood(512,1024,78,(150,104,66),(104,66,38),4);save('walnut.jpg',c,86)
# plaster
h=fbm(1024,1024,90,90,3,9)*1+fbm(1024,1024,12,12,3,8)*2;save('plaster_n.jpg',nm(h,1.5),80)
# fabric: bed linen (duvet) small stripes+stars; weave normal
def weave(N,p,s,fold=0,seed=3):
    y,x=np.mgrid[0:N,0:N];w=np.sin(x*2*math.pi/p)*np.cos(y*2*math.pi/p);h=w*.5+fbm(N,N,N/6,N/6,1,seed)*.6
    if fold:h=h+fbm(N,N,9,7,4,seed+1)*fold
    return nm(h,s)
save('linen_n.jpg',weave(1024,6,.55,9),84)
N=1536;d=np.ones((N,N,3),np.float32)*np.array([223,220,210]);im=Image.fromarray(d.astype(np.uint8));dr=ImageDraw.Draw(im)
for i in range(420):
    x,y=R.uniform(0,N),R.uniform(0,N);k=R.random();c=[(92,116,150),(70,92,128),(196,150,84),(170,180,190)][int(R.integers(4))]
    if k<.12:
        r=R.uniform(20,34);dr.ellipse((x-r,y-r,x+r,y+r),fill=c);dr.arc((x-r*1.8,y-r*.5,x+r*1.8,y+r*.5),-20,200,fill=(120,130,145),width=4)
    elif k<.45:
        r=R.uniform(7,14);dr.polygon([(x+r*(1 if j%2==0 else .42)*math.sin(j*math.pi/5),y-r*(1 if j%2==0 else .42)*math.cos(j*math.pi/5)) for j in range(10)],fill=c)
    else:
        r=R.uniform(2,4.5);dr.ellipse((x-r,y-r,x+r,y+r),fill=c)
d=np.array(im).astype(np.float32);d=cv2.GaussianBlur(d,(0,0),1.1)*(.95+.1*fbm(N,N,N/5,N/5,1,4))[...,None];save('duvet.jpg',d,87)
# quilt normal
y,x=np.mgrid[0:N,0:N]/N;q=np.abs(np.sin(x*math.pi*5))**.5*np.abs(np.sin(y*math.pi*6))**.5;h=q*26+fbm(N,N,16,14,4,22)*16+fbm(N,N,60,50,3,23)*3+np.sin(x*N)*np.sin(y*N)*.3;save('duvet_n.jpg',nm(h,.9),86)
# rug (round) polar
N=1024;y,x=np.mgrid[0:N,0:N];rx,ry=(x-N/2)/(N/2),(y-N/2)/(N/2);r=np.hypot(rx,ry);c=np.ones((N,N,3),np.float32)*np.array([58,74,104])
for a,b,cc in[(.93,1.1,(196,190,176)),(.60,.63,(196,190,176)),(.30,.32,(196,190,176))]:c[(r>a)&(r<b)]=cc
def disc(px,py,rr,cc):c[((rx-px)**2+(ry-py)**2)<rr*rr]=cc
disc(0,0,.15,(214,158,74));disc(.31*math.cos(1),.31*math.sin(1),.055,(172,110,84));disc(.615*math.cos(3.6),.615*math.sin(3.6),.085,(112,148,158));disc(.615*math.cos(.2),.615*math.sin(.2),.05,(180,130,100))
sh=fbm(N,N,N/3,N/3,2,31);c*=(.72+.5*sh)[...,None];save('rug.jpg',c,86);save('rug_n.jpg',nm(sh*4+fbm(N,N,60,60,2,32)*3,1.2),84)
F=lambda s,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def rocket(d,cx,by,h,w,kind,ln,fill=None,lw=3):
    # simple technical elevation; base y=by, height h, width w
    t=by-h;f=fill
    L=lambda p:d.line(p,fill=ln,width=lw)
    n=[(cx+w/2*math.sin(k/14*math.pi/2)**.75,t+h*(.17 if kind!='big' else .12)*(k/14)) for k in range(15)]
    pts=[(2*cx-a,b) for a,b in n[::-1]]+n+[(cx+w/2,by),(cx-w/2,by)]
    d.polygon(pts,fill=f,outline=ln);L(pts+[pts[0]])
    if kind=='model':
        for s in 1,-1:
            q=[(cx+s*w/2,by-h*.2),(cx+s*w*1.5,by-h*.06),(cx+s*w*1.5,by+h*.03),(cx+s*w/2,by-h*.01)];d.polygon(q,fill=f,outline=ln);L(q)
        L([(cx-w/2,t+h*.17),(cx+w/2,t+h*.17)])
    if kind in('mid','big'):
        for z in(.17,.42,.47,.8) if kind=='mid' else(.12,.41,.435,.7):L([(cx-w/2,t+h*z),(cx+w/2,t+h*z)])
        for s in 1,-1:
            z0=.93 if kind=='mid' else .33;q=[(cx+s*w/2,t+h*(z0-.06)),(cx+s*w*(.85 if kind=='mid' else .82),t+h*(z0+.05)),(cx+s*w*(.85 if kind=='mid' else .82),t+h*(z0+.08)),(cx+s*w/2,t+h*(z0+.08))];d.polygon(q,fill=f,outline=ln);L(q)
            if kind=='big':q=[(cx+s*w/2,t+h*.10),(cx+s*w*.75,t+h*.135),(cx+s*w*.75,t+h*.155),(cx+s*w/2,t+h*.155)];d.polygon(q,fill=f,outline=ln);L(q)
    for k in range(-1,2):
        x=cx+k*w*.28;L([(x-w*.08,by),(x-w*.12,by+w*.16),(x+w*.12,by+w*.16),(x+w*.08,by)])
# blueprint for desk
W,H=1400,1000;im=Image.new('RGB',(W,H),(38,78,132));d=ImageDraw.Draw(im);ln=(222,232,244)
for i in range(0,W,28):d.line((i,0,i,H),fill=(52,93,148) if i%140 else (70,112,168),width=1)
for i in range(0,H,28):d.line((0,i,W,i),fill=(52,93,148) if i%140 else (70,112,168),width=1)
d.rectangle((24,24,W-24,H-24),outline=ln,width=4)
r=Image.new('RGBA',(1000,700),(0,0,0,0));rd=ImageDraw.Draw(r);rocket(rd,350,640,560,74,'model',ln,None,4);r=r.rotate(90,expand=True);im.paste(r,(210,60),r)
d.text((70,60),'MODEL 01',font=F(66,True),fill=ln);d.text((72,142),'paper rocket  1 : 1',font=F(32),fill=ln)
for a,b,t in[((330,700),(890,700),'dĺžka 420 mm'),((330,770),(425,770),'špička 70')]:
    d.line((*a,*b),fill=ln,width=3)
    for p in(a,b):d.line((p[0],p[1]-16,p[0],p[1]+16),fill=ln,width=3)
    d.text(((a[0]+b[0])/2-90,a[1]+10),t,font=F(28),fill=ln)
for i,t in enumerate(['1  body – cardboard tube Ø 40','2  nose cone – balsa','3  fins – 3 pcs','4  parachute Ø 300']):d.text((70,815+i*36),t,font=F(26),fill=ln)
for k in range(3):
    x=960+k*130;d.polygon([(x,900),(x,760),(x+90,820),(x+90,915)],outline=ln);d.line([(x,900),(x,760),(x+90,820),(x+90,915),(x,900)],fill=ln,width=4)
a=np.array(im).astype(np.float32)*(.9+.2*fbm(H,W,4,5,4,41))[...,None];a[:, W//2-2:W//2+1]*=.86;a[H//2-2:H//2+1]*=.86;save('blueprint.jpg',a,88)
# poster: evolution of rockets
W,H=900,1270;im=Image.new('RGB',(W,H),(226,219,203));d=ImageDraw.Draw(im);ink=(34,46,66)
d.rectangle((0,0,W,215),fill=(176,72,50));d.text((52,46),'OD MODELU',font=F(74,True),fill=(240,233,216));d.text((52,128),'PO OBRIE RAKETY',font=F(48,True),fill=(240,233,216))
for x,h,w,k,f,t in[(110,70,13,'model',(200,90,60),'0,4 m'),(260,250,34,'mid',(206,206,200),'25 m'),(450,560,56,'mid',(222,222,216),'70 m'),(690,860,84,'big',(176,182,188),'120 m')]:
    rocket(d,x,1130,h,w,k,ink,f,3);d.text((x-34,1165),t,font=F(24,True),fill=ink)
d.line((40,1148,W-40,1148),fill=ink,width=4);a=np.array(im).astype(np.float32)*(.95+.1*fbm(H,W,5,4,4,43))[...,None];save('poster1.jpg',a,88)
# poster 2: moon
W,H=900,900;y,x=np.mgrid[0:H,0:W];rx,ry=(x-450)/330,(y-430)/330;r2=rx*rx+ry*ry;z=np.sqrt(np.clip(1-r2,0,1));m=r2<1
lx=np.clip(rx*-.55+ry*-.35+z*.76,0,1)
hgt=fbm(H,W,5,5,6,51);cr=np.zeros((H,W),np.float32)
for i in range(420):
    a,b=R.uniform(-1,1,2);s=.012+.09*R.random()**5
    if a*a+b*b>.95:continue
    q=np.hypot((rx-a)/max(.25,math.sqrt(1-a*a-b*b)) if abs(a)>abs(b) else rx-a,ry-b)/s;cr+=np.where(q<1,-(1-q*q)*.6,np.where(q<1.35,.35*(1.35-q)/.35,0))*min(1,s*22)
g=cv2.Sobel(cr+hgt*2,cv2.CV_32F,1,1,ksize=3)
v=(.62+.45*(hgt-.5)*2.2-.32*(fbm(H,W,3,3,3,52)>.53)*fbm(H,W,3,3,3,53)+cr*.10+g*.5)*lx**.8
c=np.ones((H,W,3),np.float32)*np.array([15,18,26]);c[m]=(np.clip(v,0,1)[...,None]*np.array([226,222,212]))[m]
st=R.random((H,W))>.9992;c[st&~m]=200;im=Image.fromarray(np.clip(c,0,255).astype(np.uint8));ImageDraw.Draw(im).text((330,810),'M E S I A C',font=F(38),fill=(214,210,200));im.save(O+'poster2.jpg',quality=88)
# cutting mat
W,H=900,600;im=Image.new('RGB',(W,H),(38,92,74));d=ImageDraw.Draw(im)
for i in range(30,W-29,28):d.line((i,30,i,H-30),fill=(96,146,120),width=2 if (i-30)%140==0 else 1)
for i in range(30,H-29,27):d.line((30,i,W-30,i),fill=(96,146,120),width=1)
for i in range(60):
    x,y=R.uniform(80,W-80),R.uniform(60,H-60);a=R.uniform(0,3.1);l=R.uniform(20,120);d.line((x,y,x+l*math.cos(a),y+l*math.sin(a)),fill=(62,116,96),width=1)
im.save(O+'mat.jpg',quality=88)
# clock face
im=Image.new('RGB',(512,256),(8,10,12));d=ImageDraw.Draw(im)
def seg(x,y,ch,s=1):
    S={'0':'abcdef','7':'abc','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','8':'abcdefg','9':'abcdfg'}[ch];w,h=78,150
    P={'a':(8,0,w-8,14),'d':(8,h-14,w-8,h),'g':(8,h/2-7,w-8,h/2+7),'f':(0,8,14,h/2-4),'b':(w-14,8,w,h/2-4),'e':(0,h/2+4,14,h-8),'c':(w-14,h/2+4,w,h-8)}
    for k in S:a=P[k];d.rounded_rectangle((x+a[0],y+a[1],x+a[2],y+a[3]),5,fill=(120,235,190))
for x,c in((52,'0'),(152,'7'),(292,'0'),(392,'0')):seg(x,53,c)
for y in(95,150):d.ellipse((252,y,270,y+18),fill=(120,235,190))
im.save(O+'clock.png')
# outside: morning countryside
W,H=1600,900;y=np.linspace(0,1,H)[:,None];c=(np.array([150,190,232])*(1-y[...,None]**.8)+np.array([255,232,200])*y[...,None]**.8)*np.ones((H,W,1));cl=fbm(H,W,7,4,5,61);k=np.clip((cl-.52)*3,0,1)*(1-y*.6);c=c*(1-k[...,None])+np.array([255,248,238])*k[...,None]
for i,(b,am,co) in enumerate([(.60,.10,(170,186,196)),(.68,.09,(134,158,150)),(.77,.07,(98,128,92)),(.88,.05,(86,118,62))]):
    ln=b+am*(fbm(4,W,2,3+i,3,70+i)[1]-.5)*2;m=(y>ln[None]);tx=fbm(H,W,120,200,3,80+i);col=np.array(co)*(.75+.5*tx[...,None]);
    if i>=2:
        tr=ln-.02-.03*fbm(4,W,2,70,3,90+i)[1]*(fbm(4,W,2,8,2,95+i)[1]>.5);t=(y>tr[None])&~m;c[t]=(np.array([58,82,54])*(.7+.6*tx[...,None]))[t]
    c[m]=col[m]
c=cv2.GaussianBlur(c.astype(np.float32),(0,0),2.2);save('out.jpg',c,84)
# book spines atlas 16
im=Image.new('RGB',(1024,512));d=ImageDraw.Draw(im);T=['VESMÍR','RAKETY','ATLAS HVIEZD','FYZIKA','MARS','LIETADLÁ','MESIAC','STROJE','ENCYKLOPÉDIA','KOZMONAUTI','MODELY','PLANÉTY','ELEKTRINA','DINOSAURY','MATEMATIKA','OCEÁN']
C=[(150,52,42),(38,62,100),(210,170,80),(52,96,82),(196,100,50),(74,82,98),(226,220,204),(94,60,84),(34,40,52),(170,140,104),(62,112,146),(180,64,70),(228,196,132),(80,110,60),(140,150,160),(28,76,96)]
for i in range(16):
    x=i*64;d.rectangle((x,0,x+64,512),fill=C[i]);f=(236,228,206) if sum(C[i])<420 else (40,40,46);d.rectangle((x+3,30,x+60,36),fill=f);d.rectangle((x+3,470,x+60,476),fill=f)
    t=Image.new('RGBA',(400,60),(0,0,0,0));ImageDraw.Draw(t).text((6,10),T[i],font=F(32,True),fill=f);t=t.rotate(-90,expand=True);im.paste(t,(x+4,60),t)
a=np.array(im).astype(np.float32);a*=(.9+.2*fbm(512,1024,20,40,3,99))[...,None];save('books.jpg',a,88)
# cardboard
h=fbm(512,512,120,8,3,33);save('card.jpg',np.array([188,150,108])*(.88+.24*h[...,None]),84)
