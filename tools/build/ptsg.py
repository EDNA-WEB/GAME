from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,math,json
exec(open('cptex.py').read().split('# guľatina')[0])
R=random.Random(9);F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'}[b],s)
W=2048;A=Image.new('RGB',(W,W),(60,66,74));U={};cur=[0,0,0]
QQ=[]
def put_(n,im):
    w,h=im.size
    if cur[0]+w>W:cur[0]=0;cur[1]+=cur[2]+8;cur[2]=0
    assert cur[1]+h<=W,(n,cur);A.paste(im,(cur[0],cur[1]));x,y=cur[0],cur[1];U[n]=[(x+1.5)/W,1-(y+h-1.5)/W,(x+w-1.5)/W,1-(y+1.5)/W];cur[0]+=w+8;cur[2]=max(cur[2],h)
def put(n,im):QQ.append((n,im))
def ct(d,x,y,t,f,c):b=d.textbbox((0,0),t,font=f);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,fill=c)
def star(d,x,y,r,c,n=7,k=.5,o=None):d.polygon([(x+(r if i%2==0 else r*k)*math.sin(i*math.pi/n),y-(r if i%2==0 else r*k)*math.cos(i*math.pi/n)) for i in range(2*n)],fill=c,outline=o)
im=Image.new('RGB',(900,150),(22,40,78));d=ImageDraw.Draw(im);d.rectangle((6,6,893,143),outline=(226,232,240),width=4);ct(d,450,72,'BLACKWOOD POLICE',F(96),(240,244,250));put('sign',im)
im=Image.new('RGB',(300,300),(22,40,78));d=ImageDraw.Draw(im);star(d,150,150,142,(208,168,70),7,.72,(120,90,30));d.ellipse((58,58,242,242),fill=(22,40,78),outline=(120,90,30),width=5);star(d,150,138,52,(224,190,96),5,.42);ct(d,150,212,'POLICE',F(34),(236,226,190));put('crest',im)
for n,t in(('r_bri','BRIEFING'),('r_dis','DISPATCH'),('r_evi','EVIDENCE'),('r_boo','BOOKING'),('r_bul','DETECTIVES'),('r_sec','SECRETARY'),('r_chf','CHIEF OF POLICE'),('r_obs','OBSERVATION'),('r_int','INTERROGATION'),('r_cel','CELL BLOCK'),('r_vis','VISITING')):
    im=Image.new('RGB',(330,72),(28,34,44));d=ImageDraw.Draw(im);d.rectangle((3,3,326,68),outline=(150,160,172),width=2);ct(d,165,34,t,F(38),(236,238,240));put(n,im)
def face_(d,x,y,s,skin,hair,cap=0,band=0):
    d.ellipse((x-s*.42,y-s*.55,x+s*.42,y+s*.55),fill=skin);d.pieslice((x-s*.48,y-s*.66,x+s*.48,y+s*.30),180,360,fill=hair);d.ellipse((x-s*.24,y-s*.10,x-s*.10,y),fill=(20,20,24));d.ellipse((x+s*.10,y-s*.10,x+s*.24,y),fill=(20,20,24));d.line((x-s*.16,y+s*.28,x+s*.16,y+s*.25),fill=(90,40,36),width=max(2,int(s*.05)))
    if band:d.rectangle((x-s*.44,y+s*.06,x+s*.44,y+s*.44),fill=(40,40,46))
    if cap:d.pieslice((x-s*.5,y-s*.8,x+s*.5,y+s*.1),180,360,fill=(40,60,120))
def wanted(n,t,L,skin,hair,**k):
    im=Image.new('RGB',(250,350),(230,214,176));d=ImageDraw.Draw(im);d.rectangle((6,6,243,343),outline=(70,50,34),width=3);ct(d,125,36,'WANTED',F(50),(70,40,26));d.rectangle((45,68,205,228),fill=(196,184,156));face_(d,125,155,100,skin,hair,**k);ct(d,125,250,t,F(26),(60,36,24))
    for i,l in enumerate(L):ct(d,125,280+i*24,l,F(18),(90,60,40))
    put(n,im)
wanted('w1','THE CLOCK THIEF',['Height: 1.36 m','Dressed in black','REWARD: 20 EUR'],(60,60,66),(24,24,28),band=0);wanted('w2','BIG TONY',['Steals tyres.','All of them.'],(214,168,136),(70,40,26));wanted('w3','NANA ROSE',['Bingo fraud.','Dangerous.'],(230,196,170),(220,220,224));wanted('w4','UNKNOWN',['Eats evidence.','Probably a dog.'],(150,110,70),(110,76,44))
# nástenka prípadu
im=Image.new('RGB',(760,460),(168,122,78));a=np.asarray(im,np.float32);a+=(fbm(460,5,30,760)[...,None]-.5)*50;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);P=[]
for i,(x,y,t) in enumerate(((120,110,'GRANNY'),(330,80,'CLOCK'),(560,110,'GYM'),(200,300,'VAN?'),(420,270,'???'),(640,320,'DEREK'),(330,400,'22:47'))):
    w,h=104,92;d.rectangle((x-w/2-4,y-h/2-4,x+w/2+4,y+h/2+22),fill=(240,238,230));q=(60+R.randrange(60),70+R.randrange(60),80+R.randrange(60));d.rectangle((x-w/2,y-h/2,x+w/2,y+h/2),fill=q)
    if i in(0,4,5):face_(d,x,y+6,62,(196,156,128) if i!=4 else (36,36,40),(210,210,212) if i==0 else (30,30,34))
    elif i==1:d.rectangle((x-20,y-24,x+20,y+24),fill=(120,76,40));d.polygon([(x-28,y-22),(x+28,y-22),(x,y-44)],fill=(90,54,30));d.ellipse((x-14,y-12,x+14,y+16),fill=(236,230,210))
    ct(d,x,y+h/2+9,t,F(17),(40,30,30));P.append((x,y-h/2-2))
for i,j in((0,1),(1,2),(1,4),(3,4),(4,5),(4,6),(2,5),(0,3)):d.line((*P[i],*P[j]),fill=(200,30,30),width=3)
for x,y in P:d.ellipse((x-6,y-6,x+6,y+6),fill=(210,40,36))
d.rectangle((560,20,730,60),fill=(250,232,110));ct(d,645,40,'WHO IS HE?',F(26),(170,30,26));put('case',im)
# mapa mesta
im=Image.new('RGB',(560,460),(222,226,216));d=ImageDraw.Draw(im)
for _ in range(60):x,y=R.randrange(560),R.randrange(460);d.rectangle((x,y,x+R.randrange(20,70),y+R.randrange(16,50)),fill=R.choice([(198,204,196),(206,196,184),(188,208,184)]))
for k in range(5):y=50+k*90;d.line((0,y,560,y+R.randrange(-24,24)),fill=(250,250,244),width=12)
for k in range(6):x=40+k*100;d.line((x,0,x+R.randrange(-24,24),460),fill=(250,250,244),width=12)
d.line((0,330,200,260,380,300,560,220),fill=(120,170,210),width=18)
for x,y in((130,100),(300,210),(430,120),(220,360)):d.ellipse((x-8,y-8,x+8,y+8),fill=(210,40,36))
d.rectangle((0,0,560,30),fill=(28,44,80));ct(d,280,14,'BLACKWOOD DISTRICT',F(22),(240,240,240));put('cmap',im)
# meranie výšky
im=Image.new('RGB',(330,480),(214,212,204));d=ImageDraw.Draw(im)
for i in range(13):
    y=480-(i+1)*36;d.line((0,y,330,y),fill=(40,40,44),width=4 if i%2 else 2);ct(d,28,y-14,str(80+i*10),F(24),(40,40,44));ct(d,302,y-14,str(80+i*10),F(24),(40,40,44))
put('hgt',im)
def scr(n,fn):im=Image.new('RGB',(320,220),(10,18,26));fn(ImageDraw.Draw(im));put(n,im)
def s1(d):
    d.rectangle((0,0,320,24),fill=(30,70,130));d.text((8,4),'RECORDS',font=F(15),fill=(230,240,250));d.rectangle((12,40,92,136),fill=(60,70,80));face_(d,52,92,56,(200,160,130),(50,34,26))
    for i,t in enumerate(('NAME: ZERO','AGE: ?','HOME: CLOSET','CLOCKS: 1')):d.text((106,42+i*24),t,font=F(17),fill=(150,220,170))
    for i in range(3):d.rectangle((12,154+i*18,300-i*40,164+i*18),fill=(40,80,90))
def s2(d):
    for k in range(6):d.line((0,k*40,320,k*40),fill=(24,60,50));d.line((k*60,0,k*60,220),fill=(24,60,50))
    d.line([(x,110+30*math.sin(x*.07)) for x in range(0,320,4)],fill=(80,220,130),width=3);d.ellipse((200,60,216,76),fill=(240,70,60));d.text((8,6),'UNIT 3 - DONUT SHOP',font=F(16),fill=(190,240,200))
def s3(d):
    d.rectangle((0,0,320,220),fill=(20,60,40))
    for c in range(7):
        for r in range(1+c%4):x,y=12+c*43,14+r*24;d.rectangle((x,y,x+36,y+50),fill=(244,244,240),outline=(90,90,90));d.text((x+4,y+2),R.choice('A234567'),font=F(16),fill=R.choice([(190,30,30),(20,20,20)]))
def s4(d):
    for i in range(4):
        x,y=(i%2)*160,(i//2)*110;d.rectangle((x+3,y+3,x+156,y+106),fill=(46,50,54));d.polygon([(x+3,y+106),(x+60,y+50),(x+110,y+50),(x+156,y+106)],fill=(70,76,80));d.text((x+8,y+6),'CAM '+str(i+1),font=F(13),fill=(200,240,200))
    d.ellipse((66,60,78,84),fill=(20,20,24))
for n,f in(('s1',s1),('s2',s2),('s3',s3),('s4',s4)):scr(n,f)
def note(n,w,h,t,L,c=(246,244,236),h1=(150,30,26),s=24,tx=(40,40,46)):
    im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im);ct(d,w/2,32,t,F(38),h1)
    for i,l in enumerate(L):d.text((20,68+i*(s+11)),l,font=F(s),fill=tx)
    put(n,im)
note('ru',300,380,'STATION RULES',['1. Hands visible.','2. No crying at the desk.','3. The coffee is ours.','4. Donuts are evidence.','5. "It wasn\'t me" is','    not an alibi.','6. Clocks stay outside.'],s=23)
note('po1',270,360,'LIE DETECTOR',['It knows.','','It always knows.','','(Unless you breathe','slowly. Do not','breathe slowly.)'],c=(30,44,70),h1=(240,200,90),tx=(226,232,240),s=26)
note('po2',270,340,'MISSING',['One donut.','Chocolate.','Last seen: Monday.','','If you ate it,','WE WILL FIND OUT.'],c=(236,220,150),s=26)
im=Image.new('RGB',(560,300),(244,246,246));d=ImageDraw.Draw(im);ct(d,280,28,'THIS WEEK',F(34),(30,60,130))
for i,(a,b,c) in enumerate((('Clock thief','no idea','red'),('Trash truck chase','closed','green'),('Gym incident','witness: "kuku"','red'),('Donut case','PRIORITY 1','red'))):d.text((24,66+i*52),a,font=F(28),fill=(30,30,40));d.text((300,66+i*52),b,font=F(28),fill=(180,40,36) if c=='red' else (40,130,60));d.line((20,108+i*52,540,108+i*52),fill=(200,206,210),width=2)
put('wb',im)
im=Image.new('RGB',(260,340),(238,236,228));d=ImageDraw.Draw(im);d.rectangle((0,0,260,240),fill=(130,160,190));d.polygon([(0,240),(90,120),(150,190),(200,130),(260,240)],fill=(70,100,90));ct(d,130,266,'DECEMBER',F(28),(170,40,36));[ct(d,24+(i%7)*35,290+(i//7)*13,str(i+1),F(11),(50,50,56)) for i in range(21)];put('cal',im)
im=Image.new('RGB',(300,220),(226,220,206));d=ImageDraw.Draw(im);d.rectangle((10,10,290,210),outline=(150,120,60),width=5);ct(d,150,46,'CERTIFICATE',F(32),(60,50,40));ct(d,150,92,'BEST MOUSTACHE',F(28),(150,40,36));ct(d,150,126,'IN THE DISTRICT',F(22),(80,70,60));star(d,150,172,26,(208,168,70),10,.8);put('cert',im)
im=Image.new('RGB',(420,300),(168,180,190));d=ImageDraw.Draw(im);d.rectangle((0,200,420,300),fill=(80,92,80));
for i in range(7):face_(d,40+i*57,170,46,(208,168,140),R.choice([(40,30,26),(120,90,50),(90,90,94)]),cap=1);d.rectangle((14+i*57,196,66+i*57,280),fill=(34,56,110))
ct(d,210,18,'BLACKWOOD P.D. 1998',F(20),(30,40,60));put('grp',im)
im=Image.new('RGB',(260,200),(196,194,186));d=ImageDraw.Draw(im)
for i in range(4):
    for k in range(5 if i<3 else 3):
        x,y=20+i*58+k*9,30;d.line((x,y,x+2,y+44),fill=(70,66,60),width=3)
    if i<3:d.line((14+i*58,y+40,66+i*58,y+6),fill=(70,66,60),width=3)
d.text((20,96),'MIKE WAS HERE',font=F(26),fill=(80,74,66));d.text((20,136),'(3 TIMES)',font=F(22),fill=(80,74,66));put('graf',im)
im=Image.new('RGB',(200,200),(240,240,236));d=ImageDraw.Draw(im);d.ellipse((6,6,194,194),fill=(250,250,246),outline=(30,34,40),width=9)
for i in range(12):a=i*math.pi/6;d.line((100+76*math.sin(a),100-76*math.cos(a),100+88*math.sin(a),100-88*math.cos(a)),fill=(30,34,40),width=5)
d.line((100,100,100+44*math.sin(5.4),100-44*math.cos(5.4)),fill=(20,20,24),width=8);d.line((100,100,100+68*math.sin(1.2),100-68*math.cos(1.2)),fill=(20,20,24),width=5);put('clk',im)
im=Image.new('RGB',(280,360),(200,30,34));d=ImageDraw.Draw(im)
for r in range(4):
    for c in range(4):x,y=18+c*48,20+r*78;d.rectangle((x,y,x+40,y+62),fill=R.choice([(240,200,60),(60,120,200),(240,240,240),(60,160,90),(230,120,40)]))
d.rectangle((214,30,264,150),fill=(30,30,36));d.rectangle((222,40,256,64),fill=(90,220,120));put('ven',im)
for n,im in sorted(QQ,key=lambda q:-q[1].size[1]):put_(n,im)
A.save('web/a/ptsg.jpg',quality=90);A.save('rt/ptsg.jpg',quality=92);json.dump(U,open('ptsg.json','w'));print(cur,len(U))
# omietka spodná/strop s kazetami, koberec šedý
N=512;a=np.ones((N,N,3),np.float32)*np.array([226,226,220]);a+=(fbm(N,4,90)[...,None]-.5)*18;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
for _ in range(1500):x,y=R.randrange(N),R.randrange(N);d.point((x,y),fill=(170,170,166))
d.rectangle((0,0,N-1,N-1),outline=(150,152,150),width=6);sv('tilc',np.asarray(im,np.float32))
