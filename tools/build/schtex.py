from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random
R=random.Random(3);rng=np.random.default_rng(3)
F=lambda s,b='anton':ImageFont.truetype({'anton':'fnt/anton.ttf','b':'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'}[b],s)
# linoleum: dlaždice 2x2 m, 8 x 8, škvrny a obdraté miesta
N=1024;a=np.zeros((N,N,3),np.float32);k=N//4
for i in range(4):
    for j in range(4):
        c=np.array([178,172,154] if (i+j)%2 else [120,132,128],np.float32)+rng.normal(0,3);a[i*k:(i+1)*k,j*k:(j+1)*k]=c
sp=rng.random((N,N));a[sp>.975]+=22;a[sp<.03]-=26
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
for i in range(4):d.line([(0,i*k),(N,i*k)],fill=(88,88,82),width=2);d.line([(i*k,0),(i*k,N)],fill=(88,88,82),width=2)
sm=Image.new('L',(N,N),0);e=ImageDraw.Draw(sm)
for _ in range(60):
    x,y=R.random()*N,R.random()*N;l=R.uniform(20,90);an=R.uniform(0,3.1);e.line([(x,y),(x+l*np.cos(an),y+l*np.sin(an))],fill=R.randint(20,60),width=R.randint(2,7))
im=Image.composite(Image.new('RGB',(N,N),(60,58,54)),im,sm.filter(ImageFilter.GaussianBlur(3)));im.save('web/a/lino.jpg',quality=88)
# parkety telocvične
a=np.zeros((N,N,3),np.float32);n=16
for i in range(n):
    y0=i*N//n;x=-R.randint(0,300)
    while x<N:
        l=R.randint(260,420);c=np.array([196,146,86],np.float32)*R.uniform(.86,1.08);g=rng.normal(0,1,(N//n,1))*3;s=slice(max(0,x),min(N,x+l));a[y0:y0+N//n,s]=c+g[:,:,None]*np.array([1.4,1.1,.8]);a[y0:y0+N//n,max(0,min(N-1,x)):max(0,min(N-1,x))+2]*=.7;x+=l
    a[y0:y0+2]*=.7
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('web/a/gymf.jpg',quality=88)
# atlas nápisov a plagátov 2048 x 2048: mriežka 8 x 8
S=2048;q=S//8;im=Image.new('RGB',(S,S),(60,60,60));d=ImageDraw.Draw(im);AT={}
def sign(n,c,r,w,h,t,bg,fg,f='anton',sub=None,bd=None):
    x,y=c*q,r*q;W,H=w*q,h*q;d.rectangle([x,y,x+W-1,y+H-1],fill=bg)
    if bd:d.rectangle([x+8,y+8,x+W-9,y+H-9],outline=bd,width=6)
    L=t.split('\n');z=400
    while max(d.textlength(l,font=F(z,f)) for l in L)>W*.86 or z*1.12*len(L)>H*(.60 if sub else .82):z-=4
    y0=y+(H*(.80 if sub else 1)-z*1.12*len(L))/2
    for i,l in enumerate(L):d.text((x+W/2,y0+z*1.12*(i+.5)),l,font=F(z,f),fill=fg,anchor='mm')
    if sub:
        zz=60
        while d.textlength(sub,font=F(zz,'b'))>W*.86:zz-=2
        d.text((x+W/2,y+H*.86),sub,font=F(zz,'b'),fill=fg,anchor='mm')
    AT[n]=(x/S,1-(y+H)/S,(x+W)/S,1-y/S)
sign('name',0,0,8,1,'BLACKWOOD SCHOOL',(38,40,44),(233,226,205))
for i,t in enumerate(['101','102','103','104','201','202','203','204']):sign('r'+t,i,1,1,1,t,(36,58,66),(240,238,230))
for i,(k_,t) in enumerate([('prin','PRINCIPAL'),('staff','STAFF ROOM'),('boys','BOYS'),('jan','JANITOR'),('nurse','NURSE'),('det','DETENTION'),('lib','LIBRARY'),('lab','SCIENCE LAB')]):sign(k_,i,2,1,1,t.replace(' ','\n'),(36,58,66),(240,238,230))
sign('gym',0,3,2,1,'GYM',(152,38,30),(250,240,220));sign('caf',2,3,2,1,'CAFETERIA',(152,38,30),(250,240,220));sign('club',4,3,1,1,'CLUB\nKEEP OUT',(30,30,34),(255,196,40));sign('exit',5,3,1,1,'EXIT',(20,110,60),(240,250,240));sign('bus',6,3,2,1,'SCHOOL BUS',(224,169,44),(30,30,30))
P=[('p1','NO\nRUNNING',(200,60,42),(250,240,220),'in the corridors'),('p2','SPRING\nDANCE',(70,60,120),(255,210,90),'Friday, school gym'),('p3','GO\nWOLVES!',(24,40,70),(255,196,40),'Home game Saturday'),('p4','SCIENCE\nCLUB',(30,100,96),(240,240,230),'We are not weird. Ask Lin.'),('p5','BE KIND',(236,190,70),(40,40,40),'It is free'),('p6','READ\nMORE',(180,120,70),(255,250,235),'Library, 2nd floor'),('p7','CHESS\nTODAY',(240,236,226),(30,30,34),'Room 203'),('p8','WASH YOUR\nHANDS',(90,150,190),(255,255,255),'Yes, you too')]
for i,(k_,t,b,f,s_) in enumerate(P):
    sign(k_,i%8,4,1,1.5,t,b,f,'anton',s_)
sign('menu',0,6,2,1.5,'TODAY\nMYSTERY STEW',(30,34,32),(240,236,220),'anton','Do not ask what is in it');sign('freak',2,6,1,1,'FREAK',(214,206,190),(30,30,30));sign('score',3,6,3,1,'HOME 00 : 00 AWAY',(16,18,20),(255,90,50));sign('board',6,6,2,1.5,'LOST: ONE HAMSTER',(150,108,66),(250,246,236),'anton','Answers to Gary')
# graffiti
sign('gr1',2,7,1,1,'KEVIN\nRULES',(52,72,74),(220,220,210));sign('gr2',3,7,1,1,'MICKY\nSMELLS',(52,72,74),(230,200,90));sign('gr3',4,7,2,1,'ABANDON HOPE',(52,72,74),(230,110,90))
im.save('web/a/sgn.jpg',quality=88);import json;json.dump(AT,open('sgn.json','w'));print(AT.keys());im.resize((900,900)).save('/tmp/sgn.png')
