from PIL import Image,ImageDraw,ImageFont
import glob,numpy as np
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f][0]
im=Image.new('RGB',(640,512),(28,78,140));d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,626,498),40,outline=(255,255,255),width=10)
d.rounded_rectangle((180,70,460,330),34,fill=(255,255,255));d.rectangle((205,110,435,215),fill=(28,78,140));d.rectangle((315,110,325,215),fill=(255,255,255));d.ellipse((205,300,265,360),fill=(255,255,255));d.ellipse((375,300,435,360),fill=(255,255,255));d.ellipse((205,245,245,285),fill=(255,210,70));d.ellipse((395,245,435,285),fill=(255,210,70))
d.text((320,430),'BUS STOP',font=ImageFont.truetype(F,78),fill=(255,255,255),anchor='mm');im.save('rt/bstop.jpg',quality=92)
im=Image.new('RGB',(2048,256),(236,232,220));d=ImageDraw.Draw(im);d.text((1024,128),'SCHOOL BUS',font=ImageFont.truetype(F,190),fill=(196,58,34),anchor='mm');im.save('rt/buslab.jpg',quality=92)
im=Image.new('RGB',(1024,160),(12,12,14));d=ImageDraw.Draw(im);d.text((512,80),'7  SCHOOL',font=ImageFont.truetype(F,120),fill=(255,170,40),anchor='mm');a=np.array(im);a[::8]=a[::8]//3;a[:,::8]=a[:,::8]//3;Image.fromarray(a).save('rt/busdst.jpg',quality=92)
# poťah sedadiel
r=np.random.default_rng(2);N=512;im=Image.new('RGB',(N,N),(38,62,98));d=ImageDraw.Draw(im)
for _ in range(150):
    x,y=r.integers(0,N,2);a=r.uniform(0,3.14);L=r.uniform(14,34);c=[(214,112,48),(232,196,96),(70,140,160)][r.integers(3)]
    for ox in(-N,0,N):
        for oy in(-N,0,N):d.line((x+ox,y+oy,x+ox+np.cos(a)*L,y+oy+np.sin(a)*L),fill=c,width=5)
a=np.array(im).astype(float);a*=(.86+.28*r.random((N,N)))[...,None];Image.fromarray(np.clip(a,0,255).astype('uint8')).save('rt/seat.jpg',quality=88)
# protišmyková podlaha
a=np.full((N,N,3),(74,76,80),float);a+=r.normal(0,9,(N,N,1));
for i in range(0,N,32):
    for j in range(0,N,32):
        k=((i+j)//32)%2;a[i+13:i+19,j+(4 if k else 13):j+(28 if k else 19)]+=26
Image.fromarray(np.clip(a,0,255).astype('uint8')).save('rt/busfl.jpg',quality=88)
for n in('bstop','buslab','busdst','seat','busfl'):Image.open(f'rt/{n}.jpg').save(f'web/a/{n}.jpg',quality=86)
