# nová jedáleň 'cafn' v štýle Edwardovho domu (rozmery a kolízie ako c2K) + 'prox' na svetlo jedla; jedlá sú v cafood.py
import json as _j
_c=open('/home/claude/g/chod.py').read();exec(_c[:_c.index("corridor(0);SO=")]);R=random.Random(77);U=R.uniform
_f("def jar(","for y,r,h,m in((-15.17")
def apple(c,m,r=.037):la([(0,.008),(.010,0),(.024,.004),(.035,.022),(.037,.040),(.030,.060),(.016,.068),(.006,.064),(0,.056)],m,(c[0],c[1],c[2]),16);tb([(c[0],c[1],c[2]+.058),(c[0]+.004,c[1],c[2]+.080)],.0016,'kt_dol',5)
MM('ch_flr','kt_flr',(2.1,2.1),r=1,rt='kt_flr_r') if 'ch_flr' not in MAT else None
MM('cf_sgn','cf_sgn',(1,1),r=.6,nr=0,dbl=True)
for n,c,r in(('cf_stl','a2a4a4',.25),('cf_stk','8a8c8c',.35),('cf_ta','2f6b60',.38),('cf_tb','9a4a26',.38),('cf_tc','34506a',.38),('cf_por','e6e0d0',.16),('cf_cop','9a4f2a',.28)):mt(n,s(c),r)
X0,X1,Y0,Y1,H=30.2,50.,-10.,9.,4.2;KH=1.16;sp_=lambda a,b,c,d:(a/2048,1-d/2048,c/2048,1-b/2048)
SW=[(32.+i*3.6,34.8+i*3.6,.8,3.3) for i in range(5)];EW=[(-8.6+i*3.6,-5.8+i*3.6,.8,3.3) for i in range(3)]
TBX=[(32.6+i*4.3,-7.6+j*3.6) for i in range(4) for j in range(3)]
# ---------------- obal
hq(X0,X1,Y0,Y1,0,'ch_flr');F1([(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],'kt_cei')
wall('y',X0,Y0,Y1,0,H,'kt_pls',1,[(-1.,1.,0,2.3)]);wall('y',X1,Y0,Y1,0,H,'kt_pls',-1,EW);wall('x',Y0,X0,X1,0,H,'kt_pls',1,SW);wall('x',Y1,X0,X1,2.0,H,'kt_pls',-1);wall('x',Y1,X0,X1,0,2.0,'kt_til',-1)
bx((X0,Y1-.03,2.0),(X1,Y1,2.07),'lv_wal',.008,L=0);bx((X0,Y1-.02,0),(X1,Y1,.12),'lv_wak',.004,L=0)
for x in(36.25,40.55,44.85):bx((x-.12,Y0,H-.22),(x+.12,Y1,H),'lv_wal',.016,L=1)
for x in(X0+.08,X1-.08):bx((x-.08,Y0,H-.20),(x+.08,Y1,H),'lv_wal',.014,L=1)
for y in(3.15,):bx((X0,y-.14,H-.30),(X1,y+.14,H-.02),'lv_wal',.016,L=0)
corner('x',Y0,1,X0,X1,H);corner('x',Y1,-1,X0,X1,H)
cas('y',X0,(-1.,1.),2.3,1,'lv_wal',.095);wain('y',X0,1,Y0,-1.095);wain('y',X0,1,1.095,6.0);wain('x',Y0,1,X0,X1,z1=.78);wain('y',X1,-1,Y0,6.0,z1=.78)
def win(ax,p,sg,a,b,z0,z1,rd=True): # okno: ax='x' stena y=p, ax='y' stena x=p; sg = smer do miestnosti
    Q=(lambda u,d,z:(u,p+sg*d,z)) if ax=='x' else(lambda u,d,z:(p+sg*d,u,z));L0,L1=(0,2) if ax=='x' else(1,2)
    def b_(u0,d0,q0,u1,d1,q1,m,bv,L):bx(Q(u0,d0,q0),Q(u1,d1,q1),m,bv,L=L)
    rev(ax,(a,b),*( (p,p-sg*.30) ),z1,'kt_cre',z0)
    b_(a-.10,0,z0-.02,a,.03,z1+.10,'lv_wal',.006,2);b_(b,0,z0-.02,b+.10,.03,z1+.10,'lv_wal',.006,2);b_(a,0,z1,b,.03,z1+.10,'lv_wal',.006,L0);b_(a-.15,-.27,z0-.04,b+.15,.10,z0,'lv_wal',.010,L0)
    f=lambda u0,u1,q0,q1,d=0:b_(u0,-.255+d,q0,u1,-.205+d,q1,'kt_cre',.004,2 if u1-u0<.2 else L0);w=(b-a)/4
    f(a,a+.06,z0,z1);f(b-.06,b,z0,z1);f(a+.06,b-.06,z0,z0+.07);f(a+.06,b-.06,z1-.06,z1);[f(a+i*w-.028,a+i*w+.028,z0+.07,z1-.06,.002) for i in(1,2,3)];f(a+.06,b-.06,2.42,2.48,.004)
    zr=z1+.17;cy(Q(a-.30,.11,zr),Q(b+.30,.11,zr),.015,'kt_brs',10);[la([(0,-.024),(.020,-.014),(.028,0),(.020,.014),(0,.024)],'kt_brs',Q(u,.11,zr),12) for u in(a-.30,b+.30)]
    for s2,u0 in((1,a-.26),(-1,b+.26)):
        ph=U(0,6);wd=.46
        def cu(u,v,ph=ph,s2=s2,u0=u0):z=zr-.005-v*(zr-.16 if not rd else zr-.70);pin=1-.44*math.exp(-((z-1.45)/.5)**2);return Q(u0+s2*u*wd*pin,.11+.036*math.sin(u*33+ph)*(.55+.45*v)+.012*math.sin(u*13+v*5+ph),z+.006*math.sin(u*33)),(u*1.3,-v*2.9)
        fl=(s2>0)==((sg>0)==(ax=='x'));cloth((lambda u,v,cu=cu:cu(u,v)) if fl else(lambda u,v,cu=cu:cu(1-u,v)),'lv_curt',40,14);tb([Q(u0-s2*.01,.03,1.46),Q(u0+s2*wd*.32,.165,1.44),Q(u0+s2*wd*.62,.03,1.46)],.013,'ht_c3',7)
    if rd and ax=='x':rad(a+.4,b-.4,p+sg*.012,22)
for q in SW:win('x',Y0,1,*q)
for q in EW:win('y',X1,-1,*q,rd=False)
# ---------------- stoly a lavice
def turned(x,y,z0,z1,r=.036,m='lv_wal'):h=z1-z0;la([(r*.8,0),(r*1.1,.02*h),(r*.8,.06*h),(r*.7,.12*h),(r*1.2,.22*h),(r*1.35,.34*h),(r*.8,.52*h),(r*.95,.58*h),(r*.75,.62*h),(r*1.2,.70*h),(r*1.2,h)],m,(x,y,z0),14)
for k,(x,y) in enumerate(TBX):
    for j in range(5):bx((x+.0,y-.45+j*.18,.709),(x+3.,y-.45+j*.18+.1785,.745),'tr_oak',.0045,L=1)
    bx((x+.10,y-.38,.62),(x+2.90,y-.355,.709),'lv_wal',.004,L=0);bx((x+.10,y+.355,.62),(x+2.90,y+.38,.709),'lv_wal',.004,L=0)
    for a in(.16,2.84):
        bx((x+a-.03,y-.368,.624),(x+a+.03,y+.368,.706),'lv_wal',.004,L=1);[turned(x+a,y+q*.33,0,.62) for q in(1,-1)];bx((x+a-.022,y-.31,.17),(x+a+.022,y+.31,.215),'lv_wal',.006,L=1)
    bx((x+.16,y-.022,.172),(x+2.84,y+.022,.212),'lv_wal',.006,L=0)
    for sg in(1,-1):
        c=y+sg*.80
        for j in range(2):bx((x,c-.15+j*.151,.408),(x+3.,c-.15+j*.151+.149,.440),'tr_oak',.006,L=1)
        for a in(.35,2.65):
            bx((x+a-.025,c-.12,.365),(x+a+.025,c+.12,.408),'lv_wal',.005,L=1)
            for q in(1,-1):tb([(x+a,c+q*.11,.37),(x+a,c+q*.125,.20),(x+a,c+q*.15,.012)],[.020,.017,.020],'lv_wal',8)
        bx((x+.35,c-.015,.20),(x+2.65,c+.015,.235),'lv_wal',.005,L=0)
    # soľ, korenie, servítky, kečup
    t=x+1.10+(k%3)*.42
    la([(0,0),(.022,0),(.020,.045),(.017,.060),(0,.060)],'cf_por',(t,y-.03,.745),14);la([(0,.060),(.0175,.060),(.017,.070),(.008,.078),(0,.079)],'cf_stl',(t,y-.03,.745),14)
    la([(0,0),(.022,0),(.020,.045),(.017,.060),(0,.060)],'kt_dim',(t+.055,y-.015,.745),14);la([(0,.060),(.0175,.060),(.017,.070),(.008,.078),(0,.079)],'cf_stl',(t+.055,y-.015,.745),14)
    la([(0,0),(.030,0),(.032,.01),(.032,.105),(.022,.130),(.010,.140),(.006,.175),(0,.176)],'kt_red' if k%2 else 'kt_yel',(t-.085,y+.02,.745),16)
    bx((t+.11,y-.045,.745),(t+.20,y+.045,.755),'lv_wak',.002);[bx((t+.112,y+q,.755),(t+.198,y+q+.006,.845),'lv_wak',.002) for q in(-.045,.039)];bx((t+.118,y-.036,.756),(t+.192,y+.036,.862),'kt_crm',.004)
for j in range(3):
    for i in range(4):lamp(34.1+4.3*i,-7.6+3.6*j,H,.19,1.05)
for x in(33.,38.4,42.7,47.6):lamp(x,4.45 if 0 else 2.55,H-.28,.17,.75)
# ---------------- výdajný pult
A,B_=34.,46.
bx((A,6.02,.10),(B_,6.80,.86),'kt_pnt',0);bx((A+.02,6.06,0),(B_-.02,6.76,.10),'lv_wak',0);n=100
for i in range(n):
    a=A+(B_-A)*i/n;b=A+(B_-A)*(i+1)/n;mb=Mb('kt_pnt');P=lambda u,d,z:(u,6.02-d,z)
    for u0,d0,u1,d1 in((a,.002,a+.007,.014),(a+.007,.014,b-.007,.014),(b-.007,.014,b,.002)):pol(mb,[P(u0,d0,.12),P(u1,d1,.12),P(u1,d1,.84),P(u0,d0,.84)],[(u0/1.1,.1),(u1/1.1,.1),(u1/1.1,.75),(u0/1.1,.75)],(0,-1,0))
    mb.end()
for i in range(9):x=A+(B_-A)*i/8;x=min(max(x,A+.05),B_-.05);bx((x-.05,5.965,.02),(x+.05,6.03,.86),'lv_wal',.008,L=2)
bx((A-.012,5.957,.018),(B_+.012,6.03,.14),'lv_wal',.008,L=0);bx((A-.012,5.957,.78),(B_+.012,6.03,.868),'lv_wal',.008,L=0)
for x in(A-.005,B_-.03):bx((x,5.99,0),(x+.035,6.82,.87),'lv_wal',.006,L=2)
ZT=.922;PX=[34.45+i*1.45 for i in range(8)]
bx((A-.06,5.90,.87),(B_+.06,6.072,ZT),'cf_stl',.010,L=0);bx((A-.06,6.668,.87),(B_+.06,6.92,ZT),'cf_stl',.010,L=0);e=[A-.06]+[q for x in PX for q in(x-.002,x+1.122)]+[B_+.06]
for a,b in zip(e[::2],e[1::2]):bx((a,6.06,.87),(b,6.68,ZT-.0005),'cf_stl',.0,L=1)
for y in(5.56,5.66,5.76):cy((A-.04,y,.80),(B_+.04,y,.80),.014,'kt_brs',10)
for i in range(7):x=A+.12+i*(B_-A-.24)/6;tb([(x,5.53,.782),(x,5.78,.782),(x,5.93,.74),(x,5.99,.64)],.013,'kt_brs',8)
NP=8 # sklo proti dychu
for i in range(NP):x=A+.05+i*(B_-A-.1)/(NP-1);tb([(x,5.985,ZT),(x,5.985,1.14),(x,6.03,1.30),(x,6.14,1.50)],.013,'kt_brs',8);la([(0,0),(.030,0),(.026,.012),(.014,.018),(0,.018)],'kt_brs',(x,5.985,ZT),14)
F1([(A,5.80,1.10),(B_,5.80,1.10),(B_,6.02,1.49),(A,6.02,1.49)],'glass');cy((A,5.80,1.10),(B_,5.80,1.10),.008,'kt_brs',8);bx((A-.02,5.99,1.49),(B_+.02,6.22,1.52),'tr_oak',.007,L=1)
for i in range(10): # na poličke: poháre, tanieriky
    x=A+.5+i*1.2;k=i%3
    if k==0:[la([(0,0),(.055,0),(.085,.012),(.084,.016),(0,.006)],'cf_por',(x,6.105,1.52+j*.008),20) for j in range(6)]
    elif k==1:[la([(.023,0),(.032,.08),(.030,.08),(.0,.01)],'cf_por',(x+q*.07,6.105,1.52),16) for q in(-1,0,1)]
    else:la([(0,0),(.035,0),(.05,.05),(.045,.10),(.03,.13),(.032,.14),(0,.14)],'kt_brs',(x,6.105,1.52),16)
cy((A+.3,6.37,2.50),(B_-.3,6.37,2.50),.016,'kt_brs',10);[cy((x,6.37,2.50),(x,6.37,H),.010,'kt_brs',8) for x in(A+.5,40.,B_-.5)];HL=[]
for x in PX[:6]:x+=.56;cy((x,6.37,2.10),(x,6.37,2.50),.006,'kt_blk',6);la([(.018,.15),(.030,.14),(.055,.10),(.115,.02),(.125,0),(.120,0),(.108,.02),(.05,.09),(.02,.13)],'cf_cop',(x,6.37,1.98),26);la([(.002,-.02),(.028,-.008),(.034,.02),(.02,.05),(0,.06)],'ht_lam',(x,6.37,1.99),14);HL.append((x,6.37,1.94))
for i in range(3): # tabule s ponukou
    x=34.9+i*3.5;a=6.02;bx((x-.06,a,2.56),(x+3.06,a+.05,3.37),'lv_wak',.004);lab(x+.01,x+2.99,2.632,3.30,a-.004,sp_(3,i*304+3,1337,i*304+297),'cf_sgn',-1);FR_(x,x+3.,2.62,3.31,a,-1,'lv_wal',.06,.035)
    for q in(.35,2.65):cy((x+q,a+.025,3.37),(x+q,a+.025,H),.007,'kt_brs',6)
# ---------------- kuchyňa
def cab(x0,x1): # skrinky pod doskou
    bx((x0,8.33,.10),(x1,9.,.88),'kt_cre',0);bx((x0,8.38,0),(x1,8.9,.10),'lv_wak',0);n=max(1,round((x1-x0)/.62));w=(x1-x0)/n
    for i in range(n):
        a,b=x0+i*w+.012,x0+(i+1)*w-.012;bx((a,8.308,.12),(b,8.332,.66),'kt_cre',.004);bx((a+.07,8.300,.19),(b-.07,8.312,.59),'kt_pnt',.006);bx((a,8.308,.68),(b,8.332,.86),'kt_cre',.004);la([(0,0),(.008,0),(.007,.012),(.015,.022),(.012,.032),(0,.034)],'kt_brs',((a+b)/2,8.308,.77),12,Matrix.Rotation(math.pi/2,3,'X'));la([(0,0),(.008,0),(.007,.012),(.015,.022),(.012,.032),(0,.034)],'kt_brs',(b-.045 if i%2==0 else a+.045,8.308,.56),12,Matrix.Rotation(math.pi/2,3,'X'))
cab(34.,36.75);cab(38.95,40.35);cab(42.15,46.)
for a,b in((34.,36.76),(38.94,40.36),(42.14,46.02)):bx((a,8.27,.88),(b,9.,.925),'tr_oak',.008,L=1)
# sporák
bx((36.78,8.30,.06),(38.92,9.,.92),'kt_enm',.014);bx((36.80,8.34,0),(38.90,8.95,.06),'kt_dim',0);bx((36.76,8.27,.905),(38.94,9.,.932),'kt_irn',.006)
for i in(0,1):
    a=36.86+i*1.03;bx((a,8.282,.14),(a+.95,8.31,.68),'kt_enm',.012);bx((a+.14,8.276,.26),(a+.81,8.286,.52),'kt_gls',.004);cy((a+.10,8.245,.615),(a+.85,8.245,.615),.012,'kt_brs',10);[cy((a+q,8.245,.615),(a+q,8.285,.615),.008,'kt_brs',8) for q in(.14,.81)]
    for j in range(4):la([(0,0),(.026,0),(.024,.018),(.010,.022),(.009,.034),(0,.034)],'kt_blk',(a+.16+j*.21,8.300,.79),14,Matrix.Rotation(math.pi/2,3,'X'))
POTS=[]
def pot(x,y,z,r,h,m='cf_stl',fill='cf_sg',st=1):
    la([(0,0),(r*.96,0),(r,.012),(r,h-.008),(r*1.035,h),(r*.965,h),(r*.95,h*.70)],m,(x,y,z),30)
    for q in(1,-1):tb([(x+q*r*.98,y-.045,z+h*.78),(x+q*(r+.045),y-.035,z+h*.79),(x+q*(r+.045),y+.035,z+h*.79),(x+q*r*.98,y+.045,z+h*.78)],.008,'kt_brs',7)
    mb=Mb('cf_fg');n=26;c_=((fill%4+.5)/4,1-(fill//4+.5)/4)
    for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda t:((x+r*.96*math.cos(t),y+r*.96*math.sin(t),z+h*.74),(c_[0]+.112*math.cos(t),c_[1]+.112*math.sin(t)));q=[((x,y,z+h*.745),c_),f(a),f(b)];pol(mb,[k[0] for k in q],[k[1] for k in q],(0,0,1))
    mb.end();POTS.append((x,y,z+h*.78,r))
mt('cf_fg',(1,1,1),.17,tex='cf_fd.jpg',nrm='cf_fd_n.jpg')
pot(37.16,8.64,.932,.20,.30,'cf_stl',8);pot(37.68,8.66,.932,.17,.23,'cf_cop',7);pot(38.16,8.64,.932,.20,.34,'kt_enm',8);pot(38.62,8.64,.932,.16,.16,'kt_irn',12)
for x,y,z,a in((37.20,8.60,1.16,.3),(38.20,8.62,1.19,-.4)):tb([(x,y,z-.1),(x+.10*math.cos(a),y-.08,z+.16),(x+.14*math.cos(a),y-.12,z+.27)],.009,'tr_oak',7)
# digestor
mb=Mb('cf_stk');z0,z1=2.36,3.10;q0=[(36.55,8.02),(39.15,8.02),(39.15,9.),(36.55,9.)];q1=[(37.35,8.45),(38.35,8.45),(38.35,9.),(37.35,9.)]
for i,nn in((0,(0,-1,.4)),(1,(1,0,.3)),(3,(-1,0,.3))):j=(i+1)%4;pol(mb,[(*q0[i],z0),(*q0[j],z0),(*q1[j],z1),(*q1[i],z1)],None,nn)
mb.end();bx((36.52,7.99,2.24),(39.18,9.,2.37),'cf_stk',.010);bx((36.50,7.975,2.285),(39.20,8.0,2.315),'kt_brs',.004);bx((37.40,8.50,3.10),(38.30,9.,H),'cf_stk',.010);bx((36.6,8.06,2.236),(39.1,8.95,2.242),'kt_dim',0)
cy((36.62,7.95,2.14),(39.08,7.95,2.14),.009,'kt_brs',8);[tb([(x,7.95,2.14),(x,7.97,2.25)],.007,'kt_brs',6) for x in(36.7,37.9,39.0)]
for i,x in enumerate((36.85,37.1,37.35,38.3,38.6,38.85)): # naberačky a panvice na hákoch
    if i%3==2:la([(0,0),(.095,0),(.115,.03),(.110,.03),(.092,.006),(0,.006)],'cf_cop',(x,7.95,1.72),22,Matrix.Rotation(math.pi/2,3,'X'));tb([(x,7.945,1.83),(x,7.945,2.12)],.009,'kt_irn',6)
    else:tb([(x,7.95,2.13),(x,7.95,1.80)],.005,'cf_stl',6);la([(.002,-.03),(.025,-.022),(.038,0),(.036,0),(.02,-.018),(0,-.024)],'cf_stl',(x,7.95,1.79),14)
# chladnička
bx((40.42,8.24,.10),(42.08,9.,2.06),'kt_enm',.050);bx((40.50,8.30,0),(42.0,8.95,.10),'kt_dim',0)
for a,b in((40.45,41.24),(41.26,42.05)):bx((a,8.20,.16),(b,8.26,2.0),'kt_enm',.026)
for x in(41.17,41.33):tb([(x,8.20,1.0),(x,8.155,1.01),(x,8.155,1.34),(x,8.20,1.35)],.012,'kt_brs',8)
bx((40.66,8.192,1.66),(41.02,8.204,1.74),'kt_brs',.003);lab(41.50,41.86,1.20,1.70,8.196,sp_(1353+348+1,481,2039,951),'cf_sgn',-1)
for q,w in((41.52,1.71),(41.84,1.71)):la([(0,0),(.010,0),(.010,.006),(0,.008)],'kt_red',(q,8.196,w-.02),10,Matrix.Rotation(math.pi/2,3,'X'))
# police s riadom
for z in(1.42,1.82):
    bx((42.4,8.66,z),(45.9,9.,z+.032),'tr_oak',.005,L=1)
    for x in(42.7,44.15,45.6):tb([(x,8.99,z-.20),(x,8.80,z-.07),(x,8.69,z-.004)],.010,'kt_brs',6)
for i in range(7):
    x=42.62+i*.48
    for j in range(8 if i%2 else 5):la([(0,0),(.06,0),(.115,.014),(.113,.018),(0,.006)],'cf_por',(x,8.83,1.452+j*.0105),24)
    if i%3==0:jar(x,8.84,1.852,.06,.17,'kt_jar')
    elif i%3==1:[la([(0,0),(.045,0),(.082,.045),(.079,.045),(0,.01)],'cf_por' if i<5 else 'kt_enm',(x,8.83,1.852+j*.016),20) for j in range(4)]
    else:la([(0,0),(.075,0),(.085,.02),(.085,.15),(.06,.17),(.06,.185),(0,.19)],'cf_cop',(x,8.84,1.852),22)
# pracovná doska: chlieb, jablká, doska s nožom, drez
for i in range(4):loaf((34.35+i*.27,8.62+.03*(i%2),.995),.24,.12,.13) if 0 else None
for i in range(4):la([(0,0),(.05,.004),(.075,.03),(.07,.065),(.035,.095),(0,.10)],'kt_brd',(34.30+i*.19,8.66+.05*(i%2),.925),18,Matrix.Diagonal((1,1.5,1)))
bx((35.15,8.45,.925),(35.75,8.82,.948),'lv_wal',.008);bx((35.30,8.52,.950),(35.56,8.545,.953),'cf_stl',0);bx((35.56,8.515,.948),(35.68,8.55,.965),'kt_blk',.004)
for i in range(4):la([(.0,0),(.021,0),(.023,.004),(.021,.008),(0,.008)],'kt_apl',(35.30+i*.055,8.68+.01*(i%2),.948),14)
la([(0,0),(.08,0),(.16,.07),(.17,.10),(.163,.10),(.15,.07),(.07,.012),(0,.012)],'tr_oak',(36.25,8.62,.925),26);[apple((36.25+.085*math.cos(a),8.62+.085*math.sin(a),1.005 if a<6.5 else 1.06),'kt_apl' if i%3 else 'kt_grn') for i,a in enumerate((0,1.05,2.1,3.15,4.2,5.25))]
bx((39.2,8.42,.915),(40.1,8.88,.930),'cf_stl',.006);bx((39.26,8.48,.928),(40.04,8.82,.932),'cf_stk',0);tb([(39.65,8.92,.925),(39.65,8.92,1.18),(39.65,8.88,1.25),(39.65,8.76,1.25),(39.65,8.73,1.20)],.013,'kt_brs',10);[la([(0,0),(.012,0),(.012,.05),(.028,.055),(.028,.07),(0,.075)],'kt_brs',(39.65+q*.12,8.92,.925),12) for q in(1,-1)]
la([(0,0),(.055,0),(.055,.17),(.015,.19),(.015,.23),(0,.23)],'kt_grn',(39.15,8.9,.925),14)
for i in range(3):la([(0,0),(.10,0),(.14,.10),(.135,.10),(.09,.01),(0,.01)],('kt_enm','cf_cop','cf_por')[i],(43.1+i*.42,8.62,.925),24)
la([(0,0),(.11,0),(.125,.03),(.125,.25),(.10,.30),(.05,.32),(.05,.335),(0,.34)],'kt_enm',(44.9,8.64,.925),24);tb([(44.78,8.55,1.0),(44.78,8.50,1.0)],.010,'kt_brs',8)
bx((45.25,8.45,.925),(45.85,8.85,.945),'tr_oak',.006);[la([(0,0),(.05,.004),(.075,.03),(.07,.065),(.035,.095),(0,.10)],'kt_brd',(45.38+i*.17,8.64,.945),18) for i in range(3)]
# vozík s podnosmi
bx((32.9,6.9,0),(33.55,7.35,.06),'lv_wak',.006);[bx((32.9+q*.60,6.9+w*.40,.05),(32.95+q*.60,6.95+w*.40,.90),'lv_wal',.006) for q in(0,1) for w in(0,1)];[bx((32.9,6.9,z),(33.55,7.35,z+.03),'tr_oak',.006) for z in(.35,.885)]
for i in range(15):o=R.uniform(-.008,.008);bx((33.01+o,6.975,.917+i*.019),(33.43+o,7.275,.917+i*.019+.014),('cf_ta','cf_tb','cf_tc')[(i*7//5)%3],.005)
for i in range(3):[la([(0,0),(.06,0),(.115,.014),(.113,.018),(0,.006)],'cf_por',(33.06+i*.17,7.12,.38+j*.0105),20) for j in range(7)] if i!=1 else None
# nízke steny pri pulte
for a,b in((33.0,33.94),(46.06,50.)):
    bx((a,6.02,0),(b,6.10,.98),'kt_pnt',0);wain('x',6.02,-1,a,b,z1=.96);bx((a-.02,5.965,.98),(b,6.155,1.02),'tr_oak',.008,L=1)
# ---------------- steny: veľký obraz, plagáty, hodiny, automat, vozík na riad, koše, kvety
def wp(y0,y1,z0,z1,uv,sg=1,x=X0,w=.05,m='lv_wal'):labx(y0,y1,z0,z1,x+sg*.012,uv,'cf_sgn',sg);frx(y0,y1,z0,z1,x,sg,m,w,.032)
wp(-9.2,-3.05,1.48,1.48+6.15*420/1200,sp_(603,1163,1797,1577),w=.10)
wp(4.85,5.65,1.50,2.63,sp_(1353,1,1691,471));wp(3.55,4.35,1.50,2.63,sp_(1353+348,1,2039,471));wp(2.25,3.05,1.50,2.63,sp_(1353+348,481,2039,951));wp(-2.35,-1.6,1.50,2.56,sp_(1353+348,1,2039,471)) if 0 else None
labx(4.98,5.72,1.40,2.43,X1-.012,sp_(1353,481,1691,951),'cf_sgn',-1);frx(4.98,5.72,1.40,2.43,X1,-1,'lv_wal',.045,.03)
RX=Matrix.Rotation(math.pi/2,3,'Y');cl=(X0,0.,2.95);ring(cl,.27,'lv_wal',M=RX);mb=Mb('tr_pap');n=36;C_=(470/1024,1-500/1024);rr=.275
for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda t:((X0+.030,cl[1]+rr*math.sin(t),cl[2]+rr*math.cos(t)),(C_[0]+.1255*math.sin(t),C_[1]+.1255*math.cos(t)));q=[((X0+.030,cl[1],cl[2]),C_),f(a),f(b)];pol(mb,[k[0] for k in q],[k[1] for k in q],(1,0,0))
mb.end()
def hnd(t,L,w,x):b_=Mb('kt_blk');d=(math.sin(t),math.cos(t));p=(d[1],-d[0]);pol(b_,[(x,cl[1]+d[0]*k+p[0]*j,cl[2]+d[1]*k+p[1]*j) for k,j in((-.035,-w),(L,-w*.4),(L,w*.4),(-.035,w))],None,(1,0,0));b_.end()
hnd(.06,.14,.010,X0+.034);hnd(.5,.20,.008,X0+.037)
bx((49.16,2.6,0),(49.98,3.7,1.97),'kt_red',.030);labx(2.645,3.655,.09,1.86,49.155,sp_(4,944,556,1916),'cf_sgn',-1)
for z in(.12,.52,.92,1.32,1.72):bx((49.2,3.87,z),(49.96,4.78,z+.025),'tr_oak',.005,L=1)
[bx((a,b,0),(a+.045,b+.045,1.90),'lv_wal',.006) for a in(49.19,49.925) for b in(3.86,4.745)];bx((49.18,3.85,1.86),(49.97,4.80,1.90),'lv_wal',.008)
for z in(.145,.545,.945,1.345):
    for i in range(3):bx((49.28,4.0+.02*i,z+i*.05),(49.70,4.62+.02*i-.3,z+i*.05+.016),('cf_ta','cf_tb','cf_tc')[i],.005)
    [la([(0,0),(.06,0),(.115,.014),(.113,.018),(0,.006)],'cf_por',(49.5,4.56,z+j*.012),18) for j in range(5)]
for x,y in((31.,-9.4),(31.,4.9),(49.4,5.35)):bin2(x,y)
imp('plant.floor-02',(30.75,1.75,0),.7,(.62,.62,.62),.35);imp('plant.floor-02',(49.45,-9.45,0),2.,(.62,.62,.62),.35)
sign(17,0 if 0 else 47.9,Y1,-1,2.3,.44) if 0 else None
# ================= rozmiestnenie jedla
ML=[];rm=random.Random(8);CRW=[1,2,3,7,10,5]
for k,(x,y) in enumerate(TBX):
    for j in range(6):
        occ=k in CRW and(k*7+j*5)%9 and not(k==5 and j<3)
        if k==11 and j>1:continue
        if not occ and rm.random()>(.22 if k not in CRW else .4):continue
        t=rm.choice(('cf1','cf2','cf3','cf4','cf1','cf2','cf3','cf5')) if occ else rm.choice(('cf0','cf5','cf4'));s_=1 if j%2 else -1;ML.append((t,x+.6+(j>>1)*.95+rm.uniform(-.05,.05),y+s_*.235,.7452,(math.pi if s_>0 else 0)+rm.uniform(-.09,.09)))
PL=[('cp_bur','cp_bur'),('cp_fry','cp_chi'),('cp_spg','cp_spg'),('cp_mbl','cp_mbl'),('cp_stw','cp_stw'),('cp_msh','cp_pea'),('cp_sal','cp_sal'),('cp_jel','cp_pie')]
for i,(a,b) in enumerate(PL):ML.append((a,PX[i]+.28,6.37,ZT-.0035,0));ML.append((b,PX[i]+.84,6.37,ZT-.0035,math.pi if a==b else 0))
NM=len(ML);_j.dump(dict(meals=ML,lamps=LP,heat=HL,pots=POTS),open('/home/claude/g/cafn_m.json','w'));print('jedál',NM)
# ================= spojiť, svetelná mapa
exec(_v[_v.index("def join(L,n)"):_v.index("o=join(OB,'vest')")])
_l=_v[_v.index("def lm(o,mar)"):_v.index("if 'nolm' not in")];_i=_l.index('dict(ht_flr');_e=_l.index(')',_i);_l=_l[:_e]+',**dict(ch_flr=1.25,kt_pls=.85,tr_oak=1.35,kt_til=.9,cf_stl=.8,cf_sgn=1.,lv_wak=.5)'+_l[_e:];_l=_l.replace('kt_cei=1.','kt_cei=.55');exec(_l)
O=join(OB,'cafn')
for x in list(bpy.data.objects):
    if x is not O:bpy.data.objects.remove(x)
if 'nolm' not in sys.argv:lm(O,.0003)
import collections;ct=collections.Counter()
for p in O.data.polygons:ct[O.data.materials[p.material_index].name]+=len(p.vertices)-2
print('TRI',sum(ct.values()),ct.most_common(12))
# štvorčeky na svetlo jedla: 16x16 políčok
me=bpy.data.meshes.new('prox');V_,F_,U_=[],[],[]
for i,(t,x,y,z,a) in enumerate(ML):
    h=.16 if t[1]=='f' else .19;o=len(V_);V_+=[(x-.08,y-.08,z+h),(x+.08,y-.08,z+h),(x+.08,y+.08,z+h),(x-.08,y+.08,z+h)];F_.append((o,o+1,o+2,o+3));c,r=i%16,i//16;U_+=[((c+q)/16,(r+w)/16) for q,w in((0,0),(1,0),(1,1),(0,1))]
me.from_pydata(V_,[],F_);l=me.uv_layers.new(name='LM');l.data.foreach_set('uv',[q for p in U_ for q in p]);P_=bpy.data.objects.new('prox',me);S.collection.objects.link(P_);m=bpy.data.materials.new('prox');m.use_nodes=True;me.materials.append(m)
with bpy.data.libraries.load('/home/claude/g/cafood.blend') as(a,b):b.objects=[n for n in a.objects if n[:2] in('cf','cp')]
for o in b.objects:S.collection.objects.link(o);o.hide_render=True;o.location=(0,0,-50)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/cafn.blend');print('OK')
