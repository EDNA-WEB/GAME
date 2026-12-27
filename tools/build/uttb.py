from PIL import Image,ImageDraw,ImageFont
import random
F='/usr/share/fonts/truetype/google-fonts/ofl/';f=lambda n,s:ImageFont.truetype(n,s);A=F+'anton/Anton-Regular.ttf';I='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
im=Image.new('RGB',(512,864),(236,234,226));d=ImageDraw.Draw(im);d.rectangle((0,0,512,150),fill=(28,78,150));d.text((28,75),'7',font=f(A,120),fill='white',anchor='lm');d.text((120,48),'BLACKWOOD',font=f(A,50),fill='white',anchor='lm');d.text((120,108),'School · Square · Police',font=f(I,27),fill=(210,222,240),anchor='lm')
R=random.Random(3);d.text((28,186),'Weekdays',font=f(I,30),fill=(20,20,20),anchor='lm')
for i,h in enumerate(range(6,21)):
    y=226+i*40;d.rectangle((20,y-18,492,y+18),fill=(222,220,212) if i%2 else (236,234,226));d.text((40,y),f'{h:02d}',font=f(I,27),fill=(28,78,150),anchor='lm')
    for k in range(3 if h in(7,8,15,16) else 2):d.text((120+k*90,y),f'{R.randrange(0,20)+k*20:02d}',font=f(I,26),fill=(40,40,40),anchor='lm')
im.save('rt/u_ttb.jpg',quality=88)
