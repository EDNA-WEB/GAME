import cairocffi as cairo,math,random,numpy as np
from PIL import Image
R=random.Random(4);W,H=2048,512;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
for k in range(4):
    for i in range(46):
        x=k*512+R.gauss(256,95);x=min(max(x,k*512+40),k*512+472);h=R.uniform(.35,.97)*H*(1-.35*abs(x-k*512-256)/256);b=R.gauss(0,.30)*h;b=min(max(b,k*512+12-x),k*512+500-x);w=R.uniform(5,10);g=R.uniform(.7,1.15);col=R.choice([(.30,.42,.13),(.36,.48,.17),(.42,.52,.20),(.26,.37,.11),(.52,.55,.26)])
        gr=cairo.LinearGradient(0,H,0,H-h);gr.add_color_stop_rgb(0,*[v*g*.45 for v in col]);gr.add_color_stop_rgb(.5,*[v*g for v in col]);gr.add_color_stop_rgb(1,*[min(1,v*g*1.35) for v in col]);c.set_source(gr);c.move_to(x-w,H);c.curve_to(x-w*.8,H-h*.5,x+b*.4,H-h*.8,x+b,H-h);c.curve_to(x+b*.5+w,H-h*.75,x+w,H-h*.45,x+w,H);c.close_path();c.fill()
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0,3]].copy();al=a[...,3:].astype(float)/255;rgb=np.where(al>0,a[...,:3]/np.maximum(al,.01),(80,105,36));Image.fromarray(np.dstack([np.clip(rgb,0,255),a[...,3]]).astype(np.uint8)).resize((1024,256),Image.LANCZOS).save('/home/claude/g/rt/u_tuf.webp',quality=86,alpha_quality=90,exact=True)
