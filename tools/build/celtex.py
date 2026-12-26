from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np,random,math,json
R=random.Random(4);F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','s':'/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf','sb':'/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'}[b],s)
W=2048;A=Image.new('RGB',(W,W),(90,80,70));U={};QQ=[]
def put(n,im):QQ.append((n,im.convert('RGB')))
def ct(d,x,y,t,f,c):b=d.textbbox((0,0),t,font=f);d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),t,font=f,fill=c)
def old(im,k=14):a=np.asarray(im.convert('RGB')).astype(np.float32);h,w=a.shape[:2];n=np.random.RandomState(3).normal(0,1,(h//8+1,w//8+1));n=np.asarray(Image.fromarray(n.astype(np.float32)).resize((w,h),3));yy,xx=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(xx/w,1-xx/w),np.minimum(yy/h,1-yy/h));a=a+(n*k)[...,None]-np.clip(.06-e,0,1)[...,None]*700*np.array([.6,.8,1.]);return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
ron=Image.open('/tmp/ron.png').convert('RGB')
def sep(im):a=np.asarray(im.convert('L')).astype(np.float32)/255;a=np.clip((a-.06)*1.15,0,1)[...,None];return Image.fromarray((np.array([44,30,20])*(1-a)+np.array([244,226,190])*a).astype(np.uint8))
P1=ron.crop((960//2-150,60,960//2+150,480)).resize((420,588),3) if 1 else 0
def photo(im,w,h,cap=None):
    q=Image.new('RGB',(w+44,h+(96 if cap else 44)),(236,226,204));q.paste(im.resize((w,h),3),(22,22));d=ImageDraw.Draw(q)
    if cap:ct(d,(w+44)//2,h+56,cap,F(34,'s'),(70,50,40))
    return old(q,6)
put('ron',photo(sep(P1),330,430,'Ron, 8 years old'))
im=Image.new('RGB',(620,860),(222,212,188));d=ImageDraw.Draw(im);ct(d,310,60,'BLACKWOOD GAZETTE',F(42,'sb'),(40,34,30));d.line((24,104,596,104),fill=(50,44,40),width=4);ct(d,310,166,'BOY LOST AT',F(74),(36,30,28));ct(d,310,256,'MILLER\'S LAKE',F(74),(36,30,28));im.paste(sep(P1).resize((250,340),3),(28,330));d.text((300,330),'Ron Grey, 8, son of\nlocal toy maker\nWalter Grey, went out\nin a small boat on the\n14th of June, his own\nbirthday.\n\nHe was never found.\n\nMr. Grey still searches\nthe shore every night.',font=F(24,'s'),fill=(52,46,42))
for k in range(5):d.rectangle((28,700+k*26,280 if k%2 else 560,708+k*26),fill=(150,142,126))
put('news',old(im,9))
im=Image.new('RGB',(470,560),(240,236,222));d=ImageDraw.Draw(im);d.rectangle((0,0,470,96),fill=(150,44,34));ct(d,235,46,'JUNE',F(66),(250,244,230))
for k in range(30):
    x=48+(k+0)%7*62;y=150+(k+0)//7*78;ct(d,x,y,str(k+1),F(30,'b'),(60,56,54))
    if k<13:d.line((x-18,y-16,x+18,y+16),fill=(170,50,40),width=3)
d.ellipse((48+13%7*62-34,150+13//7*78-34,48+13%7*62+34,150+13//7*78+34),outline=(210,40,30),width=6);ct(d,235,520,'RON\'S BIRTHDAY!',F(34),(200,44,34));put('cal',old(im,6))
def kid_(w,h,f):
    im=Image.new('RGB',(w,h),(238,232,214));d=ImageDraw.Draw(im);f(d,w,h);return old(im,5)
def cr(d,L,c,w=6):
    for _ in range(3):d.line([(x+R.uniform(-3,3),y+R.uniform(-3,3)) for x,y in L],fill=c,width=w,joint='curve')
def stick(d,x,y,s,c):cr(d,[(x,y),(x,y+s)],c);cr(d,[(x-s*.4,y+s*.4),(x+s*.4,y+s*.3)],c);cr(d,[(x,y+s),(x-s*.3,y+s*1.6)],c);cr(d,[(x,y+s),(x+s*.3,y+s*1.6)],c);d.ellipse((x-s*.3,y-s*.6,x+s*.3,y),outline=c,width=6)
def f1(d,w,h):cr(d,[(10,h-60),(w-10,h-70)],(60,140,60),9);stick(d,130,190,90,(40,60,170));stick(d,280,240,60,(200,60,40));d.text((92,90),'DAD',font=F(36),fill=(40,60,170));d.text((250,150),'ME',font=F(36),fill=(200,60,40));d.ellipse((330,30,400,100),fill=(244,196,50))
def f2(d,w,h):cr(d,[(10,h*.6),(w*.3,h*.56),(w*.6,h*.62),(w-10,h*.57)],(50,110,190),12);cr(d,[(120,220),(300,220),(270,262),(150,262),(120,220)],(140,80,40),8);cr(d,[(210,220),(210,100),(280,200),(210,200)],(200,60,40),7);d.text((60,30),'MY BOAT',font=F(44),fill=(50,60,120))
def f3(d,w,h):cr(d,[(200,40),(150,130),(150,260),(250,260),(250,130),(200,40)],(200,50,40),9);cr(d,[(150,260),(110,310)],(200,50,40),9);cr(d,[(250,260),(290,310)],(200,50,40),9);d.text((120,330),'TO THE MOON',font=F(30),fill=(60,60,120))
put('dr1',kid_(420,390,f1));put('dr2',kid_(420,390,f2));put('dr3',kid_(400,390,f3))
im=Image.new('RGB',(170,760),(150,128,98));d=ImageDraw.Draw(im)
for k,(y,t) in enumerate(((690,'4'),(560,'5'),(440,'6'),(330,'7'),(230,'8'))):d.line((10,y,150,y),fill=(52,36,26),width=6);d.text((60,y-46),t,font=F(40),fill=(52,36,26))
d.text((16,60),'RON',font=F(72),fill=(120,40,30));put('hgt',old(im,8))
im=Image.new('RGB',(360,110),(236,232,214));d=ImageDraw.Draw(im);d.rectangle((4,4,355,105),outline=(40,60,120),width=5);ct(d,180,56,'BW 417 GR',F(70),(34,48,100));put('plate',old(im,7))
im=Image.new('RGB',(700,170),(232,232,228));d=ImageDraw.Draw(im);ct(d,350,62,'GREY & SON',F(92),(120,128,140));ct(d,350,136,'WOODEN TOYS SINCE 1987',F(34),(140,146,156));put('vans',old(im,5))
im=Image.new('RGB',(300,220),(226,210,168));d=ImageDraw.Draw(im);d.rectangle((8,8,291,211),outline=(120,70,40),width=5);ct(d,150,66,'KITE STRING',F(40),(150,50,36));ct(d,150,150,'60 m',F(70),(60,60,90));put('kite',old(im,6))
im=Image.new('RGB',(560,420),(226,216,186));d=ImageDraw.Draw(im);ct(d,280,40,'ROCKING HORSE No. 14',F(34),(50,50,80))
for k in range(9):x=R.randrange(40,500);y=R.randrange(90,380);d.rectangle((x,y,x+R.randrange(30,120),y+R.randrange(10,60)),outline=(70,80,130),width=2)
d.arc((120,220,440,440),200,340,fill=(60,70,120),width=5);cr(d,[(180,260),(200,160),(300,150),(340,110),(390,150),(350,190),(360,270)],(60,70,120),4);put('bp',old(im,6))
im=Image.new('RGB',(330,430),(236,230,208));d=ImageDraw.Draw(im);d.text((26,24),'Dear Ron,\n\nyour room is ready.\nI kept everything.\nThe bed. The train.\nThe cake candles.\n\nI know you are\nonly hiding.\n\nCome home.\n           Dad',font=F(25,'s'),fill=(40,44,80));put('let',old(im,7))
cur=[0,0,0]
for n,im in sorted(QQ,key=lambda q:-q[1].size[1]):
    w,h=im.size
    if cur[0]+w>W:cur=[0,cur[1]+cur[2]+8,0]
    assert cur[1]+h<=W,(n,cur);A.paste(im,(cur[0],cur[1]));x,y=cur[0],cur[1];U[n]=[(x+1.5)/W,1-(y+h-1.5)/W,(x+w-1.5)/W,1-(y+1.5)/W];cur[0]+=w+8;cur[2]=max(cur[2],h)
A.save('rt/clsg.jpg',quality=92);A.save('web/a/clsg.jpg',quality=88);json.dump(U,open('clsg.json','w'));print(len(U),cur);A.resize((900,900)).save('/tmp/cs.png')
