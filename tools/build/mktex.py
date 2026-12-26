# atlas supermarketu: nápisy a etikety (všetko vymyslené značky)
from PIL import Image,ImageDraw,ImageFont
import numpy as np,random,json
R=random.Random(11);F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','s':'/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'}[b],s)
W=2048;A=Image.new('RGB',(W,W),(120,120,120));U={};QQ=[]
def put(n,im):QQ.append((n,im.convert('RGB')))
def ct(d,x,y,t,f,c):b=d.textbbox((0,0),t,font=f);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,fill=c)
def fit(d,t,w,s,b='anton'):
    while s>8 and d.textlength(t,font=F(s,b))>w:s-=1
    return F(s,b)
def sign(n,t,w,h,bg,fg,s,sub=None,bd=None):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    if bd:d.rectangle((0,h-10,w,h),fill=bd)
    ct(d,w/2,h/2-(h*.13 if sub else 0),t,fit(d,t,w*.9,s),fg)
    if sub:ct(d,w/2,h*.80,sub,fit(d,sub,w*.88,int(s*.4),'b'),fg)
    put(n,im)
G=(24,112,58);Y=(250,204,60);Wt=(250,250,246);K=(24,26,30);Rd=(196,40,34)
sign('mkt','FRESHWAY',900,170,G,Wt,140);sign('s_gro','GROCERIES',430,120,G,Wt,84,'sweet · salty · baking');sign('s_ele','ELECTRONICS',430,120,(26,62,128),Wt,84,'games · sound · light');sign('s_roc','ROCKETS & HOBBY',430,120,(176,48,34),Wt,76,'everything that goes up');sign('s_bak','BAKERY',430,120,(150,92,40),Wt,84,'baked this morning. Probably.');sign('s_fru','FRUIT & VEG',430,120,(70,130,46),Wt,84);sign('s_col','COLD DRINKS',430,120,(30,120,160),Wt,84,'milk · yogurt · cola')
for i in range(4):sign('c%d'%(i+1),str(i+1),120,120,Y if i in(1,2) else (150,150,146),K,100)
sign('exit','EXIT',260,100,(20,130,70),Wt,80);sign('cam_','SMILE!',300,170,Y,K,100,'You are on camera');sign('sec','SECURITY',340,90,K,Wt,66);sign('noex','NO EXIT',260,90,Rd,Wt,66);sign('que','PLEASE WAIT HERE',420,80,Y,K,54);sign('half','-50%',220,220,Rd,Y,120,'today only')
im=Image.new('RGB',(420,560),(244,240,226));d=ImageDraw.Draw(im);d.rectangle((0,0,420,110),fill=Rd);ct(d,210,56,'SHOPLIFTERS',F(66),Wt)
for k,t in enumerate(('We search bags.','We search jackets.','We call your parents.','','No exceptions.','Not even for','small boys.')):ct(d,210,170+k*54,t,F(34,'b'),K)
put('post',im)
im=Image.new('RGB',(620,100),(250,250,246));d=ImageDraw.Draw(im) # cenovky
for i in range(8):
    x=i*77.5;d.rectangle((x+4,8,x+73,92),fill=Y if i%3==0 else (255,255,255),outline=(150,150,150));d.text((x+10,14),'%d.%02d'%(R.randrange(1,6),R.choice((49,99,29))),font=F(30),fill=Rd if i%3==0 else K);d.rectangle((x+10,58,x+60,62),fill=(150,150,150));[d.rectangle((x+10+q*5,68,x+12+q*5+(q%3),86),fill=K) for q in range(10)]
put('tags',im)
# etikety
def lab(n,a,b,bg,fg,ac,kind=0,h=230,w=170):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    for y in range(h):
        k=.88+.2*y/h;d.line((0,y,w,y),fill=tuple(min(255,int(c*k)) for c in bg))
    if kind==0:d.rectangle((0,h*.34,w,h*.62),fill=ac)
    if kind==1:d.ellipse((w*.08,h*.40,w*.92,h*.40+w*.84),fill=ac)
    if kind==2:[d.polygon((0,h*(.1+k*.3),w,h*(-.05+k*.3),w,h*(.07+k*.3),0,h*(.22+k*.3)),fill=ac) for k in range(4)]
    if kind==3:d.rectangle((w*.1,h*.36,w*.9,h*.86),fill=ac)
    if kind==4:[d.ellipse((x-13,y-13,x+13,y+13),fill=ac) for x,y in((R.randrange(10,w-10),R.randrange(int(h*.4),h-10)) for _ in range(12))]
    y1=h*.18 if kind in(1,3,4) else h*.48;ct(d,w/2,y1,a,fit(d,a,w*.88,50),fg if kind else fg);ct(d,w/2,h*.75 if kind not in(3,) else h*.93,b,fit(d,b,w*.86,22,'b'),fg if kind!=1 else K);d.line((2,0,2,h),fill=tuple(int(c*.7) for c in bg),width=4);put(n,im)
P=[('ZAPPO','corn stars',(240,170,30),(140,20,20),(255,240,200),0),('MOO-MOO','whole milk',(240,244,250),(30,70,150),(120,180,230),1),('FIZZ!','cola 0.5 l',(150,20,22),(255,255,255),(90,10,14),2),('CRUNCHO','paprika crisps',(210,60,30),(255,240,120),(240,150,40),4),('CHOKKO','milk chocolate',(80,40,24),(250,220,150),(130,70,36),0),('NOODLE ZEN','instant ramen',(250,190,40),(150,20,20),(255,240,210),1),('GRANNY\'S','strawberry jam',(250,244,230),(170,30,40),(230,90,90),1),('BEANZ','in tomato sauce',(40,140,150),(255,255,255),(210,70,40),0),('SOAPY','dish liquid',(60,170,90),(255,255,255),(200,240,120),2),('WHITE CLOUD','wheat flour',(236,232,220),(60,70,90),(180,190,210),0),('OATIES','porridge oats',(196,150,90),(70,40,20),(236,214,170),3),('ORANGY','juice 1 l',(250,150,30),(255,255,255),(255,200,60),1),('SPRING','still water',(150,205,235),(20,70,130),(220,240,250),2),('PASTA NONNA','spaghetti',(30,60,130),(255,220,90),(240,200,90),3),('HOT DEVIL','chili sauce',(30,26,26),(255,90,30),(190,30,20),0),('GUMMO','sour worms',(120,200,60),(140,20,110),(230,80,170),4),('CAFFO','ground coffee',(56,34,26),(230,190,130),(120,70,40),1),('POPS','popcorn',(240,240,240),(190,30,40),(210,50,50),2),('SUDSY','washing powder',(50,90,190),(255,255,255),(250,210,60),1),('CATTO','cat food',(130,70,150),(255,255,255),(240,200,220),3)]
for i,(a,b,bg,fg,ac,k) in enumerate(P):lab('p%d'%i,a,b,bg,fg,ac,k)
E_=[('SOUNDO','headphones',(28,30,36),(240,240,240),(60,64,76),1),('PIXO 3','game console',(36,34,90),(120,230,255),(90,60,190),3),('VOLTO','AA batteries',(200,150,30),(20,20,24),(30,30,34),0),('LUMI','LED torch',(20,60,60),(255,240,120),(40,120,110),2),('SKYCAM','on-board camera',(230,232,236),(190,40,30),(70,74,84),1),('RADIOX','walkie-talkie',(70,90,50),(240,230,160),(110,130,80),3)]
for i,q in enumerate(E_):lab('e%d'%i,*q)
H_=[('MODEL 01','rocket kit',(20,30,70),(255,210,60),(200,60,40),2),('BOOM CO.','rocket motors',(190,50,30),(255,230,120),(110,20,16),0),('LAUNCH PAD','adjustable angle',(60,66,74),(255,190,50),(120,130,140),3),('CHUTE XL','soft landing',(240,110,40),(255,255,255),(250,190,120),1),('PAINTY','3 colours',(245,245,240),(30,90,170),(230,60,60),4),('MARBLES','50 pieces',(120,190,220),(20,40,90),(40,90,190),4),('BANDS','rubber, 100 pcs',(236,226,200),(160,40,30),(200,120,60),2),('GLUE IT','super strong',(250,220,50),(20,20,20),(230,60,40),0)]
for i,q in enumerate(H_):lab('h%d'%i,*q)
for n,c1,c2 in(('tv1',(20,40,120),(240,120,60)),('tv2',(10,60,60),(230,220,90)),('tv3',(90,20,60),(250,160,120))): # obrazovky
    im=Image.new('RGB',(320,180));d=ImageDraw.Draw(im)
    for y in range(180):d.line((0,y,320,y),fill=tuple(int(a+(b-a)*(y/180)**1.5) for a,b in zip(c1,c2)))
    d.ellipse((210,40,262,92),fill=(255,240,200));d.polygon((0,180,70,90,130,140,200,80,320,170,320,180),fill=tuple(c//3 for c in c1));d.polygon((90,40,104,70,104,120,76,120,76,70),fill=(240,240,240));d.polygon((90,40,102,66,78,66),fill=(210,50,40));d.polygon((80,122,100,122,90,160),fill=(255,190,60));put(n,im)
cv=Image.new('RGB',(640,360),(14,18,20));d=ImageDraw.Draw(cv) # monitory SBS
for k in range(4):
    x,y=(k%2)*320+6,(k//2)*180+6;d.rectangle((x,y,x+308,y+168),fill=(70,82,80));[d.rectangle((x+20+q*58,y+40,x+50+q*58,y+150),fill=(38,46,46)) for q in range(5)];d.ellipse((x+90+k*30,y+70,x+104+k*30,y+84),fill=(170,180,176));d.rectangle((x+90+k*30,y+84,x+104+k*30,y+116),fill=(150,160,156));d.text((x+8,y+6),'CAM %d'%(k+1),font=F(20,'b'),fill=(220,235,225))
put('mon',cv)
cur=[0,0,0]
for n,im in sorted(QQ,key=lambda q:-q[1].size[1]):
    w,h=im.size
    if cur[0]+w>W:cur=[0,cur[1]+cur[2]+6,0]
    assert cur[1]+h<=W,(n,cur);A.paste(im,(cur[0],cur[1]));x,y=cur[0],cur[1];U[n]=[(x+2)/W,1-(y+h-2)/W,(x+w-2)/W,1-(y+2)/W];cur[0]+=w+6;cur[2]=max(cur[2],h)
A.save('rt/mksg.jpg',quality=92);A.save('web/a/mksg.jpg',quality=88);json.dump(U,open('mksg.json','w'));print(len(U),cur);A.resize((1000,1000)).save('/tmp/mk.png')
