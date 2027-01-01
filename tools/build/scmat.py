import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
H,W=608*2,1448*2;rng=np.random.default_rng(4)
m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);F=lambda s:ImageFont.truetype('/home/claude/g/fnt/anton.ttf',s)
def t(y,s,x,fs):
    f=F(fs);d.text((W/2+x,y),s,font=f,fill=255,anchor='mm')
d.rectangle((70,70,W-70,H-70),outline=255,width=16);d.rectangle((104,104,W-104,H-104),outline=255,width=5)
t(290,'STOP BULLYING',0,330);t(615,'IN THIS SCHOOL',0,330)
d.line((240,790,W-240,790),fill=255,width=8)
t(900,'WIPE YOUR FEET HERE, NOT ON OTHERS',0,118)
t(1040,'THANK YOU. THE MANAGEMENT.',0,62)
a=cv2.GaussianBlur(np.array(m).astype(np.float32)/255,(0,0),3)
n=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),1.6);n=(n-n.mean())/n.std();b=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),60);b=(b-b.mean())/b.std()
a=np.clip(a+n*.13*(a>.05)*(a<.98)-np.clip(n-1.1,0,1)*.5*a,0,1)[...,None]
c=np.array([134,100,64])*(1-a)+np.array([34,28,24])*a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);w=np.exp(-(((xx/W-.5)/.30)**2+((yy/H-.55)/.34)**2))[...,None]
c=c*(1+.17*n[...,None])*(1+.05*b[...,None]);c=c*(1-.22*w)+np.array([92,84,74])*.22*w
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((1448,608),Image.LANCZOS).save('/home/claude/repo/game/a/sc_mat.jpg',quality=88)
