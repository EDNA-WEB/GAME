from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random,math,json,glob
R=random.Random(3);F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W=2048;A=Image.new('RGB',(W,W),(40,38,36));AT={};y=x=rh=0
def put(n,im):
    global x,y,rh
    if x+im.width+8>W:x=0;y+=rh+8;rh=0
    A.paste(im,(x,y));AT[n]=[(x+1)/W,1-(y+im.height-1)/W,(x+im.width-1)/W,1-(y+1)/W];x+=im.width+8;rh=max(rh,im.height)
S=3
def new(w,h,c):im=Image.new('RGB',(w*S,h*S),c);return im,ImageDraw.Draw(im)
def fin(n,im):put(n,im.resize((im.width//S,im.height//S),Image.LANCZOS))
def tx(d,p,t,s,c,b=1,a='mm'):d.text((p[0]*S,p[1]*S),t,font=F(s*S,b),fill=c,anchor=a)
def dial(d,cx,cy,r,lab,mx,st,val,u,red=None):
    e=lambda a,q:((cx+q*math.cos(a))*S,(cy+q*math.sin(a))*S);d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=(14,14,15),outline=(150,150,150),width=2*S);n=mx//st
    for i in range(n*4+1):
        a=math.radians(140+260*i/(n*4));big=i%4==0;d.line([e(a,r*.90),e(a,r*(.74 if big else .82))],fill=(236,232,214) if not(red and i/(n*4)>red) else (220,50,30),width=(3 if big else 1)*S)
        if big:q=e(a,r*.58);tx(d,(q[0]/S,q[1]/S),str(i//4*st),int(r*.135),(236,232,214))
    tx(d,(cx,cy+r*.36),u,int(r*.12),(190,186,170),0);tx(d,(cx,cy+r*.62),lab,int(r*.12),(210,120,60));a=math.radians(140+260*val/mx);d.line([e(a+math.pi,r*.16),e(a,r*.80)],fill=(240,90,30),width=5*S);d.ellipse([(cx-r*.1)*S,(cy-r*.1)*S,(cx+r*.1)*S,(cy+r*.1)*S],fill=(30,30,32))
im,d=new(760,260,(18,18,19))
dial(d,250,130,116,'148 213',180,20,0,'km/h');dial(d,508,130,116,'',6,1,0,'x1000',.8);dial(d,80,92,62,'FUEL',4,1,1.1,'1/4');dial(d,680,92,62,'TEMP',4,1,.4,'C',.75)
for i,(t,c) in enumerate((('OIL',(200,40,30)),('BRAKE',(200,40,30)),('BATT',(200,40,30)))):d.rounded_rectangle([(24+i*0)*S,(172+i*28)*S,(136)*S,(194+i*28)*S],4*S,fill=(34,16,14));tx(d,(80,183+i*28),t,14,(120,40,34))
for i,t in enumerate(('HIGH','BELT')):d.rounded_rectangle([624*S,(172+i*28)*S,736*S,(194+i*28)*S],4*S,fill=(16,20,34));tx(d,(680,183+i*28),t,14,(50,70,120))
fin('dash',im)
im,d=new(560,150,(16,16,17));d.rounded_rectangle([120*S,16*S,440*S,66*S],5*S,fill=(4,4,5),outline=(70,70,72),width=S);d.rectangle([128*S,24*S,432*S,58*S],fill=(20,20,21));d.rounded_rectangle([120*S,76*S,440*S,112*S],3*S,fill=(38,56,40));
for i in range(12):d.line([(140+i*25)*S,80*S,(140+i*25)*S,(96 if i%2 else 90)*S],fill=(210,220,190),width=2*S)
for i,t in enumerate(('88','92','96','100','104','108')):tx(d,(152+i*52,104),t,11,(220,226,196))
d.line([300*S,78*S,300*S,110*S],fill=(240,70,30),width=3*S)
for i in range(6):d.rounded_rectangle([(122+i*54)*S,120*S,(168+i*54)*S,140*S],3*S,fill=(52,52,54),outline=(90,90,92));tx(d,(145+i*54,130),str(i+1),11,(220,220,220))
tx(d,(60,132),'VOLUME',11,(190,190,190),0);tx(d,(500,132),'TUNE',11,(190,190,190),0);tx(d,(280,41),'STEREO CASSETTE',13,(130,130,132));fin('radio',im)
im,d=new(560,120,(16,16,17))
for j,(l,r_) in enumerate((('COLD','HOT'),('OFF','MAX'))):
    yy=36+j*50;d.rounded_rectangle([90*S,(yy-4)*S,470*S,(yy+4)*S],4*S,fill=(3,3,4));tx(d,(48,yy),l,13,(90,150,230) if j==0 else (220,220,220));tx(d,(512,yy),r_,13,(230,80,60) if j==0 else (220,220,220))
fin('heat',im)
im,d=new(520,112,(236,234,224));d.rounded_rectangle([5*S,5*S,515*S,107*S],10*S,outline=(20,30,70),width=4*S);tx(d,(260,60),'BWD 47-19',66,(20,30,70));tx(d,(260,16),'BLACKWOOD',13,(150,30,30));fin('plate',im)
# lieky
im,d=new(360,170,(246,247,248));d.rectangle([0,0,360*S,46*S],fill=(30,92,150));tx(d,(16,24),'CORDIPRIL 10 mg',24,(255,255,255),1,'lm');tx(d,(16,70),'High blood pressure',19,(30,50,80),1,'lm');tx(d,(16,96),'1 tablet every morning',14,(60,60,60),0,'lm');tx(d,(16,118),'Do not stop without your doctor',12,(150,30,30),0,'lm');d.rectangle([250*S,60*S,340*S,150*S],fill=(214,48,40));P=[(295+34*math.sin(t)**3,104-2.1*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in [k/40*6.283 for k in range(40)]];d.polygon([(a*S,b*S) for a,b in P],fill=(255,255,255));tx(d,(16,148),'28 tablets',13,(90,90,90),0,'lm');fin('pbox',im)
im,d=new(420,64,(120,170,205))
for i,t in enumerate('MTWTFSS'):d.rounded_rectangle([(6+i*59)*S,6*S,(58+i*59)*S,58*S],7*S,fill=(170,206,230),outline=(90,130,165),width=2*S);tx(d,(32+i*59,32),t,30,(24,50,80))
fin('pweek',im)
im,d=new(200,150,(196,200,204))
for i in range(4):
    for j in range(3):d.ellipse([(16+i*46)*S,(12+j*46)*S,(48+i*46)*S,(44+j*46)*S],fill=(238,240,242) if (i+j)%3 else (150,154,158),outline=(120,124,128),width=2*S)
fin('pbl',im)
im,d=new(260,330,(250,246,214));tx(d,(130,26),'BLACKWOOD POLICE',17,(20,40,90));tx(d,(130,54),'PARKING TICKET',22,(170,30,30));[d.line([20*S,(92+i*24)*S,(240-(i%3)*40)*S,(92+i*24)*S],fill=(110,110,130),width=2*S) for i in range(6)];tx(d,(130,262),'45 €',40,(20,20,20));tx(d,(130,302),'UNPAID',20,(170,30,30));fin('tick',im)
im,d=new(260,340,(214,202,176));d.rectangle([14*S,14*S,246*S,290*S],fill=(120,108,88));d.ellipse([84*S,60*S,176*S,176*S],fill=(196,176,146));d.polygon([(40*S,290*S),(70*S,190*S),(190*S,190*S),(220*S,290*S)],fill=(54,48,42));d.polygon([(112*S,190*S),(148*S,190*S),(130*S,250*S)],fill=(226,216,196));d.rectangle([84*S,56*S,176*S,84*S],fill=(70,60,50));d.rectangle([62*S,80*S,198*S,90*S],fill=(60,52,44));d.ellipse([104*S,108*S,116*S,116*S],fill=(40,34,28));d.ellipse([144*S,108*S,156*S,116*S],fill=(40,34,28));d.line([108*S,150*S,152*S,150*S],fill=(80,60,50),width=5*S);d.ellipse([106*S,132*S,154*S,146*S],fill=(110,96,80));tx(d,(130,314),'Herbert, 1961',22,(60,48,36),0);fin('herb',im.filter(ImageFilter.GaussianBlur(1.6)))
im,d=new(330,210,(236,226,196));d.rectangle([0,0,330*S,210*S],outline=(120,90,50),width=4*S)
for i in range(7):d.line([R.randrange(330)*S,0,R.randrange(330)*S,210*S],fill=R.choice([(190,90,60),(120,150,110),(90,130,170)]),width=R.choice([3,5])*S)
tx(d,(165,24),'ROAD MAP 1988',20,(120,40,30));fin('map',im)
im,d=new(150,210,(38,110,60));d.polygon([(75*S,10*S),(125*S,80*S),(98*S,80*S),(140*S,150*S),(10*S,150*S),(52*S,80*S),(25*S,80*S)],fill=(70,160,86));d.rectangle([62*S,150*S,88*S,190*S],fill=(110,76,44));tx(d,(75,122),'PINE',22,(240,250,240));fin('pine',im)
im,d=new(300,120,(235,228,210));tx(d,(150,34),'SWEET MINT',30,(20,110,70));tx(d,(150,78),'since 1949',18,(110,110,90),0);fin('mint',im)
im,d=new(300,190,(60,20,24));tx(d,(150,60),'MARCHES',34,(240,220,170));tx(d,(150,100),'for a strict morning',18,(230,210,180),0);tx(d,(150,150),'SIDE A',24,(240,220,170));fin('cass',im)
im,d=new(240,150,(232,228,216));[d.line([(16)*S,(40+i*18)*S,224*S,(40+i*18)*S],fill=(150,170,200),width=S) for i in range(6)];tx(d,(120,20),'THE BOY',18,(150,30,30));[tx(d,(18,34+i*20),t,13,(30,40,90),0,'lm') for i,t in enumerate(('rude','steals food','hides things','needs a firm hand','ask for 100 €'))];fin('note',im)
print(y+rh);H=((y+rh)//256+1)*256
A=A.crop((0,0,W,H));k=W/H
for n in AT:a=AT[n];AT[n]=[a[0],1-(1-a[1])*k,a[2],1-(1-a[3])*k]
A.save('gcsg.jpg',quality=90);json.dump(AT,open('gcsg.json','w'));print(A.size)
# latka sedadiel: velúr s jemnou károu
N=512;V=Image.new('RGB',(N,N));p=V.load()
for j in range(N):
    for i in range(N):
        a=.5+.5*math.sin(i/N*6.2832*4);b=.5+.5*math.sin(j/N*6.2832*4);s=(i//2+j//2)%2;k=.74+.14*(a>.86)+.14*(b>.86)-.10*(a<.05)-.1*(b<.05)+.05*s+R.uniform(-.07,.07);p[i,j]=(int(126*k),int(88*k),int(62*k))
V.save('velr.jpg',quality=88)
# háčkovaná deka
V=Image.new('RGB',(N,N));d=ImageDraw.Draw(V);C=[(176,62,58),(210,150,60),(86,120,96),(96,110,150)]
for a in range(4):
    for b in range(4):
        for k,q in enumerate(((236,226,204),C[(a+b)%4],(236,226,204),C[(a*2+b+1)%4])):m=k*16;d.rectangle([a*128+m,b*128+m,a*128+127-m,b*128+127-m],fill=q)
p=V.load()
for j in range(N):
    for i in range(N):k=.80+.22*(math.sin(i*.78)*math.sin(j*.78))+R.uniform(-.05,.05);p[i,j]=tuple(max(0,min(255,int(c*k))) for c in p[i,j])
V.save('croc.jpg',quality=88)
