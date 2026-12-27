# textúry Edwardovej komory -> rt/k_* (CC0 Poly Haven / ambientCG z npm balíkov + vlastné kresby)
src=open('utex.py').read();exec(src[:src.index("if want('asph')")])
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
N=1024;yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N
P=A+'brown_planks_04_2k_jpg/brown_planks_04_'
def tone(a,hexm,sat=.45,ct=1.): # premaľuje na odtieň, zachová kresbu
    l=lum(a);l=l/l.mean();g=a/np.maximum(a.mean((0,1)),1);c=hx(hexm)*((l[...,None]**ct)*(1-sat)+(g**ct)*sat);return c
if want('brd'):
    a=rd(P+'diff_2k.jpg',2048)[...,:3];n=rd(P+'nor_2k.jpg',2048)[...,:3];print('G',n[...,1].mean(),'R',n[...,2].mean())
    n[...,1]-=n[...,1].mean()-127.5;n[...,2]-=n[...,2].mean()-127.5
    f=fbm(2048,5,3,3)[...,None];c=tone(a,'76604b',.5,1.12)*(.78+.44*f)
    c=np.rot90(c,1);n2=np.rot90(n,1).copy() # vlákna zvislo
    u=n2/127.5-1;r=n2.copy();r[...,2]=(u[...,1]*.5+.5)*255;r[...,1]=(u[...,2]*.5+.5)*255
    wr('k_brd',cv2.resize(c,(1024,1024),interpolation=cv2.INTER_AREA),90);wr('k_brd_n',cv2.resize(r,(1024,1024),interpolation=cv2.INTER_AREA),90)
if want('flr'):
    a=cv2.imread(O+'lv_floor.jpg').astype(np.float32);a=cv2.resize(a,(N,N));g=fbm(N,5,3,8);w=np.clip((fbm(N,5,4,21)-.47)*4,0,1)[...,None]
    c=tone(a,'6d543f',.55,.9);c=c*(1-w*.55)+tone(a,'8d7a66',.25,.6)*w*.55;c*=(.70+.5*g)[...,None]
    st=np.clip((fbm(N,4,5,33)-.63)*9,0,1)[...,None]*.45;c*=1-st
    wr('k_flr',c,90);Image.open(O+'lv_floor_n.jpg').resize((N,N)).save(O+'k_flr_n.jpg',quality=90)
if want('wal'): # stará omietka, ktorá odpadáva z tehly
    b=rd(X+'wall.brick-red__diff.jpg.png',N)[...,:3];bn=rd(X+'wall.brick-red__nor_gl.jpg.png',N)[...,:3]
    p=rd(X+'wall.plaster-white__diff.jpg.png',N)[...,:3];pn=rd(X+'wall.plaster-white__nor_gl.jpg.png',N)[...,:3]
    b=tone(b,'7f5240',.75,1.)*(.7+.5*fbm(N,4,4,51))[...,None]
    f=fbm(N,7,2,57,.52);d=(f-.585)+.05*(fbm(N,4,24,58)-.5);m=np.clip(d*70,0,1) # 1 = tehla
    e=bl(m,3.2);lip=np.clip(e*(1-m)*3,0,1);und=np.clip(bl(np.roll(np.roll(1-m,7,0),4,1),4)*m*1.5,0,1)
    pl=tone(p,'b5a78c',.3,1.25);g1=fbm(N,6,3,60);g2=fbm(N,5,6,61);pl*=(.72+.52*g1)[...,None]
    dmp=np.clip((g2-.52)*5,0,1)[...,None];pl=pl*(1-dmp*.38*np.array([1.15,1.,.92]));rim=np.clip((bl(dmp[...,0],5)-.35)*4,0,1)*np.clip((.65-bl(dmp[...,0],5))*4,0,1);pl*=1-.22*rim[...,None]*np.array([1.3,1,.8])
    # vlasové trhliny
    cr=np.zeros((N,N),np.float32);r=np.random.default_rng(5)
    for _ in range(11):
        x,y=r.random(2)*N;a=r.uniform(0,6.28);Q=[(x,y)]
        for i in range(int(r.uniform(18,60))):a+=r.normal(0,.38);x+=8*math.cos(a);y+=8*math.sin(a);Q.append((x,y))
        for ox in(-N,0,N):
            for oy in(-N,0,N):cv2.polylines(cr,[np.round((np.array(Q)+[ox,oy])*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3)
    pl*=1-.6*np.clip(cr*1.4,0,1)[...,None]
    pl=pl*(1-lip[...,None]*.25)+hx('cfc3aa')*lip[...,None]*.25
    c=pl*(1-m[...,None])+b*(1-.62*und[...,None])*m[...,None];H=bl((1-m)*1.,1.3)*5+.6*fbm(N,4,40,62)-1.2*bl(cr,.8)
    nn=nadd(bn*m[...,None]+pn*(1-m[...,None]),nrm(H,1.1));wr('k_wal',c,90);wr('k_wal_n',nn,90)
if want('mat'): # pásikavý matrac
    l=lum(rd('/tmp/npx/tx/fabric.linen__diff.jpg.png',N));l/=l.mean();u=(xx*8)%1;s=lambda c,w:np.clip((w/2-np.abs(u-c))*60,0,1)
    k=np.clip(s(.3,.22)+s(.10,.035)+s(.5,.035),0,1)[...,None];c=hx('c3b89d')*(1-k)+hx('4d6076')*k;c=c*(1+(l-1)*1.7)[...,None]*(.80+.32*fbm(N,5,3,71))[...,None]
    q=fbm(N,6,3,73);t=np.clip((q-.56)*9,0,1);rg=np.clip((bl(t,6)-.2)*3,0,1)*np.clip((.8-bl(t,6))*2,0,1);c=c*(1-.20*t[...,None]*np.array([1.5,1.05,.6]))*(1-.25*rg[...,None]*np.array([1.4,1.,.6]))
    wr('k_mat',c,89)
if want('lin'):
    l=lum(rd('/tmp/npx/tx/fabric.linen__diff.jpg.png',N));l/=l.mean();c=np.repeat((205*(1+(l-1)*2.)*(.88+.24*fbm(N,5,3,81)))[...,None],3,2);wr('k_lin',c,88);cv2.imwrite(O+'k_lin_n.jpg',nadd(rd('/tmp/npx/tx/fabric.linen__nor_gl.jpg.png',N)[...,:3],nrm(bl(fbm(N,4,5,82),3)*22,.7)).clip(0,255).astype(np.uint8),[1,88])
if want('blk'): # vlnená károvaná deka
    a=rd('/tmp/npx/tx/fabric.boucle__diff.jpg.png',N)[...,:3];l=lum(a);l=(l-l.min())/(l.max()-l.min());h=a[...,2]/np.maximum(a[...,0],1)
    d=hx('27352f');e=hx('8a8468');c=d+(e-d)*l[...,None];t=np.clip((h-h.mean())*1.3,0,1)[...,None];c=c*(1-t)+hx('8c3f30')*(.45+.8*l[...,None])*t;c*=(.82+.34*fbm(N,4,4,85))[...,None]
    wr('k_blk',c,89);wr('k_blk_n',rd('/tmp/npx/tx/fabric.boucle__nor_gl.jpg.png',N)[...,:3],89)
if want('crd'):
    l=fbm(512,5,6,91);z=np.random.default_rng(3).random((512,512)).astype(np.float32);z=bl(z,1);x5=np.arange(512)[None]/512
    c=hx('a07c52')*(.86+.22*l+.7*(z-.5)+.035*np.sin(x5*2*np.pi*64))[...,None];wr('k_crd',c,88)
if want('pap'): # atlas papierov: kresby, plány, mapa hviezd, kalendár
    S=2;W=1024;I=Image.new('RGB',(W*S,W*S),(214,202,176));D=ImageDraw.Draw(I);r=np.random.default_rng(9)
    HW=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];pick=lambda *k:next((f for q in k for f in HW if q in f.lower()),HW[0]);fh=pick('caveat','comic','kalam','patrick','humor','oblique');fs=pick('dejavusanscondensed-bold','sans-bold','bold')
    print(fh,fs);F=lambda s,p=fh:ImageFont.truetype(p,int(s*S))
    def ln(ps,c,w=2,j=.8): # trasená ceruzka
        q=[]
        for (a,b),(e,f) in zip(ps,ps[1:]):
            n=max(2,int(math.hypot(e-a,f-b)/7));q+=[(a+(e-a)*i/n+r.normal(0,j),b+(f-b)*i/n+r.normal(0,j)) for i in range(n)]
        q.append(ps[-1]);D.line([(x*S,y*S) for x,y in q],fill=c,width=int(w*S),joint='curve')
        if r.random()<.8:D.line([((x+r.normal(0,.9))*S,(y+r.normal(0,.9))*S) for x,y in q],fill=c,width=max(1,int(w*S*.5)))
    el=lambda x,y,a,b,c,w=2:ln([(x+a*math.cos(t*.26),y+b*math.sin(t*.26)) for t in range(26)],c,w,.5)
    def sheet(x,y,w,h,c,rule=None):
        D.rectangle((x*S,y*S,(x+w)*S,(y+h)*S),fill=c)
        if rule:
            for q in range(int(y)+26,int(y+h),18):D.line((x*S,q*S,(x+w)*S,q*S),fill=rule,width=S)
        if rule:D.line(((x+34)*S,y*S,(x+34)*S,(y+h)*S),fill=(214,150,140),width=S)
    pc=(58,62,78);rd_=(176,58,44)
    # 1 raketa (0,0,360,512)
    sheet(0,0,360,512,(226,216,192),(170,184,200));cx=186
    ln([(cx-44,360),(cx-44,170),(cx-26,110),(cx,72),(cx+26,110),(cx+44,170),(cx+44,360),(cx-44,360)],pc,3);el(cx,196,19,19,pc,3);el(cx,196,12,12,(70,110,160),2);ln([(cx-44,290),(cx-92,372),(cx-88,398),(cx-44,356)],pc,3);ln([(cx+44,290),(cx+92,372),(cx+88,398),(cx+44,356)],pc,3)
    for i in range(16):a=-34+i*4.6;ln([(cx+a,366),(cx+a*1.25+r.normal(0,3),420+r.random()*40)],(206,98,40) if i%2 else (226,160,50),3,1.4)
    for i in range(13):ln([(cx-42+i*6.6,236),(cx-34+i*6.6,268)],rd_,2.4,1)
    D.text((262*S,130*S),'nose:\nplastic\nbottle',font=F(17),fill=pc);ln([(256,146),(204,104)],pc,1.4);D.text((258*S,330*S),'fins =\ncereal box',font=F(17),fill=pc);D.text((44*S,470*S),'ONE DAY. OUT OF HERE.',font=F(23),fill=rd_)
    # 2 hviezdy (360,0,300,400)
    sheet(360,0,300,400,(34,44,70))
    for _ in range(240):x,y=360+r.random()*296,r.random()*396;q=r.random()**3*1.7+.4;D.ellipse(((x-q)*S,(y-q)*S,(x+q)*S,(y+q)*S),fill=(220,224,232))
    B=[(420,90),(470,120),(505,150),(560,160),(570,230),(500,225),(505,150)]
    for u in(B,[(400,290),(440,270),(480,300),(530,285),(590,320)]):
        D.line([(x*S,y*S) for x,y in u],fill=(140,160,200),width=S);[D.ellipse(((x-4)*S,(y-4)*S,(x+4)*S,(y+4)*S),fill=(246,236,200)) for x,y in u]
    D.text((510*S,370*S),'NIGHT SKY · NORTH',font=F(17,fs),fill=(190,200,220),anchor='mm')
    # 3 plán rakety (660,0,364,260)
    sheet(660,0,364,260,(46,84,128))
    for i in range(0,364,18):D.line(((660+i)*S,0,(660+i)*S,260*S),fill=(62,102,148),width=S)
    for i in range(0,260,18):D.line((660*S,i*S,1024*S,i*S),fill=(62,102,148),width=S)
    w_=(222,232,240);ln([(700,130),(730,108),(930,104),(930,156),(730,152),(700,130)],w_,2);ln([(930,104),(966,70),(976,74),(976,186),(966,190),(930,156)],w_,2)
    for x in(780,840,890):ln([(x,107),(x,153)],w_,1.5)
    D.text((706*S,196*S),'MARK 1   length 41 cm',font=F(20),fill=w_);D.text((706*S,222*S),'engine: ???',font=F(20),fill=w_)
    # 4 kalendár (660,260,364,300)
    sheet(660,260,364,300,(230,224,208));D.rectangle((660*S,260*S,1024*S,312*S),fill=(150,48,40));D.text((842*S,286*S),'DAYS IN THIS HOUSE',font=F(26,fs),fill=(240,232,214),anchor='mm')
    for j in range(5):
        for i in range(7):
            x,y=674+i*48,324+j*45;D.rectangle((x*S,y*S,(x+44)*S,(y+41)*S),outline=(150,146,136),width=S);D.text(((x+5)*S,(y+3)*S),str(j*7+i+1) if j*7+i<31 else '',font=F(12,fs),fill=(110,106,98))
            if j*7+i<24:ln([(x+6,y+8),(x+38,y+36)],rd_,2.6);ln([(x+38,y+8),(x+6,y+36)],rd_,2.6)
    # 5 obal časopisu (360,400,300,400)
    for i in range(400):D.line((360*S,(400+i)*S,660*S,(400+i)*S),fill=(int(18+i*.12),int(22+i*.10),int(48+i*.16)),width=S+1)
    D.text((510*S,440*S),'ROCKETEER',font=F(47,fs),fill=(240,196,60),anchor='mm');D.text((510*S,474*S),'THE MAGAZINE THAT GOES UP',font=F(13,fs),fill=(230,230,230),anchor='mm')
    D.ellipse((390*S,690*S,760*S,1060*S),fill=(120,96,80));D.polygon([(q[0]*S,q[1]*S) for q in((500,540),(524,500),(548,540),(548,650),(500,650))],fill=(226,222,214));D.polygon([(q[0]*S,q[1]*S) for q in((500,610),(478,664),(500,650))],fill=(180,60,46));D.polygon([(q[0]*S,q[1]*S) for q in((548,610),(570,664),(548,650))],fill=(180,60,46));D.ellipse((514*S,556*S,534*S,576*S),fill=(70,110,150));D.polygon([(q[0]*S,q[1]*S) for q in((506,652),(524,730),(542,652))],fill=(244,170,60))
    D.text((372*S,592*S),'BUILD\nIT\nAT\nHOME',font=F(22,fs),fill=(240,236,226))
    # 6 zoznam (0,512,360,288)
    sheet(0,512,360,288,(222,214,190),(170,184,200))
    for i,t in enumerate(('THINGS I NEED','1. tube','2. glue (ask Kelko?)','3. engine','4. money','5. nobody watching')):D.text(((48)*S,(530+i*40)*S),t,font=F(27 if i else 30),fill=pc if i else rd_)
    ln([(46,590),(120,586)],rd_,3);ln([(46,630),(300,624)],rd_,3)
    # 7 čiarky (660,560,364,240): zárezy do dreva sa kreslia ako biela krieda na tmavom
    sheet(660,560,364,240,(66,50,38))
    k=0
    for j in range(3):
        for i in range(5):
            x,y=684+i*66,580+j*72
            for q in range(4):ln([(x+q*10,y),(x+q*10+r.normal(0,2),y+44)],(208,200,184),2.4,.7)
            if k<13:ln([(x-7,y+36),(x+38,y+8)],(208,200,184),2.4,.7)
            k+=1
    # 8 komiks (0,800,512,224) chrbty zošitov + (512,800,512,224) lepiaca páska a pavučinová šeď
    for i in range(14):c=[(170,60,46),(60,90,130),(210,170,70),(70,110,80),(90,70,110)][i%5];D.rectangle((0,(800+i*16)*S,512*S,(815+i*16)*S),fill=c);D.text((20*S,(801+i*16)*S),('CAPTAIN NOBODY  No. %d'%(i+3)),font=F(11,fs),fill=(236,230,214))
    D.rectangle((512*S,800*S,1024*S,1024*S),fill=(196,176,120))
    I=I.resize((W,W),Image.LANCZOS);a=np.asarray(I).astype(np.float32)[...,::-1];g=fbm(N,5,4,95);a=a*(.86+.24*g)[...,None]*(1+.10*(np.random.default_rng(1).random((N,N,1))-.5))
    f=np.clip((fbm(N,5,3,96)-.60)*8,0,1)[...,None]*.16;a=a*(1-f*np.array([1.5,1.,.6]));wr('k_pap',a,92)
if want('web'): # pavučina
    S=2;I=Image.new('L',(512*S,512*S),0);D=ImageDraw.Draw(I);r=np.random.default_rng(4);A_=[-.02+i*(math.pi/2+.04)/9 for i in range(10)];Ln=[r.uniform(.75,1.05)*500 for _ in A_]
    for a,l in zip(A_,Ln):D.line((0,0,l*math.cos(a)*S,l*math.sin(a)*S),fill=150,width=2)
    for k in range(5,30):
        q=[(l*(k/30)**1.15*(1+r.normal(0,.012))) for l in Ln]
        for i in range(9):
            if r.random()<.13:continue
            P0=(q[i]*math.cos(A_[i]),q[i]*math.sin(A_[i]));P1=(q[i+1]*math.cos(A_[i+1]),q[i+1]*math.sin(A_[i+1]));m=((P0[0]+P1[0])/2*.955,(P0[1]+P1[1])/2*.955);D.line([(P0[0]*S,P0[1]*S),(m[0]*S,m[1]*S),(P1[0]*S,P1[1]*S)],fill=int(r.uniform(70,125)),width=1)
    a=np.asarray(I.resize((512,512),Image.LANCZOS));Image.merge('RGBA',[Image.new('L',(512,512),v) for v in(190,184,172)]+[Image.fromarray(a)]).save(O+'k_web.webp',quality=80)
