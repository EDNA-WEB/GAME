# textúry novej triedy -> rt/tr_* (vlastné kresby)
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
fnt=lambda k:next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if k in f)
SE,SA,NA=fnt('DejaVuSerif-Bold'),fnt('DejaVuSans-Bold'),fnt('LiberationSansNarrow-Bold') if any('LiberationSansNarrow-Bold' in f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)) else fnt('DejaVuSansCondensed-Bold')
# tabuľa: zotretá krieda, 4,0 x 1,4 m
W,H=1536,544;f=cv2.resize(fbm(1024,6,3,71),(W,H));y,x=np.mgrid[0:H,0:W].astype(np.float32)
c=np.ones((H,W,3),np.float32)*hx('1f3a30');sm=np.zeros((H,W),np.float32);R1=np.random.default_rng(8)
for i in range(46):
    cx,cy=R1.uniform(0,W),R1.uniform(40,H-40);a=R1.normal(0,.35);L=R1.uniform(120,420);w=R1.uniform(18,46);u=(x-cx)*math.cos(a)+(y-cy)*math.sin(a);v=-(x-cx)*math.sin(a)+(y-cy)*math.cos(a)+18*np.sin(u/70+i)
    sm+=np.exp(-(v/w)**4)*np.clip(1-(u/L)**4,0,1)*R1.uniform(.05,.20)*(.55+.45*np.sin(v*1.3+f*30))
sm=np.clip(sm,0,.55)*(.5+f);c=c*(1-sm[...,None]*.62)+hx('b9c4b8')*sm[...,None]*.62
g=Image.new('L',(W,H),0);D=ImageDraw.Draw(g)
HW2=ImageFont.truetype(fnt('DejaVuSans-Oblique'),40)
for t,p in(('2 + 2',(60,470)),('silence!',(1330,470))):D.text(p,t,font=HW2,fill=255)
gh=cv2.GaussianBlur(np.asarray(g).astype(np.float32)/255,(0,0),2.2);c+=gh[...,None]*20
c*=(.86+.28*f)[...,None];wr('tr_brd',c,90)
# atlas 1024
S=2;W=1024;I=Image.new('RGB',(W*S,W*S),(214,202,172));D=ImageDraw.Draw(I)
B=lambda a,b,c,d,col,o=None,w=1:D.rectangle((a*S,b*S,c*S,d*S),fill=col,outline=o,width=w*S)
t=lambda x,y,q,s,col,p=SE,an='mm':D.text((x*S,y*S),q,font=ImageFont.truetype(p,int(s*S)),fill=col,anchor=an)
E=lambda x,y,r,col,o=None,w=1,ry=None:D.ellipse(((x-r)*S,(y-(ry or r))*S,(x+r)*S,(y+(ry or r))*S),fill=col,outline=o,width=w*S)
# 1 pravidlá 0..240 x 0..340
B(0,0,240,340,(232,222,192),(110,40,30),6);t(120,40,'CLASS RULES',25,(110,34,26))
for i,q in enumerate(('1. Sit.','2. Do not talk.','3. Do not laugh.','4. Do not ask.','5. Have fun.')):t(28,92+i*46,q,21,(40,40,46),SE,'lm')
t(120,320,'BLACKWOOD SCHOOL, 1961',11,(110,34,26))
# 2 slnečná sústava 250..490
B(250,0,490,340,(22,28,48),(150,120,60),5);E(250+120,330,96,(196,132,40));E(370,330,82,(224,164,60))
D.rectangle((250*S,341*S,490*S,360*S),fill=(214,202,172))
for i,(r,c_) in enumerate(((5,(170,150,130)),(8,(214,180,120)),(9,(80,130,170)),(6,(180,80,50)),(20,(200,160,120)),(17,(214,190,130)),(11,(140,190,200)),(11,(70,100,180)))):
    yy=216-i*21;xx=370+math.sin(i*1.9)*84;E(xx,yy,r,c_)
    if i==5:D.arc(((xx-28)*S,(yy-8)*S,(xx+28)*S,(yy+8)*S),0,360,fill=(230,210,160),width=3*S)
t(370,26,'THE SOLAR SYSTEM',19,(236,214,150));t(370,318,'(we are not the middle)',11,(60,30,10))
# 3 čítanie 500..740
B(500,0,740,340,(150,56,40),(236,220,180),5);t(620,60,'READ',58,(240,224,184));t(620,112,'MORE',44,(240,224,184));B(560,150,680,236,(240,224,184));B(560,150,620,236,(222,204,160));[B(568,164+i*13,612,167+i*13,(150,120,90)) or B(628,164+i*13,672,167+i*13,(150,120,90)) for i in range(5)];t(620,272,'Books do not shout',17,(240,224,184));t(620,296,'at you.',17,(240,224,184))
# 4 mucha/telo: rez rakety 750..1010
B(750,0,1010,340,(226,218,190),(40,60,84),5);t(880,30,'HOW A ROCKET WORKS',17,(40,60,84))
P=lambda q,col,o=None:D.polygon([(a*S,b*S) for a,b in q],fill=col,outline=o)
P([(880,52),(912,110),(912,250),(848,250),(848,110)],(198,204,206),(40,60,84));P([(880,52),(912,110),(848,110)],(176,54,40),(40,60,84));P([(848,210),(820,268),(848,250)],(176,54,40));P([(912,210),(940,268),(912,250)],(176,54,40));B(856,122,904,164,(110,150,176),(40,60,84),2);B(856,170,904,240,(214,164,70),(40,60,84),2);P([(860,254),(900,254),(880,300)],(226,130,40))
for yy,q in((80,'nose'),(143,'oxygen'),(205,'fuel'),(278,'noise')):D.line((915*S,yy*S,946*S,yy*S),fill=(40,60,84),width=2*S);t(950,yy,q,13,(40,60,84),SA,'lm')
t(880,324,'Do not try this at school',12,(150,40,30))
# 5 triedna fotografia 0..330 x 370..590
B(0,370,330,590,(60,56,50));B(14,384,316,560,(150,142,124));B(14,470,316,560,(110,102,86))
R2=np.random.default_rng(4)
for r_ in range(3):
    for i in range(9):
        x=34+i*33+(r_%2)*10;yy=540-r_*38;k=int(R2.integers(60,120));E(x,yy+18,14,(k,k-6,k-14),None,1,22);E(x,yy-10,8,(206,180,150),None,1,10);D.pieslice(((x-9)*S,(yy-22)*S,(x+9)*S,(yy-2)*S),180,360,fill=(int(R2.integers(30,120)),50,34))
E(34+4*33+10,540-38-10,9,(150,142,124),None,1,11);t(165,575,'CLASS OF THIS YEAR',13,(220,206,170))
# 6 hodiny 340..600 x 370..630
E(470,500,128,(236,230,212),(60,40,24),6)
for i in range(60):a=i*math.pi/30;r0=100 if i%5==0 else 110;D.line(((470+r0*math.sin(a))*S,(500-r0*math.cos(a))*S,(470+118*math.sin(a))*S,(500-118*math.cos(a))*S),fill=(30,28,26),width=(5 if i%5==0 else 2)*S)
for i in range(1,13):a=i*math.pi/6;t(470+84*math.sin(a),500-84*math.cos(a),str(i),22,(30,28,26))
t(470,545,'TICK & SONS',9,(90,60,40))
# 8 zošity 0..  x 740..900 ; papiere
for i,(c_,q) in enumerate((((60,90,130),'MATHS'),((130,50,40),'ENGLISH'),((70,100,60),'HISTORY'),((190,150,70),'NOTES'))):
    a=i*130;B(a,740,a+120,900,c_,tuple(int(v*.7) for v in c_),3);B(a+22,762,a+98,804,(232,224,200));t(a+60,783,q,13,(40,40,50))
B(530,740,650,900,(240,236,222));[B(540,760+i*12,640 if i%4!=3 else 600,762+i*12,(120,130,160)) for i in range(11)]
B(660,740,780,900,(240,236,222));t(720,800,'F',70,(180,30,24));[B(670,850+i*12,770,852+i*12,(120,130,160)) for i in range(4)]
# 9 riaditeľ v ráme 610..780 x 370..600
B(610,370,780,600,(70,60,44));E(695,600,74,(50,54,66),None,1,90);E(695,470,38,(204,164,130),None,1,46);D.pieslice((655*S,418*S,735*S,500*S),180,360,fill=(80,66,50));D.line((677*S,492*S,713*S,492*S),fill=(110,60,50),width=3*S);[E(x,466,4,(30,26,24)) for x in(681,709)]
D.rectangle((610*S,601*S,780*S,645*S),fill=(214,202,172));B(630,606,760,636,(180,146,70));t(695,621,'Principal Crane',13,(50,36,20))
# 10 oznamy 790..1010 x 370..640
B(790,370,890,500,(240,232,150));[t(840,392+i*24,q,13,(60,50,90),SA) for i,q in enumerate(('LOST:','one tooth.','Finder may','keep it.'))]
B(905,380,1010,520,(238,236,228));t(957,405,'DETENTION',13,(150,30,24));[t(957,430+i*20,q,13,(40,50,80),SA) for i,q in enumerate(('Edward','Edward','Edward','Edward'))]
B(800,515,895,640,(200,216,226));[t(847,540+i*22,q,12,(40,40,60),SA) for i,q in enumerate(('CHOIR','cancelled.','Forever.','Thank you.'))]
B(910,535,1005,640,(236,214,206));t(957,560,'MENU',14,(120,40,30));[t(957,584+i*18,q,11,(50,40,40),SA) for i,q in enumerate(('Mon: soup','Tue: soup','Wed: same soup'))]
# 7 abeceda 0..1024 x 650..730
B(0,650,1024,730,(228,220,196),(80,60,40),3)
for i in range(26):t(20+i*39.4,690,chr(65+i),30,(120,34,26) if i%3==0 else (36,52,70) if i%3==1 else (50,74,44))
a=np.asarray(I.resize((W,W),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(W,6,5,113);f2=fbm(W,5,3,114);a=a*(.80+.32*f)[...,None];d=np.clip((f2-.55)*4,0,1)[...,None]*.18;a=a*(1-d*np.array([1.6,1.1,.7]));a+=((np.random.default_rng(1).random((W,W))-.5)*9)[...,None];wr('tr_pap',a,92)

# korok
f=fbm(512,7,24,211);g=fbm(512,5,60,212);c=np.ones((512,512,3),np.float32)*hx('9a6f42');c*=(.62+.75*f)[...,None];k=np.clip((g-.60)*9,0,1)[...,None];c=c*(1-k*.55)+hx('5a3a20')*k*.55;k=np.clip((.40-g)*9,0,1)[...,None];c=c*(1-k*.4)+hx('c79a62')*k*.4;wr('tr_crk',c,88)
