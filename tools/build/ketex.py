# textúry Kelkovej izby -> rt/ke_* (podklady CC0 Poly Haven + vlastné kresby + snímky postavy z hry)
src=open('kutex.py').read();exec(src[:src.index("\nif want('flr')")])
BD_=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold' in f);HW='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf';SF_=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSerif-Bold' in f)
def crown(D,x,y,s,col):D.polygon([(x+a*s,y+b*s) for a,b in((-1,.6),(-1.05,-.45),(-.5,.05),(0,-.8),(.5,.05),(1.05,-.45),(1,.6))],fill=col);[D.ellipse((x+a*s-.13*s,y+b*s-.13*s,x+a*s+.13*s,y+b*s+.13*s),fill=col) for a,b in((-1.05,-.5),(0,-.86),(1.05,-.5))]
def star(D,x,y,r,col,k=.45,a0=0):D.polygon([(x+(r if i%2==0 else r*k)*math.sin(i*math.pi/5+a0),y-(r if i%2==0 else r*k)*math.cos(i*math.pi/5+a0)) for i in range(10)],fill=col)
lin=cv2.resize(lum(rd(T1+'fabric.linen__diff.jpg.png')),(N,N));lin/=lin.mean()
if want('wpp'): # kráľovsky modrá tapeta so zlatými korunkami; 0,8 m
    I=Image.new('L',(N*2,N*2),0);D=ImageDraw.Draw(I)
    for i in range(6):
        for j in range(6):x=(i+.5*(j%2)+.25)*N*2/6;y=(j+.5)*N*2/6;[(crown if (i+j)%1==0 and j%2==0 else star)(*((D,x+ox,y,34,255) if j%2==0 else (D,x+ox,y,26,255))) for ox in(-N*2,0,N*2)]
    a=np.asarray(I.resize((N,N),Image.LANCZOS)).astype(np.float32)[...,None]/255;st=(((xx*12)%1)<.5).astype(np.float32);st=bl(st,.8)[...,None];f=fbm(N,6,3,3);c=hx('2f5688')*(1-st)+hx('2a4e7d')*st;c=c*(1-a)+hx('c39a48')*a;c*=(.90+.18*f)[...,None]*(1+(lin-1)*.4)[...,None];wr('ke_wpp',c,89);rgh('ke_wpp_r',.82-.42*a[...,0]);wr('ke_wpp_n',nrm((lin-1)*4+a[...,0]*1.,.5),86)
if want('flr'): # svetlé dubové parkety (rybia kosť)
    k=6;S=N/k*1.;src_=rd(T1+'floor.oak__diff.jpg.png',1024)[...,:3];ns_=rd(T1+'floor.oak__nor_gl.jpg.png',1024)[...,:3];M2=N;L=N//4*2;w=N//8;c=np.zeros((N,N,3),np.float32);sm=np.zeros((N,N),np.float32);R1=np.random.default_rng(4)
    # kosť: striedavo vodorovné a zvislé lamely 4:1 na mriežke
    own=np.full((N,N),-1,np.int32);n=0
    for q in range(-16,24):
        for r in range(-16,24):
            x0,y0=q*w+r*4*w*0,0
    g=np.zeros((8,8,3),int) # [typ, id-x, id-y] pre dlažbu 8x8 štvorcov, lamela 4x1
    for y in range(8):
        for x in range(8):
            d=(x-y)%8;g[y,x]=(0,(x-d)%8,y) if d<4 else (1,x,(y-(7-d))%8)
    for y in range(8):
        for x in range(8):
            t,a,b=g[y,x];rs=np.random.default_rng(a*31+b*7+t*101+5);sy,sx=rs.integers(0,1024-w),rs.integers(0,1024-4*w);p=src_[sy:sy+w,sx:sx+4*w];pn=(x-a)%8 if t==0 else (y-b)%8;tl=p[:,pn*w:(pn+1)*w];tl=tl if t==0 else np.rot90(tl);tl=tl*rs.uniform(.86,1.14);c[y*w:(y+1)*w,x*w:(x+1)*w]=tl
            e=2
            if t==0:sm[y*w:y*w+e,x*w:(x+1)*w]=1;(sm.__setitem__((slice(y*w,(y+1)*w),slice(x*w,x*w+e)),1) if pn==0 else None)
            else:sm[y*w:(y+1)*w,x*w:x*w+e]=1;(sm.__setitem__((slice(y*w,y*w+e),slice(x*w,(x+1)*w)),1) if pn==0 else None)
    f=fbm(N,6,3,7);c=tone(c,'a9794a',.55,1.05)*(.88+.22*f)[...,None]*(1-.55*sm[...,None]);wr('ke_flr',c,90);wr('ke_flr_n',nrm(-sm*1.5+lum(c)/60,.6),84);rgh('ke_flr_r',.30+.18*f+.3*sm)
if want('rug'): # koberec s cestami; 1,7 x 1,2 m -> 1024 x 723
    W,H=1024,723;S=2;I=Image.new('RGB',(W*S,H*S),(94,146,78));D=ImageDraw.Draw(I);r=lambda a,b,c_,d,col,rad=0:D.rounded_rectangle((a*S,b*S,c_*S,d*S),rad*S,fill=col);l=lambda P,col,w_:(D.line([(x*S,y*S) for x,y in P],fill=col,width=w_*S,joint='curve'),[D.ellipse(((x-w_/2)*S,(y-w_/2)*S,(x+w_/2)*S,(y+w_/2)*S),fill=col) for x,y in P])
    RD_=[[(110,120),(110,600),(500,600),(910,600),(910,120),(500,120),(110,120)],[(500,120),(500,600)],[(110,360),(910,360)]]
    for P in RD_:l(P,(206,200,186),104)
    for P in RD_:l(P,(74,76,82),84)
    for P in RD_:
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            n=max(1,int(math.hypot(x1-x0,y1-y0)/40));[D.line(((x0+(x1-x0)*(i+.25)/n)*S,(y0+(y1-y0)*(i+.25)/n)*S,(x0+(x1-x0)*(i+.75)/n)*S,(y0+(y1-y0)*(i+.75)/n)*S),fill=(236,226,190),width=5*S) for i in range(n)]
    for x,y in((500,360),(110,360),(910,360),(500,120),(500,600)):r(x-44,y-44,x+44,y+44,(74,76,82));[r(x-34+i*17,y-58,x-25+i*17,y-44,(236,232,220)) for i in range(5)]
    def house(x,y,w,h,c1,c2,t=''):r(x,y,x+w,y+h,c1,6);D.polygon([((x-8)*S,(y+h*.42)*S),((x+w/2)*S,(y-12)*S),((x+w+8)*S,(y+h*.42)*S)],fill=c2);r(x+w*.42,y+h*.62,x+w*.60,y+h,(90,60,40));D.text(((x+w/2)*S,(y+h*.50)*S),t,font=ImageFont.truetype(BD_,17*S),fill=(255,255,255),anchor='mm')
    house(200,200,90,80,(200,70,52),(120,50,40));house(330,190,90,86,(226,178,70),(150,90,40));r(196,430,290,520,(84,150,196),40);D.ellipse((330*S,430*S,420*S,520*S),fill=(66,118,58));D.ellipse((348*S,446*S,402*S,502*S),fill=(84,140,72));house(600,190,220,96,(206,196,172),(92,110,136),'POLICE');house(610,430,90,86,(170,96,150),(100,56,92));r(740,426,840,520,(214,96,60),6);D.text((790*S,472*S),'TOYS',font=ImageFont.truetype(BD_,24*S),fill=(255,240,200),anchor='mm')
    a=np.asarray(I.resize((W,H),Image.LANCZOS)).astype(np.float32)[...,::-1];q=np.random.default_rng(3).random((H,W)).astype(np.float32);q=cv2.GaussianBlur(q,(0,0),1.1);q=(q-q.mean())/q.std();f=cv2.resize(fbm(1024,5,4,9),(W,H));yy1,xx1=np.mgrid[0:H,0:W];e=np.minimum(np.minimum(xx1,W-xx1),np.minimum(yy1,H-yy1));b=(e<16)[...,None];a=a*(1-b)+hx('8c3b34')*b;a=(a*.80+a.mean(2,keepdims=True)*.12)*(1+.13*q)[...,None]*(.80+.34*f)[...,None];wr('ke_rug',a,90);wr('ke_fur_n',cv2.resize(nrm(cv2.resize(q,(512,512))*2.2,.7),(512,512)),86)
if want('cur'): # látka s hviezdami; 0,6 m
    I=Image.new('L',(N,N),0);D=ImageDraw.Draw(I);R1=np.random.default_rng(6)
    for i in range(5):
        for j in range(5):x,y=(i+.5*(j%2)+.25)*N/5,(j+.5)*N/5;rr=R1.uniform(20,38);[star(D,x+ox,y,rr,255,a0=i*.7+j) for ox in(-N,0,N)]
    a=np.asarray(I).astype(np.float32)[...,None]/255;c=hx('24406b')*(1-a)+hx('d9b45c')*a;c*=(1+(lin-1)*1.8)[...,None]*(.86+.24*fbm(N,4,3,8))[...,None];c=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA);wr('ke_cur',c,90)
if want('fur'):
    q=np.random.default_rng(8).random((512,512)).astype(np.float32);q1=cv2.GaussianBlur(q,(0,0),sigmaX=.8,sigmaY=3.2);q2=cv2.GaussianBlur(np.random.default_rng(9).random((512,512)).astype(np.float32),(0,0),sigmaX=3.,sigmaY=1.);q=(q1-q1.mean())/q1.std()+.6*(q2-q2.mean())/q2.std();wr('ke_fur',(255*np.clip(.74+.10*q,0,1))[...,None].repeat(3,2),86)
def cut(i,h): # postava bez zeleného pozadia
    a=cv2.imread(f'/home/claude/g/rt/ke_kf{i}.png').astype(np.float32);g=a[...,1]-np.maximum(a[...,0],a[...,2]);al=np.clip(1-g/90.,0,1);a=np.clip(a*1.42,0,255);a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])*1.02);ys,xs=np.where(al>.5);x0,x1,y0=xs.min(),xs.max(),ys.min();a,al=a[y0:,x0:x1+1],al[y0:,x0:x1+1];k=h/a.shape[0];sz=(int(a.shape[1]*k),h);return cv2.resize(a,sz,interpolation=cv2.INTER_AREA),cv2.resize(al,sz,interpolation=cv2.INTER_AREA)[...,None]
def paste(P,im,al,cx,y0,out=6): # s bielym obrysom
    h,w=al.shape[:2];x0=int(cx-w/2);H_,W_=P.shape[:2];pad=out+2;al2=np.zeros((H_,W_),np.float32);im2=np.zeros_like(P);ya,xa=max(0,y0),max(0,x0);yb,xb=min(H_,y0+h),min(W_,x0+w);al2[ya:yb,xa:xb]=al[ya-y0:yb-y0,xa-x0:xb-x0,0];im2[ya:yb,xa:xb]=im[ya-y0:yb-y0,xa-x0:xb-x0]
    if out:o=cv2.dilate(al2,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*out+1,2*out+1)))[...,None];P[:]=P*(1-o)+np.array([232,244,250],np.float32)*o
    P[:]=P*(1-al2[...,None])+im2*al2[...,None]
def rays(w,h,cx,cy,c1,c2,n=14):y,x=np.mgrid[0:h,0:w].astype(np.float32);a=np.arctan2(y-cy,x-cx);m=np.clip(np.sin(a*n)*8+.5,0,1)[...,None];r=np.hypot(x-cx,y-cy)/h;return (hx(c1)*(1-m)+hx(c2)*m)*(1.08-.35*r)[...,None]
def txt(P,q,x,y,s,col,font=BD_,an='mm',ol=None,w=0):
    I=Image.fromarray(np.clip(P[...,::-1],0,255).astype(np.uint8));ImageDraw.Draw(I).text((x,y),q,font=ImageFont.truetype(font,int(s)),fill=col,anchor=an,stroke_width=w,stroke_fill=ol);P[:]=np.asarray(I).astype(np.float32)[...,::-1]
if want('pap'): # atlas 2048: plagáty, úlohy, krabice s hrami, štítky, diplomy
    A_=np.full((2048,2048,3),(196,214,222),np.float32)
    # plagát 1: SUPER KELKO 0,0 720x1016
    P=rays(720,1016,360,430,'c8452c','e0912f');yy1,xx1=np.mgrid[0:1016,0:720];dt=((np.hypot((xx1%16)-8,(yy1%16)-8)<(1+6*np.clip(yy1/1016,0,1)))*(yy1>500))[...,None];P=P*(1-dt*.16);im,al=cut(0,640);paste(P,im,al,360,250,8);txt(P,'SUPER',360,92,104,(255,236,150),ol=(90,24,18),w=9);txt(P,'KELKO',360,196,128,(255,255,255),ol=(90,24,18),w=10);P[892:1016]=hx('2a2030');txt(P,'HE CAN DO ANYTHING',360,926,40,(255,220,120));txt(P,'(Mom said so)',360,980,28,(230,230,230),HW);A_[0:1016,0:720]=P
    # plagát 2: KELKO FOR PRESIDENT štvorec 730,0 600x600
    P=rays(600,600,300,330,'2c4f86','8fb0cf',10);im,al=cut(1,470);paste(P,im,al,300,130,6);P[0:104]=hx('a8322c');txt(P,'KELKO',300,54,84,(255,255,255));P[520:600]=hx('f0ead8');txt(P,'FUTURE BOSS OF EVERYTHING',300,560,30,(40,60,110));A_[0:600,730:1330]=P
    # obal časopisu 1340,0 340x480 ; portrét 1690,0 340x480
    P=rays(340,480,170,300,'3b8a78','6fc0a4');im,al=cut(2,380);paste(P,im,al,170,130,4);txt(P,'WINNER',170,44,66,(255,240,120),ol=(20,50,44),w=4);txt(P,'BOY OF THE MONTH',170,100,24,(255,255,255));A_[0:480,1340:1680]=P
    P=np.ones((480,340,3),np.float32)*hx('5c4a36')*(.8+.5*np.exp(-((np.mgrid[0:480,0:340][1]-170)/150.)**2-((np.mgrid[0:480,0:340][0]-190)/190.)**2))[...,None];im,al=cut(1,420);paste(P,im,al,170,66,0);P=cv2.bilateralFilter(np.clip(P,0,255).astype(np.uint8),9,40,9).astype(np.float32);A_[0:480,1690:2030]=P
    # domáca úloha 730,620 420x300
    P=np.full((300,420,3),(226,238,240),np.float32);P[::20]*=.86;P[:,44:46]=(150,150,230);txt(P,'MATHS   homework',60,30,22,(40,50,120),HW,'lm');[txt(P,q,60,70+i*34,24,(40,50,120),HW,'lm') for i,q in enumerate(('2 + 2 = 22','7 x 8 = who cares','100 - 1 = ask Edward','Edward did the rest.'))];txt(P,'A',350,96,110,(190,36,30),HW);txt(P,'Bravo!',350,170,28,(190,36,30),HW);A_[620:920,730:1150]=P
    # hry: 6 obalov 160x210 od 0,1030 ; stolové hry 4x (400x90) od 980,1030
    for i,(q,c1,c2,b) in enumerate((('KART\nKING','c23a2a','e8b23c',0),('ZOMBIE\nFARM','2e5a34','9ac04a',1),('MEGA\nPUNCH','3a2a66','c85aa0',2),('SPACE\nCHEF','1e3a5e','58b0d0',0),('GOLF\nWARS','4a7a3a','e0d890',1),('TAX\nHERO','5a4a3a','d0b080',2))):P=rays(160,210,80,120,c1,c2,7);im,al=cut(b,130);[txt(P,s_,80,26+j*32,30,(255,255,255),ol=(20,20,20),w=3) for j,s_ in enumerate(q.split('\n'))];P[186:]=hx('1a1a1c');txt(P,'NEW',80,198,16,(255,230,90));star_=0;A_[1030:1240,i*160:(i+1)*160]=P
    for i,(q,c1,c2) in enumerate((('MONEY MONEY','2c6a48','f0e6c0'),('WHO ATE IT?','8a3030','f4dca0'),('BLAME YOUR BROTHER','34508a','ffffff'),('I WIN AGAIN','b07a28','2a1a10'))):P=np.ones((90,400,3),np.float32)*hx(c1);P[6:10]=hx(c2);P[80:84]=hx(c2);txt(P,q,200,46,38 if len(q)<14 else 30,tuple(int(c2[k:k+2],16) for k in(0,2,4)));A_[1030+i*95:1120+i*95,980:1380]=P
    # visačky darčekov 0,1260 3x 240x130 ; štítky pohárov 4x 240x70 od 0,1400
    for i,q in enumerate(('To: Kelko\nfrom Mom','To: Kelko\nfrom Dad','To: Kelko\n(Tuesday)')):P=np.full((130,240,3),(214,236,244),np.float32);[txt(P,s_,120,40+j*48,34,(120,40,34),HW) for j,s_ in enumerate(q.split('\n'))];A_[1260:1390,i*250:i*250+240]=P
    for i,q in enumerate(('1st PLACE\nEATING','1st PLACE\nSLEEPING','WINNER\n(he cried)','BEST SON\nEVER')):P=np.ones((90,240,3),np.float32)*hx('b08a3a')*np.linspace(1.15,.85,90)[:,None,None];[txt(P,s_,120,26+j*38,32,(50,34,14)) for j,s_ in enumerate(q.split('\n'))];A_[1400:1490,i*250:i*250+240]=P
    # knihy nedotknuté: chrbty 8x (60x330) od 1400,1030 ; štítok HRAČKY 1050,1430 300x90
    for i,(q,c1) in enumerate((('HOW TO SHARE','7a3a34'),('SAYING SORRY','34566a'),('VEGETABLES','4a6a3a'),('MATHS 1','8a6a34'),('MATHS 1 (again)','8a6a34'),('MANNERS','5a3a66'),('LOSING IS OK','3a6a64'),('READING','6a4a3a'))):P=np.ones((60,330,3),np.float32)*hx(c1);P[4:8]=hx('d8b868');P[52:56]=hx('d8b868');txt(P,q,165,31,29,(238,226,190),SF_);A_[1030:1360,1400+i*62:1460+i*62]=np.rot90(P)
    P=np.full((90,300,3),(200,226,236),np.float32);txt(P,'BROKEN TOYS',150,45,36,(60,60,66),HW);A_[1430:1520,1050:1350]=P
    # tabuľka na dvere/skriňu: NO EDWARDS 1400,1400 380x260
    P=np.ones((260,380,3),np.float32)*hx('e8c23a');P[12:248,12:368]=hx('f4d65a');txt(P,'NO EDWARDS',190,80,43,(30,28,26));txt(P,'ALLOWED',190,142,52,(180,30,26));txt(P,'(knock, then go away)',190,206,28,(30,28,26),HW);A_[1400:1660,1400:1780]=P
    # vlajočka 0,1510 480x220 trojuholník KELKO ; rebríček 500,1510 400x520 vkladom
    P=np.ones((220,480,3),np.float32)*hx('9a2f2a');txt(P,'KELKO',150,110,84,(250,226,150),ol=(60,14,12),w=4);A_[1510:1730,0:480]=P
    P=np.full((500,400,3),(208,228,232),np.float32);txt(P,'CHORES',200,40,44,(40,50,110));P[72:75]=(60,60,60)
    for i,(q,b) in enumerate((('dishes','E'),('laundry','E'),('garden','E'),('trash','E'),('toilets','E'),('eat cake','K'))):txt(P,q,30,112+i*62,32,(40,40,44),HW,'lm');txt(P,{'E':'Edward','K':'Kelko'}[b],370,112+i*62,32,(170,40,34) if b=='E' else (36,110,60),HW,'rm');P[142+i*62:144+i*62,20:380]*=.8
    A_[1510:2010,500:900]=P
    f=fbm(1024,6,5,111);f=cv2.resize(f,(2048,2048));wr('ke_pap',A_*(.90+.16*f)[...,None],89)
if want('scr'): # pozastavená hra na TV
    W,H=960,540;P=np.zeros((H,W,3),np.float32);y=np.linspace(0,1,H)[:,None,None];P[:]=hx('3a78c0')*(1-y)+hx('a8d8f0')*y;I=Image.fromarray(P[...,::-1].astype(np.uint8));D=ImageDraw.Draw(I);b=lambda a,c,d,e,col:D.rectangle((a,c,d,e),fill=col);R1=np.random.default_rng(2)
    for i in range(30):b(i*32,476,i*32+30,506,(150,84,44));b(i*32,508,i*32+30,540,(126,68,36));b(i*32,468,i*32+30,476,(94,176,64))
    for x,y0,n in((120,330,4),(420,250,3),(690,340,5)):[b(x+i*32,y0,x+i*32+30,y0+28,(206,140,60)) for i in range(n)]
    for x,y0 in((130,120),(560,90),(800,150)):[D.ellipse((x+i*34,y0-abs(1-i)*-12,x+i*34+60,y0+44),fill=(244,248,252)) for i in range(3)]
    for i in range(3):D.ellipse((436+i*32,212,456+i*32,236),fill=(250,214,60))
    x,y0=250,392;[b(x+a*8,y0+c_*8,x+a*8+8,y0+c_*8+8,col) for c_,row in enumerate(('..OOOO..','.OOOOOO.','.OSSSS..','.SKSKS..','.SSSSS..','.RRRRR..','RWWWWWR.','SRRRRRS.','.GGGGG..','.GG.GG..')) for a,ch in enumerate(row) for col in [{'O':(204,96,30),'S':(240,196,160),'K':(30,30,40),'R':(226,120,40),'W':(240,236,226),'G':(80,88,60)}.get(ch)] if col]
    P=np.asarray(I).astype(np.float32)[...,::-1].copy();txt(P,'KELKO  000010',30,34,34,(255,255,255),an='lm',ol=(20,30,60),w=4);txt(P,'LIVES x0',W-30,34,34,(255,255,255),an='rm',ol=(20,30,60),w=4);P[190:380,250:710]=P[190:380,250:710]*.22;txt(P,'GAME OVER',480,248,62,(250,90,70),ol=(40,10,10),w=5);txt(P,'Blame your brother?  YES / YES',480,326,24,(255,244,190));P[::3]*=.9;wr('ke_scr',P,90)
