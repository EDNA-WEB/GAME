# ============ suterén s laboratóriom (L), ulica (S), vnútro domčeka (K)
mt('asph',tex='asph.jpg',nrm='asph_n.jpg',r=.95,scale=(2.5,2.5));mt('concr',tex='concr.jpg',nrm='concr_n.jpg',r=.9,scale=(2.,2.));mt('brick',tex='brick.jpg',nrm='brick_n.jpg',r=.9,scale=(1.92,1.28));mt('ptab',tex='ptab.jpg',r=.6);mt('chalk',tex='chalk.jpg',r=.9);mt('shop',tex='shop.jpg',r=.4);mt('bstop',tex='bstop.jpg',r=.4);mt('winx',s('1c2830'),.08);mt('curt2',s('e9e6dc'),.9,dbl=True)
mt('glow',s('ffffff'),.5,emit=(1,.96,.88));mt('facb',s('a9bcc2'),.95,nrm='plaster_n.jpg',scale=(1.3,1.3));mt('facg',s('d8b98a'),.95,nrm='plaster_n.jpg',scale=(1.3,1.3));mt('facr',s('c98d78'),.95,nrm='plaster_n.jpg',scale=(1.3,1.3))
# ---------------- SUTERÉN: schodisko z obývačky na západ
GG='L';ZO=-2.52;sy0,sy1=-11.0,-10.12;n_=14;dz=2.58/n_;dx=.20;sx0=-1.55
wx(yn,BS[0],BS[1],2.0,2.05,'white',-1) if 0 else None
frame_x(yn,BS,-1);wy(BS[0],yn,-11.0,0,2.0,'white',1);wy(BS[1],yn,-11.0,0,2.0,'white',-1);hq(*BS,yn,-11.0,2.0,'white',False);hq(*BS,yn,-11.0,.002,'walnut')
wxo(-11.0,-4.3,-.58,-2.6,2.3,'concr',1,[(*BS,0,2.0)]);wx(sy1,-4.3,-.58,-2.6,2.3,'concr',-1);wy(-.58,sy0,sy1,0,2.3,'concr',-1);hq(-4.3,-.58,sy0,sy1,2.3,'concr',False);wy(-4.3,sy0,sy1,-.08,2.3,'concr',1)
hq(sx0,-.58,sy0,sy1,0,'concr')
for i in range(n_):
    z=-(i+1)*dz;x=sx0-i*dx;B((x-dx,sy0,z-.04),(x+.018,sy1,z),'plank',bev=.004);B((x-.012,sy0,z),(x,sy1,z+dz-.04),'concr',bev=0)
CY((sx0+.1,sy1-.06,.92),(sx0-n_*dx+.1,sy1-.06,.92-2.58),.02,'metal')
for i in(1,7,13):CY((sx0-i*dx,sy1-.06,.86-i*dz),(sx0-i*dx,sy1,.82-i*dz),.008,'metal')
CY((-2.6,-10.56,2.3),(-2.6,-10.56,2.0),.006,'dark');SP_((-2.6,-10.56,1.95),.05,'glow')
ZO=-5.10;Lx=(-7.8,-4.3);Ly=(-11.0,-5.5);Lh=2.5
hq(*Lx,*Ly,0,'concr');hq(*Lx,*Ly,Lh,'concr',False);wy(Lx[0],*Ly,0,Lh,'brick',1);wx(Ly[0],*Lx,0,Lh,'concr',1);wx(Ly[1],*Lx,0,Lh,'concr',-1);wyo(Lx[1],*Ly,0,Lh,'concr',-1,[(sy0,sy1,0,Lh-.02)]);hq(Lx[1],sx0-n_*dx+.02,sy0,sy1,.0,'concr')
for x in(-6.9,-5.2):
    CY((x,Ly[0],Lh-.14),(x,Ly[1],Lh-.14),.045,'metal');[CY((x,y,Lh-.14),(x,y+.03,Lh-.14),.06,'dark') for y in(-9.6,-7.4,-6.0)]
CY((Lx[0]+.12,-10.9,Lh-.3),(Lx[0]+.12,-5.6,Lh-.3),.03,'red')
for y in(-9.6,-7.2):
    B((-6.75,y-.10,Lh-.30),(-5.45,y+.10,Lh-.24),'white',bev=.006);CY((-6.70,y,Lh-.325),(-5.50,y,Lh-.325),.018,'glow')
    for x in(-6.6,-5.6):CY((x,y,Lh-.24),(x,y,Lh),.004,'dark')
# hlavný stôl s kachličkami pri tehlovej stene
def bench(x0,x1,y0,y1,h):
    B((x0,y0,h-.05),(x1,y1,h),'counter',bev=.006)
    B((x0+.04,y0+.03,.08),(x1-.06,y1-.03,h-.05),'white',bev=.004);B((x0+.08,y0+.05,0),(x1-.12,y1-.05,.08),'dark',bev=0)
BH=.80;bench(Lx[0],-7.10,-10.1,-6.2,BH)
for i in range(6):
    y=-10.04+i*.635;B((-7.158,y+.01,.12),(-7.142,y+.615,.72),'front',bev=.004);CY((-7.125,y+.22,.66),(-7.125,y+.42,.66),.006,'metal')
wy(Lx[0]+.008,-10.1,-6.2,BH,BH+.55,'tile',1)
for z,a,b in((1.55,-9.9,-8.4),(1.92,-9.9,-8.4),(1.55,-7.5,-6.3)):B((Lx[0],a,z),(Lx[0]+.24,b,z+.025),'birch',bev=.004)
RB=random.Random(5);k_=0
for z,a,b in((1.575,-9.85,-8.45),(1.945,-9.85,-8.45),(1.575,-7.45,-6.35)):
    y=a+.06
    while y<b:
        rr_=RB.uniform(.032,.05);h=RB.uniform(.10,.20);m=RB.choice(['teal','cush','red','denim','porc','suit','leaf']);LA([(0,0),(rr_,0),(rr_*1.02,.01),(rr_,h*.68),(rr_*.42,h*.82),(rr_*.42,h),(0,h)],m,c=(Lx[0]+.12,y,z),n=20);B((Lx[0]+.12+rr_*.80,y-.022,z+h*.18),(Lx[0]+.122+rr_*1.03,y+.022,z+h*.5),'paper',bev=0);y+=rr_*2+RB.uniform(.02,.05)
# stojan so skúmavkami (drevo), sklo je zvlášť
def rack(cx,cy,z,n,ax='y'):
    L=n*.045+.03
    a=(cx-.035,cy-L/2) if ax=='y' else(cx-L/2,cy-.035);b=(cx+.035,cy+L/2) if ax=='y' else(cx+L/2,cy+.035)
    B((*a,z),(*b,z+.012),'birch',bev=.003);B((*a,z+.085),(*b,z+.095),'birch',bev=.003)
    for s_ in(0,1):
        p=(a[0],a[1] if s_==0 else b[1]-.012) if ax=='y' else(a[0] if s_==0 else b[0]-.012,a[1]);q=(b[0],p[1]+.012) if ax=='y' else(p[0]+.012,b[1]);B((*p,z),(*q,z+.12),'birch',bev=.002)
rack(-7.38,-9.35,BH,6);rack(-7.55,-7.25,BH,6)
# kahan, mikroskop, váhy, drez
LA([(0,0),(.05,0),(.052,.012),(.02,.022),(.012,.03),(.012,.14),(.015,.145),(.015,.15),(0,.15)],'metal',c=(-7.40,-8.62,BH));CY((-7.40,-8.62,BH+.03),(-7.6,-8.72,BH+.02),.006,'cush')
for a in range(3):CY((-7.40+.075*math.cos(a*2.1),-8.62+.075*math.sin(a*2.1),BH),(-7.40+.055*math.cos(a*2.1),-8.62+.055*math.sin(a*2.1),BH+.20),.004,'dark')
LA([(.045,0),(.065,0),(.065,.006),(.045,.006),(.045,0)],'dark',c=(-7.40,-8.62,BH+.20))
B((-7.62,-8.16,BH),(-7.40,-7.98,BH+.03),'dark',bev=.008);B((-7.61,-8.10,BH+.03),(-7.55,-8.04,BH+.30),'dark',bev=.012);CY((-7.50,-8.07,BH+.38),(-7.485,-8.07,BH+.16),.020,'white');CY((-7.51,-8.07,BH+.38),(-7.535,-8.07,BH+.44),.014,'dark');B((-7.55,-8.13,BH+.12),(-7.40,-8.01,BH+.13),'dark',bev=.002);B((-7.60,-8.095,BH+.26),(-7.46,-8.045,BH+.31),'white',bev=.01);CY((-7.58,-8.14,BH+.10),(-7.58,-8.0,BH+.10),.018,'metal')
B((-7.56,-6.86,BH),(-7.34,-6.62,BH+.05),'suit',bev=.008);CY((-7.45,-6.74,BH+.05),(-7.45,-6.74,BH+.062),.075,'metal');B((-7.345,-6.80,BH+.012),(-7.335,-6.68,BH+.04),'screen',bev=0)
B((-7.62,-10.06,BH-.001),(-7.24,-9.72,BH+.002),'steel',bev=.002);CY((-7.70,-9.89,BH),(-7.70,-9.89,BH+.24),.011,'metal');CY((-7.70,-9.89,BH+.23),(-7.50,-9.89,BH+.21),.009,'metal')
# stôl na stavbu rakety v strede miestnosti
B((-5.75,-8.5,.70),(-4.85,-6.7,.745),'birch',bev=.006)
for x in(-5.70,-4.96):
    for y in(-8.45,-6.80):B((x,y,0),(x+.06,y+.06,.70),'walnut',bev=.004)
B((-5.65,-8.4,.745),(-5.05,-7.5,.749),'blueprint',bev=0);B((-5.62,-7.3,.745),(-5.30,-6.82,.80),'red',bev=.01);[CY((-5.2+.02*k,-7.1+.05*k,.75),(-5.06+.02*k,-7.1+.05*k,.75),.006,m) for k,m in enumerate(('yellow','teal','red'))]
CY((-5.02,-7.95,.79),(-5.32,-7.95,.79),.038,'white');cyl(zz((-5.32,-7.95,.79)),zz((-5.44,-7.95,.79)),.038,'red',GG,r2=.004);chair(-5.3,-6.35,math.pi,'teal');chair(-6.05,-7.9,math.pi/2,'cush')
# tabuľa, periodická tabuľka, skrinka prvej pomoci, hasiaci prístroj, kotol, police
q=[(-6.95,Ly[1]-.012,1.05),(-5.45,Ly[1]-.012,1.05),(-5.45,Ly[1]-.012,1.99),(-6.95,Ly[1]-.012,1.99)];quad([zz(p) for p in q],'chalk',GG)
for a,b in(((-7.0,1.0),(-5.4,1.05)),((-7.0,1.99),(-5.4,2.04)),((-7.0,1.05),(-6.95,1.99)),((-5.45,1.05),(-5.4,1.99))):B((a[0],Ly[1]-.03,a[1]),(b[0],Ly[1],b[1]),'walnut',bev=.003)
B((-6.6,Ly[1]-.07,.985),(-5.8,Ly[1]-.02,1.0),'walnut',bev=.002);[CY((-6.4+.1*k,Ly[1]-.045,1.006),(-6.34+.1*k,Ly[1]-.045,1.006),.005,m) for k,m in enumerate(('paper','yellow','rose'))]
q=[(Lx[1]-.008,-8.05,.95),(Lx[1]-.008,-9.55,.95),(Lx[1]-.008,-9.55,1.95),(Lx[1]-.008,-8.05,1.95)];quad([zz(p) for p in q],'ptab',GG)
CY((-4.42,-5.9,.0),(-4.42,-5.9,.42),.075,'red',n=28);CY((-4.42,-5.9,.42),(-4.42,-5.9,.50),.03,'dark');CY((-4.42,-5.9,.47),(-4.50,-5.98,.25),.012,'dark')
B((-4.32-.12,-7.3,1.35),(-4.32,-6.9,1.72),'white',bev=.008);B((-4.442,-7.12,1.44),(-4.438,-7.08,1.62),'red',bev=0);B((-4.442,-7.19,1.51),(-4.438,-7.01,1.55),'red',bev=0)
CY((-7.35,-5.95,0),(-7.35,-5.95,1.45),.24,'white',n=40);CY((-7.35,-5.95,1.45),(-7.35,-5.95,Lh),.05,'metal');CY((-7.10,-5.95,.9),(-7.085,-5.95,.9),.05,'metal')
B((-6.35,-10.96,0),(-4.75,-10.62,.04),'steel',bev=0)
for x in(-6.35,-4.79):
    for y in(-10.96,-10.66):B((x,y,0),(x+.04,y+.04,1.75),'steel',bev=0)
for z in(.55,1.1,1.71):B((-6.35,-10.96,z),(-4.75,-10.62,z+.03),'steel',bev=0)
for x,z,w,h,m in((-6.2,.04,.42,.32,'card'),(-5.7,.04,.38,.26,'teal'),(-5.2,.04,.36,.36,'card'),(-6.25,.58,.30,.22,'yellow'),(-5.8,.58,.5,.30,'card'),(-5.15,.58,.28,.24,'red'),(-6.2,1.13,.45,.28,'card'),(-5.6,1.13,.30,.20,'suit')):B((x,-10.93,z),(x+w,-10.65,z+h),m,bev=.006)
LA([(0,0),(.05,0),(.055,.09),(.05,.18),(.02,.32),(0,.40)],'mow',c=(-5.0,-10.8,1.13));[B((-5.0-.002+.06*math.cos(a),-10.8+.06*math.sin(a)-.002,1.13),(-5.0+.002+.06*math.cos(a),-10.8+.06*math.sin(a)+.002,1.22),'dark',bev=0) for a in(0,2.1,4.2)]
B((-6.55,-9.0,0),(-5.95,-7.0,.012),'rug' if 0 else 'carpet',bev=.004)
# hák s okuliarmi a plášťom
B((-4.33,-6.6,1.5),(-4.30,-6.0,1.58),'walnut',bev=.004)
# ---- sklo laboratória (bez svetelnej mapy)
ZO=0;LZ=-5.10
def gl(prof,c,n=22):lathe(prof,'glass','labg',(c[0],c[1],c[2]+LZ),n)
def liq(prof,c,m,n=18):lathe(prof,m,'labq',(c[0],c[1],c[2]+LZ),n)
def tubeg(x,y,z,f,m):
    rt=.0095;ln=.125;a=[(rt*math.sin(t),rt-rt*math.cos(t)) for t in(0,.4,.8,1.2,1.57)];gl(a+[(rt,ln),(rt+.0025,ln),(rt+.0025,ln+.002),(rt-.001,ln+.002)],(x,y,z),14)
    if f:r_=rt*.84;liq([(r_*math.sin(t),.0015+r_-r_*math.cos(t)) for t in(0,.4,.8,1.2,1.57)]+[(r_,f),(0,f)],(x,y,z),m,12)
def erl(x,y,z,s_,f,m):
    p=[(0,0),(.045,0),(.048,.006),(.016,.088),(.016,.125),(.020,.128)];gl([(a*s_,b*s_) for a,b in p],(x,y,z))
    if f:k=1-f;liq([(0,.003*s_),(.043*s_,.003*s_),(.045*s_,.008*s_),((.045-.031*f)*s_,(.006+.082*f)*s_),(0,(.006+.082*f)*s_)],(x,y,z),m)
def bea(x,y,z,s_,f,m):
    gl([(0,0),(.034*s_,0),(.036*s_,.005),(.036*s_,.092*s_),(.040*s_,.096*s_)],(x,y,z))
    if f:liq([(0,.003),(.0335*s_,.003),(.0335*s_,.09*s_*f),(0,.09*s_*f)],(x,y,z),m)
for m,c in(('lq1','d8472f'),('lq2','2f7fd0'),('lq3','58b04a'),('lq4','e0b23a'),('lq5','8b4bb8'),('lq6','38b3a6')):mt(m,s(c),.1)
for i in range(6):tubeg(-7.38,-9.35+(i-2.5)*.045,BH+.012,(.05,.075,.04,.09,.06,.07)[i],f'lq{i+1}');tubeg(-7.55,-7.25+(i-2.5)*.045,BH+.012,(.03,0,.05,.02,0,.06)[i],f'lq{(i*2)%6+1}')
erl(-7.52,-9.05,BH,1.35,.55,'lq2');erl(-7.40,-8.62,BH+.207,1.0,.5,'lq5');erl(-7.30,-7.62,BH,1.6,.4,'lq3');bea(-7.60,-8.88,BH,1.2,.6,'lq4');bea(-7.26,-9.10,BH,.9,.45,'lq1');bea(-7.60,-7.62,BH,1.5,0,'lq1');bea(-7.62,-7.05,BH,1.1,.7,'lq6');erl(-7.62,-6.45,BH,1.2,.65,'lq1');erl(-7.35,-6.42,BH,.9,.5,'lq4')
# ---------------- ULICA
GG='S';ZO=-2.67
X_=(4.52,8.9);yS,yN=-45.,9.
for i in range(3):
    for j in range(6):hq(5.4+i*1.17,5.4+(i+1)*1.17,-17.1+j*2.9,-17.1+(j+1)*2.9,0,'grass')
hq(4.4,5.4,-17.1,.3,0,'grass');hq(8.05,8.9,yS,-17.1,0,'grass');hq(5.4,8.9,.3,yN,0,'grass')
B((4.52,-13.3,-.05),(5.35,-11.4,.145),'slab',bev=.01);B((5.2,-13.0,-.05),(5.65,-11.75,.07),'slab',bev=.01)
for i in range(9):B((5.62+i*.37,-12.95,-.05),(5.62+i*.37+.35,-11.8,.02),'slab',bev=.006)
B((4.40,-13.45,2.42),(5.75,-11.25,2.52),'white',bev=.01);[CY((5.6,y,.0),(5.6,y,2.44),.045,'white') for y in(-13.32,-11.38)];CY((5.0,-12.38,2.42),(5.0,-12.38,2.36),.07,'glow')
# chodníky, cesta
for j in range(18):
    y=yS+j*3;hq(8.9,10.4,y,y+3,.02,'slab')
    for i in range(2):hq(10.55+i*2.75,10.55+(i+1)*2.75,y,y+3,-.10,'asph')
B((10.4,yS,-.14),(10.55,yN,.02),'concr',bev=.01)
for a,b in((yS,-2.35),(4.35,yN)):
    B((16.05,a,-.14),(16.2,b,.02),'concr',bev=.01);y=a
    while y<b-1e-3:hq(16.2,17.8,y,min(b,y+3),.02,'slab');y+=3
for y0,y1 in((-3.7,-2.35),(4.35,5.7)):
    for x in range(8):hq(17.8+x*3,17.8+(x+1)*3,y0,y1,.021,'slab')
B((16.05,-2.35,-.14),(41.8,-2.2,.02),'concr',bev=.01);B((16.05,4.2,-.14),(41.8,4.35,.02),'concr',bev=.01)
for x in range(9):
    for a in(0,1):hq(16.05+x*3,16.05+(x+1)*3,-2.2+a*3.2,1.0+a*3.2,-.10,'asph')
for i in range(8):B((17.6+i*3.2,.95,-.1005),(19.2+i*3.2,1.05,-.097),'paper',bev=0)
wx(yS-.01+36.,41.8,60,0,.01,'brick',1) if 0 else None
for j in range(15):B((13.25,yS+j*3.2+.6,-.1005),(13.36,yS+j*3.2+2.2,-.097),'paper',bev=0)
for i in range(7):B((10.8+i*.76,-6.2,-.1005),(11.2+i*.76,-3.6,-.097),'paper',bev=0)
# plot predzáhradky
def low(a,b):
    a,b=Vector(a),Vector(b);n=max(1,int((b-a).length/.16));d=(b-a)/n;ax=0 if abs(d.x)>abs(d.y) else 1
    for i in range(n):p=a+d*(i+.5);q=(.055,.011) if ax==0 else(.011,.055);B((p.x-q[0],p.y-q[1],.06),(p.x+q[0],p.y+q[1],.92),'white',bev=0)
    for z in(.25,.70):o=.02;B((min(a.x,b.x)-(o if ax else 0),min(a.y,b.y)-(0 if ax else o),z),(max(a.x,b.x)+(o if ax else 0),max(a.y,b.y)+(0 if ax else o),z+.07),'white',bev=0)
low((8.85,-17.1,0),(8.85,-13.05,0));low((8.85,-11.7,0),(8.85,.2,0));low((5.5,.25,0),(8.85,.25,0))
for y in(-13.05,-11.7):B((8.77,y-.08,0),(8.93,y+.08,1.1),'white',bev=.01);SP_((8.85,y,1.16),.08,'white')
B((8.60,-11.45,0),(8.66,-11.39,1.0),'walnut',bev=.004);B((8.50,-11.56,1.0),(8.76,-11.28,1.22),'red',bev=.03)
# východná fasáda domu
wy(5.5,-11.1,2.0,0,5.55,'facade',1);wx(2.0,-2.3,5.5,0,5.55,'facade',1);wx(-11.0,4.52,5.5,0,2.75,'facade',1) if 0 else wx(-11.0,4.52,5.5,0,2.75,'facade',-1)
def win_e(x,y0,y1,z0,z1,m='frost'):
    wy(x+.012,y0,y1,z0,z1,m,1);wy(x+.016,y0,y0+.24,z0+.02,z1-.02,'curt2',1);wy(x+.016,y1-.24,y1,z0+.02,z1-.02,'curt2',1)
    for q in((y0-.07,y0,z0-.07,z1+.07),(y1,y1+.07,z0-.07,z1+.07),(y0,y1,z0-.07,z0),(y0,y1,z1,z1+.07),((y0+y1)/2-.025,(y0+y1)/2+.025,z0,z1)):B((x,q[0],q[2]),(x+.05,q[1],q[3]),'white',bev=.004)
    B((x,y0-.12,z0-.11),(x+.12,y1+.12,z0-.07),'white',bev=.005)
for y0,y1,z0,z1 in((-3.55,-2.25,3.62,4.72),(-6.6,-5.7,3.9,4.6),(-.6,.8,3.62,4.72),(-9.6,-8.3,.9,2.1),(-6.2,-4.9,.9,2.1),(-3.2,-1.9,.9,2.1),(-.4,.9,.9,2.1)):win_e(5.5,y0,y1,z0,z1)
P([(-2.8,2.5,5.35),(-2.8,-4.6,8.6),(6.0,-4.6,8.6),(6.0,2.5,5.35)][::-1],'roof');me=bpy.data.meshes.new('t');me.from_pydata([zz(p) for p in((5.5,-11.1,5.5),(5.5,2.0,5.5),(5.5,-4.6,8.5))],[],[(0,1,2)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,'facade',GG)
P([(6.0,-11.6,5.30),(6.0,-4.6,8.55),(6.0,-4.6,8.72),(6.0,-11.6,5.47)],'white');P([(6.0,2.5,5.47),(6.0,-4.6,8.72),(6.0,-4.6,8.55),(6.0,2.5,5.30)],'white')
# domy oproti a po stranách
def hs(x,y0,y1,h,m,rm,sg,ds=0): # priečelie v rovine x, sg = smer k ulici
    d=6.5;xb=x-sg*d;wy(x,y0,y1,0,h,m,sg);wx(y0,min(x,xb),max(x,xb),0,h,m,-1);wx(y1,min(x,xb),max(x,xb),0,h,m,1)
    xm_=(x+xb)/2;rh=2.6
    for a,b in(((x+sg*.35,h-.12),(xm_,h+rh)),((xm_,h+rh),(xb,h-.12))):
        q=[(a[0],y0-.35,a[1]),(a[0],y1+.35,a[1]),(b[0],y1+.35,b[1]),(b[0],y0-.35,b[1])];n=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1]));P(q if n.z>0 else q[::-1],'roof')
    for y,s_ in((y0,-1),(y1,1)):
        q=[(x,y,h),(xb,y,h),(xm_,y,h+rh)];me=bpy.data.meshes.new('t');n=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1]));me.from_pydata([zz(p) for p in(q if n.y*s_>0 else q[::-1])],[],[(0,1,2)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,m,GG)
    B((min(x,x+sg*.40),y0-.35,h-.20),(max(x,x+sg*.40),y1+.35,h-.10),'white',bev=0)
    B((min(x,x+sg*.035),y0-.02,0),(max(x,x+sg*.035),y1+.02,.42),'concr',bev=.006)
    CY((x+sg*.44,y0-.36,h-.17),(x+sg*.44,y1+.36,h-.17),.055,'steel');CY((x+sg*.06,y1-.12,.0),(x+sg*.06,y1-.12,h-.3),.036,'steel');CY((x+sg*.06,y1-.12,h-.3),(x+sg*.42,y1-.12,h-.17),.034,'steel')
    cy0=y0+(y1-y0)*.68;B((xm_-.32+sg*.9,cy0-.28,h+.9),(xm_+.32+sg*.9,cy0+.28,h+rh+.55),'brick',bev=.01);B((xm_-.38+sg*.9,cy0-.34,h+rh+.55),(xm_+.38+sg*.9,cy0+.34,h+rh+.64),'concr',bev=.01)
    L=y1-y0;k=max(2,int(L/2.3))
    for fl in range(1 if h<3.6 else 2):
        for i in range(k):
            c=y0+(i+.5)*L/k;z=.95+fl*2.7
            if fl==0 and i==ds:
                B((x if sg>0 else x-.05,c-.45,.05),(x+.05 if sg>0 else x,c+.45,2.1),R.choice(['front','walnut','red']),bev=.006);B((min(x,x+sg*.7),c-.7,0),(max(x,x+sg*.7),c+.7,.10),'concr',bev=.01);continue
            wy(x+sg*.012,c-.5,c+.5,z,z+1.15,'frost',sg)
            for a_,b_ in((c-.5,c-.5+R.uniform(.12,.26)),(c+.5-R.uniform(.12,.26),c+.5)):wy(x+sg*.016,a_,b_,z+.02,z+1.13,'curt2',sg)
            B((min(x,x+sg*.13),c-.62,z-.12),(max(x,x+sg*.13),c+.62,z-.075),'concr',bev=.004)
            for q in((c-.57,c-.5,z-.07,z+1.22),(c+.5,c+.57,z-.07,z+1.22),(c-.5,c+.5,z-.07,z),(c-.5,c+.5,z+1.15,z+1.22),(c-.025,c+.025,z,z+1.15)):B((min(x,x+sg*.05),q[0],q[2]),(max(x,x+sg*.05),q[1],q[3]),'white',bev=0)
hs(20.2,-30,-22.5,3.0,'facb','roof',-1,1);hs(20.6,-21.3,-13.2,5.6,'facr','roof',-1,1);hs(20.2,-12,-4.6,3.1,'facade','roof',-1,2);hs(20.4,6.4,13,5.6,'facb','roof',-1,1);hs(43.5,-9,1.0,5.6,'facg','roof',-1,1);hs(43.5,2.0,10.5,3.1,'facr','roof',-1,1)
hs(6.4,2.6,8.8,3.1,'facr','roof',1,1)
for y in(-22,-12.6,-4.0,6.0):B((17.85,y-.02,0),(20.0,y+.02,.9),'white',bev=0)
hq(17.8,20.7,yS,-3.7,.005,'grass');hq(17.8,20.7,5.7,yN,.005,'grass');hq(20.7,43.5,-14,-3.7,.004,'grass');hq(20.7,43.5,5.7,16,.004,'grass');hq(41.8,43.5,-3.7,5.7,.004,'grass')
hs(20.4,-38.5,-31.5,5.6,'facg','roof',-1,1);hs(7.6,-38,-31,3.0,'facb','roof',1,1)
wx(yS-.01,2,8.9,0,2.2,'brick',1);wx(yS-.01,17.8,26,0,2.2,'brick',1);B((2,yS-.3,2.2),(8.95,yS+.03,2.3),'concr',bev=.01);B((17.75,yS-.3,2.2),(26,yS+.03,2.3),'concr',bev=.01);wy(8.9,yS-6,yS,0,2.2,'brick',1);wy(17.8,yS-6,yS,0,2.2,'brick',-1)
for j in range(10):
    y=yS-(j+1)*3;hq(8.9,10.4,y,y+3,.02,'slab');hq(16.2,17.8,y,y+3,.02,'slab')
    for i in range(2):hq(10.55+i*2.75,10.55+(i+1)*2.75,y,y+3,-.10,'asph')
B((10.4,yS-30,-.14),(10.55,yS,.02),'concr',bev=.01);B((16.05,yS-30,-.14),(16.2,yS,.02),'concr',bev=.01);hq(-4,8.9,yS-30,yS-.3,.0,'grass');hq(17.8,32,yS-30,yS-.3,.0,'grass')
# obchod na severnom konci
ox0,ox1,oy=9.2,17.4,7.2;wxo(oy,ox0,ox1,0,3.2,'brick',-1,[(12.6,13.6,0,2.2),(9.7,12.1,.7,2.3),(14.2,16.9,.7,2.3)]);wy(ox0,oy,oy+3,0,3.2,'brick',-1);wy(ox1,oy,oy+3,0,3.2,'brick',1);hq(ox0,ox1,oy,oy+3,3.2,'concr');B((ox0-.1,oy-.12,3.15),(ox1+.1,oy+.1,3.32),'white',bev=.01)
q=[(11.0,oy-.06,2.42),(15.2,oy-.06,2.42),(15.2,oy-.06,3.08),(11.0,oy-.06,3.08)];quad([zz(p) for p in q],'shop',GG);B((10.95,oy-.05,2.37),(15.25,oy,3.13),'dark',bev=.01)
hq(ox0,ox1,oy,oy+2.6,.03,'tilef');wx(oy+2.6,ox0,ox1,0,3.2,'hallw',-1);hq(ox0,ox1,oy,oy+2.6,2.6,'white',False);wx(oy+.10,ox0,9.7,0,3.2,'hallw',1);B((12.55,oy,.03),(12.6,oy+.08,2.2),'dark',bev=0);B((13.6,oy,.03),(13.65,oy+.08,2.2),'dark',bev=0)
for a,b in((9.7,12.1),(14.2,16.9)):
    B((a-.06,oy-.04,.64),(b+.06,oy+.06,.70),'dark',bev=0);B((a-.06,oy-.04,2.3),(b+.06,oy+.06,2.36),'dark',bev=0);[B((x-.025,oy-.03,.7),(x+.025,oy+.05,2.3),'dark',bev=0) for x in(a,(a+b)/2,b)]
for x0 in(9.5,11.0,14.4,15.9):
    for z in(.35,.85,1.35,1.8):
        B((x0,oy+2.05,z),(x0+1.35,oy+2.5,z+.03),'white',bev=0);x=x0+.05
        while x<x0+1.25:w=R.uniform(.06,.14);h=R.uniform(.12,.30);B((x,oy+2.1,z+.03),(x+w,oy+2.35,z+.03+h),R.choice(['red','yellow','teal','paper','cush','leaf','denim','mow']),bev=0);x+=w+.015
B((12.2,oy+1.5,.03),(14.0,oy+2.0,.95),'front',bev=.01);B((12.15,oy+1.45,.95),(14.05,oy+2.05,.99),'birch',bev=.005);[CY((x,oy+1.2,2.6),(x,oy+1.2,2.52),.12,'glow') for x in(10.8,13.1,15.6)]
# lampy, stromy, autá, koše, zastávka
SL=((9.15,-26.),(9.15,-16.),(9.15,-6.),(9.15,4.),(17.5,-21.),(17.5,-9.),(17.5,-4.4))
for x,y in SL:
    sg=1 if x<13 else -1;CY((x,y,0),(x,y,.5),.075,'dark');cyl(zz((x,y,.5)),zz((x,y,4.4)),.05,'dark',GG,r2=.032);CY((x,y,4.4),(x+sg*1.2,y,4.62),.028,'dark');B((min(x+sg*.95,x+sg*1.5),y-.10,4.60),(max(x+sg*.95,x+sg*1.5),y+.10,4.68),'dark',bev=.01);B((min(x+sg*1.02,x+sg*1.44),y-.07,4.585),(max(x+sg*1.02,x+sg*1.44),y+.07,4.60),'glow',bev=0)
LF2=[]
for x,y,r in((7.2,-15.4,1.2),(7.3,-7.0,1.35),(7.2,-1.8,1.1),(18.8,-22.0,1.3),(18.9,-12.7,1.2),(18.8,-4.2,1.3),(7.4,1.6,1.0),(7.4,-42.5,1.4),(19.2,-42.5,1.5),(7.2,-52,1.6),(19.6,-53,1.7),(7.0,-62,1.5),(19.8,-64,1.6),(23.5,-5.3,1.3),(30,-5.6,1.4),(36.5,-5.4,1.2),(28.8,7.4,1.3),(33,7.6,1.4),(19.0,-31,1.2)):
    tube([(x,y,-.1),(x,y,.8),(x+.06,y,1.7),(x,y+.05,2.7)],[.17,.11,.09,.05],'bark',10);LF2+=blob_((x,y,3.15),(r*1.05,r*1.05,r*.95),int(150*r));LF2+=blob_((x+.25*r,y-.3*r,3.15+r*.75),(r*.6,r*.6,r*.5),int(40*r))
    for k_ in range(4):
        a_=k_*1.6+x;tube([(x,y,2.1+.12*k_),(x+.35*r*math.cos(a_),y+.35*r*math.sin(a_),2.6+.1*k_),(x+.7*r*math.cos(a_),y+.7*r*math.sin(a_),3.1+.12*k_)],[.045,.03,.015],'bark',7)
for i in range(9):LF2+=blob_((5.95,-10.4+i*1.15,.36),(.40,.62,.42),26)
cards(LF2,'foliage',.235,'folis')
def car(x,y,yaw,m):
    M=Matrix.Rotation(yaw,3,'Z');pr=[(-2.05,.38),(-2.08,.70),(-1.95,.92),(-1.35,.98),(-.75,1.42),(.55,1.46),(1.15,1.02),(1.85,.90),(2.08,.72),(2.05,.36)];bm=bmesh.new();ro=[]
    for w_,k in((-.80,.93),(-.86,1),(.86,1),(.80,.93)):ro.append([bm.verts.new((a*(k if abs(a)>1.9 else 1),w_*(.86 if b>1.2 else 1),b if b<1 else b)) for a,b in pr])
    n=len(pr)
    for u,v in zip(ro,ro[1:]):
        for i in range(n):bm.faces.new((u[i],u[(i+1)%n],v[(i+1)%n],v[i]))
    bm.faces.new(ro[0][::-1]);bm.faces.new(ro[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=.045,segments=3,affect='EDGES',profile=.6)
    T_=Matrix.Translation(Vector(zz((x,y,-.10))))@M.to_4x4();bmesh.ops.transform(bm,matrix=T_,verts=bm.verts[:]);o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,m,GG)
    tp=lambda p:zz(tuple(Vector((x,y,-.10))+M@Vector(p)))
    def bx_(a,b,m,bev=.006):
        o=box(a,b,m,GG,bev=bev);o.data.transform(Matrix.Translation(Vector(zz((x,y,-.10))))@M.to_4x4());return o
    for sg in(1,-1):
        for a in(-1.28,1.30):cyl(tp((a,.70*sg,.33)),tp((a,.868*sg,.33)),.375,'dark',GG,n=30)
        bx_((-.92,min(.80*sg,.872*sg),.20),(.92,max(.80*sg,.872*sg),.31),'dark');bx_((.80,min(.86*sg,1.03*sg),.98),(.92,max(.86*sg,1.03*sg),1.10),m,.02)
        for a in(-.34,-1.16):bx_((a,min(.860*sg,.884*sg),.86),(a+.15,max(.860*sg,.884*sg),.885),'steel',.004)
        for a in(-.10,.98,-1.06):bx_((a-.004,min(.858*sg,.864*sg),.36),(a+.004,max(.858*sg,.8640*sg),1.0),'dark',0)
    bx_((2.06,-.26,.42),(2.095,.26,.52),'paper',.002);bx_((-2.11,-.26,.60),(-2.075,.26,.70),'paper',.002);bx_((2.04,-.74,.36),(2.09,.74,.40),'dark',.004);bx_((2.055,-.34,.60),(2.085,.34,.74),'dark',.004)
    for sg in(1,-1):
        w=.752*sg
        for pl in([(-1.12,1.02),(-.72,1.36),(-.14,1.38),(-.14,1.02)],[(-.06,1.02),(-.06,1.38),(.52,1.40),(.98,1.03)]):
            q=[tp((a,(.875 if b<1.1 else .765)*sg,b)) for a,b in pl];q=q if sg<0 else q[::-1];me=bpy.data.meshes.new('t');me.from_pydata(q[::-1],[],[(0,1,2,3)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,'screen',GG)
        for a in(-1.28,1.30):cyl(tp((a,.70*sg,.31)),tp((a,.885*sg,.31)),.31,'dark',GG,n=28);cyl(tp((a,.88*sg,.31)),tp((a,.895*sg,.31)),.19,'steel',GG,n=20)
        for a,mm in((2.085,'paper'),(-2.10,'red')):box(tp((min(a,a+.02),.55*sg-.16,.62)) if 0 else (0,0,0),(0,0,0),mm,GG) if 0 else cyl(tp((a-.03,.58*sg,.70)),tp((a,.58*sg,.70)),.10,mm,GG,n=16)
    for pl,sg in(([(1.17,1.045),(.585,1.445)],1),([(-1.33,1.005),(-.77,1.41)],-1)):
        (a0,b0),(a1,b1)=pl;q=[tp((a0+.02*sg,-.70,b0+.012)),tp((a0+.02*sg,.70,b0+.012)),tp((a1+.02*sg,.62,b1+.006)),tp((a1+.02*sg,-.62,b1+.006))];me=bpy.data.meshes.new('t');me.from_pydata(q if sg>0 else q[::-1],[],[(0,1,2,3)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,'screen',GG)
car(15.15,-17.5,math.pi/2,'mow');car(15.15,-9.8,math.pi/2,'teal');car(15.15,-26.5,math.pi/2,'porc');car(7.0,5.6,math.pi/2,'suit') if 0 else None;car(27,-1.25,math.pi,'suit')
for x,y,m in((9.25,-14.4,'front'),(9.25,-13.85,'teal'),(17.4,-14.0,'front')):B((x,y,.02),(x+.42,y+.46,.92),m,bev=.02);B((x-.02,y-.02,.92),(x+.46,y+.48,.99),m,bev=.02)
B((16.9,-7.9,.02),(17.0,-7.8,2.3),'steel',bev=.004);B((16.9,-6.1,.02),(17.0,-6.0,2.3),'steel',bev=.004);B((16.3,-8.0,2.3),(17.1,-5.9,2.38),'front',bev=.01);B((16.75,-7.6,.42),(17.0,-6.3,.47),'birch',bev=.004);B((16.93,-7.8,.35),(16.96,-6.1,2.1),'frost' if 0 else 'steel',bev=0)
CY((10.15,-13.9,.02),(10.15,-13.9,2.75),.032,'steel');B((9.86,-13.925,2.28),(10.44,-13.875,2.76),'yellow',bev=.01);q=[(9.90,-13.865,2.32),(10.40,-13.865,2.32),(10.40,-13.865,2.72),(9.90,-13.865,2.72)];quad([zz(p) for p in q][::-1],'bstop',GG,uv=((1,0),(0,0),(0,1),(1,1)));q=[(9.90,-13.935,2.32),(10.40,-13.935,2.32),(10.40,-13.935,2.72),(9.90,-13.935,2.72)];quad([zz(p) for p in q],'bstop',GG);B((9.98,-13.92,1.35),(10.32,-13.88,1.85),'white',bev=.004)
# ---------------- VNÚTRO ZÁHRADNÉHO DOMČEKA
GG='K';ZO=-2.67;ix0,ix1,iy0,iy1=hx_0+.03,hx_1-.03,hy_0+.03,hy_1-.03
hq(ix0,ix1,iy0,iy1,.03,'plank');wxo(iy1,ix0,ix1,0,2.95,'plank',-1,[(6.0,6.85,0,1.80)]) if 0 else wxo(iy1,ix0,ix1,0,1.95,'plank',-1,[(6.0,6.85,0,1.80)]);wx(iy0,ix0,ix1,0,1.95,'plank',1);wyo(ix0,iy0,iy1,0,1.95,'plank',1,[(-26.8,-26.0,.95,1.6)]);wy(ix1,iy0,iy1,0,1.95,'plank',-1)
for y,s_ in((iy0,1),(iy1,-1)):
    q=[(ix0,y,1.95),(ix1,y,1.95),(xm,y,2.93)];q=q if s_<0 else q[::-1];me=bpy.data.meshes.new('t');me.from_pydata([zz(p) for p in q],[],[(0,1,2)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,'plank',GG)
wx(iy1,6.0,6.85,0,.03,'plank',1)
for y in(-27.0,-26.4,-25.8):B((ix0,y-.03,1.92),(ix1,y+.03,1.99),'birch',bev=.004);
for x in(ix0,ix1-.05):
    for y in(-27.0,-26.4,-25.8):B((x,y-.025,.03),(x+.05,y+.025,1.95),'birch',bev=0)
for q in((-26.82,-26.78,.93,1.62),(-26.02,-25.98,.93,1.62),(-26.82,-25.98,.93,.97),(-26.82,-25.98,1.58,1.62),(-26.415,-26.385,.95,1.6)):B((hx_0-.01,q[0],q[2]),(ix0+.03,q[1],q[3]),'white',bev=.003)
B((ix0+.02,iy0+.02,.74),(7.0,iy0+.56,.79),'plank',bev=.004);B((ix0+.02,iy0+.02,.25),(7.0,iy0+.50,.28),'plank',bev=.004)
for x in(ix0+.04,6.90):
    for y in(iy0+.05,iy0+.46):B((x,y,.03),(x+.07,y+.07,.74),'birch',bev=.003)
B((ix0+.15,iy0+.005,1.0),(6.95,iy0+.02,1.75),'card',bev=.002);hz=iy0+.035
for k,x in enumerate((5.75,5.95,6.12,6.30,6.52,6.74)):
    if k in(0,3):CY((x,hz,1.15),(x,hz,1.45),.011,'walnut');B((x-.05,hz-.018,1.45),(x+.05,hz+.018,1.49),'metal',bev=.005)
    elif k in(1,4):CY((x,hz,1.32),(x,hz,1.42),.014,'red');CY((x,hz,1.16),(x,hz,1.32),.004,'metal')
    else:B((x-.012,hz-.008,1.2),(x+.012,hz+.008,1.5),'metal',bev=.003);B((x-.035,hz-.008,1.48),(x+.035,hz+.008,1.55),'metal',bev=.006)
for x,h,r_,m in((5.62,.16,.07,'balsa'),(5.85,.12,.06,'cush'),(6.05,.20,.05,'teal')):LA([(0,0),(r_*.8,0),(r_,h),(r_*.92,h),(r_*.75,.01),(0,.01)],'cush' if m=='balsa' else m,c=(x,iy0+.3,.79))
B((6.35,iy0+.12,.79),(6.75,iy0+.40,.99),'red',bev=.012);CY((6.45,iy0+.26,1.03),(6.65,iy0+.26,1.03),.012,'metal')
for x,y in((5.62,iy0+.28),(5.92,iy0+.26),(6.25,iy0+.30)):SF((x-.15,y-.18,.03),(x+.15,y+.18,.22),R.choice(['paper','leaf','cush']),8,4,.01)
for x,m in((7.62,'walnut'),(7.62,'metal')):pass
for k,(y,m) in enumerate(((-26.75,'red'),(-26.55,'metal'),(-26.2,'leaf'))):CY((ix1-.10,y,.03),(ix1-.05,y,1.55),.013,'walnut');B((ix1-.13,y-.13,.03),(ix1-.07,y+.13,.10 if k!=1 else .30),m,bev=.01)
CY((ix1-.35,-25.55,.03),(ix1-.35,-25.55,.10),.19,'dark',n=30);[LA([(.15,0),(.19,0),(.19,.035),(.15,.035),(.15,0)],'leaf',c=(ix1-.35,-25.55,.10+k*.036),n=30) for k in range(4)]
# veľká raketa pod plachtou
bm=bmesh.new();ro=[];cx_,cy_=6.95,-26.72
for z,r_ in((1.62,.02),(1.52,.09),(1.38,.15),(1.1,.19),(.8,.21),(.5,.25),(.25,.31),(.035,.40)):ro.append([bm.verts.new((cx_+r_*math.cos(a)*(1+.10*math.sin(a*6+z)*(1.6-z)),cy_+r_*math.sin(a)*(1+.10*math.sin(a*6+z)*(1.6-z)),z+ZO)) for a in[k*2*math.pi/42 for k in range(42)]])
for u,v in zip(ro,ro[1:]):
    for k in range(42):bm.faces.new((v[k],v[(k+1)%42],u[(k+1)%42],u[k]))
bm.faces.new(ro[0]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new('bluesh',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'bluesh',GG)
CY((xm,-26.4,2.35),(xm,-26.4,2.9),.004,'dark');SP_((xm,-26.4,2.31),.045,'glow')
# ---------------- pohyblivé: vchodové dvere, dvere domčeka, dvere do suterénu
ZO=0.
b_=G2('fleaf');W_=FD[1]-FD[0]
for a,b in(((0,-.022,0),(W_,.022,1.11)),((0,-.022,1.91),(W_,.022,2.035)),((0,-.022,1.11),(.18,.022,1.91)),((W_-.18,-.022,1.11),(W_,.022,1.91))):b_(a,b,'front',bev=.003)
for sg in(1,-1):
    for z0,z1 in((.14,.62),(.74,1.0)):b_((.12,min(.022*sg,.030*sg),z0),(W_-.12,max(.022*sg,.030*sg),z1),'front',bev=.006)
    cyl((W_-.08,0,1.02),(W_-.08,sg*.07,1.02),.012,'metal','fleaf');cyl((W_-.075,sg*.065,1.02),(W_-.20,sg*.065,1.02),.010,'metal','fleaf')
b_((.18,-.006,1.11),(W_-.18,.006,1.91),'glass',bev=0);b_((W_/2-.014,-.016,1.11),(W_/2+.014,.016,1.91),'front',bev=.002)
b_=G2('sleaf');b_((0,-.018,.02),(.85,.018,1.79),'front',bev=.004);[b_((.06,-.035,z),(.79,-.018,z+.10),'front',bev=.004) for z in(.2,.95,1.6)]
for sg in(1,-1):cyl((.76,sg*.045,.98),(.76,sg*.045,1.12),.009,'metal','sleaf')
b_=G2('duv2')
GG='E'

# trsy trávy a kvety popri ulici
GG='S';ZO=-2.67;bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');tn=[]
def tuf(x,y,w,h):
    for a in(R.uniform(0,1.5),R.uniform(1.6,3.1)):
        dx,dy=math.cos(a)*w,math.sin(a)*w;f=bm.faces.new([bm.verts.new(zz(p)) for p in((x-dx,y-dy,-.01),(x+dx,y+dy,-.01),(x+dx,y+dy,h),(x-dx,y-dy,h))])
        for l,t in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=t
        tn.extend([(0,0,1)]*4)
for _ in range(1500):
    k=R.random()
    if k<.34:x=8.78+R.uniform(-.09,.02);y=R.uniform(-17,0)
    elif k<.52:x=R.uniform(6.4,8.7);y=R.uniform(-17,-.1)
    elif k<.70:x=8.9-R.random()*.10;y=R.uniform(-44,-17.3)
    elif k<.90:x=17.84+abs(R.gauss(0,.25));y=R.uniform(-44,-4)
    else:x=R.uniform(8.1,8.8);y=R.uniform(-30,-17.4)
    if x<8.75 and -13.1<y<-11.6:continue
    tuf(x,y,R.uniform(.09,.17),R.uniform(.09,.22))
o=new('tuft',bm);o.data.materials.append(MAT['tuft'][0]);o['g']='tufs';o['nl']=1;OB.append(o);o.data.normals_split_custom_set(tn)
for i in range(70):
    x=6.45+R.uniform(0,.35);y=-10.6+R.random()*9.6;h=R.uniform(.12,.26);CY((x,y,0),(x+R.uniform(-.02,.02),y,h),.004,'leaf',n=5);SP_((x,y,h),R.uniform(.018,.032),R.choice(['red','yellow','rose','paper','cush']))
for y in(-20.,-31.,-8.):CY((13.0,y,-.104),(13.0,y,-.096),.33,'dark',n=32)
GG='E'
