# atlas nápisov kapitoly 1
from PIL import Image,ImageDraw,ImageFont
import json,math,random,glob
N=2048;im=Image.new('RGB',(N,N),(236,232,222));d=ImageDraw.Draw(im);A={};R=random.Random(3)
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f][0];ft=lambda s:ImageFont.truetype(F,s)
def slot(n,x,y,w,h):A[n]=[(x+3)/N,1-(y+h-3)/N,(x+w-3)/N,1-(y+3)/N];return x,y,w,h
x,y,w,h=slot('maya',0,0,512,256);d.rectangle((x,y,x+w,y+h),fill=(250,214,226));d.text((x+w/2,y+h/2),'MAYA',font=ft(150),fill=(196,62,112),anchor='mm')
for i in range(26):
    a,b=R.randint(20,490),R.choice([R.randint(12,40),R.randint(214,244)]);d.ellipse((a-7,b-7,a+7,b+7),fill=R.choice([(255,196,60),(240,120,160),(120,190,220)]))
x,y,w,h=slot('truck',512,0,768,256);d.rectangle((x,y,x+w,y+h),fill=(52,112,70));d.text((x+w/2,y+100),'CITY WASTE',font=ft(112),fill=(244,240,226),anchor='mm');d.text((x+w/2,y+200),'WE COME AT 7:10. NOT 7:11.',font=ft(38),fill=(255,206,70),anchor='mm')
x,y,w,h=slot('police',1280,0,768,256);d.rectangle((x,y,x+w,y+h),fill=(26,52,104));d.text((x+w/2,y+h/2),'POLICE',font=ft(190),fill=(246,246,246),anchor='mm')
x,y,w,h=slot('face',0,256,512,512);d.rectangle((x,y,x+w,y+h),fill=(70,42,24));d.ellipse((x+24,y+24,x+w-24,y+h-24),fill=(240,228,200),outline=(150,110,50),width=12)
for k,r in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):a=k*math.pi/6;d.text((x+256+185*math.sin(a),y+256-185*math.cos(a)),r,font=ft(40),fill=(60,34,18),anchor='mm')
d.text((x+256,y+330),'TUCKER',font=ft(44),fill=(150,40,30),anchor='mm')
for a,l,q in((1.9,110,12),(4.6,160,8)):d.line((x+256,y+256,x+256+l*math.sin(a),y+256-l*math.cos(a)),fill=(40,24,14),width=q)
x,y,w,h=slot('sk1',512,256,384,512);d.rectangle((x,y,x+w,y+h),fill=(238,232,214))
def rk(cx,cy,s,c):
    d.polygon([(cx,cy-s),(cx+s*.3,cy-s*.4),(cx+s*.3,cy+s*.6),(cx-s*.3,cy+s*.6),(cx-s*.3,cy-s*.4)],outline=c,width=5);d.line((cx-s*.3,cy+s*.2,cx-s*.6,cy+s*.75,cx-s*.3,cy+s*.6),fill=c,width=5);d.line((cx+s*.3,cy+s*.2,cx+s*.6,cy+s*.75,cx+s*.3,cy+s*.6),fill=c,width=5);d.ellipse((cx-s*.13,cy-s*.2,cx+s*.13,cy+s*.06),outline=c,width=4)
rk(x+190,y+230,170,(40,60,120));d.line((x+150,y+350,x+190,y+440,x+230,y+350),fill=(220,90,40),width=6);d.text((x+192,y+478),'ONE DAY',font=ft(44),fill=(40,60,120),anchor='mm')
x,y,w,h=slot('sk2',896,256,384,512);d.rectangle((x,y,x+w,y+h),fill=(230,226,212))
for k,(a,b) in enumerate(((90,120),(250,90),(300,210),(140,260),(60,380),(240,400))):d.ellipse((x+a-30,y+b-30,x+a+30,y+b+30),outline=(60,60,70),width=4);d.text((x+a,y+b),str(k+1),font=ft(30),fill=(60,60,70),anchor='mm')
d.line((x+90,y+150,x+140,y+230),fill=(200,60,40),width=4);d.line((x+250,y+120,x+300,y+180),fill=(200,60,40),width=4);d.text((x+192,y+480),'STARS',font=ft(36),fill=(60,60,70),anchor='mm')
x,y,w,h=slot('vhs',1280,256,512,128);d.rectangle((x,y,x+w,y+h),fill=(238,234,220));d.text((x+w/2,y+40),'LIVING ROOM CAM',font=ft(42),fill=(30,30,40),anchor='mm');d.text((x+w/2,y+92),'DO NOT TOUCH',font=ft(36),fill=(190,40,30),anchor='mm')
x,y,w,h=slot('mon',1280,384,512,384);d.rectangle((x,y,x+w,y+h),fill=(36,48,44))
for j in range(0,h,6):d.line((x,y+j,x+w,y+j),fill=(28,38,35),width=2)
d.polygon([(x+40,y+300),(x+180,y+180),(x+360,y+180),(x+480,y+300)],fill=(66,82,76));d.rectangle((x+210,y+90,x+262,y+165),fill=(130,150,140));d.text((x+22,y+20),'REC',font=ft(34),fill=(230,70,60));d.ellipse((x+100,y+26,x+122,y+48),fill=(230,70,60));d.text((x+w-24,y+h-46),'CAM 1',font=ft(30),fill=(190,210,200),anchor='rm')
x,y,w,h=slot('pr1',0,768,512,256);d.rectangle((x,y,x+w,y+h),fill=(226,222,206));d.text((x+w/2,y+80),'EAT. SIT. SHUT UP.',font=ft(46),fill=(40,44,50),anchor='mm');d.text((x+w/2,y+170),'NO SECOND HELPINGS',font=ft(38),fill=(170,40,30),anchor='mm')
# tapety: ružová so srdiečkami, babkina kvetinová
x,y,w,h=slot('wpp',0,1024,1024,1024);d.rectangle((x,y,x+w,y+h),fill=(246,206,220))
for j in range(8):
    for i in range(8):
        a,b=x+i*128+(64 if j%2 else 0)+40,y+j*128+50;c=(255,240,245) if (i+j)%2 else (238,164,190)
        if a+30<x+w:d.ellipse((a-20,b-18,a+2,b+4),fill=c);d.ellipse((a-2,b-18,a+20,b+4),fill=c);d.polygon([(a-19,b-3),(a+19,b-3),(a,b+22)],fill=c)
x,y,w,h=slot('wpg',1024,1024,1024,1024);d.rectangle((x,y,x+w,y+h),fill=(206,192,160))
for j in range(10):
    for i in range(10):
        a,b=x+i*102+(51 if j%2 else 0)+36,y+j*102+50
        if a+26>=x+w:continue
        for k in range(5):q=k*1.2566+j;d.ellipse((a+13*math.cos(q)-9,b+13*math.sin(q)-9,a+13*math.cos(q)+9,b+13*math.sin(q)+9),fill=(166,96,90) if (i+j)%3 else (120,128,150))
        d.ellipse((a-6,b-6,a+6,b+6),fill=(224,190,90));d.line((a,b+16,a-4,b+42),fill=(112,124,84),width=4)
for i in range(0,1024,102):d.line((x+i,y,x+i,y+h),fill=(196,181,147),width=3)
im.save('rt/c1sg.jpg',quality=90);im.save('web/a/c1sg.jpg',quality=88);json.dump(A,open('c1sg.json','w'))
