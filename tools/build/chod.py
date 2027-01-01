# nová školská chodba: 'chod' (prízemie, hala, schodisko), 'chou' (poschodie) so svetelnou mapou; 'chd' 'chdd' 'chdg' 'chlk' krídla dverí a skrinky
import sys
_qs=open('/home/claude/g/kuch.py').read();exec(_qs[:_qs.index("WC=.98")]);R=random.Random(47);U=R.uniform
_ts=open('/home/claude/g/tried.py').read();_v=open('/home/claude/g/vest.py').read()
_f=lambda a,b,q=_qs:exec(q[q.index(a):q.index(b,q.index(a))],globals())
_f("def cas(","cas('y',KX[0],KD");_f("def rev(","rev('x',BD");_f("def cloth(","def tow(");_f("def sheet(","sheet(3.62");_f("def swi(","swi('y',KX[0]")
exec(_ts[_ts.index("MM('ke_flr'"):_ts.index("X0,X1,Y0,Y1,H=")])
ZO=0.;GG='T';PH=1.16;ap=lambda a,b,c,d:(a/1024,1-d/1024,c/1024,1-b/1024);cp=lambda a,b,c,d:(a/2048,1-d/2048,c/2048,1-b/2048)
_f("def lab(","# ================= obal",_ts);_f("def wain(","wain('y',X0",_ts);_f("def rad(","for k,(a,b)",_ts);_f("def ring(","RY=",_ts);_f("def frx(","frx(-9.10",_ts);_f("frm=lambda","frm(-12.9",_ts)
MM('ch_flr','kt_flr',(2.1,2.1),r=1,rt='kt_flr_r');MM('ch_lkr','ch_lkr',(1,1),r=.42);MM('ch_sgn','ch_sgn',(1,1),r=.5,nr=0,dbl=True)
for n,c,r in(('ch_lka','3f625f',.45),('ch_lkb','6f3027',.45),('ch_hol','0e1212',.9),('ch_fro','93a49b',.35),('ch_ext','9a261c',.3),('ch_gol','b98a34',.28)):mt(n,s(c),r)
FR_=lambda x0,x1,z0,z1,y,sg,m='lv_wal',w=.04,d=.026:frm(x0,x1,z0,z1,y,sg,m,w,d)
CY0,CY1=-2.2,2.2;H=3.2;H1=3.5;CLS=[(-24.2,-15.2),(-15.,-6.),(6.,15.),(15.2,24.2)];D=lambda c:(c[0]+.7,c[0]+1.65)
ND={'staff':(-22.4,-21.45),'prin':(-13.6,-12.65),'boys':(-6.2,-5.25),'jan':(4.4,5.35),'nurse':(9.0,9.95),'det':(17.2,18.15)};UD={'club':(-27.6,-26.65),'lab':(-10.6,-9.65),'lib':(6.4,8.2)}
SG=lambda i:cp(i%8*256,i//8*128,i%8*256+256,i//8*128+128)
def segs(a,b,ops,m=.18):
    c=a;o=[]
    for p,q in sorted(ops):
        if p-m>c:o.append((c,p-m))
        c=q+m
    if c<b:o.append((c,b))
    return o
# ---- skrinky
def rq(mb,p,sg,a,b,z0,z1,d0,d1,bv,uv=None,m2=None): # dvere so skoseným okrajom
    P=lambda u,d,z:(u,p+sg*d,z);n=V((0,sg,0));o=[(a,z0),(b,z0),(b,z1),(a,z1)];i=[(a+bv,z0+bv),(b-bv,z0+bv),(b-bv,z1-bv),(a+bv,z1-bv)];c=((a+b)/2,(z0+z1)/2)
    for k in range(4):
        j=(k+1)%4;e=V((o[k][0]+o[j][0]-2*c[0],0,o[k][1]+o[j][1]-2*c[1])).normalized();e=V((0,0,1 if k==2 else -1)) if k%2==0 else V((1 if k==1 else -1,0,0))
        pol(m2,[P(o[k][0],d0,o[k][1]),P(o[j][0],d0,o[j][1]),P(o[j][0],d1-bv*.6,o[j][1]),P(o[k][0],d1-bv*.6,o[k][1])],None,e);pol(m2,[P(o[k][0],d1-bv*.6,o[k][1]),P(o[j][0],d1-bv*.6,o[j][1]),P(i[j][0],d1,i[j][1]),P(i[k][0],d1,i[k][1])],None,e*.5+n)
    pol(mb,[P(*q[:1],d1,q[1]) for q in i],uv,n)
def front(u,p,sg,red,cell,mb,ma,mh,num=True): # u = ľavý okraj skrinky, šírka .38
    m2='ch_lkb' if red else 'ch_lka';a,b=(u+.010,u+.370);z0,z1=.125,1.845;c0=cell/8;fl=sg>0
    U0,U1=(c0+.123,c0+.002) if fl else(c0+.002,c0+.123);rq(mb,p,sg,a,b,z0,z1,.400,.424,.007,[(U0,.004),(U1,.004),(U1,.996),(U0,.996)],ma[m2])
    P=lambda q,d,z:(q,p+sg*d,z);n=V((0,sg,0));x0,x1=u+.09,u+.29
    for z in(1.545,1.590,1.635,1.680,1.725): # žalúzie
        pol(mh,[P(x0,.4246,z),P(x1,.4246,z),P(x1,.4246,z+.020),P(x0,.4246,z+.020)],None,n);k=ma[m2]
        pol(k,[P(x0-.004,.425,z+.026),P(x1+.004,.425,z+.026),P(x1+.004,.439,z+.008),P(x0-.004,.439,z+.008)],None,n+V((0,0,1)));pol(k,[P(x0-.004,.425,z+.026),P(x0-.004,.439,z+.008),P(x0-.004,.425,z+.004)],None,(-1,0,0));pol(k,[P(x1+.004,.425,z+.026),P(x1+.004,.439,z+.008),P(x1+.004,.425,z+.004)],None,(1,0,0))
    hx=u+.322 if not fl else u+.058;w=.021 # kľučka
    pol(ma['kt_stl'],[P(hx-w,.4252,.93),P(hx+w,.4252,.93),P(hx+w,.4252,1.13),P(hx-w,.4252,1.13)],None,n);pol(mh,[P(hx-.012,.4256,.965),P(hx+.012,.4256,.965),P(hx+.012,.4256,1.095),P(hx-.012,.4256,1.095)],None,n)
    bx(tuple(P(hx-.008,.420,.985)),tuple(P(hx+.008,.449,1.055)),'kt_stl',mb=ma['kt_stl'],skip='');c=u+.19
    if num:bx(P(c-.038,.420,1.435),P(c+.038,.4275,1.475),'kt_brs',mb=ma['kt_brs'])
    if R.random()<.28:
        y=p+sg*.447;tb([(hx-.013,y,.975),(hx-.013,y,.998),(hx,y,1.008),(hx+.013,y,.998),(hx+.013,y,.975)],.0032,'kt_stl',5);bx((hx-.019,y-.008,.938),(hx+.019,y+.008,.975),'kt_brs',.004)
RL=random.Random(9)
def topper(x,p,sg,k): # veci na skrinkách
    z=1.905;y=p+sg*.20
    if k==0:bx((x-.21,y-.13,z),(x+.21,y+.13,z+.25),'kt_brd',.005);bx((x-.035,y-.132,z+.02),(x+.035,y+.132,z+.253),'kt_crm',0)
    elif k==1:
        for i,(w,m) in enumerate(((.15,'ht_c3'),(.14,'ht_c4'),(.12,'ht_c1'))):o=RL.uniform(-.02,.02);bx((x-w+o,y-.10,z+i*.045),(x+w+o,y+.10,z+i*.045+.042),m,.004)
    elif k==2:la([(.125*math.sin(a),-.125*math.cos(a)) for a in np.linspace(.001,math.pi-.001,14)],'kt_apl',(x,y,z+.123),20);tb([(x+.126*math.cos(t),y+.126*math.sin(t),z+.123) for t in np.linspace(0,2*math.pi,25)],.003,'kt_blk',4);tb([(x+.126*math.cos(t),y,z+.123+.126*math.sin(t)) for t in np.linspace(0,2*math.pi,25)],.003,'kt_blk',4)
    elif k==3: # kufrík
        bx((x-.27,y-.15,z),(x+.27,y+.15,z+.155),'ht_c5',.022);[bx((x+q-.02,y-.153,z+.005),(x+q+.02,y+.153,z+.158),'lv_wak',.003) for q in(-.17,.17)];tb([(x-.06,y+sg*.150,z+.09),(x-.05,y+sg*.178,z+.095),(x+.05,y+sg*.178,z+.095),(x+.06,y+sg*.150,z+.09)],.008,'lv_wak',6)
    elif k==4:[cy((x-.38+i*.01,y-.07+i*.055,z+.03+(.04 if i==1 else 0)),(x+.36,y-.05+i*.05,z+.03+(.04 if i==1 else 0)),.026,'kt_pap' if 0 else ['kt_crm','ht_c2','kt_crm'][i],10) for i in range(3)]
    elif k==5:trophy(x,y,z,.30);trophy(x+.18,y+.02,z,.20)
def trophy(x,y,z,h,m='ch_gol'):
    la([(0,0),(.045,0),(.045,.028),(.036,.034),(0,.034)],'lv_wak',(x,y,z),14);la([(0,.034),(.026,.034),(.010,.055),(.009,h*.45),(.018,h*.50),(.048,h*.66),(.058,h),(.053,h),(.042,h*.68),(0,h*.56)],m,(x,y,z),16)
    for q in(1,-1):tb([(x+q*.052,y,z+h*.92),(x+q*.086,y,z+h*.90),(x+q*.084,y,z+h*.72),(x+q*.044,y,z+h*.64)],.0045,m,5)
NL=[0]
def lockers(p,a,b,sg,skip=None):
    n=int((b-a)/.38);o=a+((b-a)-n*.38)/2
    if n<1:return
    mb=Mb('ch_lkr');mh=Mb('ch_hol');ma={k:Mb(k) for k in('ch_lka','ch_lkb','kt_stl','kt_brs')};yy=lambda d:p+sg*d;gap=None
    cel=[]
    for i in range(n):
        red=(i//6)%5==3;NL[0]+=1;k=NL[0]
        if skip and abs(o+i*.38+.19-skip)<.19:gap=o+i*.38;continue
        c=RL.choice((6,6,7)) if red else RL.choice((0,1,3,0,1,3,2 if k%2 else 0,4 if k%3==0 else 1,5 if k%5==0 else 3));front(o+i*.38,p,sg,red,c,mb,ma,mh)
    mb.end();mh.end()
    for u,w in(((o,gap),(gap+.38,o+n*.38)) if gap is not None else((o,o+n*.38),)):bx((u,yy(0),.11),(w,yy(.403),1.862),'ch_lka',mb=ma['ch_lka'])
    [m.end() for m in ma.values()]
    bx((o+.004,yy(0),0),(o+n*.38-.004,yy(.385),.11),'lv_wak',0,L=0);bx((o-.014,yy(0),1.862),(o+n*.38+.014,yy(.442),1.902),'lv_wal',.010,L=0)
    if gap is not None: # vnútro hrdinovej skrinky
        g0,g1=gap+.004,gap+.376;mb=Mb('ch_lka');P=lambda u,d,z:(u,yy(d),z);N_=V((0,sg,0))
        pol(mb,[P(g0,.02,.12),P(g1,.02,.12),P(g1,.02,1.86),P(g0,.02,1.86)],None,N_);pol(mb,[P(g0,.02,.12),P(g1,.02,.12),P(g1,.40,.12),P(g0,.40,.12)],None,(0,0,1));pol(mb,[P(g0,.02,.12),P(g0,.40,.12),P(g0,.40,1.86),P(g0,.02,1.86)],None,(1,0,0));pol(mb,[P(g1,.02,.12),P(g1,.40,.12),P(g1,.40,1.86),P(g1,.02,1.86)],None,(-1,0,0));bx(P(g0,.02,1.42),P(g1,.38,1.435),'ch_lka',mb=mb);mb.end()
        c=(g0+g1)/2;[bx((g0+.03+i*.045,yy(.10),1.436),(g0+.068+i*.045,yy(.30),1.436+.2+.02*(i%3)),m,.003) for i,m in enumerate(('ht_c3','ht_c1','ht_c2','ht_c4'))];lab(c-.09,c+.09,.95,1.19,yy(.022),cp(890,1060,1250,1300),'ch_sgn',sg)
        tb([(c+.02,yy(.05),1.32),(c+.02,yy(.12),1.31),(c+.02,yy(.13),1.35)],.005,'kt_brs',6);bx((c-.12,yy(.06),.121),(c+.10,yy(.32),.40),'ht_c1',.05)
    q=o+RL.uniform(.3,1.2)
    while q<o+n*.38-.5:
        topper(q,p,sg,RL.choice((0,0,1,1,2,3,3,4,5)));q+=RL.uniform(1.0,3.2)
def sign(i,x,p,sg,z=1.56,w=.40):h=w/2;bx((x-w/2-.006,p,z-.006),(x+w/2+.006,p+sg*.010,z+h+.006),'kt_brs',.002);lab(x-w/2,x+w/2,z,z+h,p+sg*.0115,SG(i),'ch_sgn',sg)
def post(i,x,p,sg,z=1.42,h=.80): # plagát
    w=h*334/470;a,b=(i%6)*341,580+(i//6)*480;t=.0;lab(x-w/2,x+w/2,z,z+h,p+sg*.006,cp(a+1,b+1,a+333,b+469),'ch_sgn',sg)
    for q in(-1,1):la([(0,0),(.007,0),(.007,.004),(0,.007)],'ch_gol',(x+q*(w/2-.02),p+sg*.006,z+h-.02),8,Matrix.Rotation(-sg*math.pi/2,3,'X'))
def pic(uv,x,z,w,h,p,sg,m='kt_brs',at='ch_sgn'):FR_(x-w/2,x+w/2,z,z+h,p,sg,m,.032,.028);lab(x-w/2,x+w/2,z,z+h,p+sg*.012,uv,at,sg)
PICS=[(cp(520,1060,880,1300),.72,.48,'lv_wal'),(cp(520,1310,880,1550),.72,.48,'kt_brs'),(cp(890,1060,1250,1300),.72,.48,'lv_wal'),(cp(890,1310,1070,1550),.36,.48,'kt_brs'),(cp(1080,1310,1260,1550),.36,.48,'kt_brs'),(cp(1270,1310,1450,1550),.36,.48,'kt_brs'),(ap(4,374,326,586),.72,.48,'lv_wal'),(ap(611,371,779,599),.36,.48,'kt_brs')]
def cork(x0,x1,z0,z1,p,sg):
    FR_(x0,x1,z0,z1,p,sg);bx((x0,p,z0),(x1,p+sg*.012,z1),'tr_crk',0);r=random.Random(int(x0*10));US=[(791,371,889,499),(906,381,1009,519),(801,516,894,639),(911,536,1004,639),(661,741,779,899),(531,741,649,899)];n=max(2,int((x1-x0)/.30))
    for i in range(n):
        for z in((z0+z1)/2+.22,(z0+z1)/2-.22):
            if r.random()<.15:continue
            u=US[r.randrange(6)];w=.17;h=w*(u[3]-u[1])/(u[2]-u[0]);x=x0+(x1-x0)*(i+.5)/n+r.uniform(-.03,.03);zz_=z+r.uniform(-.03,.03);lab(x-w/2,x+w/2,zz_-h/2,zz_+h/2,p+sg*.0145,ap(*u),sg=sg);la([(0,0),(.007,0),(.007,.005),(0,.008)],['kt_red','ht_blu','kt_yel'][r.randrange(3)],(x,p+sg*.0145,zz_+h/2-.012),8,Matrix.Rotation(-sg*math.pi/2,3,'X'))
def exting(x,p,sg):
    y=p+sg*.085;la([(0,0),(.066,0),(.070,.012),(.070,.36),(.055,.41),(.022,.43),(.022,.455),(0,.455)],'ch_ext',(x,y,.62),20);la([(0,0),(.028,0),(.028,.03),(.012,.045),(0,.045)],'kt_blk',(x,y,1.075),12);tb([(x+.02,y,1.10),(x+.085,y+sg*.01,1.07),(x+.092,y+sg*.02,.90),(x+.080,y+sg*.02,.74)],.009,'kt_blk',6);bx((x-.012,min(y,y+sg*.07),1.112),(x+.012,max(y,y+sg*.07),1.124),'kt_blk',0);bx((x-.075,p,.80),(x+.075,p+sg*.018,.83),'kt_irn',0);sign(18,x,p,sg,1.30,.26)
def bench(x0,x1,p,sg,ax='x'): # lavička so šírkou .45, výška .45
    T=(lambda a,b:(a,b)) if ax=='x' else (lambda a,b:(b,a))
    def bb(u0,d0,z0,u1,d1,z1,m,bv):bx((*T(u0,p+sg*d0),z0),(*T(u1,p+sg*d1),z1),m,bv,L=0 if ax=='x' else 1)
    for i in range(4):bb(x0,.03+i*.115,.412,x1,.03+i*.115+.100,.445,'lv_wal',.008)
    for u in(x0+.18,x1-.18):
        q=lambda d,z:(*T(u,p+sg*d),z);tb([q(.06,.01),q(.09,.12),q(.07,.30),q(.05,.40)],[.018,.014,.014,.018],'kt_irn',7);tb([q(.42,.01),q(.39,.12),q(.41,.30),q(.43,.40)],[.018,.014,.014,.018],'kt_irn',7);tb([q(.05,.40),q(.43,.40)],.014,'kt_irn',7);tb([q(.085,.17),q(.24,.24),q(.395,.17)],.010,'kt_irn',6)
def bag(x,y,z,yaw,m,m2): # školský batoh
    c,s_=math.cos(yaw),math.sin(yaw);n0=len(OB);bx((-.16,-.09,0),(.16,.09,.40),m,.055);bx((-.12,-.145,.04),(.12,-.075,.21),m2,.03);bx((-.155,-.098,.29),(.155,.06,.415),m2,.045);tb([(-.04,.02,.40),(-.03,.02,.455),(.03,.02,.455),(.04,.02,.40)],.009,'kt_blk',6)
    for q in(-.09,.09):tb([(q,.085,.36),(q*1.1,.14,.30),(q*1.2,.13,.12),(q,.085,.05)],.012,'kt_blk',5)
    M=Matrix.Translation(V((x,y,z+ZO)))@Matrix.Rotation(yaw,4,'Z')@Matrix.Translation(V((0,0,-ZO)));[o.data.transform(M) for o in OB[n0:]]
def bin2(x,y):la([(.150,0),(.185,.60),(.196,.612),(.196,.630),(.180,.632),(.172,.600),(.140,.05),(0,.05)],'kt_irn',(x,y,0),26);la([(.1645,.18),(.176,.182),(.1785,.215),(.169,.217)],'kt_brs',(x,y,0),26);[la([(.03,0),(.036,.02),(.02,.045),(0,.05)],'tr_chk',(x+dx,y+dy,.50+dz),8) for dx,dy,dz in((.05,.03,.05),(-.06,.02,.03),(0,-.07,.05),(.02,.02,.09))];la([(0,.52),(.150,.53)],'tr_chk',(x,y,0),14)
LP=[]
def lamp(x,y,h,r=.15,dr=.48):
    la([(0,h),(.060,h),(.066,h-.010),(.044,h-.030),(.010,h-.036)][::-1],'kt_brs',(x,y,0),20);cy((x,y,h-dr),(x,y,h-.03),.008,'kt_brs',8);z=h-dr-.12;la([(.010,.10),(.050,.095),(.062,.070),(.060,.050),(.050,.050)][::-1],'kt_brs',(x,y,z),22);la([(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(.001,2.72,18)],'ht_lam',(x,y,z-.08),28);LP.append((x,y,ZO+z-.08))
def corner(ax,p,sg,a,b,z=3.2):q=sorted((p,p+sg*.05));bx(*(((a,q[0],z-.085),(b,q[1],z)) if ax=='x' else((q[0],a,z-.085),(q[1],b,z))),'lv_wal',.014)
def side(p,sg,a0,a1,ops,lk): # stena chodby s otvormi a skrinkami; ops=(x0,x1,h)
    wall('x',p,a0,a1,0,H,'kt_pls',sg,[(a,b,0,h) for a,b,h in ops])
    c=[a0]+[q for a,b,h in sorted(ops) for q in(a-.095,b+.095)]+[a1]
    for a,b in zip(c[::2],c[1::2]): # obloženie len tam, kde nie sú skrinky
        for q0,q1 in segs(a,b,[(u+.02,w-.02) for u,w in lk if u<b and w>a],0):
            if q1-q0>.06:wain('x',p,sg,q0,q1)
    for a,b,h in ops:cas('x',p,(a,b),h,sg,'lv_wal',.095);rev('x',(a,b),p-sg*.2,p,h,'lv_wal');bx((a,p-sg*.2,0),(b,p,.008),'lv_wak',0)
    corner('x',p,sg,a0,a1)
def corridor(f):
    hq(-30,30,CY0,CY1,0,'ch_flr');F1([(-30,CY0,H),(-30,CY1,H),(30,CY1,H),(30,CY0,H)],'kt_cei')
    for i in range(15):x=-29.4+4.2*i;bx((x-.09,CY0,H-.15),(x+.09,CY1,H),'lv_wal',.012,L=1)
    for i in range(14):lamp(-27.3+4.2*i,0,H)
def lkall(L,p,sg,skip=None):
    out=[]
    for a,b in L:
        n=int((b-a)/.38)
        if n:o=a+((b-a)-n*.38)/2;out.append((o,o+n*.38));lockers(p,a,b,sg,skip)
    return out
RR=random.Random(3)
def highs(p,sg,lk,ops): # obrazy nad skrinkami
    k=RR.randrange(8)
    for a,b in lk:
        x=a+.9
        while x<b-.5:
            uv,w,h,m=PICS[k%8];k+=1
            pic(uv,x,2.36,w,h,p,sg,m,'tr_pap' if (k-1)%8>5 else 'ch_sgn');x+=RR.uniform(1.9,3.1)
# ================================================================ prízemie
corridor(0);SO=[(*D(c),2.15) for c in CLS]
lkS=lkall(segs(-29.8,-5.9,[(a,b+.45) for a,b,h in SO[:2]]),CY0,1)+lkall(segs(5.9,29.8,[(a,b+.45) for a,b,h in SO[2:]]),CY0,1,10.0)
side(CY0,1,-30,-5.8,SO[:2],lkS);side(CY0,1,5.8,30,SO[2:],lkS);highs(CY0,1,lkS,0)
for i,c in enumerate(CLS):sign(i,D(c)[1]+.33,CY0,1)
NO=[(*v,2.15) for v in ND.values()];LN=[];GAP=[]
for a,b in segs(-29.8,-3.2,[(v[0],v[1]+.45) for v in ND.values() if v[0]<0],.2):
    if b-a<7 or a<-22:LN.append((a,b))
    else:LN+=[(a,a+(b-a)*.42),(b-(b-a)*.32,b)];GAP.append((a+(b-a)*.42,b-(b-a)*.32))
LN+=[(a,b) for a,b in segs(3.2,29.8,[(v[0],v[1]+.45) for v in ND.values() if v[0]>0]+[(25.4,27.2)],.2) if b-a>1.6]
lkN=lkall(LN,CY1,-1);side(CY1,-1,-30,-3,NO[:3],lkN);side(CY1,-1,3,30,NO[3:]+[(25.6,27.,2.3)],lkN);highs(CY1,-1,lkN,0);print('GAP',GAP,LN)
for k,i in(('staff',9),('prin',8),('boys',10),('jan',11),('nurse',12),('det',13)):sign(i,ND[k][1]+.33,CY1,-1)
sign(17,26.3,CY1,-1,2.52,.44)
for j,(a,b) in enumerate(GAP):
    m=(a+b)/2;w=b-a
    if w>1.6:cork(m-.62,m+.10,1.42,2.22,CY1,-1);post(0,m+.55,CY1,-1,1.42,.80);exting(b-.16,CY1,-1) if w>2.1 else None;pic(*PICS[2+j][:1],m,2.42,PICS[2+j][1],.46,CY1,-1,PICS[2+j][3])
exting(3.55,CY1,-1);post(4,28.9-.3 if 0 else 24.35,CY1,-1,1.45,.72) if 0 else None
# konce
for x,sg,u in((-30,1,cp(1112,402,1548,558)),(30,-1,cp(1562,402,2046,558))):
    wall('y',x,CY0,CY1,0,H,'kt_pls',sg,[(-1.,1.,0,2.3)]);cas('y',x,(-1.,1.),2.3,sg,'lv_wal',.095);rev('y',(-1.,1.),x-sg*.2,x,2.3,'lv_wal');bx((x-sg*.2,-1.,0),(x,1.,.008),'lv_wak',0);corner('y',x,sg,CY0,CY1);[wain('y',x,sg,a,b) for a,b in((CY0,-1.095),(1.095,CY1))]
    w=.80;h=w*2*156/(436 if sg>0 else 484);h=min(h,.52);w=h*(436 if sg>0 else 484)/156/2;labx(-w,w,2.50,2.50+h,x+sg*.030,u,'ch_sgn',sg);bx((x,-w-.02,2.48),(x+sg*.028,w+.02,2.52+h),'kt_brs',.006)
bin2(-3.4,1.92);bin2(29.62,-1.72);bin2(5.4,-2.7)
# ---- vstupná hala
hy=-11.4;X_=5.8
hq(-X_,X_,hy,CY0,0,'ch_flr');F1([(-X_,hy,H),(-X_,CY0,H),(X_,CY0,H),(X_,hy,H)],'kt_cei')
for y in(CY0-.02,-7.2):bx((-X_,y-.12,H-.17),(X_,y+.12,H),'lv_wal',.014,L=0)
for sg in(1,-1):
    wall('y',-sg*X_,hy,CY0,0,H,'kt_pls',sg);wain('y',-sg*X_,sg,hy,CY0);corner('y',-sg*X_,sg,hy,CY0);bx((-sg*X_-.03,CY0-.16,0),(-sg*X_+.03,CY0+.03,H-.17),'lv_wal',.012,L=2)
WH=((-5.,-2.9),(2.9,5.));MD=((-2.1,-.05),(.05,2.1))
wall('x',hy,-X_,X_,0,H,'kt_pls',1,[(a,b,.9,2.7) for a,b in WH]+[(a,b,0,2.55) for a,b in MD]);corner('x',hy,1,-X_,X_)
for a,b in((-X_,-2.195),(2.195,X_)):wain('x',hy,1,a,b,z1=.88)
cas('x',hy,(-2.1,2.1),2.55,1,'lv_wal',.095);[rev('x',q,hy-.3,hy,2.55,'lv_wal') for q in MD];bx((-.05,hy-.05,0),(.05,hy+.022,2.55),'lv_wal',.006,L=2);bx((-2.1,hy-.3,0),(2.1,hy,.008),'lv_wak',0)
for a,b in WH:
    z0,z1=.9,2.7;rev('x',(a,b),hy,hy-.30,z1,'kt_cre',z0)
    for lo,hi in(((a-.085,z0-.02),(a,z1+.085)),((b,z0-.02),(b+.085,z1+.085)),((a,z1),(b,z1+.085))):bx((lo[0],hy,lo[1]),(hi[0],hy+.026,hi[1]),'lv_wal',.005)
    bx((a-.13,hy-.27,z0-.035),(b+.13,hy+.085,z0),'lv_wal',.008,L=0);yf=hy-.255;fr=lambda x0,x1,q0,q1:bx((x0,yf,q0),(x1,yf+.045,q1),'kt_cre',.004);w=(b-a)/3
    fr(a,a+.055,z0,z1);fr(b-.055,b,z0,z1);fr(a+.055,b-.055,z0,z0+.065);fr(a+.055,b-.055,z1-.055,z1);[fr(a+i*w-.03,a+i*w+.03,z0+.065,z1-.055) for i in(1,2)];bx((a+.05,yf+.003,2.08),(b-.05,yf+.048,2.14),'kt_cre',.004)
    rad(a+.25,b-.25,hy+.012,17);cy((a-.24,hy+.105,2.86),(b+.24,hy+.105,2.86),.013,'kt_brs',10)
    for x in(a-.24,b+.24):la([(0,-.02),(.018,-.012),(.024,0),(.018,.012),(0,.02)],'kt_brs',(x,hy+.105,2.86),12,Matrix.Rotation(math.pi/2,3,'Y'))
    for sg,x in((1,a-.20),(-1,b+.20)):
        ph=U(0,6);wd=.34
        def cu(u,v,x=x,sg=sg,ph=ph):z=2.855-v*2.02;pin=1-.42*math.exp(-((z-1.30)/.42)**2);q=x+sg*(u*wd*pin);d=.034*math.sin(u*31+ph)*(.55+.45*v)+.012*math.sin(u*13+v*5+ph);return (q,hy+.105+d,z+.006*math.sin(u*31)),(u*1.,-v*2.2)
        cloth((lambda u,v,cu=cu:cu(u,v)) if sg>0 else (lambda u,v,cu=cu:cu(1-u,v)),'lv_curt',40,12);tb([(x-sg*.01,hy+.05,1.31),(x+sg*wd*.32,hy+.152,1.295),(x+sg*wd*.62,hy+.05,1.31)],.012,'ht_c3',7)
bx((-1.70,hy+.028,2.665),(1.70,hy+.060,3.105),'lv_wak',.008) if 0 else None
labx_=0;w=1.42;bx((-w-.02,hy,2.675),(w+.02,hy+.028,3.105),'kt_brs',.006);lab(-w,w,2.69,3.09,hy+.030,cp(2,402,1098,558),'ch_sgn',1)
for x in(-4.35,0,4.35):
    for y in(-9.35,-4.75):lamp(x,y,H,.17,.40)
mb=Mb('ch_sgn');n=48;C_=(256/2048,1-1320/2048);r=1.25;c=(0,-6.2)
for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda t:((c[0]+r*math.sin(t),c[1]+r*math.cos(t),.004),(C_[0]+.1215*math.sin(t),C_[1]+.1215*math.cos(t)));q=[((*c,.004),C_),f(b),f(a)];pol(mb,[k[0] for k in q],[k[1] for k in q],(0,0,1))
mb.end();la([(r-.01,0),(r-.005,.007),(r+.018,.007),(r+.024,0)],'ch_gol',(*c,0),64)
MM('ht_mat','ht_mat',(1,1),r=1.,nr=0) if 'ht_mat' not in MAT else None
bx((-1.6,-10.95,0),(1.6,-9.55,.014),'kt_dol',.004);Mb('ht_mat').add([(-1.55,-10.90,.0145),(1.55,-10.90,.0145),(1.55,-9.60,.0145),(-1.55,-9.60,.0145)],[(0,0),(2,0),(2,1),(0,1)]).end()
for sg in(1,-1): # vitríny s pohármi
    x=sg*5.78;X=lambda d:x-sg*d;y0,y1=-9.8,-6.4
    def b3(d0,u0,z0,d1,u1,z1,m,bv=.004,L=None):bx((X(d0),u0,z0),(X(d1),u1,z1),m,bv,L=L)
    b3(0,y0,0,.42,y1,.09,'lv_wak',0,1);b3(.0,y0+.01,.09,.40,y1-.01,.90,'lv_wal',.004,1);b3(0,y0-.02,.90,.445,y1+.02,.935,'lv_wal',.009,1)
    for i in range(4):
        a=y0+.03+i*(y1-y0-.06)/4;b=a+(y1-y0-.06)/4;b3(.395,a+.012,.12,.418,b-.012,.87,'lv_wal',.006,2);b3(.410,a+.085,.20,.424,b-.085,.79,'lv_wak',.010,2);la([(0,0),(.007,0),(.006,.012),(.013,.022),(.010,.030),(0,.032)],'kt_brs',(X(.418),(b-.045 if i%2==0 else a+.045),.55),12,Matrix.Rotation(-sg*math.pi/2,3,'Y'))
    b3(0,y0+.02,.935,.012,y1-.02,2.14,'ht_c3',0,2)
    for u in(y0,-8.11,y1-.035):b3(0,u,.935,.40,u+.035,2.16,'lv_wal',.004,2)
    b3(0,y0+.03,1.535,.36,y1-.03,1.56,'lv_wal',.003,1);b3(0,y0-.03,2.14,.44,y1+.03,2.20,'lv_wal',.010,1);b3(.0,y0-.015,2.20,.41,y1+.015,2.225,'lv_wal',.006,1)
    for i in range(12):
        u=y0+.24+i*.268;z=.935 if i%2 else 1.56
        if abs(u+8.09)>.07:trophy(X(.20+U(-.05,.05)),u,z,U(.20,.42),'ch_gol' if R.random()<.72 else 'kt_stl')
    for i,u in enumerate((-9.35,-7.45)):labx(u-.13,u+.13,1.62,1.96,-0+X(.016),PICS[3+i+(sg>0)][0] if i+(sg>0)<3 else PICS[5][0],'ch_sgn',-sg)
    trophy(X(.22),-8.7,2.225,.34);bx((X(.36),-7.7,2.225),(X(.08),-7.2,2.42),'kt_brd',.005)
    bench(-5.5,-3.7,x,-sg,'y')
    imp('plant.floor-02',(sg*5.12,-10.72,0),.7*sg,(.62,.62,.62),.35)
bag(-5.52,-5.05,.445,-math.pi/2+.1,'ht_c3','ht_c1');bag(5.50,-4.2,.445,math.pi/2-.15,'ht_c4','ht_c5');bag(5.30,-5.62,0,math.pi/2+.5,'ht_c1','ht_c2')
q=(X_-.0);bx((-X_,-5.55,1.36),(-X_+.012,-3.65,2.42),'tr_crk',0);frx(-5.55,-3.65,1.36,2.42,-X_,1,'lv_wal',.05,.03)
US=[(791,371,889,499),(906,381,1009,519),(801,516,894,639),(911,536,1004,639),(661,741,779,899),(531,741,649,899)]
labx(-4.95,-4.35,1.46,1.46+.60*470/334,-X_+.016,cp(1706,581,2038,1049),'ch_sgn')
for y,z,k in((-5.32,2.12,0),(-5.30,1.70,3),(-4.08,2.10,1),(-3.86,1.72,5),(-4.14,1.62,2)):u=US[k];w=.19;h=w*(u[3]-u[1])/(u[2]-u[0]);labx(y-w/2,y+w/2,z-h/2,z+h/2,-X_+.016,ap(*u))
for i,y in((3,-5.45),(2,-3.75)):a=i*341;labx(y-.28,y+.28,1.40,2.19,X_-.008,cp(a+1,581,a+333,1049),'ch_sgn',-1)
labx(-4.95,-4.25,1.52,2.36,X_-.012,cp(1271,1061,1449,1299),'ch_sgn',-1);frx(-4.95,-4.25,1.52,2.36,X_,-1,'lv_wal',.04,.028)
RY=Matrix.Rotation(-math.pi/2,3,'Y');cl=(X_,-2.95,2.50);ring(cl,.19,'lv_wal',M=RY);mb=Mb('tr_pap');n=36;C_=(470/1024,1-500/1024);rr=.195
for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda t:((X_-.030,cl[1]-rr*math.sin(t),cl[2]+rr*math.cos(t)),(C_[0]+.1255*math.sin(t),C_[1]+.1255*math.cos(t)));q=[((X_-.030,cl[1],cl[2]),C_),f(b),f(a)];pol(mb,[k[0] for k in q],[k[1] for k in q],(-1,0,0))
mb.end()
def hand(t,L,w,x):b_=Mb('kt_blk');d=(-math.sin(t),math.cos(t));p=(d[1],-d[0]);pol(b_,[(x,cl[1]+d[0]*k+p[0]*j,cl[2]+d[1]*k+p[1]*j) for k,j in((-.025,-w),(L,-w*.4),(L,w*.4),(-.025,w))],None,(-1,0,0));b_.end()
hand(4.30,.10,.008,X_-.034);hand(1.6,.15,.006,X_-.037)
# ---- schodisko
sy0,sy1,sy2=2.7,6.7,8.8;W3=2.9;n_=10;rz=H1/2/n_;rx=(sy1-sy0)/n_;TH=H1*2-.2
for i in range(n_):
    for s_,x0,x1 in((1,.12,3.),(-1,-3.,-.12)):
        y=sy0+i*rx if s_>0 else sy1-i*rx;z=(i+1)*rz+(0 if s_>0 else H1/2);ya,yb=(y-.03,y+rx) if s_>0 else(y-rx,y+.03);bx((x0,ya,z-.035),(x1,yb,z),'ke_flr' if 0 else 'lv_wal',.007,L=0);pol(mb:=Mb('kt_cre'),[(x0,y,z-rz),(x1,y,z-rz),(x1,y,z-.03),(x0,y,z-.03)],None,(0,-s_,0));mb.end()
bx((-3,sy1-.0,H1/2-.15),(3,sy2,H1/2-.001),'lv_wal',0,L=0);hq(-3,3,sy1,sy2,H1/2,'ke_flr')
hq(-3,3,CY1,sy1,0,'ch_flr')
# steny schodiska: hladká omietka, natretý pás a lišta pozdĺž schodov
def sw(x,sg,path):
    mb=Mb('kt_pls');mg=Mb('kt_pnt');sc_=1.1
    for (y0,z0),(y1,z1) in zip(path,path[1:]):
        P=lambda y,z,d=0:(x+sg*d,y,z);n=max(1,round(abs(y1-y0)/.118))
        pol(mb,[P(y0,z0),P(y1,z1),P(y1,TH),P(y0,TH)],None,(sg,0,0))
        for i in range(n):
            a,b=i/n,(i+1)/n;ya,yb=y0+(y1-y0)*a,y0+(y1-y0)*b;za,zb=z0+(z1-z0)*a,z0+(z1-z0)*b;g=.007*(1 if yb>ya else -1);sl=(zb-za)/(yb-ya)
            for u0,d0,u1,d1 in((ya,.004,ya+g,.016),(ya+g,.016,yb-g,.016),(yb-g,.016,yb,.004)):e0,e1=za+(u0-ya)*sl,za+(u1-ya)*sl;q=[(u0,e0-.2),(u1,e1-.2),(u1,e1+1.06),(u0,e0+1.06)];pol(mg,[P(u0,q[0][1],d0),P(u1,q[1][1],d1),P(u1,q[2][1],d1),P(u0,q[3][1],d0)],[(k[0]/sc_,k[1]/sc_) for k in q],(sg,0,0))
        for h,w_,d in((1.05,.055,.030),(1.105,.022,.050)): # lišty
            for e in((d,0),):
                q0,q1=(y0,z0+h),(y1,z1+h);m_=Mb('lv_wal');pol(m_,[P(*q0,d),P(*q1,d),P(q1[0],q1[1]+w_,d),P(q0[0],q0[1]+w_,d)],None,(sg,0,0));pol(m_,[P(q0[0],q0[1]+w_,0),P(q1[0],q1[1]+w_,0),P(q1[0],q1[1]+w_,d),P(q0[0],q0[1]+w_,d)],None,(0,0,1));pol(m_,[P(*q0,0),P(*q1,0),P(*q1,d),P(*q0,d)],None,(0,0,-1));m_.end()
    mb.end();mg.end()
sw(3.,-1,[(CY1,0),(sy0,0),(sy1,H1/2),(sy2,H1/2)]);sw(-3.,1,[(CY1,H1),(sy0,H1),(sy1,H1/2),(sy2,H1/2)])
wall('x',sy2,-3.,3.,H1/2,TH,'kt_pls',-1,[(-1.6,1.6,3.6,6.1)]);ZS=ZO;ZO=H1/2;wain('x',sy2,-1,-3.,3.);ZO=ZS
a,b,z0,z1=-1.6,1.6,3.6,6.1;rev('x',(a,b),sy2,sy2+.30,z1,'kt_cre',z0)
for lo,hi in(((a-.085,z0-.02),(a,z1+.085)),((b,z0-.02),(b+.085,z1+.085)),((a,z1),(b,z1+.085))):bx((lo[0],sy2-.026,lo[1]),(hi[0],sy2,hi[1]),'lv_wal',.005)
bx((a-.13,sy2-.085,z0-.035),(b+.13,sy2+.27,z0),'lv_wal',.008,L=0);yf=sy2+.21
for q in((a,a+.055,z0,z1),(b-.055,b,z0,z1),(a,b,z0,z0+.06),(a,b,z1-.055,z1),(a,b,5.2,5.26),*[(a+i*.8-.03,a+i*.8+.03,z0,z1) for i in(1,2,3)]):bx((q[0],yf,q[2]),(q[1],yf+.045,q[3]),'kt_cre',.004)
F1([(-3,CY1,TH),(-3,sy2,TH),(3,sy2,TH),(3,CY1,TH)],'kt_cei');wall('x',CY1,-3,3,H,H1,'kt_pls',-1) if 0 else None
wall('x',CY1,-3.,-.1,0,H,'kt_pls',-1);wain('x',CY1,-1,-3.,-.1);bx((-3.,CY1-.02,H-.12),(3.,CY1+.12,H1-.0),'lv_wal',.010,L=0);corner('x',CY1,-1,-3,-.1);post(1,-2.35,CY1,-1,1.40,.88);pic(*PICS[0][:1],-1.25,1.62,.96,.64,CY1,-1,'lv_wal')
mb=Mb('kt_pls');pol(mb,[(-.1,CY1,0),(-.1,sy1,0),(-.1,sy1,H1/2-.1),(-.1,sy0,H1-.1),(-.1,CY1,H1-.1)],None,(1,0,0));mb.end() # bok ľavého ramena
mb=Mb('kt_pls');pol(mb,[(-3,sy1,H1/2-.12),(-.1,sy1,H1/2-.12),(-.1,sy0,H1-.12),(-3,sy0,H1-.12)],None,(0,0,-1));mb.end()
for x,za,zb in((.12,0,H1/2),(-.12,H1,H1/2)): # zábradlie: schodnica, stĺpiky, madlo
    f=lambda y:za+(zb-za)*(y-sy0)/(sy1-sy0);s_=1 if x>0 else -1
    m_=Mb('lv_wal')
    for d,nn in((-.022,-1),(.022,1)):pol(m_,[(x+d,sy0-.05,f(sy0)-.16),(x+d,sy1,f(sy1)-.16),(x+d,sy1,f(sy1)+.20),(x+d,sy0-.05,f(sy0)+.20)],None,(nn,0,0))
    pol(m_,[(x-.022,sy0-.05,f(sy0)+.20),(x+.022,sy0-.05,f(sy0)+.20),(x+.022,sy1,f(sy1)+.20),(x-.022,sy1,f(sy1)+.20)],None,(0,0,1));m_.end()
    n=19
    for i in range(1,n):
        y=sy0+(sy1-sy0)*i/n;z=f(y)+.20;h=.70;la([(.011,0),(.011,.06),(.017,.08),(.010,.11),(.016,.26),(.018,.33),(.011,.52),(.016,.56),(.010,.60),(.010,h)],'kt_cre',(x,y,z),8)
    tb([(x,sy0-.04,f(sy0)+.915),(x,sy1+.02,f(sy1)+.925)],.034,'lv_wal',10)
for y,z,h in((sy0-.09,0,1.12),(sy1+.07,H1/2,1.12)):
    for x in((.12,) if z==0 else(.0,)):bx((x-.06,y-.06,z),(x+.06,y+.06,z+h),'lv_wal',.010);la([(0,0),(.072,0),(.075,.018),(.045,.030),(.050,.045),(.062,.075),(.050,.110),(0,.125)],'lv_wal',(x,y,z+h),18)
# zábradlie na poschodí
x=.0
bx((-.06,sy0-.15,H1),(.06,sy0-.03,H1+1.12),'lv_wal',.010);la([(0,0),(.072,0),(.075,.018),(.045,.030),(.050,.045),(.062,.075),(.050,.110),(0,.125)],'lv_wal',(0,sy0-.09,H1+1.12),18)
bx((-.06,CY1,H1),(.06,CY1+.12,H1+1.12),'lv_wal',.010);la([(0,0),(.072,0),(.075,.018),(.045,.030),(.050,.045),(.062,.075),(.050,.110),(0,.125)],'lv_wal',(0,CY1+.06,H1+1.12),18)
bx((.06,CY1+.02,H1),(3.,CY1+.10,H1+.12),'lv_wal',.006,L=0);tb([(.05,CY1+.06,H1+.95),(3.,CY1+.06,H1+.95)],.034,'lv_wal',10);tb([(0,CY1+.12,H1+.95),(0,sy0-.15,H1+.95)],.034,'lv_wal',10)
for i in range(1,15):la([(.011,.10),(.011,.16),(.017,.18),(.010,.21),(.016,.40),(.018,.48),(.011,.70),(.016,.74),(.010,.78),(.010,.95)],'kt_cre',(.06+i*.196,CY1+.06,H1),8)
for i in range(1,3):la([(.011,0),(.011,.16),(.017,.18),(.010,.21),(.016,.40),(.018,.48),(.011,.70),(.016,.74),(.010,.78),(.010,.95)],'kt_cre',(0,CY1+.12+i*.077,H1),8)
hq(-3.,.1,CY1,sy0+.02,H1+.001,'ch_flr');ZS=ZO;pic(*PICS[1][:1],0,4.75-2.2+.0,1.1,.73,sy2,-1,'kt_brs') if 0 else None
lamp(0,5.2,TH,.20,.75);lamp(1.5,CY1+.75,H-.0,.0001,.1) if 0 else None
A0=OB[:];OB.clear()
# ================================================================ poschodie
ZO=H1;corridor(1)
lkS=lkall(segs(-29.8,29.8,[(a,b+.45) for a,b,h in SO]+[(-5.6,5.6)]),CY0,1);GO=[(-4.4,-1.6,2.5),(1.6,4.4,2.5)];side(CY0,1,-30,30,SO+GO,lkS);highs(CY0,1,lkS,0)
for a,b,h in GO:cas('x',CY0-.2,(a,b),h,-1,'lv_wal',.095)
for i,c in enumerate(CLS):sign(4+i,D(c)[1]+.33,CY0,1)
lkN=lkall(segs(-29.8,-3.2,[(-28,-25.4),(-10.8,-8.9)],.1)+segs(3.4,29.8,[(6.2,9.0)],.1),CY1,-1);side(CY1,-1,-30,-3,[(*UD['club'],2.15),(*UD['lab'],2.15)],lkN);side(CY1,-1,3,30,[(*UD['lib'],2.3)],lkN);highs(CY1,-1,lkN,0)
sign(16,-26.24,CY1,-1);sign(15,-9.30,CY1,-1);sign(14,8.62,CY1,-1);pic(cp(35,1420-321,477,1541),0,1.42,.66,.66,CY0,1,'kt_brs') if 0 else None
post(3,-.55,CY0,1,1.36,.86);post(4,.55,CY0,1,1.36,.86);post(2,-5.15,CY0,1,1.40,.80);post(5,5.1,CY0,1,1.40,.80);bench(-.95,.95,CY0+.0,1);bag(-.55,CY0+.24,.445,.2,'ht_c2','ht_c5');exting(-5.62,CY0,1)
for x,sg in((-30,1),(30,-1)):
    wall('y',x,CY0,CY1,0,H,'kt_pls',sg,[(-1.,1.,.9,2.6)]);wain('y',x,sg,CY0,CY1,z1=.88);corner('y',x,sg,CY0,CY1)
    rev('y',(-1.,1.),x,x-sg*.30,2.6,'kt_cre',.9)
    for lo,hi in(((-1.085,.88),(-1.,2.685)),((1.,.88),(1.085,2.685)),((-1.,2.6),(1.,2.685))):bx((x,lo[0],lo[1]),(x+sg*.026,hi[0],hi[1]),'lv_wal',.005)
    bx((x-sg*.27,-1.13,.865),(x+sg*.085,1.13,.90),'lv_wal',.008,L=1);xf=x-sg*.255
    for q in((-1.,-.945,.9,2.6),(.945,1.,.9,2.6),(-1,1,.9,.96),(-1,1,2.545,2.6),(-.03,.03,.9,2.6),(-1,1,2.0,2.06)):bx((xf,q[0],q[2]),(xf+sg*.045,q[1],q[3]),'kt_cre',.004)
    imp('plant.table',(x+sg*-.08,.45*sg,.90),.6,(1.,1.,1.));cy((x+sg*.105,-1.24,2.76),(x+sg*.105,1.24,2.76),.013,'kt_brs',10)
    for s2 in(1,-1):
        ph=U(0,6);wd=.34
        def cu(u,v,x=x,sg=sg,ph=ph,s2=s2):z=2.755-v*1.95;pin=1-.42*math.exp(-((z-1.30)/.42)**2);q=-s2*1.20+s2*(u*wd*pin);d=.034*math.sin(u*31+ph)*(.55+.45*v);return (x+sg*(.105+d),q,z),(u*1.,-v*2.2)
        cloth(cu,'lv_curt',36,12)
A1=OB[:];OB.clear();ZO=0.
# ================================================================ krídla dverí (y = hrúbka)
def panel(x0,x1,z0,z1,m='lv_wal',m2='lv_wak'):
    bx((x0,-.008,z0),(x1,.008,z1),m2,0,L=2)
    for sg in(1,-1):q=sorted((sg*.006,sg*.016));bx((x0+.035,q[0],z0+.035),(x1-.035,q[1],z1-.035),m,.007,L=2)
def leafd(W,Hd,th,zg,tp,gl,nx,nz,kick):
    fb=lambda a,b,c,d,L:bx((a,-th,c),(b,th,d),'lv_wal',.004,L=L);st=.115
    fb(0,st,0,Hd,2);fb(W-st,W,0,Hd,2);fb(st,W-st,0,.24,0);fb(st,W-st,zg-.13,zg,0);fb(st,W-st,tp,Hd,0);m=W/2;fb(m-.045,m+.045,.24,zg-.13,2);panel(st,m-.045,.24,zg-.13);panel(m+.045,W-st,.24,zg-.13)
    bx((st,-.005,zg),(W-st,.005,tp),gl,0)
    for i in range(1,nx):x=st+(W-2*st)*i/nx;bx((x-.013,-.016,zg),(x+.013,.016,tp),'lv_wal',.003,L=2)
    for i in range(1,nz):z=zg+(tp-zg)*i/nz;bx((st,-.016,z-.013),(W-st,.016,z+.013),'lv_wal',.003,L=0)
    if kick:[bx((.02,min(sg*th,sg*(th+.003)),.02),(W-.02,max(sg*th,sg*(th+.003)),.20),'kt_brs',0) for sg in(1,-1)]
leafd(.95,2.14,.022,1.15,2.02,'ch_fro',2,3,1)
for sg in(1,-1):
    y=sg*.022;bx((.862,min(y,y+sg*.006),.93),(.908,max(y,y+sg*.006),1.12),'kt_brs',.003);la([(0,0),(.012,0),(.012,.022),(.022,.032),(.029,.046),(.026,.062),(.012,.070),(0,.070)],'kt_brs',(.885,y+sg*.004,1.05),16,Matrix.Rotation(-sg*math.pi/2,3,'X'));bx((.881,min(y,y+sg*.0072),.955),(.889,max(y,y+sg*.0072),.985),'kt_blk',0)
B0=OB[:];OB.clear()
leafd(.995,2.29,.022,1.05,2.12,'glass',2,3,1)
for sg in(1,-1):y=sg*.022;bx((.16,min(y+sg*.045,y+sg*.030),.955),(.86,max(y+sg*.045,y+sg*.030),1.00),'kt_brs',.006);[cy((q,y,.978),(q,y+sg*.034,.978),.010,'kt_brs',8) for q in(.20,.82)]
B1=OB[:];OB.clear()
leafd(1.02,2.54,.024,.86,2.40,'glass',2,3,1)
for sg in(1,-1):y=sg*.024;tb([(.945,y,.98),(.945,y+sg*.055,.99),(.945,y+sg*.055,1.36),(.945,y,1.37)],.013,'kt_brs',8)
B2=OB[:];OB.clear()
# dvierka hrdinovej skrinky: pánt x=0, čelo -y
mb=Mb('ch_lkr');mh=Mb('ch_hol');ma={k:Mb(k) for k in('ch_lka','ch_lkb','kt_stl','kt_brs')};ST=R.getstate();R.seed(1);front(-.010,.412,-1,False,1,mb,ma,mh,False);R.setstate(ST);mb.end();mh.end();[m.end() for m in ma.values()]
bx((.002,-.011,.127),(.358,.012,1.843),'ch_lka',0);import json;AT=json.load(open('/home/claude/g/sgn.json'));mt('sgn',tex='sgn.jpg',r=.45);u=AT['freak'];lab(.09,.27,1.14,1.40,-.0135,u,'sgn',-1)
B3=OB[:];OB.clear()
# ================= spojiť
exec(_v[_v.index("def join(L,n)"):_v.index("o=join(OB,'vest')")])
_l=_v[_v.index("def lm(o,mar)"):_v.index("if 'nolm' not in")];exec(_l.replace("dict(ht_flr=1.6,ht_wpp=1.2,kt_cei=1.,","dict(ch_flr=1.1,kt_cei=.62,ch_lkr=1.05,ch_lka=.6,ch_lkb=.6,ch_hol=.3,kt_stl=.3,ch_gol=.45,ch_sgn=1.,lv_wak=.6,"))
K=[(A0,'chod'),(A1,'chou'),(B0,'chd'),(B1,'chdd'),(B2,'chdg'),(B3,'chlk')];OO=[join(L,n) for L,n in K]
for x in list(bpy.data.objects):
    if x not in OO:bpy.data.objects.remove(x)
if 'nolm' not in sys.argv:lm(OO[0],.0003);lm(OO[1],.0003)
import collections
for o in OO:
    ct=collections.Counter()
    for p in o.data.polygons:ct[o.data.materials[p.material_index].name]+=len(p.vertices)-2
    print('TRI',o.name,sum(ct.values()),ct.most_common(12))
json.dump(LP,open('/home/claude/g/chodlp.json','w'));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/chod.blend');print('OK')
