# textúry domu pani Millerovej -> rt/ml_pap.jpg (vlastné kresby)
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
fnt=lambda k:next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if k in f)
SE,SA=fnt('DejaVuSerif-Bold'),fnt('DejaVuSans-Bold');S=2;W=1024;I=Image.new('RGB',(W*S,W*S),(205,192,164));D=ImageDraw.Draw(I)
B=lambda a,b,c,d,col,o=None,w=1:D.rectangle((a*S,b*S,c*S,d*S),fill=col,outline=o,width=w*S)
t=lambda x,y,q,s,col,p=SE,an='mm':D.text((x*S,y*S),q,font=ImageFont.truetype(p,int(s*S)),fill=col,anchor=an)
E=lambda x,y,r,col,o=None,w=1,ry=None:D.ellipse(((x-r)*S,(y-(ry or r))*S,(x+r)*S,(y+(ry or r))*S),fill=col,outline=o,width=w*S)
P=lambda q,col,o=None:D.polygon([(a*S,b*S) for a,b in q],fill=col,outline=o)
# mačky: 3 portréty 0..240, 250..490, 500..740 x 0..300
def cat(x0,bg,c,c2,nm,eye,hat):
    B(x0,0,x0+240,300,bg);x=x0+120;E(x,300,92,c,None,1,110);E(x,150,66,c);P([(x-60,120),(x-52,50),(x-14,96)],c);P([(x+60,120),(x+52,50),(x+14,96)],c);P([(x-50,106),(x-47,68),(x-26,94)],c2);P([(x+50,106),(x+47,68),(x+26,94)],c2);E(x,176,30,c2,None,1,22)
    for s in(-1,1):
        E(x+s*27,142,15,eye,None,1,13);E(x+s*27,142,4,(12,12,12),None,1,12);[D.line(((x+s*18)*S,(176+k*5)*S,(x+s*82)*S,(168+k*13)*S),fill=(240,236,224),width=S) for k in(-1,0,1)]
    P([(x-8,164),(x+8,164),(x,174)],(180,96,90));D.arc(((x-14)*S,170*S,x*S,188*S),0,180,fill=(60,40,36),width=2*S);D.arc((x*S,170*S,(x+14)*S,188*S),0,180,fill=(60,40,36),width=2*S)
    if hat==1:P([(x-34,212),(x,224),(x-34,240)],(150,30,40));P([(x+34,212),(x,224),(x+34,240)],(150,30,40))
    if hat==2:B(x-40,214,x+40,226,(60,80,130));E(x,232,9,(214,176,70))
    if hat==3:B(x-34,60,x+34,92,(26,26,30));B(x-48,90,x+48,98,(26,26,30))
    B(x0+50,270,x0+190,294,(206,176,96));t(x,282,nm,15,(50,34,16))
cat(0,(78,60,52),(150,146,140),(206,200,192),'Napoleon',(214,190,70),3);cat(250,(50,70,64),(196,120,56),(232,196,150),'Sigmund',(120,170,90),1);cat(500,(74,58,80),(40,38,42),(92,86,92),'Mr Miller II',(220,200,80),2)
# manžel 750..1000 x 0..300
B(750,0,1000,300,(96,82,62));E(875,300,92,(52,52,58),None,1,96);E(875,130,48,(200,164,132),None,1,60);D.pieslice((824*S,62*S,926*S,166*S),180,360,fill=(70,58,46));B(834,146,916,158,(70,58,46));[E(x,126,5,(30,26,24)) for x in(857,893)];D.line((858*S,172*S,892*S,172*S),fill=(110,60,50),width=3*S);P([(875,204),(862,224),(875,280),(888,224)],(120,40,40));B(790,266,960,294,(206,176,96));t(875,280,'Mr Miller (the first)',12,(50,34,16))
# diplom 0..330 x 320..550
B(0,320,330,550,(236,226,196),(120,90,40),6);t(165,352,'DIPLOMA',28,(70,44,20));t(165,388,'Agatha Miller',22,(40,40,60));t(165,416,'may repair the heads of children.',13,(60,50,40));t(165,440,'Correspondence course, 6 weeks',12,(60,50,40));t(165,464,'Grade: passed (second attempt)',12,(60,50,40));E(270,505,24,(160,40,36));t(90,512,'signed: A. Miller',12,(40,40,90))
# výšivka 340..640 x 320..550
B(340,320,640,550,(238,232,214),(150,60,60),5);t(490,380,'HOME',46,(150,50,56));t(490,428,'SWEET',38,(70,100,70));t(490,478,'WIPE YOUR FEET',27,(60,80,130));[(E(370+i*40,522,6,(190,70,80)),E(370+i*40,532,3,(80,120,70))) for i in range(7)]
# ciferník 650..890 x 320..560
E(770,440,116,(238,230,206),(110,80,40),5)
for i in range(12):
    a=i*math.pi/6;t(770+92*math.sin(a),440-92*math.cos(a),('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')[i],19,(36,30,26))
E(770,440,54,(226,214,184),(150,120,70),2);t(770,478,'MILLER',10,(110,80,40))
# dečka 0..300 x 570..870 (kruhová čipka na tmavom)
B(0,570,300,870,(92,62,40))
for r_,c_ in((140,(236,230,214)),(122,(92,62,40)),(116,(236,230,214)),(84,(200,190,170)),(78,(236,230,214))):E(150,720,r_,c_)
for i in range(28):a=i*math.pi/14;E(150+138*math.cos(a),720+138*math.sin(a),13,(236,230,214));E(150+138*math.cos(a),720+138*math.sin(a),5,(92,62,40));E(150+100*math.cos(a),720+100*math.sin(a),6,(120,88,62))
# listy / zložka 320..620 x 570..870: poznámky o deťoch
B(320,570,620,870,(240,234,216));t(470,596,'CHILDREN: NOTES',19,(130,34,30))
for i,q in enumerate(('Edward - tripped. Cried.','Edward - stands on the bus.','Edward - smiles. Why?','Kevin - stupid.','Rusty - stupid too.','Maya - polite. Suspicious.','Kelko - eats too much.','Everybody - too loud.')):t(336,634+i*29,q,16,(36,44,90),SA,'lm')
# účet za klobásu 640..780 x 570..870
B(640,570,790,870,(246,244,238));t(715,592,'FRESHWAY',18,(30,90,50));[t(652,628+i*26,a,12,(40,40,40),SA,'lm') or t(780,628+i*26,b,12,(40,40,40),SA,'rm') for i,(a,b) in enumerate((('Sausage','3.20'),('Sausage','3.20'),('Rat stuff','4.90'),('Biscuits','1.10'),('Biscuits','1.10')))];t(715,790,'TOTAL 13.50',16,(20,20,20));t(715,830,'Have a nice day!',12,(60,60,60),SA)
# noviny 800..1010 x 570..870
B(800,570,1010,870,(222,214,194));t(905,592,'BLACKWOOD GAZETTE',14,(30,30,30));t(905,624,'SCHOOL BOILER',18,(20,20,20));t(905,646,'EXPLODES',18,(20,20,20));B(812,662,998,752,(120,112,98));P([(850,750),(880,690),(905,722),(930,680),(970,750)],(70,64,58));[B(812,764+i*12,900,768+i*12,(140,132,116)) or B(910,764+i*12,998,768+i*12,(140,132,116)) for i in range(8)]
# štítky zásuviek a kvetinový pás 0..1024 x 890..1010 (čalúnenie)
B(0,890,1024,1010,(120,52,60))
R2=np.random.default_rng(3)
for i in range(70):x,y=R2.uniform(10,1014),R2.uniform(900,1000);[E(x+6*math.cos(k*1.257),y+6*math.sin(k*1.257),5,(214,160,150)) for k in range(5)];E(x,y,4,(226,196,110));E(x+13,y+5,4,(90,110,70),None,1,2)
a=np.asarray(I.resize((W,W),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(W,6,5,113);a=a*(.82+.30*f)[...,None];a+=((np.random.default_rng(1).random((W,W))-.5)*9)[...,None];wr('ml_pap',a,92)
