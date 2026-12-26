# atlas nemocnice, kina, knižnice a garáže (i4sg) + koberec kina (cink)
s=open('pltex.py').read();exec(s[:s.index('Q=[]\n')]);b=s.index('def brd');exec('Q=[]\n'+s[b:s.index("try:\n")].split("brd(340")[0])
from scipy.ndimage import gaussian_filter as gfl
U_=json.load(open('cfsg.json'))['mis'];a_=Image.open('rt/cfsg.jpg');ron_=a_.crop((int(U_[0]*W),int((1-U_[3])*W),int(U_[2]*W),int((1-U_[1])*W))).crop((54,94,305,376))
IV=(240,236,222);NV=(24,44,78);RDc=(184,36,30);TL=(30,110,120);GN=(40,92,60);GD=(214,170,80);OR=(232,128,40)
T_=lambda t,x,y,f,c=None,a='mm':(t,x,y,f,c,a)
# --- nemocnica
brd(760,130,(236,242,244),TL,[T_('RECEPTION',380,66,bl(100))],'hre');brd(420,120,(236,242,244),TL,[T_('WARD 3',210,62,bl(84))],'hwd');brd(420,120,(236,242,244),TL,[T_('EXAM ROOM',210,62,bl(76))],'hex');brd(420,120,(240,210,60),BK,[T_('X-RAY',210,62,bl(84))],'hxr')
brd(320,430,IV,BK,[T_('E',160,70,an(130)),T_('F P',160,165,an(82)),T_('T O Z',160,236,an(58)),T_('L P E D',160,292,an(42)),T_('P E C F D',160,336,an(30)),T_('if you can read this',160,374,bl(24)),T_('stop squinting',160,402,bl(20))],'hey')
im,d=brd(320,430,(120,196,206),NV,[T_('WASH',160,60,bl(90),IV),T_('YOUR HANDS',160,120,bl(58),IV),T_('Yes, you.',160,392,cv(54),IV)],'hp1');[d.ellipse((x-r,y-r,x+r,y+r),outline=IV,width=5) for x,y,r in((110,210,34),(190,190,24),(220,260,44),(130,290,28),(170,330,16),(80,330,20))]
im,d=brd(320,430,(236,226,196),RDc,[T_('FEELING BAD?',160,56,bl(62)),T_('Take a number.',160,320,bl(48),BK),T_('FEELING WORSE?',160,362,bl(34),RDc),T_('Take two.',160,398,bl(36),BK)],'hp2');d.rounded_rectangle((90,110,230,270),30,fill=RDc);d.rectangle((146,130,174,250),fill=IV);d.rectangle((106,176,214,204),fill=IV)
def xr(n,f):
    k=np.zeros((420,320),np.float32);im=Image.fromarray(k);d=ImageDraw.Draw(im);f(d);a=np.array(im);a=gfl(a,2.2)+.35*gfl(a,14);r=np.random.default_rng(3);a=a+r.normal(0,.02,a.shape)+.10;a=np.clip(a,0,1)[...,None];Q.append((n,Image.fromarray(np.clip(np.array([150,200,230])*a+np.array([14,26,40]),0,255).astype(np.uint8))))
def rib(d):
    d.rounded_rectangle((150,30,170,390),8,fill=.8)
    for i in range(9):
        y=70+i*30;w=70+18*math.sin(i/8*3.1)+20;[d.arc((160-w if s<0 else 160,y-20,160 if s<0 else 160+w,y+44),180 if s<0 else 270,270 if s<0 else 360,fill=.6,width=9) or d.arc((160-w if s<0 else 160-w*.0,y-30,160 if s<0 else 160+w,y+40),90 if s<0 else 0,180 if s<0 else 90,fill=.42,width=7) for s in(-1,1)]
    d.line((60,60,150,48),fill=.7,width=11);d.line((260,60,170,48),fill=.7,width=11);d.ellipse((150,170,215,260),fill=.35)
def hnd(d):
    d.polygon((110,380,210,380,200,280,240,190,80,190,120,280),fill=.22)
    for i,(x,y,a) in enumerate(((84,196,-.35),(122,180,-.12),(160,176,0),(198,186,.14),(238,240,.55))):
        L=(64,46,30) if i<4 else(50,38);px,py=(x,y);qx,qy=130+i*16,300;d.line((qx,qy,px,py),fill=.62,width=13)
        for l in L:nx,ny=px+math.sin(a)*l,py-math.cos(a)*l;d.line((px+math.sin(a)*5,py-math.cos(a)*5,nx,ny),fill=.75,width=11);px,py=nx,ny
    [d.ellipse((120+k%4*20,302+k//4*18,140+k%4*20,320+k//4*18),fill=.6) for k in range(8)];d.line((140,345,136,412),fill=.7,width=20);d.line((182,345,186,412),fill=.7,width=17)
def skl(d):d.ellipse((66,40,254,250),fill=.5);d.rounded_rectangle((112,200,208,330),22,fill=.5);d.ellipse((94,150,146,204),fill=.08);d.ellipse((174,150,226,204),fill=.08);d.polygon((160,196,146,232,174,232),fill=.08);[d.rectangle((116+i*13,258,126+i*13,296),fill=.85) for i in range(7)];d.line((112,276,208,276),fill=.05,width=4);d.ellipse((140,90,180,120),fill=.95)
xr('xr1',rib);xr('xr2',hnd);xr('xr3',skl)
im=Image.new('RGB',(320,240),(4,14,10));d=ImageDraw.Draw(im);[d.line((0,y,320,y),fill=(10,34,24)) for y in range(0,240,24)];P=[]
for x in range(320):t=(x%80)/80;y=110-(60 if .42<t<.46 else -22 if .46<=t<.50 else 10*math.sin((t-.6)*12) if .6<t<.86 else 0);P.append((x,y))
d.line(P,fill=(70,255,140),width=4);d.text((250,196),'72',font=an(56),fill=(70,255,140),anchor='mm');d.line([(x,185+10*math.sin(x/12)) for x in range(200)],fill=(80,190,255),width=3);Q.append(('ecg',im))
im=Image.new('RGB',(330,560),(30,60,120));d=ImageDraw.Draw(im);d.rectangle((16,70,236,470),fill=(230,238,240));d.text((165,36),'SNACKS',font=an(54),fill=IV,anchor='mm')
for r in range(5):
    d.rectangle((16,140+r*76,236,146+r*76),fill=(120,126,134))
    for c in range(5):k=R.choice([(200,50,40),(230,180,50),(60,140,80),(120,60,140),(230,120,40),(60,110,190)]);d.rounded_rectangle((24+c*42,84+r*76,58+c*42,140+r*76),5,fill=k);d.rectangle((28+c*42,104+r*76,54+c*42,118+r*76),fill=(250,246,230))
d.rectangle((248,120,318,190),fill=(16,20,26));d.text((283,154),'2 €',font=bl(40),fill=(90,255,160),anchor='mm');[d.rounded_rectangle((252+(i%3)*23,210+i//3*26,270+(i%3)*23,230+i//3*26),3,fill=(190,196,204)) for i in range(9)];d.rectangle((40,492,220,540),fill=(14,20,34));Q.append(('ven',im))
im=Image.new('RGB',(220,300),(120,84,50));d=ImageDraw.Draw(im);d.rectangle((14,30,206,288),fill=IV);d.rectangle((70,10,150,40),fill=(170,176,184));[d.line((28,70+i*22,R.randrange(120,190),70+i*22),fill=(60,70,110),width=3) for i in range(9)];Q.append(('hcl',im))
brd(300,300,IV,BK,[],'clk');im,d=Q[-1][1],ImageDraw.Draw(Q[-1][1]);d.rectangle((0,0,300,300),fill=(236,238,240));[d.line((150+118*math.cos(a),150+118*math.sin(a),150+(136)*math.cos(a),150+136*math.sin(a)),fill=BK,width=8) for a in[k*math.pi/6 for k in range(12)]];d.line((150,150,96,110),fill=BK,width=12);d.line((150,150,186,52),fill=BK,width=8);d.ellipse((140,140,160,160),fill=RDc)
# --- kino: plagáty vymyslených filmov
def pst(n,bg,f,T):
    im=Image.new('RGB',(320,460),bg);d=ImageDraw.Draw(im);f(d,im);[d.text((x,y),t,font=ft,fill=c,anchor='mm',stroke_width=2,stroke_fill=(16,12,14)) for t,x,y,ft,c in T];a=np.array(im,np.float32)*(1.05-.25*np.linspace(0,1,460)[:,None,None])+np.random.default_rng(1).normal(0,4,(460,320,1));Q.append((n,Image.fromarray(np.clip(a,0,255).astype(np.uint8))))
def f1(d,im):
    [d.ellipse((R.randrange(320),R.randrange(300),0,0)[:2]*1+(0,0),fill=None) if 0 else None];r=random.Random(3)
    for i in range(70):x,y=r.randrange(320),r.randrange(330);d.rectangle((x,y,x+2,y+2),fill=(230,230,250))
    d.ellipse((190,30,290,130),fill=(230,214,150));d.polygon((70,460,250,460,180,250,150,250),fill=(240,130,40));d.polygon((110,460,215,460,172,250,156,250),fill=(255,220,120));d.rounded_rectangle((132,120,196,262),26,fill=(226,226,230));d.polygon((132,150,164,80,196,150),fill=RDc);d.polygon((132,220,104,276,132,262),fill=RDc);d.polygon((196,220,224,276,196,262),fill=RDc);d.ellipse((150,158,178,186),fill=(80,160,200))
pst('po1',(24,26,64),f1,[('THE ROCKET MAN',160,340,an(46),(255,214,90)),('FROM NOWHERE',160,392,an(46),(255,214,90)),('He left. Nobody noticed.',160,436,cv(34),IV)])
def f2(d,im):
    d.rectangle((0,250,320,460),fill=(120,40,34));[d.rectangle((x,300-h,x+34,460),fill=(48,30,44)) for x,h in((0,40),(38,90),(76,20),(210,70),(250,30),(288,110))];d.ellipse((80,90,250,270),fill=(120,130,150));d.ellipse((170,50,250,130),fill=(96,150,120));d.polygon((244,84,290,98,244,110),fill=GD);d.ellipse((204,74,226,96),fill=(250,120,40));d.ellipse((211,81,220,90),fill=BK);d.polygon((90,160,20,120,60,220),fill=(90,100,120));[d.line((x,262,x-6,310),fill=OR,width=8) for x in(140,186)]
pst('po2',(226,140,60),f2,[('ATTACK OF THE',160,352,an(38),IV),('GIANT PIGEON',160,398,an(50),(255,230,110)),('It wants your sandwich.',160,440,cv(32),IV)])
def f3(d,im):d.rectangle((0,300,320,460),fill=(14,18,26));d.ellipse((60,70,260,270),fill=(210,216,220));d.polygon((0,460,130,250,190,250,320,460),fill=(30,36,48));d.rounded_rectangle((112,130,208,300),16,fill=(18,20,28));d.ellipse((138,160,182,204),fill=(255,230,140));[d.line((160,204+i*26,160,216+i*26),fill=(90,90,100),width=6) for i in range(9)]
pst('po3',(30,44,70),f3,[('LAST TRAIN',160,350,an(54),IV),('TO BLACKWOOD',160,402,an(40),(200,70,60)),('One way only.',160,440,cv(34),IV)])
def f4(d,im):d.rectangle((60,50,260,300),fill=(150,154,166));d.line((160,50,160,300),fill=(60,62,74),width=6);[d.ellipse((x-34,150,x+34,218),fill=c) or d.rounded_rectangle((x-44,212,x+44,300),18,fill=e) for x,c,e in((118,(220,170,140),(40,60,110)),(204,(226,180,150),(180,50,80)))];d.polygon((160,96,128,68,140,50,160,64,180,50,192,68),fill=RDc)
pst('po4',(230,170,180),f4,[('LOVE IN',160,340,an(46),IV),('ELEVATOR FOUR',160,390,an(42),(255,240,200)),('Going down.',160,436,cv(36),IV)])
brd(700,150,(20,14,18),(255,220,110),[T_('NOW SHOWING',350,78,an(100))],'cns');brd(560,150,(120,24,26),(255,220,110),[T_('TICKETS 3 €',280,78,an(92))],'cti');brd(420,130,(20,14,18),(255,220,110),[T_('HALL 1',210,68,an(92))],'cha')
brd(620,320,(24,18,20),IV,[T_('POPCORN',30,60,bl(64),None,'lm'),T_('2 €',590,60,bl(64),GD,'rm'),T_('LEMONADE',30,130,bl(64),None,'lm'),T_('1 €',590,130,bl(64),GD,'rm'),T_('HOT DOG',30,200,bl(64),None,'lm'),T_('do not',590,200,cv(60),RDc,'rm'),T_('No refunds. No seconds.',310,276,cv(46),(200,196,180))],'cmn')
brd(400,110,(30,20,80),(120,240,255),[T_('STAR DUST',200,58,an(82))],'ccm');im=Image.new('RGB',(300,240),(6,6,20));d=ImageDraw.Draw(im);[d.rectangle((x,y,x+2,y+2),fill=(200,200,255)) for x,y in[(R.randrange(300),R.randrange(240)) for _ in range(60)]];[d.ellipse((x,y,x+r,y+r),fill=(150,120,90)) for x,y,r in((40,40,40),(180,60,56),(110,120,30))];d.polygon((150,190,136,220,164,220),fill=(120,240,255));d.text((150,20),'INSERT COIN',font=bl(34),fill=(255,220,90),anchor='mm');Q.append(('csc',im))
im=Image.new('RGB',(200,240),(250,246,236));d=ImageDraw.Draw(im);[d.rectangle((x,0,x+20,240),fill=RDc) for x in range(0,200,40)];d.ellipse((30,70,170,170),fill=(255,226,120));d.text((100,120),'POP',font=an(64),fill=RDc,anchor='mm');Q.append(('cpb',im))
# --- knižnica
for n,t in(('lb1','ROCKETS'),('lb2','HISTORY'),('lb3','FICTION'),('lb4','LAW'),('lb5','NATURE'),('lb6','ART')):brd(360,90,(70,44,28),GD,[T_(t,180,47,bl(64))],n)
brd(460,240,IV,BK,[T_('SILENCE',230,84,an(110)),T_('The books are sleeping.',230,190,cv(50),RDc)],'lsi');brd(420,150,(70,44,28),GD,[T_('NEWSPAPERS',210,52,bl(68)),T_('1951 to last Tuesday',210,112,cv(42))],'lnw');brd(420,150,IV,BK,[T_('DUE BACK',210,48,bl(64)),T_('yesterday',210,106,cv(64),RDc)],'ldu')
im,d=brd(300,400,(26,38,84),IV,[T_('ROCKETRY',150,56,an(60)),T_('FOR BEGINNERS',150,108,an(38)),T_('and other people',150,352,cv(40),GD),T_('with no friends',150,382,cv(40),GD)],'lbk');d.polygon((150,140,126,196,126,280,174,280,174,196),fill=IV);d.polygon((150,140,130,186,170,186),fill=RDc);d.polygon((132,280,168,280,150,334),fill=OR)
im=Image.new('RGB',(420,560),(222,212,186));d=ImageDraw.Draw(im);d.text((210,44),'The Blackwood Gazette',font=bl(48),fill=BK,anchor='mm');d.line((14,76,406,76),fill=BK,width=3);d.text((210,116),'LOCAL BOY',font=an(56),fill=BK,anchor='mm');d.text((210,176),'STILL MISSING',font=an(56),fill=BK,anchor='mm');im.paste(ron_.resize((170,190)).convert('L').convert('RGB'),(20,216)) if 'ron_' in globals() else d.rectangle((20,216,190,406),fill=(120,116,106));[d.line((206,222+i*13,R.randrange(360,402),222+i*13),fill=(90,84,74),width=3) for i in range(15)];[d.line((20,422+i*13,R.randrange(340,402),422+i*13),fill=(90,84,74),width=3) for i in range(10)];Q.append(('lnp',im))
def bks(n,sd): # rad chrbtov kníh
    r=random.Random(sd);im=Image.new('RGB',(620,150),(24,16,12));d=ImageDraw.Draw(im);x=0
    while x<612:
        w=r.randrange(12,34);h=r.randrange(104,146);c=r.choice([(110,34,30),(34,58,92),(46,84,56),(150,120,70),(70,46,34),(200,190,166),(92,40,84),(30,34,40),(176,92,40),(60,90,96),(130,130,120)]);k=r.uniform(.75,1.15);c=tuple(min(255,int(v*k)) for v in c);d.rectangle((x,150-h,x+w-2,150),fill=c);d.line((x+2,150-h,x+2,150),fill=tuple(min(255,int(v*1.35)) for v in c));d.line((x+w-3,150-h,x+w-3,150),fill=tuple(int(v*.55) for v in c));e=GD if sum(c)<330 else(60,40,30)
        if w>16:d.rectangle((x+4,150-h+16,x+w-6,150-h+19),fill=e);d.rectangle((x+4,150-24,x+w-6,150-21),fill=e);[d.rectangle((x+w//2-3,150-h+30+q*9,x+w//2+2,150-h+35+q*9),fill=e) for q in range(min(6,(h-60)//9))]
        x+=w+(r.randrange(8,26) if r.random()<.04 else 0)
    Q.append((n,im))
for i in range(6):bks(f'bk{i}',i+3)
im=Image.new('RGB',(520,300),(150,186,200));d=ImageDraw.Draw(im);r_=np.random.default_rng(8);nz=gfl(r_.normal(0,1,(300,520)),26);nz=(nz-nz.min())/(nz.max()-nz.min());a=np.array(im);a[nz>.54]=(176,164,110);a[nz>.62]=(120,140,84);a[nz>.74]=(150,110,70);im=Image.fromarray(a);d=ImageDraw.Draw(im);[d.line((x,0,x,300),fill=(110,140,150)) for x in range(0,520,52)];[d.line((0,y,520,y),fill=(110,140,150)) for y in range(0,300,50)];d.rectangle((0,0,519,299),outline=(70,44,28),width=10);d.text((260,278),'THE WORLD (approximately)',font=bl(28),fill=BK,anchor='mm');Q.append(('lwm',im))
# --- garáž
brd(360,430,(230,196,60),BK,[T_('RULES',180,50,an(76)),T_('1. No questions.',30,130,bl(44),None,'lm'),T_('2. No police.',30,186,bl(44),None,'lm'),T_('3. No refunds.',30,242,bl(44),None,'lm'),T_('4. The car was',30,298,bl(44),None,'lm'),T_('always this color.',30,342,bl(44),None,'lm'),T_('Derek',250,396,cv(56),RDc)],'gru')
brd(420,320,(30,32,36),IV,[T_('PAINT JOB',28,50,bl(56),None,'lm'),T_('15 €',392,50,bl(56),GD,'rm'),T_('DENTS OUT',28,116,bl(56),None,'lm'),T_('10 €',392,116,bl(56),GD,'rm'),T_('NEW PLATES',28,182,bl(56),None,'lm'),T_('shh',392,182,cv(60),RDc,'rm'),T_('Cash only. Always.',210,266,cv(48),(190,186,170))],'gpr')
for i,(t,c) in enumerate((('BLK 417',(236,236,226)),('HERO 0',(236,214,120)),('NO 1 ME',(206,222,236)),('OOPS 33',(236,236,226)))):
    im,d=brd(300,90,c,NV,[T_(t,150,48,bl(80))],f'gp{i}');d.rounded_rectangle((4,4,295,85),10,outline=NV,width=4)
im=Image.new('RGB',(960,420),(176,140,92));d=ImageDraw.Draw(im);[d.ellipse((x,y,x+4,y+4),fill=(70,50,30)) for x in range(12,960,24) for y in range(12,420,24)] # tabuľa s náradím
MT=(196,200,206)
for i in range(9):x=40+i*34;L=230-i*16;d.rounded_rectangle((x,40,x+12,40+L),4,fill=MT);d.ellipse((x-8,28,x+20,56),fill=MT);d.ellipse((x-1,24,x+13,42),fill=(176,140,92));d.ellipse((x-6,28+L,x+18,52+L),fill=MT);d.ellipse((x+1,35+L,x+11,46+L),fill=(176,140,92))
for i,c in enumerate((RDc,GD,(40,90,160),RDc,(40,120,70))):x=370+i*36;d.rounded_rectangle((x,40,x+20,120),6,fill=c);d.rectangle((x+7,120,x+13,220-i*14),fill=MT)
d.rounded_rectangle((570,60,590,250),5,fill=(120,72,40));d.rounded_rectangle((540,36,622,82),6,fill=(90,94,100));d.rounded_rectangle((660,50,676,240),5,fill=RDc);d.polygon((640,46,700,46,700,84,664,84),fill=(120,124,130));d.line((740,60,900,60),fill=(120,72,40),width=26);d.polygon((740,72,900,72,900,100,740,128),fill=MT);d.ellipse((730,160,840,270),outline=(30,30,34),width=18);d.ellipse((850,170,930,250),outline=RDc,width=14)
[d.rounded_rectangle((40+i*70,320,96+i*70,392),6,fill=c) or d.rectangle((46+i*70,340,90+i*70,366),fill=IV) for i,c in enumerate((RDc,(40,90,160),GD,(40,120,70),(60,60,64),OR,(150,150,150),RDc,(40,90,160),(110,70,40),GD,(60,60,64)))];Q.append(('gtl',im))
im,d=brd(300,420,IV,BK,[T_('DECEMBER',150,250,bl(56),RDc)],'gca');d.rectangle((10,10,290,220),fill=(120,170,200));d.rectangle((10,150,290,220),fill=(90,120,70));d.rounded_rectangle((50,110,250,176),14,fill=RDc);d.polygon((90,112,112,74,190,74,214,112),fill=RDc);d.polygon((102,110,118,82,184,82,202,110),fill=(200,226,236));[d.ellipse((x,150,x+44,194),fill=BK) or d.ellipse((x+12,162,x+32,182),fill=MT) for x in(72,184)];[d.text((38+(i%7)*37,290+i//7*28),str(i+1),font=bl(26),fill=BK,anchor='mm') for i in range(31)]
im,d=brd(200,300,(40,80,190),IV,[T_('NITRO',100,70,an(70)),T_('N2O',100,140,an(56),GD),T_('do not lick',100,210,cv(38)),T_('seriously',100,246,cv(38))],'gno')
brd(520,120,(32,34,38),OR,[T_('SPARE PARTS  ·  NO QUESTIONS',260,62,bl(46))],'gsp')
SH=dict(hre=.7,cns=.75,cti=.75,cmn=.75,gtl=.95,lsi=.75,lnw=.8,ldu=.7,cha=.75,gp0=.6,gp1=.6,gp2=.6,gp3=.6,clk=.6,hcl=.6,lbk=.75,cpb=.6,ven=.9)
Q=[(n,q.resize((round(q.size[0]*SH[n]),round(q.size[1]*SH[n])),3) if n in SH else q.resize((round(q.size[0]*.76),round(q.size[1]*.76)),3)) for n,q in Q];pack('i4sg',Q,(80,72,64))
# koberec kina 512×512 opakovateľný
n=512;im=Image.new('RGB',(n*2,n*2),(84,16,24));d=ImageDraw.Draw(im);r=random.Random(5)
for k in range(26):
    x,y,a,s_=r.randrange(n*2),r.randrange(n*2),r.random()*6.28,r.uniform(24,60);c=r.choice([(222,170,60),(40,110,130),(200,84,40),(150,40,90)])
    for ox in(-n*2,0,n*2):
        for oy in(-n*2,0,n*2):
            if k%3:d.polygon([(x+ox+(s_ if i%2==0 else s_*.42)*math.cos(a+i*math.pi/5),y+oy+(s_ if i%2==0 else s_*.42)*math.sin(a+i*math.pi/5)) for i in range(10)],fill=c)
            else:d.arc((x+ox-s_,y+oy-s_,x+ox+s_,y+oy+s_),0,250,fill=c,width=9)
im=im.resize((n,n),3);a=np.array(im,np.float32)+np.random.default_rng(2).normal(0,9,(n,n,1));Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('rt/cink.jpg',quality=92);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('web/a/cink.jpg',quality=86)
