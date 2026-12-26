# atlasy pre kostol (chsg) a múzeum (musg)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,random,math,numpy as np
FT=lambda n,s:ImageFont.truetype(f'/home/claude/g/fnt/{n}.ttf',s);R=random.Random(9);W=2048
def pack(name,Q,bg):
    A=Image.new('RGB',(W,W),bg);U={};c=[0,0,0]
    for n,im in sorted(Q,key=lambda q:-q[1].size[1]):
        w,h=im.size
        if c[0]+w>W:c=[0,c[1]+c[2]+8,0]
        assert c[1]+h<=W,(n,c);A.paste(im,(c[0],c[1]));x,y=c[0],c[1];U[n]=[(x+2)/W,1-(y+h-2)/W,(x+w-2)/W,1-(y+2)/W];c[0]+=w+8;c[2]=max(c[2],h)
    A.save(f'rt/{name}.jpg',quality=92);A.save(f'web/a/{name}.jpg',quality=88);json.dump(U,open(f'{name}.json','w'));A.resize((1000,1000)).save(f'/tmp/{name}.png');print(name,c)
Q=[]
# ---------- vitráže: Voronoi sklíčka s olovom, farby podľa motívu
def glass(w,h,f,n,seed):
    r=np.random.default_rng(seed);P=np.stack([r.uniform(0,w,n),r.uniform(0,h,n)],1);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d1=np.full((h,w),1e9,np.float32);d2=d1.copy();ix=np.zeros((h,w),int)
    for i,(a,b) in enumerate(P):
        d=np.hypot(xx-a,yy-b);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));ix=np.where(m,i,ix);d1=np.where(m,d,d1)
    C=np.array([f(a/w,b/h,r) for a,b in P],np.float32);im=C[ix]*(.82+.18*np.sin(xx*.11+yy*.07)[...,None]);im*=(.88+.24*r.random((h//4+1,w//4+1)).repeat(4,0).repeat(4,1)[:h,:w,None]);im[(d2-d1)<3.2]=(14,13,16);return Image.fromarray(np.clip(im,0,255).astype(np.uint8))
def pal(*c):return [np.array(q,np.float32) for q in c]
B=pal((26,58,150),(34,84,176),(18,40,110),(60,120,196));RD=pal((150,24,26),(186,44,30));G_=pal((214,160,48),(236,190,90));GN=pal((30,104,66),(50,130,74))
def pick(L,r):return L[r.integers(len(L))]
def w1(x,y,r): # holubica a lúče
    if abs(x-.5)<.17 and .3<y<.42 or abs(x-.5)<.07 and .25<y<.52:return np.array((232,232,224),np.float32)
    if min(x,1-x)<.12 or y>.94:return pick(RD,r)
    a=math.atan2(y-.36,x-.5);return pick(G_,r) if (a*6/math.pi)%2<.8 and y<.75 else pick(B,r)
def w2(x,y,r): # kalich
    if .42<x<.58 and .5<y<.72 or .3<x<.7 and .38<y<.52 or .32<x<.68 and .72<y<.77:return pick(G_,r)
    if math.hypot(x-.5,(y-.26)*1.9)<.17:return np.array((240,232,206),np.float32)
    return pick(GN,r) if min(x,1-x)<.12 else pick(B if y<.6 else RD,r)
def w3(x,y,r): # loď v búrke
    if .22<x<.78 and .60<y<.67:return np.array((116,62,30),np.float32)
    if .3<x<.7 and .3<y<.6 and abs(x-.5)<(y-.24)*.62:return np.array((226,216,190),np.float32)
    if y>.67:return pick(B,r)
    return pick(G_,r) if min(x,1-x)<.12 else pick(pal((74,60,110),(96,84,130),(52,46,92)),r)
for n,f,s in(('g1',w1,1),('g2',w2,2),('g3',w3,3)):Q.append((n,glass(300,760,f,230,s)))
def ros(x,y,r):
    d=math.hypot(x-.5,y-.5);a=math.atan2(y-.5,x-.5)
    if d<.1:return pick(G_,r)
    if d<.3:return pick(RD if int((a+math.pi)*8/6.283)%2 else B,r)
    return pick(B if int((a+math.pi)*16/6.283)%2 else G_,r)
Q.append(('ros',glass(512,512,ros,330,7)))
def brd(w,h,bg,fg,T,n):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
    for t,x,y,f,c,a in T:d.text((x,y),t,font=f,fill=c or fg,anchor=a)
    Q.append((n,im));return im,d
bl=lambda s:FT('barl',s);dm=lambda s:FT('dms',s);cv=lambda s:FT('cav',s);an=lambda s:FT('anton',s);CR=(238,228,204);BK=(34,28,24)
brd(340,470,(44,28,20),CR,[('HYMNS',170,50,bl(62),None,'mm')]+[(t,170,140+i*78,an(66),None,'mm') for i,t in enumerate(('112','47','309','6'))],'hym')
brd(520,130,(236,226,200),BK,[('OFFERINGS',260,46,bl(66),None,'mm'),('For those who have less',260,98,cv(42),None,'mm')],'off')
brd(520,150,(236,226,200),BK,[('CONFESSION',260,50,bl(70),None,'mm'),('Sat 4 pm, or when it hurts',260,112,cv(44),None,'mm')],'con')
try:
    U=json.load(open('cfsg.json'))['mis'];a=Image.open('rt/cfsg.jpg');ron=a.crop((int(U[0]*W),int((1-U[3])*W),int(U[2]*W),int((1-U[1])*W)));ron=ron.crop((54,94,305,376))
except Exception as e:print(e);ron=Image.new('RGB',(250,282),(120,116,110))
im=Image.new('RGB',(330,430),(24,20,18));im.paste(ron,(40,34));d=ImageDraw.Draw(im);d.text((165,350),'Ron Grey',font=bl(50),fill=CR,anchor='mm');d.text((165,398),'We still hope.',font=cv(44),fill=(214,170,90),anchor='mm');Q.append(('ron',im))
im=Image.new('RGB',(620,300),(238,234,226));d=ImageDraw.Draw(im);[d.rectangle((a,0,a+16,300),fill=(196,158,74)) for a in(20,584)];d.rectangle((286,60,334,250),fill=(196,158,74));d.rectangle((226,110,394,154),fill=(196,158,74));Q.append(('alt',im))
def ikon(n,bg,rb,hr): # postava svätca
    im=Image.new('RGB',(300,430),bg);d=ImageDraw.Draw(im);d.ellipse((70,40,230,200),fill=(222,176,70));d.polygon((60,430,90,220,150,180,210,220,240,430),fill=rb);d.ellipse((108,72,192,180),fill=(206,160,122));d.pieslice((100,62,200,160),180,360,fill=hr);d.polygon((112,150,188,150,150,226),fill=hr);d.ellipse((126,112,138,120),fill=(30,22,18));d.ellipse((162,112,174,120),fill=(30,22,18));d.rectangle((146,120,154,142),fill=(176,128,96));d.line((150,250,150,390),fill=(222,176,70),width=10);d.line((118,290,182,290),fill=(222,176,70),width=10);im=im.filter(ImageFilter.GaussianBlur(1.2));Q.append((n,im))
ikon('ik1',(120,40,34),(38,58,110),(70,44,28));ikon('ik2',(40,70,60),(140,44,36),(150,146,140))
pack('chsg',Q,(60,48,40))
# ---------- múzeum
Q=[];NV=(16,24,48);WH=(234,240,248);AC=(255,150,46)
w,h=2030,440;a=np.zeros((h,w,3),np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);r=np.random.default_rng(3);a[:]=(8,12,28)
for i in range(26):
    cx,cy,s=r.uniform(0,w),h*.5+120*math.sin(i*.8)*r.random(),r.uniform(60,230);a+=np.exp(-(((xx-cx)/s)**2+((yy-cy)/(s*.55))**2))[...,None]*np.array([(38,26,84),(18,54,110),(96,34,70),(20,70,90)][i%4])*.62
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
for _ in range(1500):x,y,s=r.uniform(0,w),r.uniform(0,h),r.random()**5*2.6;d.ellipse((x-s,y-s,x+s,y+s),fill=tuple(int(v) for v in np.array((255,244,226))*(.35+.65*r.random())))
from scipy.ndimage import gaussian_filter as gf
FB=sum(gf(r.standard_normal((h+200,w)),s_)*s_*k_ for s_,k_ in((26,1.),(11,.6),(5,.35)));FB/=FB.std()*2.2;FB=np.pad(FB,((0,200),(0,0)),'wrap')
def ball(cx,cy,R_,c1,c2,band=0,ring=0):
    global im
    q=np.array(im,np.float32);X=(xx-cx)/R_;Y=(yy-cy)/R_;m=X*X+Y*Y<1;z=np.sqrt(np.clip(1-X*X-Y*Y,0,1));l=np.clip(-.62*X-.35*Y+.70*z,0,1);nz=np.sin(Y*band+np.sin(X*5)*.6) if band else np.clip(FB[int(cy)%200:,:][:h,:w]*2.6,-1,1);t=(nz*.5+.5)[...,None];c=np.array(c1)*(1-t)+np.array(c2)*t;q=np.where(m[...,None],c*(.05+l[...,None]*1.05),q);im=Image.fromarray(np.clip(q,0,255).astype(np.uint8))
ball(330,240,120,(60,110,190),(210,220,226));ball(560,120,38,(180,176,168),(120,116,112));ball(1130,200,78,(196,96,54),(130,58,36));ball(1500,235,138,(214,176,130),(160,110,76),band=16);ball(1880,150,54,(110,170,200),(70,120,180),band=8)
Q.append(('mur',im))
def info(n,t,s,L,f):
    im=Image.new('RGB',(480,330),NV);d=ImageDraw.Draw(im);d.rectangle((0,0,480,10),fill=AC);d.text((24,52),t,font=bl(48),fill=WH,anchor='lm');d.text((24,92),s,font=dm(24),fill=AC,anchor='lm')
    for i,q in enumerate(L):d.text((24,142+i*34),q,font=dm(24),fill=(190,202,222),anchor='lm')
    f(d);Q.append((n,im))
rk=lambda d:(d.polygon((400,130,424,176,424,280,376,280,376,176),fill=WH),d.polygon((376,240,352,296,376,280),fill=(200,50,40)),d.polygon((424,240,448,296,424,280),fill=(200,50,40)),d.rectangle((376,200,424,212),fill=(200,50,40)))
info('i1','HERMES IV','Flew once. Came back twice.',['Height: 41 metres','Thrust: 890 kilonewtons','This is the small copy.','The big one is in the lake.'],rk)
info('i2','ENGINE H-1','Burns 180 kg every second',['Fuel: kerosene','Oxidizer: liquid oxygen','Temperature: 3 200 °C','Please do not lick.'],lambda d:d.polygon((390,130,430,130,430,170,460,280,360,280,390,170),fill=(190,140,80)))
info('i3','CAPSULE ORION 2','Three people. Nine days.',['One toilet bag.','They never spoke','to each other again.'],lambda d:d.polygon((380,150,430,150,466,280,344,280),fill=(150,150,146)))
info('i4','MOON ROCK','3.9 billion years old',['Weight: 412 grams','Worth more than','this whole town.'],lambda d:d.polygon((350,260,370,200,420,180,462,230,450,284,372,288),fill=(130,128,124)))
info('i5','ORIGINAL IGNITER','Hermes program, 1969',['One spark. 41 metres','of consequences.','Still works.'],lambda d:(d.rectangle((388,170,432,280),fill=(200,150,70)),d.rectangle((398,140,422,170),fill=WH)))
info('i6','SPACE SUIT A7','Weight on Earth: 82 kg',['Weight on the Moon: 14 kg','Smell: gunpowder','and old socks.'],lambda d:(d.ellipse((366,130,442,206),fill=WH),d.ellipse((378,146,430,192),fill=AC),d.rectangle((364,206,444,290),fill=WH)))
def scr(n,f):im=Image.new('RGB',(300,200),(4,12,16));d=ImageDraw.Draw(im);f(d);Q.append((n,im))
GR=(70,240,140);scr('s1',lambda d:([d.line((0,y,300,y),fill=(10,50,40)) for y in range(20,200,20)],d.line([(x,100+60*math.sin(x*.035)) for x in range(0,300,4)],fill=GR,width=3),d.text((10,14),'ORBIT 14',font=bl(26),fill=GR,anchor='lm')))
scr('s2',lambda d:[d.text((10,18+i*22),t,font=dm(17),fill=AC if i==3 else GR,anchor='lm') for i,t in enumerate(('GUIDANCE     GO','BOOSTER      GO','TELEMETRY    GO','WEATHER      NO','RETRO        GO','SURGEON      GO','FLIGHT       ?'))])
scr('s3',lambda d:(d.text((150,80),'T-09',font=an(90),fill=AC,anchor='mm'),d.text((150,160),'HOLD',font=bl(40),fill=(240,60,50),anchor='mm')))
brd(900,130,NV,WH,[('BLACKWOOD SPACE MUSEUM',450,66,an(76),None,'mm')],'ttl')
brd(520,130,(180,40,32),WH,[('STAFF ONLY',260,66,an(76),None,'mm')],'stf')
brd(420,300,(236,238,242),NV,[('TICKETS',210,56,an(64),None,'mm'),('Adults   6 €',210,130,dm(36),None,'mm'),('Children   2 €',210,180,dm(36),None,'mm'),('Orphans   free',210,230,dm(36),(180,40,32),'mm')],'tic')
im=Image.new('RGB',(400,400),(210,212,214));d=ImageDraw.Draw(im);d.ellipse((10,10,390,390),fill=NV);d.ellipse((40,40,360,360),outline=AC,width=8);d.polygon((200,70,236,160,236,280,164,280,164,160),fill=WH);d.polygon((164,220,124,310,164,280),fill=(200,50,40));d.polygon((236,220,276,310,236,280),fill=(200,50,40));Q.append(('lgo',im))
im=Image.new('RGB',(300,420),(222,96,44));d=ImageDraw.Draw(im);d.ellipse((60,60,240,240),fill=(246,232,204));d.polygon((150,90,178,180,178,300,122,300,122,180),fill=(180,40,32));d.text((150,356),'TO THE MOON',font=an(48),fill=WH,anchor='mm');Q.append(('pos',im))
pack('musg',Q,NV)
