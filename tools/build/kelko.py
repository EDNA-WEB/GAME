# nová Kelkova izba: 'kelk' (svetelná mapa) + 'kedl','kedr' (krídla skrine, otáčajú sa); rozmery ako room.py
import sys
_qs=open('/home/claude/g/kuch.py').read();exec(_qs[:_qs.index("WC=.98")]);ZO=0.;R=random.Random(41);U=R.uniform
_vs=open('/home/claude/g/vest.py').read();_rs=open('/home/claude/g/room.py').read()
def _g(src,a,b,rp=()):
    t=src[src.index(a):src.index(b,src.index(a))]
    for x,y in rp:t=t.replace(x,y)
    exec(t,globals())
_g(_qs,"def rev(","rev('x',BD");_g(_qs,"def cloth(","def tow(");_g(_qs,"def sheet(","sheet(3.62");_g(_qs,"def swi(","swi('y',KX[0]");_g(_qs,"def plate(","for i in range(4):plate");_g(_qs,"def mug(","for y,m,a in((-14.92")
_g(_vs,"def pan(","pan('x',Y0",(("lv_wal","ke_whi"),("lv_wak","ke_whi")));_g(_vs,"def frm(","def pic(");_g(_vs,"def lab(","for i in range(4):c=");_g(_vs,"def laby(","kx=X1")
MM('ke_cei','kt_cei',(2.9,2.9),'f4f2ec',.95,0);MM('ke_flr','ke_flr',(1.0,1.0),r=1,rt='ke_flr_r');MM('ke_wpp','ke_wpp',(.8,.8),r=1,rt='ke_wpp_r');MM('ke_rug','ke_rug',(1,1),r=1,nr='ke_fur_n');MM('ke_cur','ke_cur',(.6,.6),r=.9,nr='k_lin_n',dbl=True);MM('ke_pap','ke_pap',(1,1),r=.6,nr=0,dbl=True);MM('ke_scr','ke_scr',(1,1),r=.15,nr=0)
for n,c in(('ke_fbr','8a5a34'),('ke_fgr','5f8f4a'),('ke_fpk','c88a96'),('ke_fcr','e2d2b4')):MM(n,'ke_fur',(.16,.16),c,1.,'ke_fur_n')
for n,c,r,mtl in(('ke_whi','e6e2d8',.38,0),('ke_wht','efece4',.45,0),('ke_gld','c8963a',.25,.75),('ke_oak','b98a58',.45,0),('ke_nvy','22395c',.4,0),('ke_red','b8322a',.28,0),('ke_ylw','e0ac34',.35,0),('ke_grn','4f8a4a',.4,0),('ke_blu','3a72b0',.3,0),('ke_org','d6702a',.35,0),('ke_pur','70488c',.4,0),('ke_blk','141518',.35,0),('ke_gry','5a5e64',.4,0),('ke_slv','b6babd',.25,.6),('ke_cak','6a3c22',.8,0),('ke_ice','ecd6d8',.5,0),('ke_glb','2a5f92',.2,0),('ke_shd','f2e6cc',.6,0),('ke_pig','d98a94',.25,0),('ke_scn','10141a',.12,0)):mt(n,s(c),r,metal=mtl)
V=Vector;X0,X1,Y0,Y1,H=-2.1,2.1,-1.8,1.8,2.55;W0,W1,Z0,Z1=-.15,1.45,.92,2.12;PH=.78;DO=(1.0,1.78)
ap=lambda a,b,c,d:(a/2048,1-d/2048,c/2048,1-b/2048)
# ================= obal
hq(X0,X1,Y0,Y1,0,'ke_flr');F1([(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],'ke_cei')
wall('y',X0,Y0,Y1,0,H,'ke_wpp',1);wall('y',X1,Y0,Y1,0,H,'ke_wpp',-1);wall('x',Y0,X0,X1,0,H,'ke_wpp',1,[(*DO,0,2.0)]);wall('x',Y1,X0,X1,0,H,'ke_wpp',-1,[(W0,W1,Z0,Z1)])
pan('y',X0,1,Y0+.02,Y1-.02,8);pan('y',X1,-1,Y0+.02,Y1-.02,8);pan('x',Y1,-1,X0,X1,9);pan('x',Y0,1,X0,DO[0]-.082,7);pan('x',Y0,1,DO[1]+.082,X1,1)
for t0,t1,o0,o1 in((0,.080,0,.020),(.056,.080,.018,.030),(0,.013,.018,.024)):
    for lo,hi in(((DO[0]-t1,0),(DO[0]-t0,2.0+t0)),((DO[1]+t0,0),(DO[1]+t1,2.0+t0)),((DO[0]-t1,2.0+t0),(DO[1]+t1,2.0+t1))):bx((lo[0],Y0+o0,lo[1]),(hi[0],Y0+o1,hi[1]),'ke_whi',.003)
for (a,b) in(((X0,Y0),(X1,Y0+.05)),((X0,Y1-.05),(X1,Y1)),((X0,Y0+.05),(X0+.05,Y1-.05)),((X1-.05,Y0+.05),(X1,Y1-.05))):bx((*a,H-.07),(*b,H),'ke_whi',.02)
# okno
rev('x',(W0,W1),Y1,Y1+.24,Z1,'ke_whi',Z0,1);fy=Y1+.13;f=.06;xm=(W0+W1)/2
for q in((W0,W0+f,Z0+f,Z1-f),(W1-f,W1,Z0+f,Z1-f),(W0,W1,Z0,Z0+f),(W0,W1,Z1-f,Z1)):bx((q[0],fy,q[2]),(q[1],fy+.06,q[3]),'ke_whi',.006)
bx((xm-.05,fy-.004,Z0+f),(xm+.05,fy+.064,Z1-f),'ke_whi',.006);bx((xm-.012,fy-.05,1.45),(xm+.012,fy-.004,1.475),'ke_gld',.003);bx((xm-.011,fy-.055,1.36),(xm+.011,fy-.038,1.475),'ke_gld',.004)
bx((W0-.06,Y1-.05,Z0-.035),(W1+.06,Y1+.13,Z0),'ke_whi',.008)
for a,b in(((W0-.075,Z0),(W0,Z1)),((W1,Z0),(W1+.075,Z1)),((W0-.075,Z1),(W1+.075,Z1+.075))):bx((a[0],Y1-.018,a[1]),(b[0],Y1,b[1]),'ke_whi',.004)
cy((W0-.30,Y1-.075,2.27),(W1+.30,Y1-.075,2.27),.011,'ke_gld',14)
for x in(W0-.315,W1+.315):la([(0,-.030),(.018,-.022),(.028,0),(.018,.022),(0,.034)],'ke_gld',(x,Y1-.075,2.27),18)
for a,b,sd in((W0-.28,W0+.08,1),(W1-.08,W1+.28,2)): # závesy previazané zlatou šnúrou
    out=-1 if sd==1 else 1;ex=a if sd==1 else b
    def cur(u,v):
        g=math.exp(-((v-.70)/.16)**2);x=a+(b-a)*u;x=ex+(x-ex)*(1-.52*g);am=.026*(.6+.4*v)*(1-.45*g);ph=u*2*math.pi*6+sd;return (x+.010*math.sin(ph*2+1)*v,Y1-.075+am*math.sin(ph+.5*math.sin(v*3+u*5)),2.258-v*1.60),(u*1.0,-v*1.60/.6)
    cloth((lambda u,v:cur(1-u,v)) if 1 else cur,'ke_cur',72,30);xx_=ex-out*.075;tb([(xx_-.085,Y1-.075,1.135),(xx_-.05,Y1-.112,1.13),(xx_+.05,Y1-.112,1.13),(xx_+.085,Y1-.075,1.135)],.010,'ke_gld',8)
cloth(lambda u,v:((lambda q:(W0-.27+(W1-W0+.54)*(1-u),Y1-.118+.012*math.sin((1-u)*70)*(.4+v)-.0,2.275-(.17+.075*abs(math.sin((1-u)*math.pi*4)))*v))(0),((1-u)*3.6,-v*.42)),'ke_cur',150,8)
# ================= posteľ (perina je samostatná, rozmery sa nesmú meniť)
b0,b1,c0,c1=-2.08,-1.16,-.27,1.77
def board(y0,y1,top,rise,z0=0): # čelo s oblúkom
    n=22;P=[(b0,z0)]+[(b0+(b1-b0)*i/n,top+rise*math.sin(math.pi*i/n)**1.5) for i in range(n+1)]+[(b1,z0)];mb=Mb('ke_whi')
    for a,b in zip(P[1:-1],P[2:-1]):
        for y,s_ in((y0,-1),(y1,1)):pol(mb,[(a[0],y,z0),(b[0],y,z0),(b[0],y,b[1]),(a[0],y,a[1])],None,(0,s_,0))
        pol(mb,[(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])],None,(0,0,1))
    for x,s_ in((b0,-1),(b1,1)):pol(mb,[(x,y0,z0),(x,y1,z0),(x,y1,top),(x,y0,top)],None,(s_,0,0))
    mb.end();tb([(p[0],y0-.004,p[1]-.012) for p in P[1:-1]],.011,'ke_gld',8)
board(c1-.04,c1,.90,.22);board(c0-.035,c0,.44,.07)
for x in(b0+.022,b1-.022):
    for y,z in((c1-.02,.92),(c0-.018,.46)):cy((x,y,0),(x,y,z),.026,'ke_whi',14);la([(0,0),(.026,0),(.028,.006),(.016,.014),(.027,.034),(.026,.046),(.014,.062),(0,.066)],'ke_gld',(x,y,z),18)
bx((b1-.030,c0,.13),(b1-.002,c1-.04,.315),'ke_whi',.006);bx((b0,c0,.13),(b0+.028,c1-.04,.315),'ke_whi',.006);bx((b1-.003,c0+.10,.205),(b1+.002,c1-.14,.235),'ke_gld',.001)
def crn(c,k,m='ke_gld',ax='y',sg=-1,th=.012): # koruna z plochy
    P=[(-1,-.45),(-1.08,.45),(-.52,.02),(0,.75),(.52,.02),(1.08,.45),(1,-.45)];cc=(0,-.22);mb=Mb(m);M=lambda a,b,d:(c[0]+a*k,c[1]+sg*d,c[2]+b*k) if ax=='y' else (c[0]+sg*d,c[1]+a*k,c[2]+b*k);N_=V((0,sg,0)) if ax=='y' else V((sg,0,0))
    for (a,b) in zip(P,P[1:]+P[:1]):pol(mb,[M(*cc,th),M(*a,th),M(*b,th)],None,N_);w=V(M((a[0]+b[0])/2,(a[1]+b[1])/2,0))-V(M(*cc,0));pol(mb,[M(*a,0),M(*b,0),M(*b,th),M(*a,th)],None,w)
    mb.end();[la([(0,-.11*k),(.08*k,-.08*k),(.11*k,0),(.08*k,.08*k),(0,.11*k)],'ke_red' if m=='ke_gld' else m,M(a,b+.06,th*.6),12) for a,b in((-1.08,.45),(0,.75),(1.08,.45))]
crn((-1.62,c1-.042,.92),.13)
_g(_rs,"def soft(","box((bx0+.03",(("fin(o,m,g)","fino(o,m)"),))
def fino(o,m):
    o.data.materials.clear();o.data.materials.append(MAT[m][0]);me=o.data;l=me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0];l.name='UVMap'
    for p in me.polygons:
        for li in p.loop_indices:c=me.vertices[me.loops[li].vertex_index].co;l.data[li].uv=(c.x/.4,(c.y+c.z)/.4)
    OB.append(o);return o
MM('ke_lin','k_lin',(.4,.4),'e8e6e0',.9,'k_lin_n',dbl=True);bx((b0+.03,c0+.005,.17),(b1-.03,c1-.045,.36),'ke_lin',.035)
MM('ke_lin','k_lin',(.4,.4),'e8e6e0',.9,'k_lin_n',dbl=True);o=soft((-2.03,1.20,.352),(-1.24,1.70,.50),'ke_lin',22,3.2,0,.006)
for v in o.data.vertices:
    d=math.hypot((v.co.x+1.60)/.15,(v.co.y-1.44)/.16)
    if v.co.z>.40:v.co.z-=.045*math.exp(-d*d)
# ================= nočný stolík
nx0,nx1,ny0,ny1=-1.10,-.72,1.34,1.77
bx((nx0-.008,ny0-.010,.398),(nx1+.008,ny1,.42),'ke_whi',.006);bx((nx0,ny0+.01,.03),(nx0+.018,ny1,.40),'ke_whi',.002);bx((nx1-.018,ny0+.01,.03),(nx1,ny1,.40),'ke_whi',.002);bx((nx0,ny1-.012,.03),(nx1,ny1,.40),'ke_whi',0);bx((nx0+.018,ny0+.01,.05),(nx1-.018,ny1-.01,.068),'ke_whi',.002);bx((nx0+.004,ny0-.002,.245),(nx1-.004,ny0+.02,.392),'ke_whi',.005);bx((nx0+.034,ny0-.006,.272),(nx1-.034,ny0,.365),'ke_whi',.003);bx((nx0+.018,ny0+.02,.235),(nx1-.018,ny1-.01,.243),'ke_whi',0);la([(0,0),(.007,0),(.006,.01),(.013,.018),(.012,.026),(0,.03)],'ke_gld',(-.91,ny0-.006,.32),14,Matrix.Rotation(math.pi/2,3,'X'))
M_=Matrix.Rotation(-.32,3,'Z')
def bxr(a,b,m,k,rot,piv):o=bx(a,b,m,k);o=OB[-1];T_=Matrix.Translation(piv)@rot.to_4x4()@Matrix.Translation(-V(piv));o.data.transform(T_);return o
bxr((-1.062,1.375,.421),(-.948,1.435,.488),'ke_blk',.012,M_,(-1.005,1.405,.455));la([(0,0),(.017,0),(.016,.006),(0,.007)],'ke_red',(-1.005,1.405,.487),16)
MM('clock','ke_pap',(1,1),r=.2,nr=0);mb=Mb('clock');pol(mb,[tuple(V((-1.005,1.405,.455))+M_@V(p)) for p in((-.047,-.0308,-.024),(.047,-.0308,-.024),(.047,-.0308,.024),(-.047,-.0308,.024))],[(0,0),(1,0),(1,1),(0,1)],(0,-1,0));mb.end()
la([(0,0),(.052,0),(.052,.008),(.020,.016),(.014,.03),(.024,.07),(.024,.10),(.010,.13),(.010,.17),(0,.17)],'ke_gld',(-.83,1.64,.42),24);la([(.090,.135),(.060,.27),(.057,.27),(.087,.135),(.090,.135)],'ke_shd',(-.83,1.64,.42),36)
plate((-.955,1.545,.420),.068);cw=Mb('ke_cak') # kúsok torty
def wedge(c,r,z0,z1,a0,a1,m):
    mb=Mb(m);n=8;A=[(c[0],c[1])]+[(c[0]+r*math.cos(a0+(a1-a0)*i/n),c[1]+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)];cx,cyy=sum(p[0] for p in A)/len(A),sum(p[1] for p in A)/len(A)
    for i in range(len(A)):j=(i+1)%len(A);pol(mb,[(*A[i],z0),(*A[j],z0),(*A[j],z1),(*A[i],z1)],None,((A[i][0]+A[j][0])/2-cx,(A[i][1]+A[j][1])/2-cyy,0))
    for i in range(1,len(A)-1):pol(mb,[(*A[0],z1),(*A[i],z1),(*A[i+1],z1)],None,(0,0,1))
    mb.end()
for z0,z1,m in((.426,.442,'ke_cak'),(.442,.447,'ke_ice'),(.447,.463,'ke_cak'),(.463,.470,'ke_ice')):wedge((-.990,1.535),.066,z0,z1,-.1,.75,m)
la([(0,0),(.008,.002),(.009,.009),(0,.014)],'ke_red',(-.955,1.552,.470),12)
for i,(m,w) in enumerate((('ke_red',.24),('ke_blu',.22),('ke_ylw',.23))):bx((-1.04,ny0+.05,.068+i*.026),(-1.04+w,ny0+.24,.092+i*.026),m,.002)
def wrap(x,y,z,m,a):sheet(x,y,z,.055,.040,a,(0,0,1,1),m=m,cu=.010)
for x,y,m,a in((-.62,1.20,'ke_red',.4),(-.50,1.05,'ke_ylw',2.),(-.72,.95,'ke_blu',1.1),(-.9,-.55,'ke_pur',.3),(.95,-1.1,'ke_ylw',.9),(1.25,.30,'ke_red',2.2)):MAT[m][0].use_backface_culling=False;wrap(x,y,.004,m,a)
# ================= stôl
d0,d1,e0,e1,dz=-.12,1.36,1.12,1.77,.60
bx((d0,e0,dz-.028),(d1,e1,dz),'ke_oak',.007);bx((d0+.03,e0+.02,dz-.085),(1.0,e0+.04,dz-.028),'ke_whi',.002);bx((d0+.03,e1-.04,dz-.085),(1.0,e1-.02,dz-.028),'ke_whi',.002);bx((d0+.03,e0+.02,dz-.085),(d0+.05,e1-.02,dz-.028),'ke_whi',.002)
for y in(e0+.045,e1-.045):cy((d0+.05,y,0),(d0+.05,y,dz-.028),.013,'ke_whi',14,.024);la([(0,0),(.016,0),(.017,.03),(.0145,.034),(0,.034)],'ke_gld',(d0+.05,y,0),14)
bx((.98,e0+.03,.03),(1.33,e1-.02,dz-.028),'ke_whi',.004)
for k in range(3):z=.05+k*.172;bx((.990,e0+.010,z),(1.320,e0+.032,z+.162),'ke_whi',.005);bx((1.020,e0+.005,z+.03),(1.290,e0+.012,z+.132),'ke_whi',.003);la([(0,0),(.007,0),(.006,.01),(.013,.018),(.012,.026),(0,.03)],'ke_gld',(1.155,e0+.006,z+.081),14,Matrix.Rotation(math.pi/2,3,'X'))
sheet(.555,1.335,dz+.0008,.42,.30,.0,ap(730,620,1150,920),m='ke_pap',cu=.0012)
sheet(.10,1.40,dz+.0008,.20,.28,.22,ap(1340,0,1680,480),m='ke_pap',cu=.002);sheet(.02,1.32,dz+.0032,.20,.28,-.18,ap(1340,0,1680,480),m='ke_pap',cu=.002) if 0 else None
def can(c,m,rot=None):la([(0,0),(.024,0),(.031,.006),(.032,.10),(.026,.112),(.026,.116),(.022,.113),(0,.112)],m,c,22,rot);la([(.0323,.030),(.0325,.032),(.0325,.075),(.0323,.077)],'ke_whi',c,22,rot)
can((-.03,1.62,dz),'ke_red');can((.05,1.68,dz),'ke_grn');can((.30,1.62,dz+.033),'ke_red',Matrix.Rotation(1.571,3,'X')@Matrix.Rotation(.0,3,'Z')) if 0 else None
# hamburger
bc=(.30,1.60,dz);plate(bc,.095);la([(0,0),(.048,0),(.054,.010),(.052,.018),(0,.018)],'ke_oak',(.30,1.60,dz+.008),26);la([(0,0),(.055,0),(.057,.006),(.055,.012),(0,.012)],'ke_cak',(.30,1.60,dz+.026),26);la([(0,0),(.060,.0),(.062,.002),(0,.004)],'ke_ylw',(.30,1.60,dz+.038),5);la([(0,0),(.060,0),(.058,.004),(0,.005)],'ke_grn',(.30,1.60,dz+.041),11);la([(0,0),(.055,0),(.056,.008),(.046,.028),(.026,.038),(0,.041)],'ke_oak',(.30,1.60,dz+.045),26)
la([(0,0),(.036,0),(.038,.006),(.036,.095),(.033,.095),(.033,.004),(0,.004)],'ke_gld',(.90,1.62,dz),24)
for i,m in enumerate(('ke_ylw','ke_red','ke_blu','ke_ylw','ke_grn','ke_whi')):a=i*1.1;p=V((.90+.014*math.cos(a),1.62+.014*math.sin(a),dz+.006));q=p+V((.020*math.cos(a),.020*math.sin(a),.165+.012*(i%3)));cy(p,q,.0036,m,6);la([(.0036,0),(.0008,.012),(0,.012)],'ke_oak',q,6,(q-p).to_track_quat('Z','Y').to_matrix())
lx,ly=1.18,1.60;la([(0,0),(.075,0),(.075,.012),(.02,.022),(.012,.04),(0,.04)],'ke_gld',(lx,ly,dz),28);a=V((lx,ly,dz+.03));b=V((lx+.05,ly+.02,.93));c=V((lx-.16,ly-.09,1.13));cy(a,b,.006,'ke_gld',10);cy(b,c,.006,'ke_gld',10);[la([(0,-.013),(.010,-.009),(.013,0),(.010,.009),(0,.013)],'ke_blk',p,14) for p in(b,c)]
q=V((0,0,1)).rotation_difference(V((.45,.2,.85)).normalized()).to_matrix();la([(.070,-.09),(.050,-.03),(.024,.01),(.018,.03),(0,.03),(0,.028),(.016,.026),(.022,.008),(.048,-.032),(.068,-.09),(.070,-.09)],'ke_red',c,36,q);la([(0,-.024),(.017,-.017),(.024,0),(.017,.017),(0,.024)],'ke_shd',c+q@V((0,0,-.05)),16)
# prasiatko
pg=(.72,1.63,dz);la([(0,-.055),(.030,-.052),(.050,-.03),(.055,0),(.050,.03),(.030,.052),(0,.055)],'ke_pig',(pg[0],pg[1],pg[2]+.060),24,Matrix.Rotation(1.571,3,'Y')@Matrix.Diagonal((.92,1,1.25)));[cy((pg[0]+a,pg[1]+b,pg[2]),(pg[0]+a,pg[1]+b,pg[2]+.03),.012,'ke_pig',10) for a in(-.034,.034) for b in(-.026,.026)];cy((pg[0]-.062,pg[1],pg[2]+.062),(pg[0]-.082,pg[1],pg[2]+.062),.018,'ke_pig',14);[la([(0,0),(.012,0),(0,.026)],'ke_pig',(pg[0]-.045,pg[1]+b,pg[2]+.105),8) for b in(-.022,.022)];bx((pg[0]-.014,pg[1]-.0015,pg[2]+.112),(pg[0]+.014,pg[1]+.0015,pg[2]+.117),'ke_blk',0)
# ================= polica
sx0,sx1,sy0,sy1=1.80,2.085,-.75,.35;zs=[.06,.42,.78,1.14,1.50]
for y in(sy0,sy1-.02):bx((sx0,y,0),(sx1,y+.02,1.50),'ke_whi',.003)
for z in zs:bx((sx0+.002,sy0+.02,z-.02),(sx1,sy1-.02,z),'ke_whi',.002)
bx((sx0-.012,sy0-.012,1.498-.0),(sx1,sy1+.012,1.5),'ke_whi',0) if 0 else None;bx((sx1-.008,sy0+.01,.04),(sx1,sy1-.01,1.5),'ke_nvy',0);bx((sx0+.01,sy0+.02,0),(sx0+.02,sy1-.02,.04),'ke_whi',0)
def cup(c,k,m='ke_gld',lbl=0): # pohár so štítkom smerom -x
    x,y,z=c;bx((x-.040*k-.012,y-.05*k-.012,z),(x+.040*k+.012,y+.05*k+.012,z+.055),'ke_blk',.003);w=.046*k+.010;laby(y-w,y+w,z+.010,z+.047,x-.040*k-.0128,ap(lbl*250+2,1402,lbl*250+238,1488),-1,'ke_pap')
    la([(0,0),(.034,0),(.034,.006),(.012,.016),(.009,.05),(.013,.062),(.030,.078),(.052,.115),(.058,.160),(.056,.160),(.049,.117),(.026,.082),(0,.075)],m,(x,y,z+.055),28,Matrix.Scale(k,3))
    for sg in(-1,1):tb([(x,y+sg*.050*k,z+.055+.112*k),(x,y+sg*.080*k,z+.055+.130*k),(x,y+sg*.084*k,z+.055+.155*k),(x,y+sg*.056*k,z+.055+.156*k)],.005*k,m,8)
cup((1.95,-.62,1.50),1.35,lbl=0);cup((1.95,-.38,1.50),1.10,'ke_slv',1);cup((1.95,-.14,1.50),1.2,lbl=2);cup((1.90,.27,1.50),.75,lbl=3) if 0 else None
def face(x,y0,y1,z0,z1,uv):laby(y0,y1,z0,z1,x,uv,-1,'ke_pap')
def sbox(y0,y1,z0,z1,uv,m,x0=1.83,x1=2.06):bx((x0,y0,z0),(x1,y1,z1),m,.003);face(x0-.0008,y0+.004,y1-.004,z0+.004,z1-.004,uv)
# robot, dino, autíčko (1.14)
def robot(c,k):
    x,y,z=c;B_=lambda a,b,m,e=.004:bx((x+a[0]*k,y+a[1]*k,z+a[2]*k),(x+b[0]*k,y+b[1]*k,z+b[2]*k),m,e*k*1.)
    for s_ in(-1,1):B_((-.035,s_*.030-.020,0),(.030,s_*.030+.020,.025),'ke_red');cy((x,y+s_*.03*k,z+.025*k),(x,y+s_*.03*k,z+.085*k),.011*k,'ke_gry',12);cy((x,y+s_*.062*k,z+.165*k),(x-.02*k,y+s_*.088*k,z+.11*k),.010*k,'ke_gry',12);la([(0,-.016*k),(.012*k,-.01*k),(.015*k,0),(.012*k,.01*k),(0,.016*k)],'ke_red',(x-.022*k,y+s_*.09*k,z+.10*k),12)
    B_((-.030,-.052,.085),(.030,.052,.180),'ke_blu',.010);B_((-.034,-.034,.105),(-.028,.034,.160),'ke_ylw',.003);[la([(0,0),(.006*k,0),(.005*k,.004*k),(0,.004*k)],m,(x-.034*k,y+q*k,z+.133*k),10,Matrix.Rotation(-1.571,3,'Y')) for q,m in((-.018,'ke_red'),(0,'ke_grn'),(.018,'ke_whi'))]
    B_((-.026,-.036,.190),(.026,.036,.250),'ke_slv',.010);[la([(0,0),(.011*k,0),(.009*k,.006*k),(0,.007*k)],'ke_ylw',(x-.026*k,y+q*k,z+.225*k),12,Matrix.Rotation(-1.571,3,'Y')) for q in(-.016,.016)];cy((x,y,z+.25*k),(x,y,z+.285*k),.003*k,'ke_gry',6);la([(0,-.008*k),(.008*k,0),(0,.008*k)],'ke_red',(x,y,z+.288*k),10)
robot((1.92,-.62,1.14),1.0);robot((1.94,-.45,1.14),.8)
def car(c,yaw,k,m,m2='ke_scn'):
    x,y,z=c;ca,sa=math.cos(yaw),math.sin(yaw);T_=Matrix.Translation(V(c))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(k,4);n0=len(OB)
    pr=[(-.075,.012),(-.078,.026),(-.070,.034),(-.040,.038),(-.018,.058),(.030,.058),(.050,.038),(.072,.035),(.076,.024),(.074,.012)];mb=Mb(m)
    for a,b in zip(pr,pr[1:]+pr[:1]):
        cab=lambda p:.030-(.006 if p[1]>.045 else 0);pol(mb,[(a[0],-cab(a),a[1]),(b[0],-cab(b),b[1]),(b[0],cab(b),b[1]),(a[0],cab(a),a[1])],None,V(((a[0]+b[0])/2,0,(a[1]+b[1])/2-.030)))
    for s_ in(-1,1):
        for a,b in zip(pr[1:-1],pr[2:]):pol(mb,[(0,s_*.030,.02),(a[0],s_*cab(a),a[1]),(b[0],s_*cab(b),b[1])],None,(0,s_,0))
    mb.end()
    for s_ in(-1,1):bx((-.014,s_*.0275-.0012,.040),(.030,s_*.0275+.0012,.054),m2,0)
    mb=Mb(m2);pol(mb,[(-.0375,-.022,.0415),(-.0205,-.020,.0565),(-.0205,.020,.0565),(-.0375,.022,.0415)],None,(-1,0,.8));mb.end()
    for a in(-.048,.046):
        for s_ in(-1,1):cy((a,s_*.022,.013),(a,s_*.034,.013),.013,'ke_blk',14);cy((a,s_*.034,.013),(a,s_*.0352,.013),.007,'ke_slv',10)
    for o_ in OB[n0:]:o_.data.transform(T_)
car((1.93,-.25,1.14),1.2,1.0,'ke_red');car((1.93,-.10,1.14),1.75,1.0,'ke_ylw')
gc=(1.94,.12,1.14);la([(0,0),(.055,0),(.05,.012),(.01,.02),(.008,.05),(0,.05)],'ke_gld',gc,24);la([(.095*math.sin(k*math.pi/16),-.095*math.cos(k*math.pi/16)) for k in range(17)],'ke_glb',(gc[0],gc[1],gc[2]+.150),32);tb([(gc[0],gc[1]+.103*math.sin(a),gc[2]+.150-.103*math.cos(a)) for a in np.linspace(.25,math.pi-.25,12)],.004,'ke_gld',6)
# 0,78: obaly hier čelom, vpravo voľné miesto na telefón
for i in range(6):y=-.72+i*.088;bxr((1.842,y,.781),(1.856,y+.080,.886+.0),('ke_red','ke_grn','ke_pur','ke_blu','ke_ylw','ke_oak')[i],.001,Matrix.Rotation(.0,3,'Y'),(0,0,0));face(1.8412,y+.001,y+.079,.782,.885,ap(i*160+1,1031,i*160+159,1239))
[bx((1.90,-.72+i*.021,.78),(2.05,-.72+i*.021+.018,.955),('ke_blu','ke_grn','ke_red','ke_blk','ke_pur','ke_ylw')[(i*5)%6],.001) for i in range(22)]
# 0,42: knihy ako nové + hry
for i in range(8):w=.030;y=.30-i*.0335;bx((1.84,y-w,.42),(2.02,y,.42+.232+.006*(i%3)),('ke_red','ke_blu','ke_grn','ke_oak','ke_oak','ke_pur','ke_grn','ke_cak')[i],.0015);face(1.8392,y-w+.001,y-.001,.422,.42+.230,ap(1400+i*62+1,1031,1459+i*62,1359))
for i,(q,w) in enumerate(((0,.36),(1,.34),(2,.36),(3,.32))):sbox(-.70,-.70+w,.42+i*.058,.42+i*.058+.056,ap(980+2,1030+q*95+1,1380-2,1120+q*95-1),('ke_grn','ke_red','ke_blu','ke_ylw')[i],1.825+.008*(i%2),2.06)
la([(0,0),(.055,0),(.058,.004),(.058,.13),(.046,.15),(.046,.165),(0,.165)],'kt_jar',(1.93,-.05,.42) if 0 else (1.93,-.20,.42),24);[la([(0,-.011),(.009,-.007),(.011,0),(.009,.007),(0,.011)],('ke_red','ke_ylw','ke_grn','ke_blu','ke_org')[i%5],(1.93+.050*math.cos(i*2.4)*(i%3+1)/3,-.20+.050*math.sin(i*2.4)*(i%3+1)/3,.587),8) for i in range(9)];la([(.047,.150),(.050,.152),(.050,.172),(0,.176)],'ke_red',(1.93,-.20,.42),24)
# 0,06: debny s hračkami
def crate(y0,y1,m,lb=None):
    x0,x1,z0,z1=1.815,2.06,.061,.255;t=.010
    for a,b in(((x0,y0,z0),(x0+t,y1,z1)),((x1-t,y0,z0),(x1,y1,z1)),((x0,y0,z0),(x1,y0+t,z1)),((x0,y1-t,z0),(x1,y1,z1)),((x0,y0,z0),(x1,y1,z0+t))):bx(a,b,m,.003)
    if lb:face(x0-.0008,(y0+y1)/2-.10,(y0+y1)/2+.10,.13,.19,lb)
crate(-.72,-.38,'ke_red',ap(1052,1432,1348,1518));crate(-.35,-.01,'ke_blu');crate(.02,.32,'ke_ylw')
def ball(c,r,m,n=18):la([(r*math.sin(k*math.pi/10),-r*math.cos(k*math.pi/10)) for k in range(11)],m,c,n)
for i in range(26):y=U(-.68,.28);y=-.36+.0 if False else y;ball((U(1.86,2.01),y,.225+U(0,.05)),U(.022,.040),R.choice(('ke_red','ke_ylw','ke_grn','ke_blu','ke_org','ke_whi')),12)
robot((1.92,-.55,.22),.62);car((1.90,.17,.285),.4,1.0,'ke_grn');car((1.95,-.18,.29),2.2,1.0,'ke_org')
# ================= skriňa: telo + krídla
wx0,wx1,wy0,wy1=-2.07,-1.05,-1.79,-1.235
bx((wx0,wy0,0),(wx0+.018,wy1,2.02),'ke_whi',.002);bx((wx1-.018,wy0,0),(wx1,wy1,2.02),'ke_whi',.002);bx((wx0,wy0,2.0),(wx1,wy1+.012,2.022),'ke_whi',.002);bx((wx0,wy0,.05),(wx1,wy1,.075),'ke_whi',.002);bx((wx0,wy0,0),(wx1,wy0+.01,2.02),'ke_whi',0);bx((wx0+.01,wy1-.03,0),(wx1-.01,wy1-.012,.06),'ke_whi',.002)
bx((wx0-.02,wy0,2.022),(wx1+.03,wy1+.035,2.045),'ke_whi',.006);bx((wx0-.03,wy0,2.045),(wx1+.045,wy1+.050,2.070),'ke_whi',.008);crn((-1.56,wy1+.036,2.15),.115,sg=1,th=.014)
for z0,z1 in((.16,.92),(1.02,1.90)):bx((wx1-.001,wy0+.08,z0),(wx1+.006,wy1-.08,z1),'ke_whi',.004) # bok
# škatule na skrini
def gift(c,w,d,h,m,rb='ke_gld',tag=None,yaw=0):
    n0=len(OB);x,y,z=0,0,0;bx((-w/2,-d/2,0),(w/2,d/2,h*.80),m,.003);bx((-w/2-.006,-d/2-.006,h*.78),(w/2+.006,d/2+.006,h),m,.003)
    bx((-.014,-d/2-.0075,0),(.014,d/2+.0075,h+.0015),rb,.0005);bx((-w/2-.0075,-.014,0),(w/2+.0075,.014,h+.0015),rb,.0005)
    for a in(.5,2.6,3.7,5.8):tb([(0,0,h),(.035*math.cos(a),.035*math.sin(a),h+.036),(.062*math.cos(a),.062*math.sin(a),h+.030),(.050*math.cos(a),.050*math.sin(a),h+.008),(0,0,h+.002)],.0065,rb,6)
    if tag is not None:mb=Mb('ke_pap');u=ap(tag*250+2,1262,tag*250+238,1388);pol(mb,[(-w/2-.009,.095*min(1,d/.3)+.02,h*.42),(-w/2-.009,-.055*min(1,d/.3)+.0,h*.42),(-w/2-.009,-.055*min(1,d/.3),h*.42+.075),(-w/2-.009,.095*min(1,d/.3)+.02,h*.42+.075)],[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])],(-1,0,0));mb.end()
    T_=Matrix.Translation(V(c))@Matrix.Rotation(yaw,4,'Z');[o_.data.transform(T_) for o_ in OB[n0:]]
gift((-1.80,-1.52,2.07),.34,.30,.20,'ke_red');gift((-1.36,-1.55,2.07),.26,.28,.15,'ke_grn','ke_red',yaw=.2)
# krabice s darčekmi v rohu za dverami (ešte nerozbalené)
gift((1.955,-1.60,0),.25,.32,.27,'ke_blu',tag=0);gift((1.955,-1.60,.27),.22,.27,.20,'ke_red',tag=1,yaw=-.06);gift((1.96,-1.60,.47),.18,.20,.14,'ke_grn','ke_gld',tag=2,yaw=.08);gift((1.955,-1.24,0),.24,.30,.22,'ke_pur','ke_ylw',tag=2);gift((1.955,-1.23,.22),.20,.22,.16,'ke_ylw','ke_red',tag=0,yaw=.10);gift((1.955,-.92,0),.23,.24,.18,'ke_red','ke_whi',tag=1)
# ================= televízor a konzola na stene
tx0,tx1,tz0,tz1=-.40,.78,1.02,1.70
bx((tx0,Y0+.012,tz0),(tx1,Y0+.050,tz1),'ke_blk',.006);lab(tx0+.014,tx1-.014,tz0+.020,tz1-.014,Y0+.0508,(0,0,1,1),'ke_scr')
bx((tx0-.02,Y0,.60),(tx1+.02,Y0+.215,.625),'ke_whi',.005);[bx((x,Y0,.50),(x+.02,Y0+.17,.60),'ke_whi',.004) for x in(-.28,.64)]
bx((-.10,Y0+.03,.625),(.20,Y0+.19,.680),'ke_blk',.010);bx((-.092,Y0+.1895,.650),(.192,Y0+.1912,.653),'ke_blu',0);bx((.30,Y0+.05,.625),(.70,Y0+.13,.690),'ke_gry',.012)
def pad(c,yaw,m):
    n0=len(OB);bx((-.045,-.022,.008),(.045,.022,.030),m,.010)
    for s_ in(-1,1):la([(0,-.030),(.014,-.024),(.019,0),(.015,.020),(0,.026)],m,(s_*.046,-.014,.019),14,Matrix.Rotation(s_*.35,3,'Z')@Matrix.Rotation(1.35,3,'X'));cy((s_*.022,-.006,.030),(s_*.022,-.006,.040),.0075,'ke_blk',12)
    [la([(0,0),(.0042,0),(.0035,.003),(0,.003)],q,(.036+.009*math.cos(a),.008+.009*math.sin(a),.030),8) for a,q in((0,'ke_red'),(1.57,'ke_grn'),(3.14,'ke_blu'),(4.71,'ke_ylw'))]
    T_=Matrix.Translation(V(c))@Matrix.Rotation(yaw,4,'Z');[o_.data.transform(T_) for o_ in OB[n0:]]
pad((-.24,Y0+.12,.625),.5,'ke_whi');pad((-.46,-.95,.002),2.4,'ke_red');tb([(.05,Y0+.03,.65),(.05,Y0+.012,.75),(.06,Y0+.010,.95),(.06,Y0+.02,1.05)],.004,'ke_blk',6)
tb([(.12,Y0+.18,.635),(.10,Y0+.23,.50),(.02,Y0+.26,.10),(-.10,Y0+.34,.006),(-.30,Y0+.52,.006),(-.36,-1.05,.006),(-.44,-.98,.012)],.0032,'ke_blk',6)
# ================= plagáty, listina, nápisy
def poster(cy_,cz_,w,h,uv,tilt=0,m='ke_gld'):
    laby(cy_-w/2,cy_+w/2,cz_-h/2,cz_+h/2,X0+.008,uv,1,'ke_pap');k=.022
    for a,b in(((cy_-w/2-k,cz_-h/2-k),(cy_+w/2+k,cz_-h/2)),((cy_-w/2-k,cz_+h/2),(cy_+w/2+k,cz_+h/2+k)),((cy_-w/2-k,cz_-h/2),(cy_-w/2,cz_+h/2)),((cy_+w/2,cz_-h/2),(cy_+w/2+k,cz_+h/2))):bx((X0,a[0],a[1]),(X0+.022,b[0],b[1]),m,.004)
poster(.95,1.54,.62,.875,ap(1,1,719,1015));poster(.13,1.45,.54,.54,ap(731,1,1329,599));poster(-.50,1.52,.36,.508,ap(1691,1,2029,479))
laby(-1.02,-.80,1.35,1.625,X0+.004,ap(502,1512,898,2008),1,'ke_pap');[la([(0,0),(.007,0),(.006,.004),(0,.005)],'ke_red',(X0+.004,y,1.612),10,Matrix.Rotation(1.571,3,'Y')) for y in(-1.005,-.815)]
def letter(ch,x,z,k,m,y=None): # písmená z kvádrov
    G_={'K':[(0,0,.22,1),],'E':[(0,0,.22,1),(0,0,.66,.2),(0,.4,.56,.6),(0,.8,.66,1)],'L':[(0,0,.22,1),(0,0,.66,.2)],'O':[(0,0,.2,1),(.5,0,.7,1),(0,0,.7,.2),(0,.8,.7,1)]}[ch]
    for a,b,c_,d in G_:bx((X0+.002,x+a*k,z+b*k),(X0+.030,x+c_*k,z+d*k),m,.004)
    if ch=='K':
        for (a,b,c_,d) in((.18,.45,.68,1.0),(.18,.55,.70,0)):
            mb=Mb(m);w=.13;ps=[(a,b-w),(c_-.12 if d>.5 else c_-.12,d-.0),(c_+.12,d),(a,b+w)] ;ps=[(a,b-w),(c_+.10,d),(c_-.16,d),(a,b+w)] if d>.5 else [(a,b+w),(c_+.10,d),(c_-.16,d),(a,b-w)]
            f_=lambda p,h:(X0+h,x+p[0]*k,z+p[1]*k);pol(mb,[f_(p,.030) for p in ps],None,(1,0,0));cc=(sum(p[0] for p in ps)/4,sum(p[1] for p in ps)/4)
            for i in range(4):p,q_=ps[i],ps[(i+1)%4];e=V((0,q_[1]-p[1],-(q_[0]-p[0])));mid=V((0,(p[0]+q_[0])/2-cc[0],(p[1]+q_[1])/2-cc[1]));pol(mb,[f_(p,.002),f_(q_,.002),f_(q_,.030),f_(p,.030)],None,e if e.dot(mid)>0 else -e)
            mb.end()
yl=.98
for i,ch in enumerate('KELKO'):letter(ch,-.31+i*.17 if 0 else .30-.0+i*0,2.10,.16,'ke_gld') if 0 else None
for i,ch in enumerate('KELKO'):letter(ch,.02+(i)*.175-.42+.0,2.105+.012*(i%2),.18,('ke_red','ke_ylw','ke_grn','ke_gld','ke_org')[i])
# vlajočky pri polici, hodiny, NO EDWARDS na dverách skrine
mb=Mb('ke_pap');u=ap(1,1511,479,1729);pol(mb,[(X1-.006,.98,1.92),(X1-.010,.20,1.76),(X1-.006,.98,1.60)] if 0 else [(X1-.006,.42,1.98),(X1-.010,-.30,1.985),(X1-.006,.42,2.24)],[(u[0],u[1]),(u[2],(u[1]+u[3])/2),(u[0],u[3])],(-1,0,0));mb.end()
la([(0,0),(.13,0),(.135,.006),(.135,.022),(.125,.026),(.122,.014),(0,.014)],'ke_red',(X1-.001,.92,1.95),36,Matrix.Rotation(-1.571,3,'Y'));la([(0,.0145),(.122,.0145)],'ke_whi',(X1-.001,.92,1.95),36,Matrix.Rotation(-1.571,3,'Y'))
for a,l,w in((2.1,.062,.006),(.3,.092,.004)):tb([(X1-.018,.92,1.95),(X1-.018,.92+l*math.sin(a),1.95+l*math.cos(a))],w*.6,'ke_blk',6)
for i in range(12):a=i*math.pi/6;p=lambda r:(X1-.0165,.92+r*math.sin(a),1.95+r*math.cos(a));tb([p(.102),p(.115)],.003,'ke_blk',5)
# ================= polička v rohu, medveď, plyšáky
bx((1.60,1.60,1.35),(2.09,1.795,1.372),'ke_whi',.004);[bx((x,1.66,1.27),(x+.018,1.795,1.35),'ke_whi',.004) for x in(1.68,2.0)];robot((1.72,1.70,1.372),.75);car((1.92,1.69,1.372),.2,1.15,'ke_blu');cup((2.03,1.70,1.372),.5,lbl=3) if 0 else None
def ell(c,r,m,rot=None,n=20):
    k=12;la([(math.sin(i*math.pi/k),-math.cos(i*math.pi/k)) for i in range(k+1)],m,c,n,(rot or Matrix.Identity(3))@Matrix.Diagonal(r))
def bear(c,k,yaw,m='ke_fbr',m2='ke_fcr'):
    n0=len(OB);ell((0,0,.17),(.150,.135,.175),m,n=26);ell((-.035,0,.165),(.122,.105,.135),m2,n=24);ell((-.02,0,.42),(.125,.130,.118),m,n=26);ell((-.125,0,.395),(.050,.055,.042),m2,n=18);ell((-.172,0,.412),(.012,.018,.012),'ke_blk',n=12);[ell((-.118,s_*.048,.447),(.010,.012,.013),'ke_blk',n=10) for s_ in(-1,1)]
    for s_ in(-1,1):ell((.0,s_*.108,.515),(.022,.046,.046),m,n=16);ell((-.016,s_*.108,.515),(.014,.028,.028),m2,n=14);ell((-.150,s_*.115,.062),(.130,.058,.060),m,Matrix.Rotation(-s_*.32,3,'Z'),n=18);ell((-.268,s_*.152,.070),(.022,.044,.052),m2,Matrix.Rotation(-s_*.32,3,'Z'),n=16);ell((-.060,s_*.158,.215),(.055,.050,.110),m,Matrix.Rotation(s_*.5,3,'X')@Matrix.Rotation(.45,3,'Y'),n=18)
    for s_ in(-1,1):mb=Mb('ke_red');pol(mb,[(-.135,0,.318),(-.140,s_*.066,.352),(-.140,s_*.066,.284)],None,(-1,0,0));mb.end()
    ell((-.140,0,.318),(.012,.015,.015),'ke_red',n=10)
    T_=Matrix.Translation(V(c))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(k,4);[o_.data.transform(T_) for o_ in OB[n0:]]
bear((1.88,1.52,0),1.12,.72);bear((-.42,1.60,0),.72,1.35,'ke_fpk','ke_fcr')
def dino(c,k,yaw):
    n0=len(OB);m='ke_fgr';ell((0,0,.13),(.12,.075,.085),m,n=22);ell((-.13,0,.27),(.072,.052,.050),m,n=18);tb([(-.06,0,.16),(-.10,0,.22),(-.115,0,.27)],[.058,.044,.040],m,14);tb([(.08,0,.12),(.18,0,.09),(.27,0,.05),(.33,0,.045)],[.060,.042,.022,.006],m,14);[ell((-.17,s_*.036,.288),(.008,.009,.010),'ke_blk',n=8) for s_ in(-1,1)]
    for a in(-.055,.060):[tb([(a,s_*.045,.10),(a-.01,s_*.058,.03),(a-.02,s_*.058,.0)],[.032,.028,.030],m,12) for s_ in(-1,1)]
    for i in range(7):t=i/6;x=-.10+.34*t;z=.300-.0 if i==0 else .235-.17*max(0,t-.45)*1.5-.0;z=(.29,.235,.222,.215,.185,.145,.10)[i];mb=Mb('ke_org');[pol(mb,[(x-.022,s_*.003,z-.018),(x+.022,s_*.003,z-.022),(x+.006,0,z+.030)],None,(0,s_,0)) for s_ in(-1,1)];mb.end()
    T_=Matrix.Translation(V(c))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(k,4);[o_.data.transform(T_) for o_ in OB[n0:]]
dino((-.88,-1.02,0),.85,2.6) if 0 else dino((-.36,1.24,0),.62,.5)
# hračky na parapete a na koberci
car((.10,1.80,Z0),.15,1.1,'ke_grn');car((.42,1.79,Z0),-.2,1.1,'ke_pur');robot((1.10,1.80,Z0),.55);ball((1.28,1.80,Z0+.035),.035,'ke_red',18)
gx0,gx1,gy0,gy1=-.75,.95,-1.02,.18;mb=Mb('ke_rug');n=18;k=13
for i in range(n):
    for j in range(k):
        f=lambda a,b:((gx0+(gx1-gx0)*a/n,gy0+(gy1-gy0)*b/k,.012+.0015*math.sin(a*1.1+b*1.7)),(a/n,b/k));q=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)];pol(mb,[p[0] for p in q],[p[1] for p in q],(0,0,1))
mb.end(True)
for a,b in(((gx0,gy0),(gx1,gy0)),((gx1,gy0),(gx1,gy1)),((gx1,gy1),(gx0,gy1)),((gx0,gy1),(gx0,gy0))):F1([(a[0],a[1],0),(b[0],b[1],0),(b[0],b[1],.014),(a[0],a[1],.014)],'ke_cak') if 1 else None
car((-.36,-.20,.014),1.62,1.0,'ke_red');car((.10,.02,.014),.05,1.0,'ke_ylw');car((.78,-.58,.014),1.5,1.0,'ke_blu');car((.46,-.86,.014),.25,1.0,'ke_org')
# kocky, chipsy
for x,y,z,m in((-.62,.42,0,'ke_red'),(-.55,.50,0,'ke_ylw'),(-.60,.46,.045,'ke_blu'),(-.70,.52,0,'ke_grn')):bxr((x-.0225,y-.0225,z),(x+.0225,y+.0225,z+.045),m,.004,Matrix.Rotation(U(0,1.5),3,'Z'),(x,y,z))
# lampa: planéta s prstencom
LX,LY,LZ=.1,-.2,2.20
la([(.185*math.sin(k*math.pi/18),-.185*math.cos(k*math.pi/18)) for k in range(19)],'ke_shd',(LX,LY,LZ),40);cy((LX,LY,LZ+.18),(LX,LY,H),.005,'ke_gld',8);la([(0,0),(.055,0),(.055,-.018),(.02,-.034),(0,-.034)][::-1],'ke_gld',(LX,LY,H),24)
la([(.225,-.003),(.300,-.003),(.303,0),(.300,.003),(.225,.003),(.222,0),(.225,-.003)],'ke_gld',(LX,LY,LZ),52,Matrix.Rotation(.32,3,'X')@Matrix.Rotation(.18,3,'Y'))
swi('x',Y0,.86-.01,1.12,1) if 0 else swi('x',Y0,1.93,1.12,1);swi('y',X1,.62,.88+.02,-1,0) if 0 else None
# ================= krídla skrine (samostatné; rovnaká poloha ako pôvodné)
KN=len(OB)
def leaf(x0,x1,kx):
    n0=len(OB);y0=-1.2345;bx((x0,y0-.004,.082),(x1,y0+.014,1.998),'ke_whi',.004)
    for a,b in(((x0,.082),(x0+.075,1.998)),((x1-.075,.082),(x1,1.998)),((x0+.075,.082),(x1-.075,.20)),((x0+.075,1.89),(x1-.075,1.998)),((x0+.075,.92),(x1-.075,1.00))):bx((a[0],y0+.012,a[1]),(b[0],y0+.022,b[1]),'ke_whi',.003)
    for z0,z1 in((.235,.885),(1.035,1.855)):bx((x0+.110,y0+.010,z0),(x1-.110,y0+.0165,z1),'ke_whi',.005)
    la([(0,0),(.010,0),(.007,.012),(.017,.022),(.016,.032),(0,.036)],'ke_gld',(kx,y0+.022,1.05),18,Matrix.Rotation(-math.pi/2,3,'X'))
    if kx>x0+.3:lab(x0+.135,x1-.135,1.42,1.575,y0+.0172,ap(1402,1402,1778,1658),'ke_pap')
    return OB[n0:]
LL=leaf(-2.055,-1.5625,-1.60);RR=leaf(-1.5575,-1.065,-1.52)
_g(_qs,"def join(","fd=join(")
A_=join(LL,'kedl');B_=join(RR,'kedr');o=join(OB[:KN],'kelk')
for x in list(bpy.data.objects):
    if x not in(o,A_,B_):bpy.data.objects.remove(x)
_g(_qs,"def lm(","if 'nolm'",(("K=dict(kt_flr=1.5","K=dict(ke_flr=1.4,ke_wpp=1.15,ke_rug=1.2,ke_whi=.95,ke_cur=.8,ke_gld=.45,ke_blk=.5,kt_flr=1.5"),))
if 'nolm' not in sys.argv:lm(o,.0004)
import collections
for q in(o,A_,B_):
    ct=collections.Counter()
    for p in q.data.polygons:ct[q.data.materials[p.material_index].name]+=len(p.vertices)-2
    print('TRI',q.name,sum(ct.values()),ct.most_common(14))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/kelko.blend');print('OK')
