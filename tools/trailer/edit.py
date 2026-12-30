# Strih trailera: python3 edit.py [titulky 0/1] [vystup] [nahlad: kazdy N-ty snimok]
import cv2,numpy as np,json,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
SUB=int(sys.argv[1]) if len(sys.argv)>1 else 1;OUT=sys.argv[2] if len(sys.argv)>2 else 'v.mp4';PV=int(sys.argv[3]) if len(sys.argv)>3 else 0
VT=os.environ.get('VT')=='1';FPS=30;BT=60/148;W,H=(1080,1920) if VT else (1920,1080);BAR=340 if VT else 132;U=.62 if VT else 1.
CX=dict(A2=.52,A2b=.5,A3=.5,A4=.45,A8=.5,A12=.63,FL=.62,HT=.42,HT2=.5,HT3=.48,FL2=.5,GR=.5,FG=.6,NA=.62,S5b=.52,S8=.55,S9=.52,S11=.45,S13=.52,S7=.5,ST=.62,PT=.42,PT2=.47,TV=.52,AR=.45,CH=.5,CL=.42,MU=.5,FI=.5,FI2=.64,LS=.5,LS2=.5,BU8=.5,BU9=.5,BU7=.5,C0=.45,C3=.42,EX=.5,EXb=.42,EXc=.42,CS=.6,HD=.55)
TOT=int(round(224*BT*FPS))
F=lambda b:int(round(b*BT*FPS))
# (uder, klip, posun s, uprava)  uprava: p=uder priblizenia, z=pomaly najazd, s=otras, w=biely blesk
E=[(0,None,0,''),(2,'A0',0,'f'),(8,'A1',0,''),(11,'A2',0,''),(14,'A3',0,''),(17,'A4',0,''),(19,'A6',0,''),(21,'A12',0,'z'),(25,'A8',0,'z'),(28,'A12',7*BT,'z'),(32,None,0,''),
(36,'C0',0,'p'),(38,'C3',0,'z'),(40,'FL',0,'p'),(43,'HT',.4,'p'),(46,'FL2',0,'p'),(48,'GR',0,'p'),(51,'FG',0,'p'),(54,'NA',0,'p'),(57,'HT3',0,'p'),(60,'S5b',0,'z'),
(64,'S8',1.75,'wps'),(66,'S9',0,'ps'),(70,'BK',0,'p'),(72,'HD',0,'p'),(74,'ST',0,'p'),(76,'BL',0,'p'),(78,'PT',.4,'ps'),(80,'PT2',0,'p'),(82,'S7',0,'p'),
(84,'TV',0,'p'),(88,'AR',0,'p'),(92,'CH',0,'p'),(97,'S13',0,'pz'),(100,'CS',0,'p'),(104,'S11',0,'ps'),(106,'BL',1.0,'p'),(108,'MU',0,'wz'),(114,'BK',1.0,'p'),(116,'FI',0,'p'),(120,'FI2',0,'z'),
(128,'LS',0,'z'),(134,'LS2',0,'z'),(141,'BU8',0,'z'),(146.5,'BU9',0,'z'),(151.5,None,0,''),
(152,'EXp',0,'w')]
E=E[:-1]
fast=[('S8',.9),('HT2',0),('A2b',0),('ST',.8),('AR',.8),('S9',.8),('FG',.9),('BU7',.2)]
for i,(c,o) in enumerate(fast):E.append((152+2*i,c,o,'wp' if i==0 else 'p'))
quick=[('A3',.9),('GR',1.0),('FL2',1.0),('S11',.9),('TV',1.0),('PT',.9),('NA',.9),('A1',.8),('S13',.7),('CL',.6),('HT3',.9),('C3',1.6)]
for i,(c,o) in enumerate(quick):E.append((168+i,c,o,'p'))
E+=[(180,'A12',3.2,'ps'),(181.5,'NA',.3,'ps'),(183,'S13',.2,'ps'),(184,'EX',0,'ws'),(190.5,None,0,'w'),(198.5,'EXb',0,''),(207.8,'EXc',0,''),(213.6,'EXc',3.3,''),(217.9,None,0,'')]
E.sort(key=lambda q:q[0])
CARD=[] # (od, do, text, druh)
T=lambda a,b,t,k='big',**q:CARD.append((F(a),F(b),t,k,q))
T(3,7.5,'TEASE ENGINE PRESENTS','small');T(32,35.7,'ZERO','zero')
for a,b,t in((70,72,'RIDE'),(72,74,'STALK'),(74,76,'HIDE'),(76,78,'SURVIVE'),(78,80,'ESCAPE')):T(a,b,t)
T(110,114,'BUILD')
for i,t in enumerate(('NOTHING','HERE','IS','FAIR')):T(160+2*i,162+2*i,t)
T(191,198.5,'','logo');T(218.05,224,'','end')
SB=[(21,32,'Jsi nula. Vždycky jsi byl nula. A vždycky nula zůstaneš.'),(14,18.5,'Chyťte ho! Ať nám neuteče!'),(37.5,47.8,'Víš, na začátku jsem to prostě bral. Magor. Divnej. Všechno.'),(60.6,64,'Jenže to se změnilo.')]
try:SB=json.load(open('sub.json'))
except Exception:pass
an=lambda s:ImageFont.truetype('anton.ttf',s)
fs=ImageFont.truetype('barl2.ttf',44)
def txt(t,f,col=(255,255,255),sp=0):
    if sp:
        ws=[f.getlength(c)+sp for c in t];w=int(sum(ws))
    else:w=int(f.getlength(t))
    a,d=f.getmetrics();im=Image.new('RGBA',(w+60,a+d+40),(0,0,0,0));dr=ImageDraw.Draw(im)
    if sp:
        x=30
        for c,q in zip(t,ws):dr.text((x,20),c,font=f,fill=col);x+=q
    else:dr.text((30,20),t,font=f,fill=col)
    bb=im.getbbox();return np.asarray(im.crop(bb) if bb else im).astype(np.float32)
def put(fr,im,cx,cy,s=1.,al=1.,sh=.6):
    if s!=1:im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR if s>1 else cv2.INTER_AREA)
    h,w=im.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=im[y0-y:y1-y,x0-x:x1-x];a=q[...,3:]/255*al
    if sh:
        S=cv2.GaussianBlur(a,(0,0),14)[...,None]*sh;fr[y0:y1,x0:x1]*=1-S
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+q[...,2::-1]*a
LG=Image.open('/home/claude/repo/game/a/logo.png').convert('RGBA');lw,lh=LG.size;A=np.asarray(LG).astype(np.float32)
sc=900/lw;A=cv2.resize(A,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);hh,ww=A.shape[:2]
# rozdelenie loga na dva riadky podla sikmeho okraja: horny je sivy, dolny zlty
yel=(A[...,0]-A[...,2]>60)&(A[...,3]>0);ys=np.arange(hh)[:,None];cut=hh*.42-np.arange(ww)[None]*0.075*1.0+0
top=A.copy();bot=A.copy();mk=ys<cut+hh*.035;top[...,3]*=mk;bot[...,3]*=~mk
def grade(f):
    x=f.astype(np.float32)/255;x=np.clip((x-.012)*1.06,0,1);y=x+(x*x*(3-2*x)-x)*.35;l=y.mean(2,keepdims=True);y=l+(y-l)*1.04;return y*255
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.30*np.clip((((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)-.55,0,1.4))[...,None]
clips={}
def src(n,k):
    c=clips.get(n)
    if c is None:
        p=f's/{n}.mp4'
        if not os.path.exists(p):clips[n]=0;print('CHYBA klip',n);return None
        v=cv2.VideoCapture(p);c=clips[n]=[v,-1,None,int(v.get(7))]
    if c==0:return None
    k=min(k,c[3]-1)
    if k<=c[1]-0 and k!=c[1]:c[0].set(1,k);c[1]=k-1
    while c[1]<k:
        ok,im=c[0].read();c[1]+=1
        if ok:c[2]=im
    if n=='ST':
        im=c[2];h,w=im.shape[:2];q=im[int(h*.1):int(h*.42)].astype(int);mk=((q[...,2]>120)&(q[...,1]>80)&(q[...,0]<90)&(q[...,2]-q[...,0]>90)).astype(np.uint8);mk=cv2.dilate(mk,np.ones((13,13),np.uint8));full=np.zeros((h,w),np.uint8);full[int(h*.1):int(h*.42),int(w*.45):int(w*.66)]=mk[:,int(w*.45):int(w*.66)]
        return cv2.inpaint(im,full,7,cv2.INPAINT_TELEA)
    return c[2]
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-preset','medium','-tune','film','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE) if not PV else None
cur=-1;rng=np.random.default_rng(1);ims=[];cache={}
for n in range(TOT):
    while cur+1<len(E) and n>=F(E[cur+1][0]):cur+=1
    if PV and n%PV:continue
    b,c,o,m=E[cur];k=n-F(b);L=(F(E[cur+1][0]) if cur+1<len(E) else TOT)-F(b)
    im=src(c,int(round(o*30))+k) if c else None
    if im is None:fr=np.zeros((H,W,3),np.float32)
    else:
        z=1.0
        if 'p' in m:z*=1+.07*np.exp(-k/3.2)
        if 'z' in m:z*=1+.05*k/max(1,L)
        dx=dy=0
        if 's' in m:q=np.exp(-k/7.)*(26 if c=='EX' else 13);dx,dy=rng.normal(0,q),rng.normal(0,q);z*=1.03
        s=((H-2*BAR)/im.shape[0] if VT else W/im.shape[1])*z;M=np.float32([[s,0,W/2-im.shape[1]*s*(CX.get(c,.5) if VT else .5)+dx],[0,s,H/2-im.shape[0]*s/2+dy]])
        fr=grade(cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT))*VG
        if 'f' in m:fr*=min(1,k/22)
        if c=='EXc' and o>0 and L-k<14:fr*=(L-k)/14
    if 'w' in m and k<7:fr+=(255-fr)*[.95,.7,.45,.28,.16,.08,.03][k]
    fr[:BAR]=0;fr[H-BAR:]=0
    for a,e,t,kd,q in CARD:
        if not a<=n<e:continue
        i=n-a;u=e-n
        if kd=='small':
            g=cache.setdefault(t,txt(t,an(40),(235,232,224),12));put(fr,g,W/2,H-BAR/2,U**.6,min(1,i/12,u/12),0)
        elif kd=='big':
            g=cache.setdefault(t,txt(t,an(230),(255,255,255)));put(fr,g,W/2,H-BAR-150*U,U*1.25**VT*(1+.35*np.exp(-i/1.6)+.0016*i),min(1,.4+i*.3),.55)
        elif kd=='zero':
            g=cache.setdefault(t,txt(t,an(430),(232,232,228)));put(fr,g,W/2+rng.normal(0,9*np.exp(-i/5)),H/2+rng.normal(0,9*np.exp(-i/5)),U*(1+.4*np.exp(-i/1.5)-.0012*i),min(1,u/10),0)
        elif kd=='logo':
            j=i-F(2)
            put(fr,top,W/2,H/2-20,1.25*U**.55*(1+.5*np.exp(-i/1.6)+.0004*i),min(1,.3+i*.35)*min(1,u/14),0)
            if j>=0:put(fr,bot,W/2,H/2-20,1.25*U**.55*(1+.5*np.exp(-j/1.6)+.0004*i),min(1,.3+j*.35)*min(1,u/14),0)
            if j>=0 and j<5:fr+=(255-fr)*[.5,.3,.17,.08,.03][j]
        elif kd=='end':
            al=min(1,i/4)*min(1,u/16);put(fr,A,W/2,H/2-90,.62,al,0);g=cache.setdefault('cs',txt('COMING SOON',an(74),(255,196,40),8));put(fr,g,W/2,H/2+190,1,al,0)
            g=cache.setdefault('te',txt('PC   ·   TEASE ENGINE',ImageFont.truetype('barl2.ttf',32),(170,170,166),3));put(fr,g,W/2,H/2+275,1,al,0)
    if SUB:
        for a,e,t in SB:
            if F(a)<=n<F(e):
                L_=[t]
                if VT and len(t)>30:
                    ws=t.split(' ');q=min(range(1,len(ws)),key=lambda k:abs(len(' '.join(ws[:k]))-len(' '.join(ws[k:]))));L_=[' '.join(ws[:q]),' '.join(ws[q:])]
                for q,l in enumerate(L_):
                    g=cache.setdefault('s'+l,txt(l,fs,(244,246,248)));put(fr,g,W/2,H-BAR+62+60*q if VT else H-BAR/2,min(1,(1000 if VT else 1800)/g.shape[1]),1,0)
    if VT and F(36)<=n<F(184):put(fr,A,W/2,175,.42,min(1,(n-F(36))/10),0)
    fr=np.clip(fr,0,255).astype(np.uint8)
    if PV:ims.append((n,cv2.resize(fr,(480,270),interpolation=cv2.INTER_AREA)))
    else:ff.stdin.write(fr.tobytes())
if ff:ff.stdin.close();print('ff',ff.wait())
else:
    R=-(-len(ims)//6);o=np.zeros((R*270,6*480,3),np.uint8)
    for i,(n,m) in enumerate(ims):cv2.putText(m,f'{n/30:.1f}s u{n/30/BT:.0f}',(4,14),0,.45,(0,255,255),1);o[i//6*270:i//6*270+270,i%6*480:i%6*480+480]=m
    cv2.imwrite(OUT,o,[1,80])
print('snimkov',TOT,TOT/30)
