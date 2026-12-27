# textúry novej kuchyne -> rt/kt_* (podklady CC0 Poly Haven + vlastné kresby)
src=open('utex.py').read();exec(src[:src.index("if want('asph')")])
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
T1='/tmp/npx/tx/';T2='/tmp/npx/tx2/'
def tone(a,hexm,sat=.45,ct=1.):l=lum(a);l=l/l.mean();g=a/np.maximum(a.mean((0,1)),1);return hx(hexm)*((l[...,None]**ct)*(1-sat)+(g**ct)*sat)
r_=np.random.default_rng(12)
def noise2(n,s,seed):return bl(np.random.default_rng(seed).random((n,n)).astype(np.float32),s)
if want('flr'): # stará dlažba 20 cm, šachovnica krémová / tmavozelená; 6x6 dlaždíc = 1,2 m
    k=6;S=N/k;u=(xx*k);v=(yy*k);iu=u.astype(int);iv=v.astype(int);fu=u%1;fv=v%1;e=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))+.006*(fbm(N,4,24,3)-.5)
    m=np.clip((e-.0135)*S/1.6,0,1);id_=(iu+iv)%2;rv=r_.normal(0,1,(k,k));t=rv[iv,iu]
    st=rd(T2+'floor.tile__diff.jpg.png',N);d=lum(rd(T1+'wall.plaster-white__diff.jpg.png',N));d/=d.mean();f=fbm(N,6,3,5);f2=fbm(N,6,7,6)
    a=hx('b8ad94')*(1+.05*t)[...,None];b=hx('49564e')*(1+.09*t)[...,None];c=np.where(id_[...,None]==0,a,b)
    vein=np.clip(1-np.abs(fbm(N,6,5,17)-.5)*26,0,1)*np.clip((fbm(N,4,4,18)-.4)*4,0,1);c=c*(1+(-.13*vein+.10*vein*(id_==1)*3)[...,None]);c*=(.80+.36*f+.10*(d-1)*3)[...,None]
    w=np.clip((f2-.50)*4,0,1)[...,None]*.35;c=c*(1-w)+(c*.55+hx('8a8272')*.38)*w # ošúchanie
    ed=np.clip((.075-e)*13,0,1)[...,None]*(.25+.5*f[...,None]);c*=1-.45*ed
    # odštiepené rohy, praskliny
    ch=np.zeros((N,N),np.float32);R1=np.random.default_rng(8)
    for _ in range(7):
        i,j=R1.integers(0,k,2);cx,cy=i*S,j*S;q=R1.uniform(8,24);an=R1.uniform(0,6.28,7);P_=[(cx+q*math.cos(z)*R1.uniform(.5,1),cy+q*math.sin(z)*R1.uniform(.5,1)) for z in sorted(an)]
        for ox in(0,N):
            for oy in(0,N):cv2.fillPoly(ch,[np.round((np.array(P_)+[ox,oy])*8).astype(np.int32)],1.,cv2.LINE_AA,3)
    cr=np.zeros((N,N),np.float32)
    for _ in range(3):
        i,j=R1.integers(0,k,2);x,y=(i+.02)*S,(j+R1.uniform(.2,.8))*S;an=R1.uniform(-.5,.5);Q=[(x,y)]
        while x<(i+.98)*S and (j+.02)*S<y<(j+.98)*S:an+=R1.normal(0,.22);x+=7*math.cos(an);y+=7*math.sin(an);Q.append((x,y))
        cv2.polylines(cr,[np.round(np.array(Q)*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3)
    g=hx('3a352c')*(.7+.7*fbm(N,4,30,9))[...,None];c=c*(1-ch[...,None])+hx('8f8068')*(.6+.6*f2)[...,None]*ch[...,None];c*=1-.65*cr[...,None];c=c*m[...,None]+g*(1-m[...,None]);wr('kt_flr',c,90)
    tl=np.random.default_rng(4).normal(0,1,(k,k,2));h=np.clip(e*S/9,0,1)**.6*3.2*m;h=h+((fu-.5)*tl[iv,iu,0]+(fv-.5)*tl[iv,iu,1])*1.2-ch*3-cr*1.5+.5*fbm(N,5,20,11);wr('kt_flr_n',nrm(h,.8),90);rgh('kt_flr_r',np.where(m>.5,.30+.32*np.clip(f2*1.4-.3,0,1)+.28*w[...,0]+.25*ch,.95))
if want('til'): # obklad 15x7,5 cm na väzbu; 0,9 x 0,9 m
    nx,ny=6,12;v=yy*ny;iv=v.astype(int);u=xx*nx+.5*(iv%2);iu=u.astype(int)%nx;fu=u%1;fv=v%1;sx,sy=N/nx,N/ny
    e=np.minimum(np.minimum(fu,1-fu)*sx,np.minimum(fv,1-fv)*sy);m=np.clip((e-1.9)/1.3,0,1);R1=np.random.default_rng(21);t=R1.normal(0,1,(ny,nx))[iv,iu];hue=R1.normal(0,1,(ny,nx))[iv,iu]
    f=fbm(N,6,3,22);f2=fbm(N,6,8,23);c=hx('d8d0bb')*(1+.045*t)[...,None]*(1+np.stack([-.03*hue,0*hue,.012*hue],-1));c*=(.86+.24*f)[...,None]
    c*=1-.16*np.clip((9-e)/9,0,1)[...,None]*(.4+f2)[...,None]
    crz=np.clip(1-np.abs(fbm(N,4,40,24)-.5)*60,0,1)*(R1.random((ny,nx))<.12)[iv,iu]*.35;c*=1-crz[...,None]*.5
    gr=np.clip((fbm(N,5,4,25)-.50)*6,0,1)[...,None];c=c*(1-gr*.16*np.array([1.7,1.1,.6]))
    cr=np.zeros((N,N),np.float32)
    for _ in range(4):
        i,j=R1.integers(0,nx),R1.integers(0,ny);x,y=((i+.5*(j%2)-0)*sx)+3,(j+R1.uniform(.2,.8))*sy;an=R1.uniform(-.4,.4);Q=[(x,y)];x0=x
        while x<x0+sx-6 and j*sy+3<y<(j+1)*sy-3:an+=R1.normal(0,.25);x+=6*math.cos(an);y+=6*math.sin(an);Q.append((x,y))
        cv2.polylines(cr,[np.round(np.array(Q)*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3)
    c*=1-.6*cr[...,None];g=hx('8a8069')*(.55+.75*fbm(N,4,6,26))[...,None];wr('kt_til',c*m[...,None]+g*(1-m[...,None]),90)
    tl=R1.normal(0,1,(ny,nx,2));h=(1-np.clip(1-(e-1.5)/11,0,1)**2.2)*4.2+((fu-.5)*tl[iv,iu,0]*2.2+(fv-.5)*tl[iv,iu,1]*1.4)+1.6*fbm(N,3,14,27)-cr*1.2;wr('kt_til_n',nrm(h,.75),90);rgh('kt_til_r',np.where(m>.5,.12+.20*np.clip(gr[...,0]+f2-.5,0,1),.92))
def paint(w,h,hexc,seed,edges=None): # starý náter; edges = vzdialenosť od hrán (m) alebo None
    n=max(w,h);f=cv2.resize(fbm(1024,6,4,seed),(n,n))[:h,:w];f2=cv2.resize(fbm(1024,6,9,seed+1),(n,n))[:h,:w];br=np.random.default_rng(seed).random((h,w)).astype(np.float32);br=cv2.GaussianBlur(cv2.resize(br[:h//24+2],(w,h)),(0,0),1.1);br=(br-br.mean())/br.std()
    c=hx(hexc)*(.84+.30*f+.018*br)[...,None];c=c*(1-.18*np.clip((f2-.5)*4,0,1)[...,None]);return c,f,f2,br
def wood(w,h,hexc,k=1.):a=rd(T1+'wall.oak__diff.jpg.png',1024)[...,:3];a=tone(a,hexc,.4,1.6);a=np.tile(a,(math.ceil(h/1024),math.ceil(w/1024),1));return a[:h,:w]*k
GR='6d7a66' # farba linky
if want('dor'): # dvierka: 4 varianty vedľa seba v 2048x1024, rám 16 % šírky; hore = pri úchytke
    W,H=512,1024;out=np.zeros((H,W*4,3),np.float32);R1=np.random.default_rng(31)
    for i in range(4):
        c,f,f2,br=paint(W,H,GR,40+i*3);y,x=np.mgrid[0:H,0:W].astype(np.float32);x/=W;y/=H;e=np.minimum(np.minimum(x,1-x)*W,np.minimum(y,1-y)*H*.75);fr=.15
        ix=np.minimum(x-fr,1-fr-x)*W;iy=np.minimum(y-.10,.90-y)*H*.75;inn=np.minimum(ix,iy);gv=np.exp(-(inn/5.)**2) # drážka okolo výplne
        c*=1-.42*gv[...,None]*(.6+.8*f2[...,None]);c*=(1-.10*np.exp(-((inn+3)/14.)**2))[...,None]
        gm=np.exp(-(((x-(.86 if i%2 else .14))/.16)**2+((y-.12)/.11)**2)) # mastnota pri knopke
        c=c*(1-gm[...,None]*.38*np.array([1.5,1.1,.75])*(.5+f2[...,None]))
        c=c*(1-.30*np.clip((y-.86)*7,0,1)[...,None]*(.5+f[...,None]))
        dr=np.zeros((H,W),np.float32)
        for _ in range(4):x0=R1.integers(20,W-20);L=int(R1.uniform(.15,.6)*H);y0=R1.integers(0,H//3);cv2.line(dr,(x0,y0),(x0+R1.integers(-3,4),y0+L),1.,int(R1.integers(1,4)),cv2.LINE_AA)
        c*=1-.13*cv2.GaussianBlur(dr,(0,0),1.6)[...,None]
        wk=np.clip((7*f2**1.1+2.6*(np.exp(-((y-.12)/.15)**2)*np.exp(-((x-(.9 if i%2 else .1))/.14)**2))+1.2*np.clip((y-.9)*8,0,1)-e*.42-1.7)*1.5,0,1);chp=np.clip((cv2.resize(fbm(1024,5,30,60+i),(1024,1024))[:H,:W]-.785)*16,0,1);wk=np.maximum(wk,chp*.9)
        pr=np.clip(cv2.GaussianBlur(wk,(0,0),2.2)*1.6,0,1);c=c*(1-pr[...,None]*.6)+hx('b9b29c')*pr[...,None]*.6;wd=np.rot90(wood(H,W,'7a5c40',.95),0) if 0 else wood(W,H,'76583c');c=c*(1-wk[...,None])+wd*wk[...,None];out[:,i*W:(i+1)*W]=c
    wr('kt_dor',cv2.resize(out,(2048,1024)),88)
if want('pnt'):
    for n,c,sd,wood_ in(('kt_pnt',GR,70,'76583c'),('kt_cre','cfc5ad',75,'8a7050')):
        a=fbm(N,6,4,sd);b=fbm(N,6,9,sd+1);br=np.random.default_rng(sd).random((N,N)).astype(np.float32);p=np.pad(br,((60,60),(4,4)),mode='wrap');br=cv2.GaussianBlur(p,(0,0),sigmaX=.9,sigmaY=14)[60:-60,4:-4];br=(br-br.mean())/br.std()
        q=hx(c)*(.84+.30*a+.02*br)[...,None];ch=np.clip((fbm(N,5,20,sd+2)-.77)*22,0,1)[...,None];q=q*(1-ch)+wood(N,N,wood_)*ch;q*=1-.15*np.clip((b-.52)*5,0,1)[...,None]
        wr(n,q,88)
        if n=='kt_pnt':wr('kt_pnt_n',nrm(br*.35-ch[...,0]*2.+.6*fbm(N,4,30,74),.55),88)
if want('wop'): # drevená pracovná doska z lamiel, škvrny, krúžky od hrnca
    a=rd(T1+'floor.oak__diff.jpg.png',N)[...,:3];n=rd(T1+'floor.oak__nor_gl.jpg.png',N)[...,:3];c=np.zeros_like(a);nn=np.zeros_like(n);R1=np.random.default_rng(80);k=16;h=N//k;sm=np.zeros((N,N),np.float32)
    for i in range(k+1):
        y0=i*h;y1=min(N,y0+h)
        if y0>=N:break
        x=0
        while x<N:
            L=int(R1.uniform(.28,.55)*N);L=N-x if x+L>N-120 else L;sy,sx=R1.integers(0,N-h),R1.integers(0,N);t=np.roll(a,-sx,1)[sy:sy+y1-y0,:L];t=t*R1.uniform(.88,1.12)*np.array([R1.uniform(.88,1.06),1,1]);c[y0:y1,x:x+L]=t;nn[y0:y1,x:x+L]=np.roll(n,-sx,1)[sy:sy+y1-y0,:L];sm[y0:y1,x:x+2]=1;sm[y0:y0+2,x:x+L]=1;x+=L
    c=tone(c,'86603d',.6,1.2);f=fbm(N,6,3,82);f2=fbm(N,6,7,83);c*=(.72+.52*f)[...,None];c*=1-.55*sm[...,None]
    ri=np.zeros((N,N),np.float32)
    for _ in range(3):
        cx,cy,q=R1.random()*N,R1.random()*N,R1.uniform(34,62);yy1,xx1=np.mgrid[0:N,0:N];dx=(xx1-cx+N/2)%N-N/2;dy=(yy1-cy+N/2)%N-N/2;d=np.hypot(dx,dy);ri=np.maximum(ri,np.exp(-((d-q)/3.)**2)*np.clip(f2*2.4-.6,0,1))
    c*=1-.42*ri[...,None];sp=np.clip((f2-.60)*9,0,1)[...,None];c*=1-.30*sp;cu=np.zeros((N,N),np.float32)
    for _ in range(90):x,y=R1.random(2)*N;an=R1.normal(.4,.5);L=R1.uniform(15,90);cv2.line(cu,(int(x),int(y)),(int(x+L*math.cos(an)),int(y+L*math.sin(an))),1.,1,cv2.LINE_AA)
    c=c*(1-.22*cu[...,None]);wr('kt_wop',c,90);wr('kt_wop_n',nadd(nn,nrm(-sm*1.6-cu*.6,.8)),90);rgh('kt_wop_r',.40+.35*f2+.2*sp[...,0])
if want('pls'): # omietka s mastnotou a obitými miestami; 2,2 m
    p=rd(T2+'wall.plaster-white__diff.jpg.png',N)[...,:3];n=rd(T2+'wall.plaster-white__nor_gl.jpg.png',N)[...,:3];f=fbm(N,6,3,90);f2=fbm(N,6,5,91);c=tone(p,'c9bb98',.2,.75)*(.88+.22*f)[...,None]
    d=np.clip((f2-.53)*4.5,0,1);c=c*(1-d[...,None]*.075*np.array([1.7,1.1,.6]));rm=np.clip((bl(d,4)-.3)*5,0,1)*np.clip((.7-bl(d,4))*5,0,1);c*=1-.07*rm[...,None]
    pe=np.clip((fbm(N,6,6,92,.62)-.715)*60,0,1);c=c*(1-pe[...,None])+hx('ddd5c2')*(.8+.3*f2)[...,None]*pe[...,None];cr=np.zeros((N,N),np.float32);R1=np.random.default_rng(93)
    for _ in range(5):
        x,y=R1.random(2)*N;an=R1.uniform(0,6.28);Q=[(x,y)]
        for i in range(int(R1.uniform(20,70))):an+=R1.normal(0,.35);x+=6*math.cos(an);y+=6*math.sin(an);Q.append((x,y))
        for ox in(-N,0,N):
            for oy in(-N,0,N):cv2.polylines(cr,[np.round((np.array(Q)+[ox,oy])*8).astype(np.int32)],False,1.,1,cv2.LINE_AA,3)
    c*=1-.38*cr[...,None];wr('kt_pls',c,90);wr('kt_cei',tone(p,'ddd8ca',.1,.5)*(.92+.14*f)[...,None]*(1-.25*cr[...,None]),88);wr('kt_pls_n',nadd((n-127.5)*[.45,.45,1]+127.5,nrm(-bl(pe,1.2)*3-cr*1.2+2.*fbm(N,4,12,94),.7)),90)
if want('enm'): # starý smalt: žltkastý, odtlčený, hrdza
    f=fbm(512,5,3,100);f2=fbm(512,6,8,101);c=hx('d9d3c2')*(.88+.18*f)[...,None];g=np.clip((f2-.55)*5,0,1)[...,None];c=c*(1-g*.06*np.array([1.8,1.1,.5]));q=np.clip((fbm(512,5,16,102)-.865)*40,0,1);h=np.clip(bl(q,3)*2.4,0,1)[...,None]*(1-q[...,None]);c=c*(1-h*.55)+hx('9a5a2c')*h*.55;c=c*(1-q[...,None])+hx('2c211a')*q[...,None];wr('kt_enm',c,90)
if want('gin'): # kockovaná utierka
    l=cv2.resize(lum(rd(T1+'fabric.linen__diff.jpg.png')),(512,512));l/=l.mean();y,x=np.mgrid[0:512,0:512]/512.;a=((x*8)%1<.5).astype(np.float32);b=((y*8)%1<.5).astype(np.float32);t=((a+b)/2).astype(np.float32)[...,None];c=hx('dcd4c0')*(1-t)+hx('a03c30')*t;wr('kt_gin',c*(1+(l-1)*2.)[...,None]*(.85+.25*fbm(512,4,4,105))[...,None],88)
if want('pap'): # atlas: tabuľa, pravidlá, účty, kresba, magnety, štítky (1024)
    S=2;W=1024;I=Image.new('RGB',(W*S,W*S),(214,202,176));D=ImageDraw.Draw(I);R1=np.random.default_rng(110)
    HW='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf';BF=next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold' in f);F=lambda s,p=HW:ImageFont.truetype(p,int(s*S))
    B=lambda a,b,c,d,col:D.rectangle((a*S,b*S,c*S,d*S),fill=col);t=lambda x,y,q,s,col,p=HW,an='la':D.text((x*S,y*S),q,font=F(s,p),fill=col,anchor=an);l=lambda p,col,w=2:D.line([(x*S,y*S) for x,y in p],fill=col,width=int(w*S))
    # tabuľa 0..512 x 0..680
    B(0,0,512,680,(38,44,41));chk=(222,220,208)
    t(256,34,'MENU',52,chk,an='ma');l([(150,104),(362,102)],chk,3)
    for i,(a,b) in enumerate((('MON','potatoes'),('TUE','potato soup'),('WED','soup from Tuesday'),('THU','fried potatoes'),('FRI','steak'),('SAT','cake'),('SUN','roast chicken'))):t(34,130+i*56,a,30,(233,196,110));t(130,130+i*56,b,30,chk)
    t(34,538,'EDWARD:',34,(226,122,104));t(214,538,'bread (2 slices)',32,(226,122,104));l([(214,582),(490,578)],(226,122,104),3);t(34,606,'I COUNT THEM.  - Brenda',28,chk)
    # pravidlá domu 520..780 x 0..360
    B(520,0,780,360,(238,232,214));t(650,14,'HOUSE RULES',27,(150,34,28),BF,'ma')
    for i,q in enumerate(('1. Do not touch the fridge.','2. Do not touch the TV.','3. No rockets.','4. NO ROCKETS.','5. Kelko is always right.','6. Smile when the','    social worker comes.')):t(534,64+i*38,q,17.5,(40,40,48))
    t(766,328,'Brenda & Walter',15,(60,60,110),an='ra')
    # účet 790..1010 x 0..300
    B(790,0,1010,300,(244,242,236));t(802,12,'CITY POWER',21,(40,60,110),BF);[B(802,60+i*17,802+int(R1.integers(90,190)),66+i*17,(150,150,150)) for i in range(7)];t(802,190,'TOTAL  214.60',20,(30,30,30),BF);l([(806,250),(994,232),(1000,282),(812,296),(806,250)],(190,40,34),4);t(903,246,'FINAL NOTICE',20,(190,40,34),BF,'ma')
    # Kelkova kresba 520..780 x 370..600
    B(520,370,780,600,(246,244,234));t(650,378,'ME',30,(40,80,170),an='ma');l([(650,452),(650,520)],(40,80,170),6);D.ellipse((628*S,412*S,672*S,456*S),outline=(40,80,170),width=5*S);l([(612,470),(650,484),(690,462)],(40,80,170),5);l([(630,560),(650,520),(672,560)],(40,80,170),5);t(728,520,'Edward',13,(120,120,120),an='ma');D.ellipse((722*S,540*S,734*S,552*S),outline=(120,120,120),width=2*S);l([(728,552),(728,570)],(120,120,120),2)
    x0,y0=560,420;P5=[(x0+(26 if i%2==0 else 11)*math.sin(i*math.pi/5),y0-(26 if i%2==0 else 11)*math.cos(i*math.pi/5)) for i in range(10)];D.polygon([(a*S,b*S) for a,b in P5],fill=(232,184,52));t(650,574,'A+  best son!',17,(190,40,34),an='ma')
    # nákupný zoznam 790..930 x 310..560
    B(790,310,930,560,(250,238,150))
    for i,q in enumerate(('milk','eggs','ham (Kelko)','cake (Kelko)','new TV','lock for','the bread')):t(800,320+i*32,q,18,(40,50,120))
    # štítok BREAD 520..780 x 610..680 ; múka 940..1024 x 310..450 ; cereálie 0..200 x 690..1010
    B(520,610,780,680,(206,196,168));t(650,612,'BREAD',52,(90,40,30),BF,'ma')
    B(940,310,1024,450,(232,224,204));t(982,340,'FLOUR',21,(60,80,130),BF,'ma');t(982,372,'1 kg',16,(60,80,130),BF,'ma');B(940,400,1024,412,(60,80,130))
    B(0,690,200,1010,(196,62,40));D.ellipse((20*S,720*S,180*S,850*S),fill=(238,200,70));t(100,752,'KRUNCHO',30,(130,30,24),BF,'ma');t(100,794,'corn hoops',17,(130,30,24),BF,'ma');[D.ellipse((x*S-14*S,y*S-14*S,x*S+14*S,y*S+14*S),outline=(238,190,90),width=7*S) for x,y in((40,890),(78,905),(118,886),(158,902),(58,935),(100,938),(140,932))];t(100,975,'FOR WINNERS',18,(250,236,200),BF,'ma')
    # fľaškové etikety 210..500 x 690..850
    for i,(q,c1,c2) in enumerate((('OLIVE OIL',(214,204,150),(70,86,40)),('VINEGAR',(222,214,196),(120,50,40)),('KETCHUP',(180,40,30),(248,240,220)))):x=210+i*98;B(x,690,x+90,790,c1);t(x+45,722,q,15,c2,BF,'ma');B(x,770,x+90,776,c2)
    # noviny 520..1010 x 700..1010
    B(520,700,1010,1010,(214,208,192));t(765,706,'THE MORNING STAR',36,(28,28,28),BF,'ma');l([(530,756),(1000,756)],(28,28,28),2);t(530,764,'WHO LAUNCHES ROCKETS',24,(28,28,28),BF);t(530,792,'OVER THE TOWN?',24,(28,28,28),BF)
    for k in range(3):[B(530+k*160,(960 if 0 else 830)+i*11,530+k*160+int(R1.integers(110,148)),835+i*11,(120,116,108)) for i in range(16) if not(k==1 and i<9)]
    B(690,830,840,925,(110,112,112));l([(720,920),(765,846),(812,920)],(60,62,64),8)
    a=np.asarray(I.resize((W,W),Image.LANCZOS)).astype(np.float32)[...,::-1];f=fbm(W,6,5,111);g=np.random.default_rng(1).random((W,W))-.5;dk=np.zeros((W,W),bool);dk[:680,:512]=1
    sm=np.clip((fbm(W,5,4,112)-.45)*3,0,1)[...,None];a=np.where(dk[...,None],a*(.88+.3*f[...,None])+sm*17,a*(.86+.22*f[...,None]))+g[...,None]*7;wr('kt_pap',a,91)
