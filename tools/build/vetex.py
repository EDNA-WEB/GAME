# textúry novej chodby -> rt/ht_* (podklady CC0 Poly Haven + vlastné kresby)
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
def cov(sd,ss=2):return cv2.resize(np.clip(.5-sd,0,1).astype(np.float32),(N,N),interpolation=cv2.INTER_AREA) if sd.shape[0]!=N else np.clip(.5-sd,0,1)
if want('flr'): # cementová dlažba s vlastným geometrickým vzorom, 20 cm, 5x5 = 1 m
    k=5;S=N/k;u=xx*k;v=yy*k;iu=u.astype(int);iv=v.astype(int);x=(u%1-.5)*2;y=(v%1-.5)*2;ax,ay=np.abs(x),np.abs(y);r=np.hypot(x,y);a=np.arctan2(y,x);px=2/S
    sm=lambda d:np.clip(.5-d/px/1.2,0,1)[...,None]
    cr,bl_,oc,rd_=hx('c4b797'),hx('3b4c58'),hx('a47c42'),hx('7d3f30')
    c=np.ones((N,N,3),np.float32)*cr
    def put(d,col):
        global c;m=sm(d);c=c*(1-m)+col*m
    put(1.18-(ax+ay)*1.0-.0+np.maximum(0,.0),bl_) # rohy
    put(1.42-(ax+ay),cr);put(1.55-(ax+ay),rd_);put(1.80-(ax+ay),oc)
    put(r-(.60+.20*np.cos(4*a)),bl_);put(r-(.47+.17*np.cos(4*a)),cr);put(np.maximum(ax,ay)+.35*np.minimum(ax,ay)-.30,rd_);put(r-.17,oc);put(r-.08,bl_)
    put(np.abs(ax+ay-1.05)-.018,oc)
    R1=np.random.default_rng(3);t=R1.normal(0,1,(k,k))[iv,iu];f=fbm(N,6,3,5);f2=fbm(N,6,7,6);c=c*(1+.045*t)[...,None]*(.74+.42*f)[...,None]
    w=np.clip((f2-.47)*4,0,1)[...,None]*.42;c=c*(1-w)+hx('8d8371')*w*(.7+.5*f[...,None]);sp=noise2(N,1.1,4);sp=(sp-sp.mean())/sp.std();c*=(1+.045*sp)[...,None]
    e=np.minimum(np.minimum(u%1,1-u%1),np.minimum(v%1,1-v%1))*S;m=np.clip((e-2.0+1.6*(fbm(N,4,30,7)-.5))/1.4,0,1);c*=1-.25*np.clip((14-e)/14,0,1)[...,None]*(.3+f[...,None])
    cr_=np.zeros((N,N),np.float32)
    for _ in range(4):
        i,j=R1.integers(0,k,2);X_,Y_=(i+.02)*S,(j+R1.uniform(.2,.8))*S;an=R1.uniform(-.5,.5);Q=[(X_,Y_)]
        while X_<(i+.98)*S and (j+.02)*S<Y_<(j+.98)*S:an+=R1.normal(0,.22);X_+=7*math.cos(an);Y_+=7*math.sin(an);Q.append((X_,Y_))
        cv2.polylines(cr_,[np.round(np.array(Q)*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3)
    c*=1-.6*cr_[...,None];g=hx('4a4236')*(.7+.6*f2)[...,None];wr('ht_flr',c*m[...,None]+g*(1-m[...,None]),91)
    tl=R1.normal(0,1,(k,k,2));h=np.clip(e/6,0,1)**.6*2.4*m+((u%1-.5)*tl[iv,iu,0]+(v%1-.5)*tl[iv,iu,1])*1.1-cr_*1.4+.35*sp+.6*fbm(N,4,24,11);wr('ht_flr_n',nrm(h,.7),90);rgh('ht_flr_r',np.where(m>.5,.42+.35*np.clip(f2*1.5-.35,0,1)+.15*w[...,0],.95))
if want('wpp'): # vyblednutá pásikavá tapeta s vetvičkami; 1,06 m (dva pásy)
    c=np.ones((N,N,3),np.float32)*hx('b3a57e');s8=(xx*16)%2;st=np.clip((.5-np.abs(s8-.5))*N/16/1.5,0,1)[...,None];c=c*(1-st)+hx('a4956c')*st
    I=Image.new('L',(N*2,N*2),0);D=ImageDraw.Draw(I);J=Image.new('L',(N*2,N*2),0);E_=ImageDraw.Draw(J)
    for i in range(16):
        for j in range(8):
            if (i%2)!=0:continue
            X=(i+.5)*N*2/16+N*2/16*0+0;Y=((j+.5*((i//2)%2)+.25)%8)*N*2/8;q=N*2/8
            for oy in(-N*2,0,N*2):
                pts=[(X+q*.10*math.sin(t*3.1)*.6,Y+oy+q*(.30-t*.62)) for t in np.linspace(0,1,14)];D.line(pts,fill=255,width=5)
                for t,sd in((.2,1),(.38,-1),(.56,1),(.74,-1)):
                    p=pts[int(t*13)];an=(-.75 if sd>0 else math.pi+.75)
                    for z in np.linspace(0,1,9):rr=q*.030*math.sin(z*math.pi)+1;cx=p[0]+math.cos(an)*z*q*.13;cy=p[1]+math.sin(an)*z*q*.13;D.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=255)
                p=pts[-1]
                for n in range(5):an=n*1.257+.3;E_.ellipse((p[0]+math.cos(an)*13-9,p[1]+math.sin(an)*13-9,p[0]+math.cos(an)*13+9,p[1]+math.sin(an)*13+9),fill=255)
                D.ellipse((p[0]-6,p[1]-6,p[0]+6,p[1]+6),fill=255)
    a=np.asarray(I.resize((N,N),Image.LANCZOS)).astype(np.float32)[...,None]/255;b=np.asarray(J.resize((N,N),Image.LANCZOS)).astype(np.float32)[...,None]/255;fd=(.45+.55*fbm(N,5,4,31))[...,None]
    c=c*(1-b*.75*fd)+hx('8c4a38')*b*.75*fd;c=c*(1-a*.8*fd)+hx('56604a')*a*.8*fd
    f=fbm(N,6,3,33);f2=fbm(N,6,5,34);c*=(.80+.36*f)[...,None];d=np.clip((f2-.55)*5,0,1);c*=1-d[...,None]*.16*np.array([1.7,1.1,.7])
    sx=np.abs(xx-.5)*N;s0=np.minimum(xx,1-xx)*N;pe=np.clip((1.0+9*np.clip(fbm(N,5,4,38)-.60,0,1)*12-sx)/1.4,0,1);pe=np.maximum(pe,np.clip((.9-s0)/1.4,0,1));c=c*(1-pe[...,None])+hx('cfc4aa')*(.8+.3*f2)[...,None]*pe[...,None];ed=np.clip(bl(pe,2.5)*2,0,1)*(1-pe);c*=1-.25*ed[...,None]
    pl=lum(rd(T1+'fabric.linen__diff.jpg.png',N));pl=cv2.resize(pl,(N,N));pl/=pl.mean();c*=(1+(pl-1)*.5)[...,None];wr('ht_wpp',c,90);wr('ht_wpp_n',nrm((pl-1)*7+bl((1-pe),1.)*3+a[...,0]*.5+b[...,0]*.5+3*fbm(N,4,8,36),.55),89)
if want('mat'): # kokosová rohožka 0,74 x 0,44 (1024 x 608)
    W,H=1024,608;I=Image.new('L',(W,H),0);D=ImageDraw.Draw(I);BF=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSerif-Bold' in f);D.text((W/2,H/2-92),'HOME',font=ImageFont.truetype(BF,190),fill=255,anchor='mm');D.text((W/2,H/2+96),'SWEET HOME',font=ImageFont.truetype(BF,112),fill=255,anchor='mm');D.rectangle((38,38,W-38,H-38),outline=255,width=13)
    m=np.asarray(I).astype(np.float32)/255;q=np.random.default_rng(5).random((H,W)).astype(np.float32);q=cv2.GaussianBlur(q,(0,0),1.);q=(q-q.mean())/q.std();n_=cv2.resize(fbm(1024,5,4,41),(W,H));m=np.clip((cv2.GaussianBlur(m,(0,0),1.6)-.5+.16*q-.55*np.clip(n_-.52,0,1)*2)*3+.5,0,1)[...,None]
    c=hx('7a5a36')*(1-m)+hx('2b241d')*m;yy1,xx1=np.mgrid[0:H,0:W].astype(np.float32);we=np.exp(-(((xx1/W-.5)/.30)**2+((yy1/H-.55)/.34)**2))[...,None];c=c*(1-we*.35)+hx('6d5f4c')*we*.35;c*=(1+.24*q)[...,None]*(.78+.4*n_)[...,None];wr('ht_mat',c,91)
if want('mir'): # staré zrkadlo so škvrnami
    f=fbm(512,6,5,51);y,x=np.mgrid[0:512,0:512]/511.;e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y));s_=np.clip((f+.36*np.exp(-e*20)-.78)*7,0,1)[...,None];sp=np.clip((fbm(512,3,60,52)-.80)*20,0,1)[...,None]*np.clip(1.2-e*4,0,1)[...,None];c=hx('c9ccc8')*(1-s_)+hx('4b3d2c')*s_;c=c*(1-sp)+hx('2d241b')*sp;wr('ht_mir',c,92);rgh('ht_mir_r',.05+.7*np.maximum(s_,sp)[...,0]);wr('ht_mir_m',np.repeat((255*(1-np.maximum(s_,sp))),3,2),88)
if want('pap'): # atlas: menovky, fotky, diplom, visačky na kľúče
    S=2;W=1024;I=Image.new('RGB',(W*S,W*S),(206,196,170));D=ImageDraw.Draw(I);BF=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold' in f);SF_=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSerif-Bold' in f);HW='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf'
    F=lambda s,p:ImageFont.truetype(p,int(s*S));t=lambda x,y,q,s,col,p=BF,an='mm':D.text((x*S,y*S),q,font=F(s,p),fill=col,anchor=an);B=lambda a,b,c,d,col,o=None,w=1:D.rectangle((a*S,b*S,c*S,d*S),fill=col,outline=o,width=w*S)
    # menovky 4 x (240x60) riadok y=0..60
    for i,q in enumerate(('WALTER','BRENDA','KELKO','MAYA')):B(i*250,0,i*250+240,60,(224,214,184),(90,70,40),3);t(i*250+120,31,q,30,(70,44,26),SF_)
    B(0,70,300,170,(168,132,88));t(150,120,'EDWARD',46,(40,36,34),HW) # kus kartónu
    # visačky: 320.. y 70..170
    for i,q in enumerate(('HOUSE','CAR','SHED','CLOSET')):B(320+i*150,70,320+i*150+140,170,(222,214,190));t(320+i*150+70,120,q,27,(150,40,30) if i==3 else (40,44,60))
    def man(cx,by,s,skin,hair,cl,kind): # poprsie
        E=lambda x0,y0,x1,y1,c:D.ellipse(((cx+x0*s)*S,(by+y0*s)*S,(cx+x1*s)*S,(by+y1*s)*S),fill=c);dk=lambda c,k:tuple(int(v*k) for v in c)
        E(-62,-62,62,90,cl);E(-62,-58,-8,80,dk(cl,.86));E(-17,-92,17,-40,dk(skin,.82))
        if kind=='w':E(-46,-172,46,-62,dk(hair,.8))
        E(-36,-160,36,-74,skin);E(-36,-155,-14,-84,dk(skin,.9))
        if kind=='b':[E(-42+i*11,-178+abs(i-3)*5,-16+i*11,-140+abs(i-3)*6,hair) for i in range(7)]
        elif kind=='w':D.pieslice(((cx-42*s)*S,(by-174*s)*S,(cx+42*s)*S,(by-96*s)*S),180,360,fill=hair)
        else:D.pieslice(((cx-38*s)*S,(by-168*s)*S,(cx+38*s)*S,(by-108*s)*S),180,360,fill=hair)
        for x in(-13,13):E(x-4,-122,x+4,-113,(34,28,26))
        D.arc(((cx-15*s)*S,(by-114*s)*S,(cx+15*s)*S,(by-90*s)*S),20,160,fill=(110,40,34),width=max(1,int(4*s*S)));E(-3,-114,3,-103,dk(skin,.86))
    def bg(a,b,c,d,c1,c2):
        for y in range(b*S,d*S):k=(y-b*S)/((d-b)*S);D.line((a*S,y,c*S,y),fill=tuple(int(p*(1-k)+q*k) for p,q in zip(c1,c2)))
    SK=(214,164,128);OR=(204,104,34)
    # rodinný portrét 0..520 x 190..560: Edward vystrihnutý
    bg(0,190,520,560,(96,112,120),(58,66,62));man(120,520,1.25,(196,146,110),(44,34,30),(120,36,32),'m');man(262,522,1.18,SK,(90,46,34),(140,40,48),'w');man(196,590,.92,SK,OR,(226,142,60),'b');man(330,590,.80,(222,176,142),(96,30,34),(214,140,160),'w')
    hol=[(392,560),(388,470),(402,430),(424,416),(420,372),(440,330),(474,328),(492,362),(486,414),(508,432),(518,474),(518,560)];D.polygon([(a*S,b*S) for a,b in hol],fill=(212,200,172));D.line([(a*S,b*S) for a,b in hol],fill=(238,232,216),width=3*S)
    # Kelko s pohárom 540..780 x 190..500 ; Kelko druhý 790..1020
    bg(540,190,780,500,(150,170,120),(86,110,70));man(660,480,1.25,SK,OR,(60,90,150),'b');D.pieslice((690*S,330*S,752*S,420*S),0,180,fill=(222,178,64));B(716,410,727,440,(200,150,50));B(700,438,743,450,(120,80,40))
    bg(790,190,1020,500,(170,190,206),(120,140,150));man(905,490,1.35,SK,OR,(180,50,40),'b')
    # diplom 0..330 x 580..800
    B(0,580,330,800,(236,226,198),(150,110,50),6);t(165,618,'CERTIFICATE',27,(120,40,30),SF_);t(165,656,'Best Son of the Year',18,(60,50,40),SF_);t(165,698,'KELKO',42,(40,50,90),SF_);t(165,738,'(6 years in a row)',15,(60,50,40),SF_);t(165,768,'signed: Mom',15,(60,50,40),HW)
    # lístok na dvere/zrkadlo 350..560 x 580..760
    B(350,580,560,760,(246,232,142));[t(362,606+i*34,q,20,(50,54,110),HW,'lm') for i,q in enumerate(('Shoes OFF.','Walter: wallet!','Edward: trash.','Edward: smile.'))]
    # obálky 580..1020 x 580..800
    B(580,580,790,690,(226,218,198));t(690,640,'Brenda & Walter Gray' if 0 else 'TO THE PARENTS OF',12,(50,50,60));t(690,660,'EDWARD',15,(50,50,60));B(748,592,780,626,(150,60,50));B(800,580,1010,690,(238,236,228));t(905,628,'FOSTER CARE OFFICE',14,(40,70,110));t(905,654,'URGENT',22,(180,40,34))
    a=np.asarray(I.resize((W,W),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();a[190:560,:]=hx('cec4aa')
    fo=[cv2.imread(f'/home/claude/g/rt/ht_fo{i}.jpg').astype(np.float32) for i in(0,2,3)]
    hl=[(318,662),(322,470),(328,418),(350,400),(338,360),(350,326),(378,318),(410,330),(418,365),(406,396),(432,406),(466,430),(478,560),(458,662)];q=(np.array(hl,np.float32)*8).astype(np.int32);k=np.zeros(fo[0].shape[:2],np.float32);cv2.fillPoly(k,[q],1.,cv2.LINE_AA,3);kb=np.zeros_like(k);cv2.polylines(kb,[q],True,1.,5,cv2.LINE_AA,3);fo[0]=fo[0]*(1-k[...,None])+hx('cfc3a4')*k[...,None];fo[0]=fo[0]*(1-kb[...,None]*.8)+hx('efe8d6')*kb[...,None]*.8
    for im,(x0,x1,y0,y1),(a0,a1,b0,b1) in((fo[0],(180,1160,128,790),(0,520,190,541)),(fo[1],(440,880,110,678),(540,780,190,500)),(fo[2],(290,730,110,678),(790,1030-6,190,500))):a[b0:b1,a0:a1]=cv2.resize(im[y0:y1,x0:x1],(a1-a0,b1-b0),interpolation=cv2.INTER_AREA)
    ph=a[190:560,:].copy();ph=ph*1.02+12;g_=ph.mean(2,keepdims=True);ph=ph*.80+g_*np.array([.82,.97,1.10])*.20;yy1,xx1=np.mgrid[0:370,0:1024].astype(np.float32);a[190:560,:]=ph
    f=fbm(W,6,5,111);a=a*(.86+.24*f)[...,None]+((np.random.default_rng(1).random((W,W))-.5)*9)[...,None];wr('ht_pap',a,92)
