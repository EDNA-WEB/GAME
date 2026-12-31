# nová trieda: objekt 'trie' (svetelná mapa); rozmery a miesta lavíc ako scC v sch9.py (posun x0=-15)
import sys
_qs=open('/home/claude/g/kuch.py').read();exec(_qs[:_qs.index("WC=.98")]);R=random.Random(31);U=R.uniform
_f=lambda a,b:exec(_qs[_qs.index(a):_qs.index(b,_qs.index(a))],globals())
_f("def cas(","cas('y',KX[0],KD");_f("def rev(","rev('x',BD");_f("def cloth(","def tow(");_f("def sheet(","sheet(3.62");_f("def swi(","swi('y',KX[0]")
ZO=0.;GG='T'
MM('ke_flr','ke_flr',(1.5,1.5),'9a8672',r=1,nr='ke_flr_n',rt='ke_flr_r');MM('tr_flr','ke_flr',(1.5,1.5),'a08a74',r=1,nr='ke_flr_n',rt='ke_flr_r')
MM('lv_wal','lv_wal',(1.1,1.1),r=.5,rt='lv_wal_r');MM('lv_wak','lv_wal',(1.1,1.1),'b9a694',.5,'lv_wal_n',rt='lv_wal_r');MM('tr_oak','kt_wop',(.9,.9),'c99a66',.45,'kt_wop_n');MM('tr_crk','tr_crk',(.5,.5),r=.95,nr=0)
MM('tr_brd','tr_brd',(1,1),r=.8,nr=0);MM('tr_pap','tr_pap',(1,1),r=.8,nr=0,dbl=True);MM('lv_curt','lv_curt',(.9,.9),r=.95,nr='lv_lin_n',dbl=True)
for n,c,r in(('ht_sol','1c1a18',.8),('ht_swh','d9d6cc',.55),('ht_blu','2f5fa0',.5),('ht_rad','c9c2ae',.45),('ht_lam','f2e6cc',.6),('ht_lt3','8e1f2a',.25),('tr_chk','ece8dc',.95),('tr_gre','3f6a3a',.6)):mt(n,s(c),r)
for n,c in(('ht_c1','2b3340'),('ht_c2','b8862e'),('ht_c3','7a2f2c'),('ht_c4','4b5238'),('ht_c5','8a7358')):MM(n,'k_lin',(.32,.32),c,.95,'k_lin_n',dbl=True)
X0,X1,Y0,Y1,H=-15.,-6.,-9.4,-2.4,3.2;WI=[(X0+.6+i*2.75,X0+.6+i*2.75+2.3) for i in range(3)];WZ=(.95,2.75);DO_=(X0+.7,X0+1.65);PH=1.16
ap=lambda a,b,c,d:(a/1024,1-d/1024,c/1024,1-b/1024)
def lab(x0,x1,z0,z1,y,uv,m='tr_pap',sg=1): # kolmo na y
    a=(x1,x0) if sg>0 else (x0,x1);q=[(a[0],y,z0),(a[1],y,z0),(a[1],y,z1),(a[0],y,z1)];mb=Mb(m);pol(mb,q,[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(0,sg,0));mb.end()
def labx(y0,y1,z0,z1,x,uv,m='tr_pap',sg=1): # kolmo na x (pohľad proti normále: vľavo je pri sg>0 menšie y)
    a=(y0,y1) if sg>0 else (y1,y0);q=[(x,a[0],z0),(x,a[1],z0),(x,a[1],z1),(x,a[0],z1)];mb=Mb(m);pol(mb,q,[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(sg,0,0));mb.end()
# ================= obal
hq(X0,X1,Y0,Y1,0,'tr_flr');F1([(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],'kt_cei')
opw=[(a,b,*WZ) for a,b in WI];opd=[(*DO_,0,2.15)]
wall('x',Y0,X0,X1,PH,H,'kt_pls',1,opw);wall('x',Y1,X0,X1,PH,H,'kt_pls',-1,opd);wall('y',X0,Y0,Y1,PH,H,'kt_pls',1);wall('y',X1,Y0,Y1,PH,H,'kt_pls',-1)
def wain(ax,p,sg,a,b,z1=PH,bw=.118): # zvislé natreté dosky so škárami, sokel a lišta
    bb=lambda c0,c1,z0,z_,d0,d1,m,L=None,bv=.003:bx(*(((c0,min(p+sg*d0,p+sg*d1),z0),(c1,max(p+sg*d0,p+sg*d1),z_)) if ax=='x' else ((min(p+sg*d0,p+sg*d1),c0,z0),(max(p+sg*d0,p+sg*d1),c1,z_))),m,bv,L=L)
    h=0 if ax=='x' else 1;n=max(1,round((b-a)/bw));w=(b-a)/n;N_=V((0,sg,0)) if ax=='x' else V((sg,0,0));P_=(lambda u,z,d:(u,p+sg*d,z)) if ax=='x' else (lambda u,z,d:(p+sg*d,u,z));m=Mb('kt_pnt');zt=z1-.05
    of=R.random()
    for i in range(n):
        x,X=a+i*w,a+(i+1)*w;g=.007
        for (u0,d0,u1,d1) in((x,.004,x+g,.016),(x+g,.016,X-g,.016),(X-g,.016,X,.004)):pol(m,[P_(u0,.13,d0),P_(u1,.13,d1),P_(u1,zt,d1),P_(u0,zt,d0)],[(u0/1.1+of,.13/1.1),(u1/1.1+of,.13/1.1),(u1/1.1+of,zt/1.1),(u0/1.1+of,zt/1.1)],N_)
    m.end();bb(a,b,0,.14,.002,.028,'lv_wal',h,.005);bb(a,b,z1-.075,z1-.02,.002,.024,'lv_wal',h);bb(a,b,z1-.02,z1+.012,0,.050,'lv_wal',h,.007)
wain('y',X0,1,Y0,Y1);wain('y',X1,-1,Y0,Y1);wain('x',Y1,-1,X0,DO_[0]-.095);wain('x',Y1,-1,DO_[1]+.095,X1);wain('x',Y0,1,X0,X1,z1=.93)
for a,b in((X0,WI[0][0]-.09),(WI[0][1]+.09,WI[1][0]-.09),(WI[1][1]+.09,WI[2][0]-.09),(WI[2][1]+.09,X1)):wall('x',Y0,a,b,.90,PH,'kt_pls',1)
cas('x',Y1,DO_,2.15,-1,'lv_wal',.095);rev('x',DO_,Y1,Y1+.12,2.15,'lv_wal')
for a,b in(((X0,Y0),(X1,Y0+.05)),((X0,Y1-.05),(X1,Y1)),((X0,Y0+.05),(X0+.05,Y1-.05)),((X1-.05,Y0+.05),(X1,Y1-.05))):bx((*a,H-.075),(*b,H),'lv_wal',.014)
for y in(-7.05,-4.70):bx((X0,y-.10,H-.15),(X1,y+.10,H),'lv_wal',.012,L=0) # trámy
# ================= okná: ostenie, krížové rámy, parapet, radiátor, závesy
def rad(x0,x1,y,n):
    st=(x1-x0)/(n-1)
    for i in range(n):
        x=x0+i*st
        for d in(.052,.095):cy((x,y+d,.15),(x,y+d,.72),.0135,'ht_rad',7)
        for z in(.145,.722):tb([(x,y+.036,z),(x,y+.074,z+(.018 if z>.4 else -.014)),(x,y+.112,z)],.0215,'ht_rad',7)
    for z in(.165,.700):cy((x0-.03,y+.074,z),(x1+.05,y+.074,z),.014,'ht_rad',8)
    for x in(x0,x1):cy((x,y+.074,0),(x,y+.074,.15),.016,'ht_rad',8)
    la([(0,0),(.020,0),(.022,.01),(.018,.035),(0,.037)],'kt_blk',(x1+.05,y+.074,.165),12,Matrix.Rotation(math.pi/2,3,'Y'));cy((x1+.07,y+.074,0),(x1+.07,y+.074,.165),.010,'ht_rad',8)
for k,(a,b) in enumerate(WI):
    rev('x',(a,b),Y0,Y0-.30,WZ[1],'kt_cre',WZ[0]);cas('x',Y0,(a,b),WZ[1],1,'lv_wal',.085) if 0 else None
    for lo,hi in(((a-.085,WZ[0]-.02),(a,WZ[1]+.085)),((b,WZ[0]-.02),(b+.085,WZ[1]+.085)),((a,WZ[1]),(b,WZ[1]+.085))):bx((lo[0],Y0,lo[1]),(hi[0],Y0+.026,hi[1]),'lv_wal',.005)
    bx((a-.13,Y0-.27,WZ[0]-.035),(b+.13,Y0+.085,WZ[0]),'lv_wal',.008,L=0)
    yf=Y0-.255;fr=lambda x0,x1,z0,z1,w=.0:bx((x0,yf,z0),(x1,yf+.045,z1),'kt_cre',.004)
    fr(a,a+.055,*WZ);fr(b-.055,b,*WZ);fr(a+.055,b-.055,WZ[0],WZ[0]+.065);fr(a+.055,b-.055,WZ[1]-.055,WZ[1]);w=(b-a)/3
    for i in(1,2):fr(a+i*w-.035,a+i*w+.035,WZ[0]+.065,WZ[1]-.055)
    bx((a+.05,yf+.003,2.13),(b-.05,yf+.048,2.19),'kt_cre',.004)
    for i in range(3):bx((a+i*w+.03,yf+.012,1.55),(a+(i+1)*w-.03,yf+.036,1.572),'kt_cre',.002)
    la([(0,0),(.012,0),(.010,.02),(0,.022)],'kt_brs',(a+w+.0,yf+.045,1.45),10,Matrix.Rotation(-math.pi/2,3,'X'));tb([(a+w,yf+.062,1.45),(a+w,yf+.066,1.37)],.006,'kt_brs',7)
    rad(a+.35,b-.35,Y0+.012,17)
    cy((a-.30,Y0+.105,2.90),(b+.30,Y0+.105,2.90),.013,'kt_brs',10)
    for x in(a-.30,b+.30):la([(0,-.02),(.018,-.012),(.024,0),(.018,.012),(0,.02)],'kt_brs',(x,Y0+.105,2.90),12,Matrix.Rotation(math.pi/2,3,'Y'));tb([(x+(.05 if x<a else -.05),Y0,2.90),(x+(.05 if x<a else -.05),Y0+.105,2.90)],.008,'kt_brs',7)
    for sg,x in((1,a-.26),(-1,b+.26)): # závesy stiahnuté k stenám
        ph=U(0,6);wd=.36
        def cu(u,v,x=x,sg=sg,ph=ph):
            z=2.895-v*2.10;pin=1-.42*math.exp(-((z-1.35)/.42)**2)*(1);X_=x+sg*(u*wd*pin);d=.034*math.sin(u*31+ph)*(.55+.45*v)+.012*math.sin(u*13+v*5+ph);return (X_,Y0+.105+d,z+.006*math.sin(u*31)),(u*1.0,-v*2.3)
        cloth((lambda u,v,cu=cu:cu(u,v)) if sg>0 else (lambda u,v,cu=cu:cu(1-u,v)),'lv_curt',46,14)
        tb([(x-sg*.01,Y0+.05,1.36),(x+sg*wd*.32,Y0+.152,1.345),(x+sg*wd*.62,Y0+.05,1.36)],.012,'ht_c3',7)
# ================= tabuľa (plocha musí ostať pred x0+.02, hra na ňu kreslí kriedou)
ya,yb,z0,z1=-8.2,-4.2,.95,2.35
labx(ya,yb,z0,z1,X0+.032,(0,0,1,1),'tr_brd')
for q in(((X0,ya-.09,z0-.09),(X0+.050,ya,z1+.09)),((X0,yb,z0-.09),(X0+.050,yb+.09,z1+.09)),((X0,ya,z1),(X0+.050,yb,z1+.09)),((X0,ya,z0-.09),(X0+.050,yb,z0))):bx(*q,'lv_wal',.007)
bx((X0+.02,ya-.12,z1+.09),(X0+.075,yb+.12,z1+.118),'lv_wal',.006);bx((X0+.02,ya+.02,z0-.045),(X0+.135,yb-.02,z0-.028),'lv_wal',.004);bx((X0+.125,ya+.02,z0-.045),(X0+.137,yb-.02,z0-.012),'lv_wal',.003)
for y,L,m in((-7.9,.07,'tr_chk'),(-7.7,.05,'tr_chk'),(-6.9,.08,'tr_chk'),(-6.75,.03,'kt_yel'),(-5.4,.06,'tr_chk'),(-5.2,.05,'ht_lt3')):cy((X0+.085,y,z0-.022),(X0+.085+U(-.02,.02),y+L,z0-.022),.0055,m,8)
bx((X0+.06,-6.35,z0-.028),(X0+.115,-6.18,z0-.004),'lv_wal',.004);bx((X0+.06,-6.35,z0-.004),(X0+.115,-6.18,z0+.016),'ht_c5',.006)
labx(-8.55,-3.85,2.56,2.90,X0+.006,ap(1,651,1023,729)) # abeceda
bx((X0,-8.58,2.535),(X0+.018,-3.82,2.56),'lv_wal',.003);bx((X0,-8.58,2.90),(X0+.018,-3.82,2.925),'lv_wal',.003)
# hodiny
def ring(c,r,m,w=.030,d=.055,M=None):la([(r-.004,0),(r-.004,d-.02),(r+.006,d),(r+w-.008,d),(r+w,d-.012),(r+w,0)],m,c,44,M)
RY=Matrix.Rotation(math.pi/2,3,'Y');cl=(X0,-3.30,2.45);ring(cl,.165,'lv_wal',M=RY)
mb=Mb('tr_pap');n=36;C_=(470/1024,1-500/1024);rr=.17
for i in range(n):
    a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda t:((X0+.030,cl[1]+rr*math.sin(t),cl[2]+rr*math.cos(t)),(C_[0]+.1255*math.sin(t),C_[1]+.1255*math.cos(t)));o=((X0+.030,cl[1],cl[2]),C_);q=[o,f(b),f(a)];pol(mb,[k[0] for k in q],[k[1] for k in q],(1,0,0))
mb.end()
def hand(t,L,w,x):bxm=Mb('kt_blk');d=(math.sin(t),math.cos(t));p=(d[1],-d[0]);pol(bxm,[(x,cl[1]+d[0]*k+p[0]*j,cl[2]+d[1]*k+p[1]*j) for k,j in((-.025,-w),(L,-w*.4),(L,w*.4),(-.025,w))],None,(1,0,0));bxm.end()
hand(4.75,.085,.007,X0+.034);hand(1.05,.130,.005,X0+.037)
# portrét riaditeľa
def frx(y0,y1,z0,z1,x,sg,m='kt_brs',w=.035,d=.026):
    for a,b in(((y0-w,z0-w),(y1+w,z0)),((y0-w,z1),(y1+w,z1+w)),((y0-w,z0),(y0,z1)),((y1,z0),(y1+w,z1))):q=sorted((x,x+sg*d));bx((q[0],a[0],a[1]),(q[1],b[0],b[1]),m,.006)
frx(-9.10,-8.75,1.55,2.05,X0,1);labx(-9.10,-8.75,1.55,2.05,X0+.010,ap(611,371,779,599));bx((X0,-9.02,1.43),(X0+.012,-8.83,1.475),'kt_brs',.003)
labx(-3.62,-2.98,1.30,2.02,X0+.006,ap(1,1,239,339)) # pravidlá pri dverách
# ================= katedra
dx0,dx1,dy0,dy1=X0+1.15,X0+1.85,-7.2,-5.6
bx((dx0-.03,dy0-.03,.745),(dx1+.03,dy1+.03,.785),'lv_wal',.010,L=1);bx((dx0,dy0,.70),(dx1,dy1,.745),'lv_wal',.004,L=1)
for y0_,y1_ in((dy0,dy0+.46),(dy1-.46,dy1)):
    bx((dx0+.02,y0_+.01,.06),(dx1-.01,y1_-.01,.70),'lv_wak',.004,L=2)
    for i in range(3):z=.09+i*.205;bx((dx0+.006,y0_+.03,z),(dx0+.022,y1_-.03,z+.185),'lv_wal',.005,L=1);la([(0,0),(.007,0),(.006,.012),(.012,.020),(.010,.027),(0,.029)],'kt_brs',(dx0+.006,(y0_+y1_)/2,z+.092),12,Matrix.Rotation(-math.pi/2,3,'Y'))
    for x in(dx0+.03,dx1-.07):bx((x,y0_+.02,0),(x+.05,y0_+.07,.06),'lv_wal',.004);bx((x,y1_-.07,0),(x+.05,y1_-.02,.06),'lv_wal',.004)
for i in range(4): # čelný panel ku triede
    y=dy0+.03+i*(dy1-dy0-.06)/4;Y=y+(dy1-dy0-.06)/4-.02;bx((dx1-.012,y,.14),(dx1+.004,Y,.68),'lv_wal',.006,L=2)
bx((dx1-.014,dy0+.01,.08),(dx1-.002,dy1-.01,.70),'lv_wak',.002,L=1)
# na katedre: glóbus, jablko, knihy, papiere, zvonček, lampa
def globe(x,y,z,r=.13):
    la([(0,0),(.075,0),(.078,.010),(.060,.022),(.016,.032),(.010,.060),(0,.062)],'lv_wal',(x,y,z),26);c=V((x,y,z+.075+r));t=math.radians(23);ax_=V((0,math.sin(t),math.cos(t)))
    tb([tuple(c+V((0,math.sin(t+k),math.cos(t+k)))*(r+.012)) for k in np.linspace(-.15,math.pi+.15,22)],.0055,'kt_brs',7)
    la([(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(.001,math.pi-.001,18)],'ht_blu',tuple(c),30)
    mb=Mb('tr_gre');GR=random.Random(5)
    import json as J_
    for n_,k_,R_ in J_.load(open('/home/claude/repo/game/a/world.json')):
        if k_ in('x','an'):continue
        for r_ in R_:
            q=[(r_[i],r_[i+1]) for i in range(0,len(r_),2)]
            if len(q)<9 or max(a for a,b in q)>185 or min(a for a,b in q)<-185:continue
            q=q[::max(1,len(q)//18)];m_=(sum(a for a,b in q)/len(q),sum(b for a,b in q)/len(q));f=lambda a,b:tuple(c+Matrix.Rotation(-t,3,'X')@V((math.cos(math.radians(b))*math.cos(math.radians(a+140)),math.cos(math.radians(b))*math.sin(math.radians(a+140)),math.sin(math.radians(b))))*(r+.0012))
            if max(a for a,b in q)-min(a for a,b in q)>70:
                for i in range(len(q)):
                    j=(i+1)%len(q)
                continue
            for i in range(len(q)):j=(i+1)%len(q);p=[f(*m_),f(*q[i]),f(*q[j])];pol(mb,p,None,V(p[0])-c)
    # Rusko, Kanada, USA, Čína, Brazília, Austrália zjednodušene po dielikoch
    for la0,la1,lo0,lo1 in((50,72,30,175),(50,68,-135,-62),(30,49,-122,-78),(22,48,78,122),(-28,2,-68,-40),(-35,-14,116,150)):
        for i in range(12):
            for j in range(5):
                a0=lo0+(lo1-lo0)*i/12;a1=lo0+(lo1-lo0)*(i+1)/12;b0=la0+(la1-la0)*j/5;b1=la0+(la1-la0)*(j+1)/5
                if j in(0,4) and GR.random()<.45:continue
                p=[f(a0,b0),f(a1,b0),f(a1,b1),f(a0,b1)];pol(mb,p,None,V(p[0])-c)
    mb.end(True)
zt=.785;globe(dx0+.30,dy0+.24,zt)
la([(0,.004),(.016,0),(.032,.012),(.037,.034),(.032,.056),(.016,.066),(.004,.060),(0,.058)],'kt_apl',(dx1-.14,-6.62,zt),20);tb([(dx1-.14,-6.62,zt+.058),(dx1-.136,-6.617,zt+.080)],.002,'kt_dol',5)
imp('decor.books',(dx0+.24,-5.92,zt),math.pi/2+.12,(.62,.80,.80),.20)
sheet(dx0+.36,-6.42,zt+.002,.21,.29,1.45,ap(531,741,649,899),m='tr_pap');sheet(dx0+.42,-6.50,zt+.006,.21,.29,1.9,ap(661,741,779,899),m='tr_pap')
la([(0,0),(.040,0),(.042,.008),(.036,.012),(.038,.020),(.026,.044),(.006,.052),(.006,.060),(0,.062)],'kt_brs',(dx1-.13,-5.80,zt),22) # zvonček
lx,ly=dx1-.16,dy0+.20;la([(0,0),(.075,0),(.078,.008),(.060,.020),(.012,.026),(0,.026)],'kt_brs',(lx,ly,zt),24);tb([(lx,ly,zt+.02),(lx,ly,zt+.30),(lx-.03,ly+.01,zt+.36),(lx-.08,ly+.02,zt+.37)],.0065,'kt_brs',8)
la([(.022,.075),(.045,.060),(.085,0),(.082,.0),(.043,.056),(.020,.070)],'tr_gre',(lx-.09,ly+.022,zt+.30),24)
imp('chair.dining',(dx0-.42,-6.35,0),-math.pi/2+.15,(.98,.90,.98),.36)
# ================= lavice a stoličky: liatina a dub
SE_=[]
def leg(x,y,sy): # liatinová bočnica v rovine x-z
    p=lambda u,z:(x+u,y,z)
    tb([p(-.22,.015),p(-.20,.05),p(-.11,.14),p(-.06,.30),p(-.09,.48),p(-.20,.60),p(-.22,.695)],[.013,.012,.012,.011,.011,.012,.013],'kt_irn',6);tb([p(.20,.015),p(.18,.05),p(.09,.14),p(.05,.30),p(.08,.48),p(.18,.60),p(.21,.695)],[.013,.012,.012,.011,.011,.012,.013],'kt_irn',6)
    tb([p(-.105,.145),p(0,.19),p(.085,.145)],.009,'kt_irn',6);tb([p(-.09,.48),p(0,.42),p(.08,.48)],.009,'kt_irn',6);tb([p(math.cos(a)*.042,.305+math.sin(a)*.042) for a in np.linspace(0,2*math.pi,13)],.007,'kt_irn',5)
def desk(x,y):
    for s_ in(-.29,.29):leg(x,y+s_,s_)
    bx((x-.20,y-.29,.170),(x-.185,y+.29,.200),'kt_irn',0,L=1);bx((x-.25,y-.32,.60),(x+.25,y-.305,.715),'tr_oak',.002,L=0);bx((x-.25,y+.305,.60),(x+.25,y+.32,.715),'tr_oak',.002,L=0);bx((x-.25,y-.305,.60),(x-.235,y+.305,.715),'tr_oak',.002,L=1);bx((x-.235,y-.305,.60),(x+.24,y+.305,.612),'tr_oak',0,L=1)
    bx((x-.27,y-.345,.715),(x-.155,y+.345,.742),'tr_oak',.004,L=1);bx((x-.151,y-.345,.715),(x+.265,y+.345,.742),'tr_oak',.004,L=1) # rovná lišta a doska
    la([(.022,0),(.022,.004),(.014,.005),(.013,-.004),(0,-.004)],'kt_blk',(x-.21,y+.25,.742),14);tb([(x-.185,y-.24,.7435),(x-.185,y+.12,.7435)],.0022,'lv_wal',4)
def chair(x,y,k): # x,y = stred sedadla, operadlo na +x
    m='tr_oak';w=.185
    for sx,sy in((-.16,-.16),(-.16,.16)):tb([(x+sx,y+sy,.0),(x+sx*.97,y+sy*.97,.42)],[.014,.018],m,7)
    for sy in(-.165,.165):tb([(x+.20,y+sy,0),(x+.175,y+sy,.42),(x+.20,y+sy,.62),(x+.245,y+sy*.98,.86)],[.014,.018,.016,.013],m,7)
    for z in(.16,.27):
        tb([(x-.158,y-.158,z),(x-.158,y+.158,z)],.009,m,6);tb([(x-.158,y-.16,z+.03),(x+.185,y-.163,z+.03)],.009,m,6);tb([(x-.158,y+.16,z+.03),(x+.185,y+.163,z+.03)],.009,m,6)
    n=10;mb=Mb(m)
    f=lambda i,j,t=0:(x-.20+.395*i/n,y+(-.195+.39*j/n)*(1-.10*(i/n)),.440-.012*math.exp(-(((i/n-.55)/.30)**2+((j/n-.5)/.32)**2))-t)
    for i in range(n):
        for j in range(n):q=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)];pol(mb,q,[(p[1]/.8+k*.13,p[0]/.8) for p in q],(0,0,1))
    for i in range(n):
        for a,b,N_ in(((i,0),(i+1,0),(0,-1,0)),((i,n),(i+1,n),(0,1,0)),((0,i),(0,i+1),(-1,0,0)),((n,i),(n,i+1),(1,0,0))):pol(mb,[f(*a),f(*b),f(*b,.022),f(*a,.022)],None,N_)
    mb.end()
    for z0_,z1_ in((.555,.625),(.735,.835)): # prehnuté operadlo
        mb=Mb(m);n2=8
        for i in range(n2):
            g=lambda t,z,d:(x+.205+(z-.62)*.17+.030*math.sin(t*math.pi)+d,y-.178+.356*t,z);a,b=i/n2,(i+1)/n2
            for d,sg in((-.007,-1),(.007,1)):pol(mb,[g(a,z0_,d),g(b,z0_,d),g(b,z1_,d),g(a,z1_,d)],None,(sg,0,0))
            pol(mb,[g(a,z1_,-.007),g(b,z1_,-.007),g(b,z1_,.007),g(a,z1_,.007)],None,(0,0,1));pol(mb,[g(a,z0_,-.007),g(b,z0_,-.007),g(b,z0_,.007),g(a,z0_,.007)],None,(0,0,-1))
        mb.end(True)
NB=[ap(i*130+1,741,i*130+119,899) for i in range(4)];RP=random.Random(6)
for i in range(5):
    for j in range(4):
        x=X0+3.1+i*1.22;y=Y0+.95+j*1.45;desk(x,y);chair(x+.48,y+RP.uniform(-.02,.02),i*4+j);k=(i*7+j*3)%6
        if k in(0,3):sheet(x+.02,y-.20,.7435,.16,.215,math.pi/2+RP.uniform(-.25,.25),NB[(i+j)%4],m='tr_pap',cu=.001)
        if k in(1,3):sheet(x+.05,y+.02,.7435,.20,.28,math.pi/2+RP.uniform(-.3,.3),ap(531,741,649,899),m='tr_pap',cu=.0015)
        if k in(0,1,4):a=RP.uniform(0,3);cy((x-.19+.02*math.cos(a),y-.12,.7465),(x-.19,y+.05,.7465),.0035,['kt_yel','ht_lt3','ht_blu'][k%3],6)
        if k==4:bx((x-.08,y-.25,.742),(x+.09,y-.13,.772),['ht_c3','ht_c1'][j%2],.003);bx((x-.075,y-.248,.772),(x+.085,y-.128,.792),['ht_c4','ht_c5'][j%2],.003)
def ball(x,y,z,r):mb=Mb('tr_chk');la([(r*math.sin(a)*(1+.16*math.sin(a*7)),-r*math.cos(a)) for a in np.linspace(.01,math.pi-.01,8)],'tr_chk',(x,y,z+r),9)
for x,y in((-10.9,-7.72),(-9.2,-4.75),(-13.2,-4.6),(-14.35,-8.55),(-7.6,-6.2),(-14.62,-8.70)):ball(x,y,0,.026)
la([(.120,0),(.140,.30),(.146,.305),(.140,.31),(.133,.305),(.112,.012),(0,.012)],'kt_irn',(X0+.42,-8.92,0),22);[ball(X0+.42+dx,-8.92+dy,.06+dz,.030) for dx,dy,dz in((.02,.03,0),(-.04,-.02,.02),(.05,-.05,.05))]
# ================= zadná stena: knižnica, plagáty, triedna fotografia
bz=1.15;by0,by1=-9.2,-6.4;xb0,xb1=X1-.40,X1-.02
bx((xb0-.02,by0-.02,bz-.035),(xb1,by1+.02,bz),'lv_wal',.008,L=1);bx((xb0,by0,0),(xb1,by1,.09),'lv_wal',.004,L=1);bx((xb1-.02,by0,.09),(xb1-.005,by1,bz-.035),'lv_wak',0,L=2)
for i in range(5):y=by0+i*(by1-by0-.03)/4;bx((xb0,y,.09),(xb1-.02,y+.03,bz-.035),'lv_wal',.003,L=2)
for z in(.09,.43,.77):bx((xb0+.01,by0+.03,z),(xb1-.02,by1-.03,z+.022),'lv_wal',.002,L=1)
BK=['ht_c1','ht_c3','ht_c4','ht_c5','ht_c2','kt_red','kt_blu','kt_grn','lv_wak']
def books(y0,y1,z,hm=.27,x=None):
    c=y0
    while c<y1-.02:
        t=R.choice((.022,.028,.034,.042,.05));h=U(.68,1)*hm
        if c+t>y1:break
        if R.random()<.05:c+=U(.05,.14);continue
        m=R.choice(BK);xf=(x or xb0+.045)+U(0,.018);bx((xf,c,z),(xf+.19,c+t-.001,z+h),m,.003,L=2)
        if t>.026:
            for zz_ in(.18,.80):bx((xf-.0012,c+.002,z+h*zz_),(xf,c+t-.003,z+h*zz_+.008),'kt_brs' if m!='ht_c2' else 'kt_blk',0)
        c+=t
for i in range(4):
    a=by0+i*(by1-by0-.03)/4+.034;b=by0+(i+1)*(by1-by0-.03)/4-.002
    for z,h in((.112,.27),(.452,.27),(.792,.27)):books(a,b if R.random()<.6 else a+(b-a)*U(.5,.85),z,h)
globe(xb0+.18,-8.95,bz,.115)
books(-8.62,-7.95,bz,.25,xb0+.10);la([(0,0),(.050,0),(.062,.03),(.055,.09),(.030,.13),(.034,.15),(.028,.15),(.024,.13),(0,.02)],'kt_crm',(xb0+.18,-6.60,bz),24)
imp('plant.table',(xb0+.18,-7.30,bz),.6,(1.05,1.05,1.05))
frx(-8.60,-7.50,1.62,2.35,X1,-1,'lv_wal',.045,.03);labx(-8.60,-7.50,1.62,2.35,X1-.012,ap(4,374,326,586),sg=-1)
for y,u in((-5.75,(251,1,489,339)),(-4.85,(501,1,739,339)),(-3.95,(751,1,1009,339))):
    labx(y-.31,y+.31,1.42,2.30,X1-.005,ap(*u),sg=-1)
    for dy in(-.29,.29):la([(0,0),(.006,0),(.006,.004),(0,.006)],'kt_red',(X1-.006,y+dy,2.285),8,Matrix.Rotation(-math.pi/2,3,'Y'))
# korková nástenka a vešiaky vedľa dverí
frm=lambda x0,x1,z0,z1,y,sg,m,w=.04,d=.026:[bx((a[0],min(y,y+sg*d),a[1]),(a[2],max(y,y+sg*d),a[3]),m,.005) for a in((x0-w,z0-w,x1+w,z0),(x0-w,z1,x1+w,z1+w),(x0-w,z0,x0,z1),(x1,z0,x1+w,z1))]
frm(-12.9,-11.5,1.42,2.32,Y1,-1,'lv_wal');bx((-12.9,Y1-.012,1.42),(-11.5,Y1,2.32),'tr_crk',0)
for x,z,w,u in((-12.62,1.98,.17,(791,371,889,499)),(-12.28,1.95,.18,(906,381,1009,519)),(-11.92,2.0,.16,(801,516,894,639)),(-12.50,1.60,.16,(911,536,1004,639)),(-12.05,1.58,.14,(661,741,779,899))):
    h=w*(u[3]-u[1])/(u[2]-u[0]);lab(x-w/2,x+w/2,z-h/2,z+h/2,Y1-.015,ap(*u),sg=-1);la([(0,0),(.007,0),(.007,.005),(0,.008)],['kt_red','ht_blu','kt_yel'][int(abs(x*10))%3],(x,Y1-.015,z+h/2-.012),8,Matrix.Rotation(math.pi/2,3,'X'))
_v=open('/home/claude/g/vest.py').read();rz=1.52;exec(_v[_v.index("def coat("):_v.index("coat(HX[0]")])
hx0,hx1=-10.9,-7.1;bx((hx0,Y1-.024,rz-.05),(hx1,Y1,rz+.07),'lv_wal',.006,L=0);HX=[hx0+.18+i*.43 for i in range(9)]
for x in HX:tb([(x,Y1-.024,rz+.030),(x,Y1-.055,rz+.034),(x,Y1-.082,rz+.052),(x,Y1-.088,rz+.075)],[.006,.005,.005,.007],'kt_brs',7);la([(0,-.009),(.008,-.005),(.010,0),(.008,.006),(0,.009)],'kt_brs',(x,Y1-.089,rz+.080),10)
coat(HX[0],'ht_c1',.62,.150,.055,.42,.4);coat(HX[1],'ht_c3',.58,.145,.052,.40,2.2,zi='ht_sol');coat(HX[3],'ht_c4',.64,.150,.055,.42,1.3);coat(HX[4],'ht_c5',.56,.140,.050,.38,3.0);coat(HX[7],'ht_c2',.60,.145,.052,.40,.9)
swi('x',Y1,DO_[1]+.22,1.30,-1)
# ================= svetlá: opálové gule na mosadzi
LP=[(x,y) for x in(X0+2.0,X0+4.75,X0+7.4) for y in(-7.55,-4.05)]
for x,y in LP:
    la([(0,H),(.055,H),(.060,H-.010),(.040,H-.030),(.010,H-.036)][::-1],'kt_brs',(x,y,0),20);cy((x,y,2.72),(x,y,H-.03),.008,'kt_brs',8);la([(.010,.10),(.050,.095),(.062,.070),(.060,.050),(.050,.050)][::-1],'kt_brs',(x,y,2.60),22)
    la([(.150*math.sin(a),-.150*math.cos(a)) for a in np.linspace(.001,2.72,18)],'ht_lam',(x,y,2.52),30)
# ================= spojiť
exec(_v[_v.index("def join(L,n)"):_v.index("import collections;ct=")].replace("'vest'","'trie'").replace("dict(ht_flr=1.6,ht_wpp=1.2,","dict(tr_flr=1.5,kt_pls=1.15,kt_pnt=.9,tr_brd=1.3,tr_oak=.85,tr_pap=1.1,"))
import collections;ct=collections.Counter()
for p in o.data.polygons:ct[o.data.materials[p.material_index].name]+=len(p.vertices)-2
print('TRI',sum(ct.values()),ct.most_common(18));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/trie.blend');print('OK')
