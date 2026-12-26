from cflogo import *
import json,random
R=random.Random(5);W=2048;A=Image.new('RGB',(W,W),(60,44,34));U={};QQ=[];cav=lambda s:FT('cav',s);dms=lambda s:FT('dms',s)
def put(n,im):QQ.append((n,im.convert('RGB')))
b=badge(1024)
for n,bg in(('bdg',(38,92,88)),('bdk',(30,22,18))):im=Image.new('RGB',(640,640),bg);q=b.resize((614,614),Image.LANCZOS);im.paste(q,(13,13),q);put(n,im)
put('wide',wide().resize((1040,260),Image.LANCZOS))
def chalk(n,w,h,f):
    im=Image.new('RGB',(w,h),(34,36,36));d=ImageDraw.Draw(im)
    for _ in range(260):x,y=R.randrange(w),R.randrange(h);d.line((x,y,x+R.randrange(20,120),y+R.randrange(-6,6)),fill=(40+R.randrange(6),)*3,width=R.randrange(2,9))
    im=im.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(3));d=ImageDraw.Draw(im);f(im,d,w,h);d.rectangle((0,0,w-1,h-1),outline=(120,78,46),width=14);put(n,im)
WH=(240,234,218);O=(240,160,90);T_=(130,205,196)
def m1(im,d,w,h):
    d.text((w/2,70),'Coffee',font=cav(96),fill=O,anchor='mm')
    for i,(a,p) in enumerate((('Espresso','2.0'),('Cappuccino','3.0'),('Flat white','3.2'),('House mocha','3.8'),('Decaf for kids','2.5'))):y=160+i*66;d.text((44,y),a,font=cav(58),fill=WH,anchor='lm');d.text((w-44,y),p,font=cav(58),fill=T_,anchor='rm')
def m2(im,d,w,h):
    d.text((w/2,70),'Sweet',font=cav(96),fill=O,anchor='mm')
    for i,(a,p) in enumerate((('Hot chocolate','3.0'),('House brownie','2.0'),('Butter croissant','2.0'),('Ann\'s ube cake','4.0'),('Banana bread','2.5'))):y=160+i*66;d.text((44,y),a,font=cav(58),fill=WH,anchor='lm');d.text((w-44,y),p,font=cav(58),fill=T_,anchor='rm')
def m3(im,d,w,h):
    d.text((w/2,90),'House rules',font=cav(88),fill=O,anchor='mm')
    for i,a in enumerate(('1. Be kind.','2. Pay your tab, Gordon.','3. No shouting.','4. Everybody gets','    a warm cup.')):d.text((50,180+i*62),a,font=cav(58),fill=WH,anchor='lm')
chalk('m1',560,510,m1);chalk('m2',560,510,m2);chalk('m3',560,510,m3)
def m4(im,d,w,h):d.text((w/2,96),'TODAY',font=cav(84),fill=O,anchor='mm');d.text((w/2,200),'Coffee is',font=cav(74),fill=WH,anchor='mm');d.text((w/2,275),'stronger than',font=cav(74),fill=WH,anchor='mm');d.text((w/2,350),'most people',font=cav(74),fill=WH,anchor='mm');mark(*(lambda s,x:(x,))(*surf(8,8)),0,0,1,(1,)*4,(1,)*4,(1,)*4,(1,)*4,(1,)*4) if 0 else 0
chalk('m4',440,560,m4)
im=Image.new('RGB',(360,500),(214,96,44));d=ImageDraw.Draw(im);d.ellipse((60,150,300,390),fill=(46,26,18));d.rectangle((168,190,192,330),fill=(247,236,214));d.ellipse((150,170,210,240),fill=(247,236,214));d.text((180,70),'OPEN MIC',font=dms(64),fill=(247,236,214),anchor='mm');d.text((180,446),'Every Friday',font=cav(56),fill=(247,236,214),anchor='mm');put('mic',im)
im=Image.new('RGB',(360,470),(238,232,214));d=ImageDraw.Draw(im);d.text((180,50),'MISSING',font=dms(66),fill=(170,40,30),anchor='mm')
try:ron=Image.open('/tmp/ron.png').convert('L').crop((330,60,630,400)).resize((250,283));im.paste(ron.convert('RGB'),(55,95))
except Exception:d.rectangle((55,95,305,378),fill=(150,146,138));d.ellipse((130,150,230,270),fill=(110,104,98))
d.text((180,408),'Ron Grey, 8',font=dms(40),fill=(40,34,30),anchor='mm');d.text((180,444),'last seen: Miller\'s Lake',font=dms(26),fill=(40,34,30),anchor='mm');put('mis',im)
def art(n,c,f):im=Image.new('RGB',(420,320),c);d=ImageDraw.Draw(im);f(d);put(n,im)
art('a1',(232,190,120),lambda d:(d.ellipse((250,40,340,130),fill=(222,96,52)),d.polygon((0,220,120,110,210,200,300,130,420,230,420,320,0,320),fill=(70,110,104)),d.polygon((0,260,420,240,420,320,0,320),fill=(44,80,78)))) # more a hory
art('a2',(40,74,80),lambda d:[d.ellipse((60+k*62,90+(k%2)*40,110+k*62,200+(k%2)*40),fill=[(224,122,48),(247,236,214),(150,70,40)][k%3]) for k in range(5)])
im=Image.new('RGB',(512,300),(40,30,24));d=ImageDraw.Draw(im) # chrbty kníh
x=0
while x<512:w=R.randrange(16,38);h=R.randrange(210,292);c=R.choice([(150,52,40),(38,92,88),(210,170,100),(70,60,90),(224,122,48),(230,220,196),(60,84,60)]);d.rectangle((x,300-h,x+w-2,300),fill=c);d.rectangle((x+3,300-h+24,x+w-5,300-h+34),fill=tuple(int(q*.7) for q in c));x+=w
put('bks',im)
im=Image.new('RGB',(420,200),(46,26,18));d=ImageDraw.Draw(im);d.text((210,70),'OPEN',font=dms(100),fill=(247,236,214),anchor='mm');d.text((210,158),'7 am - 10 pm',font=cav(56),fill=(224,122,48),anchor='mm');put('opn',im)
im=Image.new('RGB',(256,256),(196,150,96));d=ImageDraw.Draw(im);[d.ellipse((20+i*78,20+j*78,84+i*78,84+j*78),fill=(150,96,50)) for i in range(3) for j in range(3)];put('wal',im)
cur=[0,0,0]
for n,im in sorted(QQ,key=lambda q:-310 if q[0]=='wal' else -q[1].size[1]):
    w,h=im.size
    if cur[0]+w>W:cur=[0,cur[1]+cur[2]+8,0]
    assert cur[1]+h<=W,(n,cur);A.paste(im,(cur[0],cur[1]));x,y=cur[0],cur[1];U[n]=[(x+2)/W,1-(y+h-2)/W,(x+w-2)/W,1-(y+2)/W];cur[0]+=w+8;cur[2]=max(cur[2],h)
A.save('rt/cfsg.jpg',quality=92);A.save('web/a/cfsg.jpg',quality=88);json.dump(U,open('cfsg.json','w'));print(len(U),cur)
wide().convert('RGB').resize((1536,384),Image.LANCZOS).save('web/a/cfwide.jpg',quality=90);b.resize((768,768),Image.LANCZOS).save('web/a/cfbadge.png');A.resize((1000,1000)).save('/tmp/cfs.png')
