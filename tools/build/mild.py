# dom pani Millerovej: 'mil' (svetelná mapa), 'mild' (vchodové dvere), 'milz' (zásuvka sekretára); x -4.2..4.2, y 0..8.6, H=2.6
import sys
_qs=open('/home/claude/g/kuch.py').read();exec(_qs[:_qs.index("WC=.98")]);R=random.Random(47);U=R.uniform
def _f(a,b,s_=_qs):exec(s_[s_.index(a):s_.index(b,s_.index(a))],globals())
_f("def cas(","cas('y',KX[0],KD");_f("def rev(","rev('x',BD");ZO=0.;GG='M'
# ---- kuchyňa: linka, sporák, skrinky a chladnička z Edwardovho domu, iná farba, posunuté
MM('kt_dor','kt_dor',(1,1),'e6b8a6',r=.55,nr=0) if 0 else None
a0=len(OB);H=2.45
_f("def door(","# ================= stôl a stoličky")
T_=Matrix.Translation((-1.2,17.0,0))
for o in OB[a0:]:o.data.transform(T_)
_f("def apple(","for i in range(5):apple(");_f("def sheet(","sheet(3.62");_f("def stol(","stol(3.10");_f("def swi(","swi('y',KX[0]")
MM('ml_wpp','ht_wpp',(1.35,1.35),'ffd8cc',r=.9,nr='ht_wpp_n');MM('lv_floor','lv_floor',(2.6,2.6),r=.5,rt='lv_floor_r');MM('ml_tile','kt_flr',(1.2,1.2),'e8cfc0',r=1,nr='kt_flr_n',rt='kt_flr_r')
MM('lv_wal','lv_wal',(1.1,1.1),r=.5,rt='lv_wal_r');MM('ml_pap','ml_pap',(1,1),r=.8,nr=0,dbl=True);MM('lv_curt','lv_curt',(.6,.6),r=.95,nr='lv_lin_n',dbl=True);MM('lv_rug','lv_rug',(1,1),r=1.,dbl=True);MM('lv_plaid','lv_plaid',(.42,.42),r=.97,dbl=True);MM('u_brk','u_brk',(1.1,1.1),'b8a498',r=.95)
MM('ml_vel','k_lin',(.3,.3),'7a2f3a',.95,'k_lin_n',dbl=True);MM('ml_gren','k_lin',(.3,.3),'5b6a48',.95,'k_lin_n',dbl=True);mt('lv_brs',s('8a6a34'),.34,metal=1);mt('ht_lam',s('f2e6cc'),.6);mt('ml_sut',s('0c0b0a'),1.);mt('ml_emb',s('d8481c'),.9);mt('ml_ctg',s('8f8a84'),.6);mt('ml_cto',s('b8743a'),.6)
X0,X1,Y0,Y1,H=-4.2,4.2,0.,8.6,2.6;KP,KQ=.95,3.35;FD=(-2.55,-1.60);W1_=(-.75,.35,.85,2.12);W2_=(2.55,3.75,1.02,2.02);W3_=(2.35,3.45,.85,2.12);AR=(1.0,2.35);SX_=(-4.2,-3.22);SY=(4.55,8.05);N=13;RS=H/N+.004;TR_=(SY[1]-SY[0])/N
ap=lambda a,b,c,d:(a/1024,1-d/1024,c/1024,1-b/1024)
def lab(x0,x1,z0,z1,y,uv,m='ml_pap',sg=1):
    a=(x1,x0) if sg>0 else (x0,x1);mb=Mb(m);pol(mb,[(a[0],y,z0),(a[1],y,z0),(a[1],y,z1),(a[0],y,z1)],[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(0,sg,0));mb.end()
def labx(y0,y1,z0,z1,x,uv,m='ml_pap',sg=1):
    a=(y0,y1) if sg>0 else (y1,y0);mb=Mb(m);pol(mb,[(x,a[0],z0),(x,a[1],z0),(x,a[1],z1),(x,a[0],z1)],[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(sg,0,0));mb.end()
# ================= obal
hq(X0,X1,KQ,Y1,0,'lv_floor');hq(X0,KP,Y0,KQ,0,'lv_floor');hq(KP,X1,Y0,KQ,0,'ml_tile')
F1([(X0,Y0,H),(X0,4.9,H),(X1,4.9,H),(X1,Y0,H)],'kt_cei');F1([(SX_[1],4.9,H),(SX_[1],Y1,H),(X1,Y1,H),(X1,4.9,H)],'kt_cei')
wall('x',Y0,X0,KP,0,H,'ml_wpp',1,[(*FD,0,2.1),W1_]);wall('x',Y0,KP,X1,0,H,'kt_pls',1,[W2_]);wall('y',X0,Y0,Y1,0,H+1.9,'ml_wpp',1);wall('x',Y1,X0,X1,0,H,'ml_wpp',-1,[W3_]);wall('x',Y1,X0,SX_[1],H,H+1.9,'ml_wpp',-1);wall('y',X1,KQ,Y1,0,H,'ml_wpp',-1);wall('y',X1,Y0,KQ,0,H,'kt_pls',-1)
wall('y',KP-.06,Y0,KQ,0,H,'ml_wpp',-1,[(*AR,0,2.08)]);wall('y',KP+.06,Y0,KQ,0,H,'kt_pls',1,[(*AR,0,2.08)]);wall('x',KQ+.0,KP-.06,X1,0,H,'ml_wpp',1);wall('x',KQ-.10,KP+.06,X1,0,H,'kt_pls',-1);rev('y',AR,KP-.06,KP+.06,2.08,'lv_wal');cas('y',KP-.06,AR,2.08,-1,'lv_wal',.09);cas('y',KP+.06,AR,2.08,1,'lv_wal',.09)
# šachta schodov: hore tma
wall('y',SX_[1]+.02,4.9,Y1,H-.02,H+1.9,'ml_wpp',-1);wall('x',4.9,X0,SX_[1],H,H+1.9,'ml_wpp',1);F1([(X0,4.9,H+1.9),(X0,Y1,H+1.9),(SX_[1]+.02,Y1,H+1.9),(SX_[1]+.02,4.9,H+1.9)],'kt_cei')
for a,b in(((X0,Y0),(KP-.06,Y0+.014)),((X0,Y0),(X0+.014,SY[0])),((SX_[1],Y1-.014),(X1,Y1)),((X1-.014,KQ),(X1,Y1)),((KP-.06,KQ),(X1,KQ+.014)),((KP-.074,Y0),(KP-.06,KQ))):
    xs=[(a,b)]
    if a==(X0,Y0) and b[1]==Y0+.014:xs=[(a,(FD[0]-.09,b[1])),((FD[1]+.09,a[1]),b)]
    if a[0]==KP-.074:xs=[(a,(b[0],AR[0]-.09)),((a[0],AR[1]+.09),b)]
    for p,q in xs:bx((*p,0),(*q,.13),'lv_wal',.005);bx((p[0]-.004,p[1]-.004,.13),(q[0]+.006,q[1]+.006,.145),'lv_wal',.004);bx((p[0]-.012,p[1]-.012,2.18),(q[0]+.012,q[1]+.012,2.205),'lv_wal',.004)
cas('x',Y0,FD,2.1,1,'lv_wal',.09);rev('x',FD,Y0-.14,Y0,2.1,'lv_wal')
# ================= schody
for i in range(N):
    y=SY[0]+i*TR_;z=(i+1)*RS;bx((X0,y,z-RS),(SX_[1]-.03,y+.02,z-.03),'kt_cre',.002);bx((X0,y-.025,z-.03),(SX_[1]+.0,y+TR_+.004,z),'lv_wal',.006,L=0);bx((X0+.16,y-.028,z-.032),(SX_[1]-.17,y+TR_+.006,z+.006),'ml_vel',.004,L=1)
    pol_=[(SX_[1]-.03,y,0),(SX_[1]-.03,y+TR_,0),(SX_[1]-.03,y+TR_,z-.02),(SX_[1]-.03,y,z-.02)];mb=Mb('lv_wal');pol(mb,pol_,[(p[1]/1.1,p[2]/1.1) for p in pol_],(1,0,0));mb.end()
    if i<9:
        for k in(.25,.75):la([(0,0),(.017,0),(.017,.05),(.011,.08),(.015,.30),(.010,.52),(.016,.60),(.012,.78),(0,.78)],'kt_cre',(SX_[1]-.06,y+TR_*k,z),10)
def rail(y):return (y-SY[0])/TR_*RS+RS+.80
tb([(SX_[1]-.06,SY[0]-.02,rail(SY[0]-.02)),(SX_[1]-.06,SY[0]+9*TR_,rail(SY[0]+9*TR_))],.028,'lv_wal',12)
la([(0,0),(.055,0),(.055,.16),(.040,.19),(.045,.60),(.034,.85),(.050,.92),(.050,1.02),(.030,1.05),(.045,1.10),(.030,1.15),(0,1.16)],'lv_wal',(SX_[1]-.06,SY[0]-.06,0),20)
# ================= okná
def cloth2(x0,x1,yb,z1,L,m,wv=.03,k=30,ph=0,pin=0):
    def f(u,v):
        z=z1-v*L;c=(x0+x1)/2;xx=x0+(x1-x0)*u
        if pin:xx=(x0+(x1-x0)*u*(1-.45*math.exp(-((z-1.15)/.35)**2))) if pin>0 else (x1-(x1-x0)*(1-u)*(1-.45*math.exp(-((z-1.15)/.35)**2)))
        return (xx,yb+wv*math.sin(u*k+ph)*(.5+.5*v),z+.004*math.sin(u*k)),(u*abs(x1-x0)*1.8,-v*L)
    cloth(f,m,max(18,int(abs(x1-x0)*70)),12)
def win(w,y,sg,lace=1):
    a,b,z0,z1=w;yo=y-sg*.14;q=sorted((yo,y));rev('x',(a,b),*q,z1,'kt_cre',z0);yf=sorted((yo+sg*.02,yo+sg*.06));fr=lambda x0,x1,c0,c1:bx((x0,yf[0],c0),(x1,yf[1],c1),'kt_cre',.003)
    fr(a,a+.05,z0,z1);fr(b-.05,b,z0,z1);fr(a+.05,b-.05,z0,z0+.05);fr(a+.05,b-.05,z1-.05,z1);fr((a+b)/2-.025,(a+b)/2+.025,z0+.05,z1-.05);fr(a+.05,b-.05,(z0+z1)/2-.02,(z0+z1)/2+.02)
    for lo,hi in(((a-.08,z0),(a,z1+.08)),((b,z0),(b+.08,z1+.08)),((a,z1),(b,z1+.08))):s_=sorted((y,y+sg*.022));bx((lo[0],s_[0],lo[1]),(hi[0],s_[1],hi[1]),'kt_cre',.004)
    s_=sorted((yo+sg*.01,y+sg*.075));bx((a-.11,s_[0],z0-.03),(b+.11,s_[1],z0),'kt_cre',.006)
    if lace:
        cy((a-.22,y+sg*.09,z1+.17),(b+.22,y+sg*.09,z1+.17),.012,'lv_brs',10);[la([(0,-.022),(.02,-.012),(.026,0),(.02,.012),(0,.022)],'lv_brs',(x,y+sg*.09,z1+.17),12,Matrix.Rotation(math.pi/2,3,'Y')) for x in(a-.22,b+.22)]
        L=z1+.16-z0+.62;cloth2(a-.20,a+.22,y+sg*.09,z1+.165,L,'ml_vel',.030,34,0,1);cloth2(b-.22,b+.20,y+sg*.09,z1+.165,L,'ml_vel',.030,34,1,-1);cloth2(a-.02,b+.02,y+sg*.05,z1+.15,.34,'lv_curt',.016,46)
win(W1_,Y0,1);win(W3_,Y1,-1);win(W2_,Y0,1,0);cloth2(W2_[0]-.05,W2_[1]+.05,Y0+.05,W2_[3]+.06,.30,'kt_gin',.014,40);cy((W2_[0]-.1,Y0+.05,W2_[3]+.06),(W2_[1]+.1,Y0+.05,W2_[3]+.06),.008,'lv_brs',8)
# ================= rámy, obrázky
def frx(ax,p,a0,a1,z0,z1,sg,m='lv_brs',w=.028,d=.024):
    for a,b,c,e in((a0-w,a1+w,z0-w,z0),(a0-w,a1+w,z1,z1+w),(a0-w,a0,z0,z1),(a1,a1+w,z0,z1)):q=sorted((p,p+sg*d));bx(*(((a,q[0],c),(b,q[1],e)) if ax=='x' else ((q[0],a,c),(q[1],b,e))),m,.005)
def pc(ax,p,c,z,h,u,sg,m='lv_brs'):
    w=h*(u[2]-u[0])/(u[3]-u[1]);frx(ax,p,c-w/2,c+w/2,z-h/2,z+h/2,sg,m);(lab if ax=='x' else labx)(c-w/2,c+w/2,z-h/2,z+h/2,p+sg*.009,ap(*u),sg=sg)
CA=((2,2,238,298),(252,2,488,298),(502,2,738,298),(752,2,998,298),(3,323,327,547),(343,323,637,547))
pc('x',Y1,-.55,2.02,.44,CA[0],-1);pc('x',Y1,.95,2.02,.44,CA[2],-1);pc('x',Y1,.20,2.06,.54,CA[3],-1);pc('y',X0,3.05,1.62,.40,CA[1],1);pc('y',X0,.62,1.66,.36,CA[4],1,'lv_wal');pc('x',KQ,1.55,1.70,.42,CA[5],1,'lv_wal');pc('y',X1,6.9,1.62,.44,CA[1],-1);pc('y',X1,7.7,1.56,.40,CA[2],-1)
# ================= krb
fx,fy=.20,Y1;bx((fx-.72,fy-.34,0),(fx-.40,fy,1.12),'u_brk',.004);bx((fx+.40,fy-.34,0),(fx+.72,fy,1.12),'u_brk',.004);bx((fx-.40,fy-.34,.78),(fx+.40,fy,1.12),'u_brk',.004);bx((fx-.40,fy-.03,0),(fx+.40,fy-.005,.78),'ml_sut',0);bx((fx-.86,fy-.42,1.12),(fx+.86,fy,1.18),'lv_wal',.010,L=0);bx((fx-.80,fy-.38,1.07),(fx+.80,fy,1.12),'lv_wal',.008,L=0);bx((fx-.80,fy-.80,0),(fx+.80,fy-.34,.035),'u_brk',.006)
for x in(-.24,-.08,.08,.24):cy((fx+x,fy-.32,.10),(fx+x,fy-.06,.10),.008,'kt_irn',7)
for i,(x,z,a) in enumerate(((-.12,.15,.1),(.13,.15,-.12),(.0,.235,.25))):cy((fx+x-.20*math.cos(a),fy-.20-.08*a,z),(fx+x+.20*math.cos(a),fy-.18+.10*a,z+.02),.045,'kt_dol',12)
for i in range(16):la([(0,-.018),(.02,-.008),(.018,.012),(0,.018)],'ml_emb',(fx+U(-.24,.24),fy-U(.10,.28),.10+U(0,.03)),6)
for i,x in enumerate((-.62,-.36,.40,.62)): # mačky z porcelánu
    m=('ml_ctg','kt_porc','ml_cto','kt_blk')[i];c=(fx+x,fy-.18,1.18);la([(0,0),(.040,0),(.046,.03),(.034,.075),(.018,.095),(0,.10)],m,c,18);la([(0,.085),(.020,.090),(.028,.112),(.022,.134),(0,.142)],m,(c[0],c[1]-.008,c[2]),16)
    for s_ in(-1,1):la([(.011,0),(.0,.024)],m,(c[0]+s_*.015,c[1]-.008,c[2]+.128),6)
    tb([(c[0]+.03,c[1]+.02,c[2]+.01),(c[0]+.062,c[1]-.01,c[2]+.015),(c[0]+.05,c[1]-.04,c[2]+.02)],.007,m,7)
la([(0,0),(.05,0),(.05,.02),(.075,.02),(.080,.03),(.080,.16),(.04,.20),(0,.21)],'lv_wal',(fx+.02,fy-.17,1.18),24)
# ================= stojacie hodiny
gx,gy=-2.05,Y1-.02;bx((gx-.25,gy-.27,0),(gx+.25,gy,.42),'lv_wal',.010,L=2);bx((gx-.19,gy-.23,.42),(gx+.19,gy,1.45),'lv_wal',.006,L=2);bx((gx-.25,gy-.27,1.45),(gx+.25,gy,1.97),'lv_wal',.010,L=2);bx((gx-.28,gy-.30,1.97),(gx+.28,gy,2.03),'lv_wal',.012,L=0);bx((gx-.13,gy-.236,.52),(gx+.13,gy-.229,1.36),'kt_gls',0);cy((gx,gy-.243,.75),(gx,gy-.243,1.34),.004,'lv_brs',6);la([(0,0),(.055,0),(.058,.006),(0,.010)],'lv_brs',(gx,gy-.240,.72),24,Matrix.Rotation(math.pi/2,3,'X'))
mb=Mb('ml_pap');C_=(770/1024,1-440/1024)
for i in range(36):f=lambda t:((gx-.185*math.sin(t) if 0 else gx+.185*math.sin(t),gy-.278,1.71+.185*math.cos(t)),(C_[0]+.112*math.sin(t),C_[1]+.112*math.cos(t)));q=[((gx,gy-.278,1.71),C_),f(2*math.pi*(i+1)/36),f(2*math.pi*i/36)];pol(mb,[k[0] for k in q],[k[1] for k in q],(0,-1,0))
mb.end()
for t_,L,w in((5.3,.09,.007),(1.6,.14,.005)):
    d=(math.sin(t_),math.cos(t_));mb=Mb('kt_blk');pol(mb,[(gx+d[0]*k+d[1]*j,gy-.281,1.71+d[1]*k-d[0]*j) for k,j in((-.02,-w),(L,-w*.4),(L,w*.4),(-.02,w))],None,(0,-1,0));mb.end()
# ================= pohovka, kreslo, stolík, koberec
mb=Mb('lv_rug');rx,ry,rw,rh=.25,6.15,1.45,1.05;pol(mb,[(rx-rw,ry-rh,.012),(rx+rw,ry-rh,.012),(rx+rw,ry+rh,.012),(rx-rw,ry+rh,.012)],[(0,0),(0,1),(1,1),(1,0)],(0,0,1));mb.end();bx((rx-rw,ry-rh,0),(rx+rw,ry+rh,.011),'ml_vel',0)
def seat(cx,cy_,w,yaw,n): # čalúnené sedenie s kvetinovým pásom; sedí sa smerom +y pred otočením
    a=len(OB);uvb=ap(0,892,1023,1008);bx((-w/2,-.38,.10),(w/2,.36,.30),'ml_vel',.03,L=0);bx((-w/2,-.42,.24),(w/2,-.20,.92),'ml_vel',.07,L=0)
    for sg in(-1,1):bx((sg*w/2-.09,-.40,.10),(sg*w/2+.09,.40,.60),'ml_vel',.06,L=1);la([(0,0),(.018,0),(.028,.10),(0,.10)],'lv_wal',(sg*(w/2-.02),.32,0),10);la([(0,0),(.018,0),(.028,.10),(0,.10)],'lv_wal',(sg*(w/2-.02),-.34,0),10)
    iw=(w-.18)/n
    for i in range(n):x=-w/2+.09+i*iw;bx((x+.004,-.22,.29),(x+iw-.004,.38,.46),'ml_vel',.045,L=0);bx((x+.01,-.24,.44),(x+iw-.01,-.10,.84),'ml_vel',.05,L=0)
    lab(-w/2+.10,w/2-.10,.115,.285,.3615,uvb,sg=1);k=8;lace=Mb('lv_curt')
    for i in range(k):
        u0,u1=-w*.26+w*.52*i/k,-w*.26+w*.52*(i+1)/k;pol(lace,[(u0,-.188,.62),(u1,-.188,.62),(u1,-.200,.90),(u0,-.200,.90)],[(u0/.6,0),(u1/.6,0),(u1/.6,.45),(u0/.6,.45)],(0,1,0));pol(lace,[(u0,-.200,.925),(u1,-.200,.925),(u1,-.30,.932),(u0,-.30,.932)],[(u0/.6,0),(u1/.6,0),(u1/.6,.3),(u0/.6,.3)],(0,0,1))
    lace.end();M=Matrix.Translation((cx,cy_,0))@Matrix.Rotation(yaw,4,'Z')
    for o in OB[a:]:o.data.transform(M)
seat(.10,4.62,1.65,0,2);seat(1.98,6.55,.80,math.pi*.36,1)
la([(0,0),(.20,0),(.21,.03),(.05,.06),(.035,.30),(.06,.36),(.05,.40),(0,.40)],'lv_wal',(.20,6.05,0),24);la([(0,.40),(.44,.40),(.46,.415),(.45,.435),(0,.435)],'lv_wal',(.20,6.05,0),44)
mb=Mb('ml_pap');n=40
for i in range(n):f=lambda t:((.20+.30*math.cos(t),6.05+.30*math.sin(t),.4365),(150/1024+.146*math.cos(t),1-720/1024+.146*math.sin(t)));q=[((.20,6.05,.4365),(150/1024,1-720/1024)),f(2*math.pi*i/n),f(2*math.pi*(i+1)/n)];pol(mb,[k[0] for k in q],[k[1] for k in q],(0,0,1))
mb.end()
def cup(x,y,z,a=0):la([(0,0),(.055,.002),(.066,.012),(.064,.014),(0,.006)],'kt_porc',(x,y,z),24);la([(0,.008),(.020,.008),(.036,.05),(.034,.05),(.018,.012),(0,.012)],'kt_porc',(x,y,z),20);la([(0,.040),(.031,.040)],'kt_dol',(x,y,z),16);tb([(x+.034*math.cos(a),y+.034*math.sin(a),z+.045),(x+.054*math.cos(a),y+.054*math.sin(a),z+.040),(x+.030*math.cos(a),y+.030*math.sin(a),z+.020)],.0035,'kt_porc',6)
tq=.437;la([(0,0),(.045,0),(.075,.04),(.070,.09),(.035,.115),(.012,.125),(.014,.140),(0,.146)],'kt_porc',(.14,6.12,tq),28);tb([(.205,6.13,tq+.045),(.25,6.14,tq+.07),(.27,6.145,tq+.10)],[.012,.009,.007],'kt_porc',10);tb([(.075,6.11,tq+.09),(.025,6.10,tq+.085),(.030,6.10,tq+.04),(.075,6.11,tq+.03)],.006,'kt_porc',8);cup(.36,5.92,tq,.5);cup(.02,5.90,tq,2.6)
la([(0,0),(.08,.002),(.095,.012),(0,.006)],'kt_porc',(.24,5.84,tq),26);[la([(0,0),(.024,0),(.026,.004),(.022,.009),(0,.010)],'kt_brd',(.24+.04*math.cos(i*1.6),5.84+.04*math.sin(i*1.6),tq+.008+.004*(i%2)),14) for i in range(4)]
sheet(.40,6.24,tq+.001,.21,.30,.5,ap(801,571,1009,869),m='ml_pap')
# ================= komoda s telefónom (ľavá stena)
def drw(ax,p,a0,a1,z0,z1,sg,m='lv_wal',kn=2):
    q=sorted((p,p+sg*.016));bx(*(((a0,q[0],z0),(a1,q[1],z1)) if ax=='x' else ((q[0],a0,z0),(q[1],a1,z1))),m,.006,L=0 if ax=='x' else 1)
    for i in range(kn):c=a0+(a1-a0)*(i+.5)/kn if kn>1 else (a0+a1)/2;nn=V((0,sg,0)) if ax=='x' else V((sg,0,0));o_=(c,p+sg*.016,(z0+z1)/2) if ax=='x' else (p+sg*.016,c,(z0+z1)/2);la([(0,0),(.010,0),(.007,.010),(.014,.020),(.010,.028),(0,.030)],'lv_brs',o_,14,V((0,0,1)).rotation_difference(nn).to_matrix())
ky0,ky1=1.35,2.45;bx((X0+.01,ky0,.10),(X0+.44,ky1,.80),'lv_wal',.006,L=1);bx((X0,ky0-.03,.80),(X0+.47,ky1+.03,.83),'lv_wal',.010,L=1);[bx((X0+.03+x,y,0),(X0+.08+x,y+.05,.10),'lv_wal',.004) for x in(0,.33) for y in(ky0+.02,ky1-.07)];[drw('y',X0+.44,ky0+.03,ky1-.03,.13+i*.222,.335+i*.222,1) for i in range(3)]
px,py,pz=X0+.24,2.05,.83;bx((px-.10,py-.11,pz),(px+.10,py+.11,pz+.05),'kt_blk',.018);bx((px-.07,py-.08,pz+.045),(px+.07,py+.08,pz+.095),'kt_blk',.022) # telefón
la([(0,0),(.052,0),(.054,.006),(.048,.010),(0,.010)],'kt_porc',(px+.075,py,pz+.055),28,Matrix.Rotation(1.05,3,'Y'));[cy(tuple(V((px+.075,py,pz+.055))+Matrix.Rotation(1.05,3,'Y')@V((.036*math.cos(a),.036*math.sin(a),.010))),tuple(V((px+.075,py,pz+.055))+Matrix.Rotation(1.05,3,'Y')@V((.036*math.cos(a),.036*math.sin(a),.0112))),.0068,'kt_blk',10) for a in np.linspace(.6,5.7,10)]
tb([(px-.02,py-.125,pz+.115),(px-.02,py-.09,pz+.140),(px-.02,py,pz+.146),(px-.02,py+.09,pz+.140),(px-.02,py+.125,pz+.115)],[.020,.017,.015,.017,.020],'kt_blk',12);[la([(0,-.018),(.028,-.018),(.031,0),(.024,.014),(0,.016)],'kt_blk',(px-.02,py+s_*.122,pz+.103),18) for s_ in(-1,1)]
la([(0,0),(.055,0),(.06,.02),(.022,.05),(.030,.16),(.012,.20),(.010,.27),(0,.27)],'kt_porc',(px,1.62,pz),24);la([(.055,.42),(.13,.26),(.127,.26),(.053,.415)],'ht_lam',(px,1.62,pz),28);sheet(px+.10,1.86,pz+.001,.10,.20,1.7,ap(641,571,789,869),m='ml_pap')
bx((X0+.02,ky0+.02,1.05),(X0+.05,ky1-.02,1.07),'lv_wal',0) if 0 else None
# ================= vitrína s porcelánom (stena kuchyne, čelom do obývačky)
vx0,vx1,vy=2.05,3.25,KQ+.014;vd=.40;bx((vx0,vy,.08),(vx1,vy+vd,.80),'lv_wal',.006,L=2);bx((vx0-.02,vy,.80),(vx1+.02,vy+vd+.02,.84),'lv_wal',.008,L=0);bx((vx0+.02,vy,.84),(vx0+.06,vy+.30,1.95),'lv_wal',.004,L=2);bx((vx1-.06,vy,.84),(vx1-.02,vy+.30,1.95),'lv_wal',.004,L=2);bx((vx0+.04,vy,.84),(vx1-.04,vy+.015,1.95),'lv_wal',0,L=2);bx((vx0-.02,vy,1.95),(vx1+.02,vy+.34,2.02),'lv_wal',.012,L=0);[bx((vx0+.05,vy+.01,z),(vx1-.05,vy+.28,z+.018),'lv_wal',.002,L=0) for z in(1.18,1.54)]
for i in range(2):a=vx0+.02+i*(vx1-vx0-.04)/2;drw('x',vy+vd,a+.01,a+(vx1-vx0-.04)/2-.01,.12,.56,1,kn=1);drw('x',vy+vd,a+.01,a+(vx1-vx0-.04)/2-.01,.59,.77,1,kn=1)
for z in(.84,1.198,1.558):
    for i in range(5):
        x=vx0+.17+i*.215;k=(i+int(z*10))%4
        if k==0:cup(x,vy+.17,z,U(0,6))
        elif k==1:la([(0,0),(.095,.0),(.102,.012),(.098,.012),(0,.006)],'kt_porc',(x,vy+.05,z+.105),30,Matrix.Rotation(-1.35,3,'X'))
        elif k==2:la([(0,0),(.035,0),(.055,.04),(.03,.10),(.022,.14),(.032,.16),(.028,.16),(0,.12)],('kt_blu','kt_porc','ml_cto')[i%3],(x,vy+.16,z),22)
        else:la([(0,0),(.045,0),(.070,.04),(.064,.08),(.030,.10),(.010,.11),(.012,.124),(0,.13)],'kt_porc',(x,vy+.16,z),24)
# ================= sekretár (pravá stena): zásuvka je samostatný objekt
sy0,sy1=4.45,5.55;sx=X1-.48;bx((sx,sy0,.74),(X1-.01,sy1,.78),'lv_wal',.008,L=1)
for y in(sy0,sy1-.03):bx((sx+.02,y,0),(X1-.02,y+.03,.74),'lv_wal',.004,L=2)
bx((sx+.03,sy0+.03,.56),(sx+.05,sy0+.08,.74),'lv_wal',0);bx((sx+.03,sy1-.08,.56),(sx+.05,sy1-.03,.74),'lv_wal',0);bx((X1-.04,sy0+.03,.40),(X1-.02,sy1-.03,.74),'lv_wal',0);bx((sx+.03,sy0+.03,.55),(X1-.03,sy1-.03,.57),'lv_wal',0)
bx((X1-.30,sy0,.78),(X1-.01,sy0+.025,1.30),'lv_wal',.004,L=2);bx((X1-.30,sy1-.025,.78),(X1-.01,sy1,1.30),'lv_wal',.004,L=2);bx((X1-.31,sy0-.015,1.30),(X1,sy1+.015,1.335),'lv_wal',.008,L=1);bx((X1-.025,sy0,.78),(X1-.012,sy1,1.30),'lv_wal',0,L=2);[bx((X1-.29,sy0+.025,z),(X1-.02,sy1-.025,z+.015),'lv_wal',.002,L=1) for z in(1.03,)];[bx((X1-.29,sy0+k*(sy1-sy0)/4,1.045),(X1-.02,sy0+k*(sy1-sy0)/4+.012,1.30),'lv_wal',0,L=2) for k in(1,2,3)]
c=sy0+.04
while c<sy1-.32:t_=R.choice((.022,.03,.036,.045));h=U(.15,.215);bx((X1-.20,c,.78),(X1-.05,c+t_-.001,.78+h),R.choice(('ml_vel','ml_gren','kt_blu','kt_dol','kt_red')),.003);c+=t_
sheet(sx+.17,sy0+.34,.7815,.30,.30,1.62,ap(321,571,619,869),m='ml_pap');cy((sx+.12,sy0+.60,.786),(sx+.24,sy0+.64,.786),.0045,'kt_blu',8);la([(0,0),(.028,0),(.03,.05),(.027,.05),(.025,.006),(0,.006)],'kt_porc',(X1-.13,sy1-.12,.78),18);[cy((X1-.13,sy1-.12,.80),(X1-.13+U(-.03,.03),sy1-.12+U(-.03,.03),.92),.003,m,6) for m in('kt_yel','kt_red','kt_blu')]
for i,(z,k) in enumerate(((1.05,0),(1.05,1),(1.05,2),(1.05,3))):
    for j in range(3):bx((X1-.27+.01*j,sy0+.04+k*(sy1-sy0)/4+.02,z+j*.012),(X1-.06,sy0+.02+(k+1)*(sy1-sy0)/4-.03,z+j*.012+.010),('kt_porc','kt_crm','kt_porc')[j],.001)
stol(0,0,'lv_wal') if 0 else None
a=len(OB);stol(0,0,'lv_wal');M=Matrix.Translation((sx-.12,5.0,0))@Matrix.Rotation(math.pi/2,4,'Z')
for o in OB[a:]:o.data.transform(M)
# ================= kuchynský stolík, vešiak s palicami, rastliny, svetlá
a=len(OB);stol(0,0,'kt_cre');M=Matrix.Translation((1.42,2.72,0))@Matrix.Rotation(-.3,4,'Z')
for o in OB[a:]:o.data.transform(M)
tb([(X0+.22,.38,0),(X0+.22,.38,1.72)],.020,'lv_wal',12);[tb([(X0+.22,.38,1.60),(X0+.22+.10*math.cos(q),.38+.10*math.sin(q),1.63),(X0+.22+.13*math.cos(q),.38+.13*math.sin(q),1.70)],.009,'lv_wal',8) for q in np.linspace(0,5.2,5)];[tb([(X0+.22,.38,.12),(X0+.22+.20*math.cos(q),.38+.20*math.sin(q),.012)],.014,'lv_wal',8) for q in(.3,2.4,4.5)]
cloth(lambda u,v:((X0+.30+.09*math.cos(u*3.1-.4)*(1+.7*v)+.015*math.sin(u*30),.42+.20*(u-.5)*(1+.8*v),1.60-v*.95),(u*.7,-v)),'ml_gren',26,10)
la([(0,0),(.11,0),(.13,.02),(.12,.44),(.105,.44),(.10,.03),(0,.03)],'lv_brs',(X0+.62,.24,0),22) # stojan: palice
for q,m in((.3,'lv_wal'),(1.9,'kt_blk'),(4.0,'lv_wal')):x,y=X0+.62+.04*math.cos(q),.24+.04*math.sin(q);X,Y=X0+.62+.10*math.cos(q),.24+.10*math.sin(q);tb([(x,y,.04),(X,Y,.80),(X+.02*math.cos(q),Y+.02*math.sin(q),.86),(X+.07*math.cos(q),Y+.07*math.sin(q),.88),(X+.10*math.cos(q),Y+.10*math.sin(q),.84)],.0105,m,8)
mb=Mb('ml_pap') if 0 else None;bx((FD[0]-.02,.10,0),(FD[1]+.02,.72,.014),'kt_dol',.004)
imp('plant.floor-02',(3.72,8.05,0),.4,(.85,.85,.85),.55);imp('plant.table',(3.0,8.51,.85),.6,(.9,.9,.9));imp('plant.table',(-.25,-.02,.85),1.6,(.8,.8,.8));imp('decor.books',(3.85,6.75,0),1.5,(.8,.8,.8),.2) if 0 else None
bx((3.62,6.45,0),(4.12,7.15,.55),'lv_wal',.008,L=1);bx((3.58,6.40,.55),(4.15,7.20,.58),'lv_wal',.010,L=1);bx((3.66,6.55,.58),(4.05,7.05,.93),'lv_wal',.02,L=1);labx(6.60,6.88,.63,.88,3.655,ap(3,323,20,340),sg=-1) if 0 else None;bx((3.654,6.60,.63),(3.662,6.90,.88),'ml_gren',.004);[la([(0,0),(.018,0),(.016,.014),(0,.014)],'lv_brs',(3.66,6.97,z),14,Matrix.Rotation(-math.pi/2,3,'Y')) for z in(.68,.78)] # rádio
LP=[(-1.9,2.3),(.2,6.0),(2.55,1.75)]
for x,y in LP:
    la([(0,H),(.055,H),(.060,H-.010),(.040,H-.028),(.010,H-.034)][::-1],'lv_brs',(x,y,0),18);cy((x,y,2.22),(x,y,H-.03),.007,'lv_brs',8)
    la([(.035,2.23),(.10,2.19),(.17,2.09),(.19,2.02),(.186,2.02),(.166,2.085),(.098,2.182),(.033,2.222)],'ht_lam',(x,y,0),30);la([(0,-.04),(.03,-.026),(.036,0),(.022,.04),(0,.05)],'ht_lam',(x,y,2.10),16)
swi('x',Y0,FD[1]+.24,1.25,1)
# ================= pohyblivé časti
stat=list(OB);OB.clear()
def ddoor():
    L=FD[1]-FD[0]-.012;bx((0,-.045,.008),(L,0,2.092),'kt_dor' if 0 else 'ml_gd',.004)
    for z0,z1 in((.22,.92),(1.06,1.92)):
        for a,b in((.12,L/2-.04),(L/2+.04,L-.12)):
            for y in(.0005,-.0455):s_=sorted((y,y+(.010 if y>0 else -.010)));[bx((c0,s_[0],e0),(c1,s_[1],e1),'ml_gd',.003) for c0,c1,e0,e1 in((a,b,z0,z0+.03),(a,b,z1-.03,z1),(a,a+.03,z0,z1),(b-.03,b,z0,z1))]
    la([(0,0),(.028,0),(.026,.008),(.012,.012),(.012,.030),(.026,.040),(.030,.054),(.020,.066),(0,.068)],'lv_brs',(L-.07,0,1.0),20,Matrix.Rotation(-math.pi/2,3,'X'));la([(0,0),(.028,0),(.026,.008),(.012,.012),(.012,.030),(.026,.040),(.030,.054),(.020,.066),(0,.068)],'lv_brs',(L-.07,-.045,1.0),20,Matrix.Rotation(math.pi/2,3,'X'))
MM('ml_gd','kt_cre',(1.2,1.2),'6f8a68',r=.5,nr='kt_pnt_n');ddoor();dr=list(OB);OB.clear()
# zásuvka: začiatok = predná plocha, vysúva sa do -x
w=sy1-sy0-.17;bx((0,-w/2,.585),(.018,w/2,.728),'lv_wal',.005,L=1);[bx((.018,s_*w/2-(.010 if s_>0 else 0),.590),(.36,s_*w/2+(0 if s_>0 else .010),.70),'lv_wak' if 0 else 'lv_wal',0) for s_ in(-1,1)];bx((.35,-w/2,.590),(.36,w/2,.70),'lv_wal',0);bx((.018,-w/2+.01,.590),(.35,w/2-.01,.596),'lv_wal',0)
[la([(0,0),(.010,0),(.007,.010),(.014,.020),(.010,.028),(0,.030)],'lv_brs',(0,y,.655),14,Matrix.Rotation(-math.pi/2,3,'Y')) for y in(-.26,.26)];la([(0,0),(.012,0),(.012,.002),(0,.002)],'lv_brs',(0,0,.69),14,Matrix.Rotation(-math.pi/2,3,'Y'));bx((.05,-.30,.597),(.25,-.12,.604),'kt_porc',.001);bx((.08,.10,.597),(.30,.32,.625),'ml_vel',.004)
dz_=list(OB)
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;o.name=o.data.name=n;return o
o=join(stat,'mil');od=join(dr,'mild');oz=join(dz_,'milz')
for x in list(bpy.data.objects):
    if x not in(o,od,oz):bpy.data.objects.remove(x)
_v=open('/home/claude/g/vest.py').read();exec(_v[_v.index("def lm(o,mar):"):_v.index("if 'nolm'")].replace("dict(ht_flr=1.6,ht_wpp=1.2,","dict(lv_floor=1.5,ml_tile=1.4,ml_wpp=1.15,kt_pls=1.1,ml_vel=.75,lv_brs=.45,"))
if 'nolm' not in sys.argv:lm(o,.0004)
import collections;ct=collections.Counter()
for p in o.data.polygons:ct[o.data.materials[p.material_index].name]+=len(p.vertices)-2
print('TRI',sum(ct.values()),ct.most_common(14));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/mil.blend');print('OK')
