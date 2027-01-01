# textúry jedálne -> rt/cf_* (vlastné kresby): cf_fd = 16 vzoriek jedla, cf_sgn = tabule, plagáty, automat
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
AN='/home/claude/g/fnt/anton.ttf';fnt=lambda k:next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if k in f);SE,SA=fnt('DejaVuSerif-Bold'),fnt('DejaVuSans-Bold')
rg=np.random.default_rng(21);N=512;y,x=np.mgrid[0:N,0:N].astype(np.float32)/N;r_=np.hypot(x-.5,y-.5)*2;an=np.arctan2(y-.5,x-.5)
F=lambda o,b,s:fbm(N,o,b,s)
def st(v,k=1.):v=v-v.mean();return np.clip(.5+v/(v.std()*4+1e-6)*k,0,1)
def mixc(cs,t):
    t=np.clip(t,0,.9999)*(len(cs)-1);i=t.astype(int);f=(t-i)[...,None];C=np.array([hx(c) for c in cs]);return C[i]*(1-f)+C[i+1]*f
def spots(n,r0,r1,seed,soft=.3):
    q=np.random.default_rng(seed);o=np.zeros((N,N),np.float32)
    for _ in range(n):
        a,b=q.random(2);r=q.uniform(r0,r1);e=q.uniform(.6,1.5);dx=np.abs(x-a);dx=np.minimum(dx,1-dx);dy=np.abs(y-b);dy=np.minimum(dy,1-dy);o=np.maximum(o,np.clip((1-np.hypot(dx*e,dy/e)/r)/soft,0,1)*q.uniform(.5,1))
    return o
S_=[];Hh=[]
def sw(c,h):S_.append(np.clip(c,0,255));Hh.append(h)
a,b,d=st(F(6,3,1)),st(F(6,10,2)),st(F(5,40,3))
sw(mixc(['d9a04e','c8802f','a85a1c','7c3a10'],a*.55+b*.25+np.clip(1-r_,0,1)*.25),a*.4+d*.25) # 0 kôrka
g=st(F(5,26,4));sw(mixc(['1f0f08','43220f','6b3a1c','8a5530'],g*.75+a*.25)*(1-.5*spots(30,.02,.06,5)[...,None]),g*1.6) # 1 mäso
v=np.abs(np.sin(an*9+st(F(4,3,6))*3))**6*np.clip(r_*1.2,0,1);sw(mixc(['dfe9a8','9ccb4a','5c9c26','3a7418'],np.clip(r_*.55+a*.4,0,1))*(1+.22*v[...,None]),v*.8+b*.5) # 2 šalát
seg=np.abs(((an/(2*np.pi)*6)%1)-.5)*2;pul=np.clip((.76-r_)*12,0,1)*np.clip((r_-.22)*9,0,1)*np.clip((seg*1.0-.22)*7,0,1);c=mixc(['d8432a','c22c1c','a81c12'],a)*(1-pul[...,None]*.0);c=c*(1-pul[...,None])+mixc(['e2703a','d2501f'],b)*pul[...,None]
sd=np.zeros((N,N),np.float32);q=np.random.default_rng(8)
for i in range(6):
    for k in range(7):t=(i+.5)/6*2*np.pi+q.uniform(-.34,.34)+0;rr=q.uniform(.30,.68)/2;cx,cy=.5+rr*np.cos(t),.5+rr*np.sin(t);dx,dy=x-cx,y-cy;u=dx*np.cos(t)+dy*np.sin(t);w=-dx*np.sin(t)+dy*np.cos(t);sd=np.maximum(sd,np.clip((1-np.hypot(u/.022,w/.011))*3,0,1))
c=c*(1-sd[...,None])+hx('f0d79a')*sd[...,None];sw(np.where((r_>.93)[...,None],hx('a31710'),c),sd*.8-pul*.5+b*.2) # 3 paradajka
sw(mixc(['f6bd45','eda62c','e3921d'],a*.6+d*.2),a*.2) # 4 syr
sw(mixc(['f4cf76','e9b548','d99a2e','a8661c'],b*.35+d*.2+np.clip(np.abs(y-.5)*2-.55,0,1)*.9),d*.7) # 5 hranolka
sw(mixc(['f3d68c','e8c169','d9a94a'],a*.5+np.abs(np.sin(y*np.pi*9))*.35),np.abs(np.sin(y*np.pi*9))*.5) # 6 cestoviny
sp=spots(90,.006,.016,9);ol=spots(26,.02,.05,10,.6);c=mixc(['cf3f16','b02a0e','861808'],a*.6+b*.4);c=c*(1-.55*sp[...,None]*(b>.5)[...,None]);c=c+ol[...,None]*np.array(hx('e07a28'))*.25;sw(c,b*1.2+sp*.5) # 7 omáčka
ol=spots(44,.015,.05,11,.5);sp=spots(60,.006,.012,12);c=mixc(['8a431a','6c2e10','4a1c09'],a*.6+b*.4);c=c*(1-.28*ol[...,None])+np.array(hx('d98a34'))*.28*ol[...,None];c=c*(1-sp[...,None])+hx('3f5a1c')*sp[...,None];sw(c,b*.7+ol*.3) # 8 guláš
sw(mixc(['f0dc9a','e6c873','cfa74c'],a*.5+d*.35),d*.5+b*.3) # 9 zemiak
ring=np.clip(1-np.abs(r_-.45)*9,0,1);sw(mixc(['f2913a','e2741e','c75a10'],a*.5+d*.2)*(1+.12*ring[...,None]),d*.3) # 10 mrkva
sw(mixc(['a4c94e','7fae32','568a20'],a*.5+b*.3),b*.5) # 11 hrášok
sw(mixc(['f8ecc4','efdda6','dcc27e'],a*.5+b*.3+d*.1),b*.8+d*.4) # 12 kaša
k=st(F(5,18,13));sw(mixc(['e0a046','c67a28','9c4f16','5f290c'],k*.75+a*.25),k*2.) # 13 kura
ho=spots(120,.006,.022,14);sw(mixc(['f6e6bf','ecd4a0'],a)*(1-.28*ho[...,None]),-ho) # 14 striedka
sw(mixc(['b0182a','8f0f20','6a0816'],a*.6),a*.2) # 15 želé, čerešne
A=np.zeros((2048,2048,3),np.float32);Nn=np.zeros((2048,2048,3),np.float32)
for i in range(16):r,c=divmod(i,4);A[r*512:r*512+512,c*512:c*512+512]=S_[i];Nn[r*512:r*512+512,c*512:c*512+512]=nrm(Hh[i]*3.2,1.)
wr('cf_fd',A,90);wr('cf_fd_n',cv2.resize(Nn,(1024,1024),interpolation=cv2.INTER_AREA),88)
# ---- tabule a plagáty 2048 x 2048
S=2;I=Image.new('RGB',(4096,4096),(32,36,33));D=ImageDraw.Draw(I)
CR=(236,230,210);YL=(236,190,96);RD=(206,92,70);GN=(150,190,120)
def t(cx,cy,s,k,col,fn=AN,an='mm'):D.text((cx*S,cy*S),s,font=ImageFont.truetype(fn,k*S),fill=col,anchor=an)
def R_(a,b,c_,d,fill,o=None,w=2,r=0):D.rounded_rectangle((a*S,b*S,c_*S,d*S),r*S,fill=fill,outline=o,width=w*S)
def L_(ps,col,w=4,cl=0):D.line([(p*S,q*S) for p,q in(ps+[ps[0]] if cl else ps)],fill=col,width=int(w*S),joint='curve')
def E_(cx,cy,a,b,col=None,o=None,w=3):D.ellipse(((cx-a)*S,(cy-b)*S,(cx+a)*S,(cy+b)*S),fill=col,outline=o,width=w*S)
arc=lambda cx,cy,a,b,t0,t1,n=24:[(cx+a*math.cos(t0+(t1-t0)*i/n),cy+b*math.sin(t0+(t1-t0)*i/n)) for i in range(n+1)]
M_=[('BURGER','with fries. Looks like meat.'),('SPAGHETTI','with red sauce. Probably tomato.'),('STEW',"chef's secret. Do not ask.")]
for i,(n,s) in enumerate(M_): # 1340 x 300
    b=i*304;R_(0,b,1340,b+300,(34,40,36));t(470,b+108,n,128,YL);t(470,b+214,s,35,CR,SA);L_([(130,b+262),(810,b+262)],(120,130,118),3);cx,cy=1080,b+160
    if i==0:
        L_(arc(cx,cy-14,120,84,math.pi,2*math.pi),YL,6);L_([(cx-120,cy-14),(cx+120,cy-14)],YL,6);L_([(cx-130+q*13,cy+2+(8 if q%2 else -4)) for q in range(21)],GN,6);R_(cx-116,cy+18,cx+116,cy+42,(34,40,36),RD,5,10);R_(cx-118,cy+50,cx+118,cy+84,(34,40,36),YL,6,14);[E_(cx+q,cy+w,6,3,None,CR,2) for q,w in((-60,-52),(-20,-74),(24,-62),(62,-46),(-36,-36),(36,-34))]
    elif i==1:
        L_(arc(cx,cy+36,150,52,0,2*math.pi,48),CR,6)
        for q in range(9):L_(arc(cx-46+q*11,cy+4+5*(q%3),58,34+4*(q%2),q*.5,q*.5+4.4),YL,4)
        for q,w in((-34,-34),(14,-46),(46,-22)):E_(cx+q,cy+w,20,18,(34,40,36),RD,6)
    else:
        L_(arc(cx,cy-6,140,34,0,2*math.pi,48),CR,6);L_(arc(cx,cy-6,140,104,0,math.pi),CR,6)
        for q in(-50,0,50):L_([(cx+q+12*math.sin(w*.13),cy-52-w) for w in range(0,64,4)],(170,178,170),4)
        L_(arc(cx,cy-4,100,20,0,2*math.pi,40),RD,4)
    R_(-4,b-4,1344,b+2,(20,20,20))
def post(i,bg,ln):a=1352+(i%2)*348;b=(i//2)*480;R_(a,b,a+340,b+472,bg);R_(a+12,b+12,a+328,b+460,bg,ln,3);return a,b
a,b=post(0,(60,104,62),CR);t(a+170,b+90,'EAT YOUR',72,CR);t(a+170,b+180,'GREENS',98,YL);[ (L_(arc(a+170+q*60,b+320,30,34,2.4,7.0),CR,7),E_(a+170+q*60,b+320,26,30,(140,186,84))) for q in(-1,0,1)];t(a+170,b+420,'even the grey ones',18,CR,SA)
a,b=post(1,(150,52,38),CR);t(a+170,b+80,'NO FOOD',86,CR);t(a+170,b+180,'FIGHTS',104,YL);E_(a+170,b+318,74,62,(222,160,82));L_([(a+96,b+334),(a+244,b+334)],(96,54,26),16);L_([(a+70,b+388),(a+270,b+250)],CR,14);t(a+170,b+428,'we remember 1987',18,CR,SA)
a,b=post(2,(222,206,166),(70,52,36));t(a+170,b+86,'TRAYS',104,(70,52,36));t(a+170,b+186,'GO HERE',74,(150,52,38));L_([(a+170,b+250),(a+170,b+390)],(70,52,36),22);L_([(a+110,b+336),(a+170,b+400),(a+230,b+336)],(70,52,36),22);t(a+170,b+436,'not on the floor',18,(70,52,36),SA)
a,b=post(3,(44,62,92),YL);t(a+170,b+90,'MILK',118,CR);t(a+170,b+190,'MAKES BONES',50,YL);R_(a+112,b+262,a+228,b+400,(238,234,222));D.polygon([((a+q)*S,(b+w)*S) for q,w in((112,262),(228,262),(204,224),(136,224))],fill=(200,206,210));t(a+170,b+336,'MILK',40,(44,62,92));t(a+170,b+434,'you need them on Mondays',16,CR,SA)
# automat 560 x 980 na (0,940)
R_(0,940,560,1920,(126,34,26));R_(18,958,542,1100,(30,36,40),YL,4,10);t(280,1030,'COLD STUFF',84,YL);R_(40,1120,390,1790,(20,24,26),(196,186,160),6,8)
q=np.random.default_rng(4)
for j in range(6):
    for i in range(5):
        cx=78+i*68;cy=1172+j*106;c=[(176,54,40),(212,160,60),(70,120,96),(60,92,130),(196,186,164)][(i+j*2)%5]
        if j%2:R_(cx-22,cy-34,cx+22,cy+36,c,None,0,5);R_(cx-22,cy-8,cx+22,cy+12,CR)
        else:E_(cx,cy+2,20,36,c);R_(cx-8,cy-42,cx+8,cy-24,(200,196,180))
    R_(44,1214+j*106,386,1222+j*106,(150,146,130))
R_(412,1130,526,1330,(196,186,160),(40,36,30),4,6);[R_(424+i*34,1146+j*42,450+i*34,1178+j*42,(60,62,60),None,0,4) for i in range(3) for j in range(4)];R_(430,1380,508,1400,(20,20,20));t(469,1440,'50c',30,YL);R_(60,1810,370,1890,(16,16,16),(196,186,160),4,8);t(469,1560,'KICK\nHERE'.split('\n')[0],32,CR);t(469,1600,'HERE',32,CR)
# mliečna krabička 128 x 160: predok; hodiny
R_(600,940,760,1140,(236,234,226));R_(600,1010,760,1090,(52,84,128));t(680,1050,'MILK',50,CR);t(680,975,'BLACKWOOD',20,(52,84,128));t(680,1115,'DAIRY',22,(52,84,128))
def hills(x0,y0,w,h):
    for i in range(h*S):k=i/(h*S);D.line((x0*S,y0*S+i,(x0+w)*S,y0*S+i),fill=tuple(int(a*(1-k)+b*k) for a,b in zip((96,126,150),(232,196,140))))
    for j,c in enumerate(((120,134,116),(92,116,80),(64,90,54))):b_=y0+h*(.42+.15*j);D.polygon([((x0)*S,(y0+h)*S)]+[((x0+p)*S,(b_+h*.06*math.sin(p/w*6+j*2)+h*.03*math.sin(p/w*17+j))*S) for p in range(0,w+1,6)]+[((x0+w)*S,(y0+h)*S)],fill=c)
hills(600,1160,1200,420) # veľká nástenná maľba: údolie s rozprestretým stolom
for p,q_,k in((700,1390,1.),(820,1420,1.2),(1650,1400,1.1)):R_(p-7*k,q_-10,p+7*k,q_+80*k,(70,50,34));E_(p,q_-40*k,58*k,62*k,(176,98,40));E_(p-18*k,q_-56*k,30*k,30*k,(204,130,58))
R_(1060,1330,1230,1450,(132,70,50));D.polygon([(p*S,q*S) for p,q in((1040,1332),(1145,1262),(1250,1332))],fill=(62,48,46));[R_(1080+i*38,1356,1102+i*38,1390,(240,204,120)) for i in range(4)];R_(1420,1480,1620,1492,(150,96,54));[L_([(1440+i*160,1490),(1434+i*160,1540)],(110,70,40),7) for i in(0,1)];[E_(1450+i*36,1470,13,15,c) for i,c in enumerate(((198,66,46),(226,172,70),(198,66,46),(110,150,70),(226,172,70)))]
a=np.asarray(I.resize((2048,2048),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(2048,6,6,411);f2=fbm(2048,6,30,412);a*=(.82+.32*f)[...,None];a[:912,:1340]+=(np.clip(f2-.5,0,1)*46)[:912,:1340,None];wr('cf_sgn',a,90)
