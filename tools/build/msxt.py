# tabule vonkajška supermarketu Freshway
from cflogo import *
import json
W=2048;H_=1024;A=Image.new('RGB',(W,H_),(22,96,52));U={};cur=[0,0,0];AN=lambda s:ImageFont.truetype('/home/claude/g/fnt/anton.ttf',s);BR=lambda s:ImageFont.truetype('/home/claude/g/fnt/barl.ttf',s)
def put(n,im):
    global cur;w,h=im.size
    if cur[0]+w>W:cur=[0,cur[1]+cur[2]+8,0]
    assert cur[1]+h<=H_,n;A.paste(im,tuple(cur[:2]));x,y=cur[:2];U[n]=[(x+2)/W,1-(y+h-2)/H_,(x+w-2)/W,1-(y+2)/H_];cur[0]+=w+8;cur[2]=max(cur[2],h)
def leaf(w,h,cx,cy,k,im): # znak: list vo výseku kolesa
    s,x=surf(w,h);x.translate(cx,cy);x.scale(k,k);x.arc(0,0,100,0,7);x.set_source_rgba(1,.77,.16,1);x.fill();x.rotate(-.6);x.move_to(-74,0);x.curve_to(-40,-66,40,-66,78,0);x.curve_to(40,60,-40,60,-74,0);x.set_source_rgba(.07,.36,.18,1);x.fill();x.move_to(-88,4);x.curve_to(-30,-8,20,-6,60,0);x.set_line_width(9);x.set_line_cap(1);x.set_source_rgba(1,.96,.82,1);x.stroke()
    for a in(-30,0,30):x.move_to(a-10,-3);x.line_to(a+16,-26);x.move_to(a-10,-3);x.line_to(a+16,20)
    x.set_line_width(6);x.stroke();im.paste(pil(s),(0,0),pil(s))
G_=(20,92,50);CR_=(255,250,232)
im=Image.new('RGB',(2040,330),G_);d=ImageDraw.Draw(im);leaf(2040,330,180,165,1.38,im);f=AN(250)
x=370
for q in 'FRESHWAY':d.text((x+8,165+10),q,font=f,fill=(8,48,26),anchor='lm');d.text((x,165),q,font=f,fill=CR_,anchor='lm');x+=f.getlength(q)+16
d.text((x+50,120),'SUPER',font=AN(120),fill=(255,196,40),anchor='lm');d.text((x+50,235),'MARKET',font=AN(100),fill=CR_,anchor='lm');put('big',im)
im=Image.new('RGB',(420,560),G_);d=ImageDraw.Draw(im);leaf(420,560,210,170,1.3,im);d.text((210,370),'FRESHWAY',font=AN(96),fill=CR_,anchor='mm');d.rectangle((40,436,380,440),fill=(255,196,40));d.text((210,490),'7 - 22',font=AN(72),fill=(255,196,40),anchor='mm');put('pyl',im)
def poster(n,bg,a,b,c,fc=(255,255,255)):im=Image.new('RGB',(380,560),bg);d=ImageDraw.Draw(im);d.text((190,96),a,font=AN(84),fill=fc,anchor='mm');d.ellipse((60,170,320,430),fill=(255,196,40));d.text((190,300),b,font=AN(104),fill=(30,30,30),anchor='mm');d.text((190,496),c,font=BR(50),fill=fc,anchor='mm');put(n,im)
poster('q1',(178,40,30),'APPLES','1 €','Take ten. We watch.');poster('q2',(26,62,128),'ROCKETS','-20%','Hobby aisle');poster('q3',(36,38,42),'BIKES','89 €','Scooters inside')
im=Image.new('RGB',(380,150),(30,120,64));d=ImageDraw.Draw(im);d.text((190,75),'ENTRANCE',font=AN(84),fill=CR_,anchor='mm');put('ent',im)
A.save('rt/fwsg.jpg',quality=92);A.save('web/a/fwsg.jpg',quality=88);json.dump(U,open('fwsg.json','w'));A.save('/tmp/fw.png')
