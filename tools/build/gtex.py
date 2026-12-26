exec(open('rtex.py').read().split("# floor: oak planks")[0])
import cv2
r=np.random.default_rng(3);A=cv2.LINE_AA
# tráva 2.4 m
N=1024;S=8;im=np.zeros((N,N,3),np.uint8);b=fbm(N,N,6,6,4,5)[...,None];im[:]=np.clip(np.array((66,84,34))*(.55+.7*b),0,255)
big=np.pad(im,((64,64),(64,64),(0,0)),'wrap').copy()
for i in range(42000):
    x,y=r.integers(0,N,2);a=r.uniform(0,2*np.pi);l=r.uniform(7,20);g=r.uniform(.6,1.45);c=(int(min(255,92*g*r.uniform(.85,1.35))),int(min(255,122*g)),int(48*g))
    for dx in(0,N):
        for dy in(0,N):
            X=x+64+dx;Y=y+64+dy
            if dx and x>64 or dy and y>64:continue
            q=np.array([[X,Y],[X+l*.5*math.cos(a)+2,Y+l*.5*math.sin(a)],[X+l*math.cos(a+.25),Y+l*math.sin(a+.25)]],np.float32);cv2.polylines(big,[np.round(q*S).astype(np.int32)],False,c,int(r.integers(1,3)),A,3)
o=big[64:64+N,64:64+N];o[:64]=np.where(r.random((64,N,1))<np.linspace(0,1,64)[:,None,None],o[:64],big[64+N:128+N,64:64+N]);o[:,:64]=np.where(r.random((N,64,1))<np.linspace(0,1,64)[None,:,None],o[:,:64],big[64:64+N,64+N:128+N])
save('grass.jpg',o,86);h=cv2.GaussianBlur(o.astype(np.float32).mean(-1),(0,0),1);save('grass_n.jpg',nm(h/16,1.),82)
# listy: 512 alpha
n=512;im=np.zeros((n,n,4),np.uint8)
for i in range(150):
    a=r.uniform(0,2*np.pi);d=math.sqrt(r.random())*200;x,y=256+math.cos(a)*d,256+math.sin(a)*d;t=r.uniform(0,2*np.pi);L=r.uniform(20,34);w=L*.42;g=r.uniform(.62,1.2)
    p=[]
    for k in range(25):
        u=k/24*2*np.pi;px=math.cos(u)*L;py=math.sin(u)*w*(1-.25*math.cos(u));p.append((x+px*math.cos(t)-py*math.sin(t),y+px*math.sin(t)+py*math.cos(t)))
    cv2.fillPoly(im,[np.round(np.array(p)*S).astype(np.int32)],(int(104*g),int(134*g),int(52*g),255),A,3);e=(x+L*math.cos(t),y+L*math.sin(t));f=(x-L*math.cos(t),y-L*math.sin(t));cv2.line(im,tuple(np.round(np.array(f)*S).astype(int)),tuple(np.round(np.array(e)*S).astype(int)),(int(140*g),int(164*g),int(88*g),255),1,A,3)
m=im[...,3]>0;c=im[...,:3].copy();c[~m]=(88,112,46);Image.fromarray(np.dstack([c,im[...,3]])).save('rt/leafc.png')
# trsy trávy
im=np.zeros((256,512,4),np.uint8);im[...,:3]=(92,116,48)
for i in range(110):
    x=r.uniform(20,492);l=r.uniform(80,235);d=r.uniform(-60,60);g=r.uniform(.6,1.3);p=[]
    P0,P1,P2=np.array((x,256)),np.array((x+d*.15,256-l*.6)),np.array((x+d,256-l));wd=r.uniform(3,6)
    L=[];Rr=[]
    for k in range(9):
        u=k/8;q=(1-u)**2*P0+2*u*(1-u)*P1+u*u*P2;L.append(q-(wd*(1-u),0));Rr.append(q+(wd*(1-u),0))
    cv2.fillPoly(im,[np.round(np.array(L+Rr[::-1])*S).astype(np.int32)],(int(min(255,104*g)),int(min(255,136*g)),int(54*g),255),A,3)
Image.fromarray(im).save('rt/tuft.png')
# kôra
h=fbm(1024,512,5,34,4,31)+.4*fbm(1024,512,16,60,3,32);k=np.clip((h-h.min())/(h.max()-h.min()),0,1)[...,None];save('bark.jpg',np.array((58,46,36))*(1-k)+np.array((138,118,96))*k,86);save('bark_n.jpg',nm(k[...,0]*22,1.),84)
# dosky exteriér 1.12 m = 8 dosiek
H,W=1024,1024;col=np.zeros((H,W,3),np.float32);hh=np.zeros((H,W),np.float32);ph=H//8
for q in range(8):
    c,g=wood(ph,W,400+q,(172,134,96),(116,86,60),r.uniform(1.5,3));e=np.minimum(np.arange(ph),ph-1-np.arange(ph))[:,None];v=np.clip(e/5,0,1);col[q*ph:(q+1)*ph]=c*r.uniform(.8,1.1)*(.3+.7*v)[...,None];hh[q*ph:(q+1)*ph]=g*.4+v*3
save('plank.jpg',col,86);save('plank_n.jpg',nm(hh,1.),84)
# škridla 2 m
H=W=1024;col=np.zeros((H,W,3),np.float32);hh=np.zeros((H,W),np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
row=(yy//128).astype(int);x2=(xx+64*(row%2))%W;ci=(x2//128).astype(int);fx=(x2%128)/128;fy=(yy%128)/128
v=r.uniform(.75,1.15,(8,8))[row,ci];cv=np.sin(fx*np.pi)**.6;col[:]=np.array((150,78,58));col*=(v*(.45+.55*cv)*(.55+.45*np.clip(fy*3,0,1)))[...,None]*(.85+.3*fbm(H,W,40,40,3,9))[...,None];hh=cv*8+(1-fy)*-6;save('roof.jpg',col,86);save('roof_n.jpg',nm(hh,1.),84)
# kameň / dlažba terasy
h=fbm(1024,1024,60,60,4,51);f=fbm(1024,1024,5,5,4,52);tl=256;e=np.minimum(np.minimum(xx%tl,tl-xx%tl),np.minimum(yy%tl,tl-yy%tl));m=np.clip((e-4)/4,0,1);v=r.uniform(.88,1.08,(4,4))[(yy//tl).astype(int),(xx//tl).astype(int)]
save('slab.jpg',(np.array((168,162,150))*((.75+.3*h+.25*f)*v*(.45+.55*m))[...,None]),86);save('slab_n.jpg',nm(np.clip(e/8,0,1)*6+h*4,1.),84)
# obloha: valec 360°
H,W=640,2560;v=(1-(np.arange(H)+.5)/H)[:,None];el=v*70-8 # stupne
sky=np.array((206,222,232))*(1-np.clip(el/50,0,1)**.6)[...,None]+np.array((92,142,204))*(np.clip(el/50,0,1)**.6)[...,None];sky=np.repeat(sky,W,1)
cl=fbm(H,W,5,12,5,61);cl=np.clip((cl-.52+.05*np.clip((el-10)/40,0,1))*2.7,0,1)**1.3*np.clip((el-4)/10,0,1);sh=np.clip((fbm(H,W,5,12,5,61)-np.roll(fbm(H,W,5,12,5,61),14,0))*2.2+.9,.78,1);sky=sky*(1-cl[...,None])+np.array((252,249,244))*sh[...,None]*cl[...,None]
for i,(c,b,a,o,s) in enumerate((((150,172,186),3.2,5.,3,71),((112,140,132),1.6,3.4,5,72),((84,112,74),.2,2.6,9,73),((62,88,48),-1.4,2.6,60,74))):
    ln=b+a*(fbm(4,W,2,o,3 if i<3 else 4,s)[1]-.35);mm=np.clip((ln[None]-el)/.18,0,1)[...,None];t=fbm(H,W,80,300,3,s+9)[...,None]*(.12+.22*(i==3))+(.88-.11*(i==3));sky=sky*(1-mm)+np.array(c)*t*mm
save('sky.jpg',sky,88)
