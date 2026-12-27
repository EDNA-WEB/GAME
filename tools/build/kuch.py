# nová kuchyňa: objekt 'kuch' (svetelná mapa) + 'kufd' (dvere chladničky, otáčajú sa); rozmery ako v home2.py
import sys
_s=open('/home/claude/g/ulica.py').read();exec(_s[:_s.index("# ================= stena s otvormi")])
_l=open('/home/claude/g/liv.py').read();GG='K';ZO=-2.52;zz=lambda p:(p[0],p[1],p[2]+ZO);R=random.Random(17);U=R.uniform
import re
EXT=[];exec(_l[_l.index('def imp('):_l.index('import re\n')])
def MM(n,t,sc,c=None,r=.9,nr=None,ns=1,dbl=False,rt=None):mt(n,s(c) if c else (1,1,1),r,tex=t+'.jpg',nrm=(nr or t+'_n')+'.jpg' if nr!=0 else None,rt=rt and rt+'.jpg',scale=sc,ns=ns,dbl=dbl)
MM('kt_flr','kt_flr',(1.2,1.2),r=1,rt='kt_flr_r');MM('kt_til','kt_til',(.9,.9),r=1,rt='kt_til_r');MM('kt_dor','kt_dor',(1,1),r=.55,nr=0);MM('kt_pnt','kt_pnt',(1.1,1.1),r=.6);MM('kt_cre','kt_cre',(1.3,1.3),r=.6,nr='kt_pnt_n');MM('kt_wop','kt_wop',(1.,1.),r=1,rt='kt_wop_r');MM('kt_pls','kt_pls',(2.2,2.2),r=.93);MM('kt_cei','kt_cei',(2.9,2.9),None,.95,'kt_pls_n',ns=.6)
MM('kt_enm','kt_enm',(.9,.9),r=.28,nr=0);MM('kt_gin','kt_gin',(.42,.42),r=.95,nr='k_lin_n',dbl=True);MM('kt_pap','kt_pap',(1,1),r=.85,nr=0,dbl=True);MM('kt_lin','k_lin',(.4,.4),'b9b39f',.95,'k_lin_n',dbl=True);MM('kt_rag','k_blk',(.36,.36),None,1.,'k_blk_n')
for n,c,r in(('kt_blk','17181a',.5),('kt_dim','2a2724',.8),('kt_brs','8a6a34',.35),('kt_stl','8d9092',.3),('kt_irn','2b2a29',.65),('kt_porc','e2ddcf',.18),('kt_red','8f2a1e',.3),('kt_blu','34506a',.35),('kt_grn','4c6446',.4),('kt_yel','c79a3a',.5),('kt_gls','0d1012',.08),('kt_jar','a9b5a8',.12),('kt_oil','a08a34',.12),('kt_brd','a86f3a',.85),('kt_crm','d9b98a',.9),('kt_dol','57402a',.7),('kt_spg','c2b04a',.95),('kt_apl','a4352a',.4),('kt_soi','2c2118',1.),('kt_lamp','f2e6cc',.6)):mt(n,s(c),r)
mt('kt_chr',s('b9bcc0'),.22,metal=1)
KX=(2.17,5.4);KY=(-17.0,-13.72);H=2.45;KD=(-15.2,-14.42);BD=(2.45,3.23);KW=(3.75,4.95,1.02,2.02);cz=.86
V=Vector
def pol(mb,ps,uv,nrm): # plocha otočená von
    a,b,c=(V(p) for p in ps[:3]);n=(b-a).cross(c-b)
    if n.length<1e-10:n=(c-b).cross(V(ps[-1])-c)
    if n.dot(V(nrm))<0:ps=ps[::-1];uv=uv[::-1] if uv else None
    mb.add(ps,uv)
def wall(ax,p,a0,a1,z0,z1,m,sg,ops=()): # stena s otvormi; ax='x' -> rovina y=p
    mb=Mb(m);xs=sorted({a0,a1,*[q for o in ops for q in o[:2]]});zs=sorted({z0,z1,*[q for o in ops for q in o[2:]]})
    for x,X in zip(xs,xs[1:]):
        for z,Z in zip(zs,zs[1:]):
            if any(o[0]<=x and X<=o[1] and o[2]<=z and Z<=o[3] for o in ops):continue
            ps=[(x,p,z),(X,p,z),(X,p,Z),(x,p,Z)] if ax=='x' else [(p,x,z),(p,X,z),(p,X,Z),(p,x,Z)];pol(mb,ps,None,(0,sg,0) if ax=='x' else (sg,0,0))
    for i,ps in enumerate(mb.v and mb.f):mb.u[i]=wuv([(q[0],q[1],q[2]-ZO) for q in (mb.v[k] for k in ps)],m)
    return mb.end()
# ================= obal
WC=.98 # výška obkladu z latiek
hq(*KX,*KY,0,'kt_flr');F1([(KX[0],KY[0],H),(KX[0],KY[1],H),(KX[1],KY[1],H),(KX[1],KY[0],H)],'kt_cei')
wall('y',KX[0],*KY,WC-.02,H,'kt_pls',1,[(*KD,0,2.0)]);wall('y',KX[1],*KY,0,H,'kt_pls',-1);wall('x',KY[1],*KX,WC-.02,H,'kt_pls',-1);wall('x',KY[1],4.6,KX[1],0,WC-.03,'kt_pls',-1);wall('x',KY[0],*KX,0,H,'kt_pls',1,[(*BD,0,2.04),KW])
def bead(ax,p,sg,a,b,z1=WC): # zvislé latky
    n=max(1,round((b-a)/.085));w=(b-a)/n
    for i in range(n):
        c0,c1=a+i*w+.0012,a+(i+1)*w-.0012;q=sorted((p,p+sg*(.014+U(-.001,.001))));bx(*(((c0,q[0],.02),(c1,q[1],z1)) if ax=='x' else ((q[0],c0,.02),(q[1],c1,z1))),'kt_cre',.0025,L=2)
    for lo,hi,d in((z1-.002,z1+.020,.034),(z1-.030,z1-.002,.022),(0,.115,.024),(.115,.127,.019)):q=sorted((p,p+sg*d));bx(*(((a,q[0],lo),(b,q[1],hi)) if ax=='x' else ((q[0],a,lo),(q[1],b,hi))),'kt_cre',.004)
bead('y',KX[0],1,KY[0]+.001,KD[0]-.085);bead('y',KX[0],1,KD[1]+.085,KY[1]-.001);bead('x',KY[1],-1,KX[0]+.03,4.735)
def cas(ax,p,d,h,sg,m='kt_cre',w=.085):
    a,b=d
    for t0,t1,o0,o1 in((0,w,0,.020),(w*.70,w,.018,.032),(0,.014,.018,.025)):
        for lo,hi in(((a-t1,0),(a-t0,h+t0)),((b+t0,0),(b+t1,h+t0)),((a-t1,h+t0),(b+t1,h+t1))):q=sorted((p+sg*o0,p+sg*o1));bx(*(((lo[0],q[0],lo[1]),(hi[0],q[1],hi[1])) if ax=='x' else((q[0],lo[0],lo[1]),(q[1],hi[0],hi[1]))),m,.003)
cas('y',KX[0],KD,2.0,1);cas('x',KY[0],BD,2.04,1)
def rev(ax,d,p0,p1,h,m,z0=0,bot=None): # ostenie
    a,b=d;mb=Mb(m);mk=(lambda u,v,z:(u,v,z)) if ax=='x' else (lambda u,v,z:(v,u,z));ou=V(mk(1,0,0))
    pol(mb,[mk(a,p0,z0),mk(a,p1,z0),mk(a,p1,h),mk(a,p0,h)],None,ou);pol(mb,[mk(b,p0,z0),mk(b,p1,z0),mk(b,p1,h),mk(b,p0,h)],None,-ou);pol(mb,[mk(a,p0,h),mk(b,p0,h),mk(b,p1,h),mk(a,p1,h)],None,(0,0,-1))
    if bot:pol(mb,[mk(a,p0,z0),mk(b,p0,z0),mk(b,p1,z0),mk(a,p1,z0)],None,(0,0,1))
    mb.end()
rev('x',BD,-17.12,-17.0,2.04,'kt_cre');bx((BD[0],-17.12,-.01),(BD[1],-16.99,.012),'kt_stl',.004)
# okno
rev('x',KW[:2],-17.12,-17.0,KW[3],'kt_cre',KW[2],1)
for q in((KW[0],KW[0]+.055,KW[2]+.055,KW[3]-.055),(KW[1]-.055,KW[1],KW[2]+.055,KW[3]-.055),(KW[0],KW[1],KW[2],KW[2]+.055),(KW[0],KW[1],KW[3]-.055,KW[3]),(4.318,4.382,KW[2]+.055,KW[3]-.055)):bx((q[0],-17.10,q[2]),(q[1],-17.05,q[3]),'kt_cre',.004)
for a,b in((KW[0]+.055,4.318),(4.382,KW[1]-.055)):bx((a,-17.085,1.665),(b,-17.062,1.688),'kt_cre',.003)
bx((4.392,-17.05,1.50),(4.408,-17.035,1.60),'kt_brs',.003);cas('x',KY[0],KW[:2],KW[3],1) if 0 else None
for a,b in(((KW[0]-.08,-17.0,KW[2]-.02),(KW[0],-16.98,KW[3])),((KW[1],-17.0,KW[2]-.02),(KW[1]+.08,-16.98,KW[3])),((KW[0]-.08,-17.0,KW[3]),(KW[1]+.08,-16.976,KW[3]+.085))):bx(a,b,'kt_cre',.004)
bx((KW[0]-.10,-17.06,KW[2]-.035),(KW[1]+.10,-16.93,KW[2]-.005),'kt_cre',.006)
# ================= linka
def door(o,u,w,h,m='kt_dor',var=0,flip=0,th=.020,fr=.055,vv=(0,1),knob=None,ang=0,dep=.010): # rámové dvierka; o = ľavý dolný roh, u = smer šírky, normála = u x z ... von
    O=V(o);Ud=V(u);N=V((Ud.y,-Ud.x,0));Z=V((0,0,1));mb=Mb(m);ca,sa=math.cos(ang),math.sin(ang);UU=Ud*ca+Z*sa;ZZ=Z*ca-Ud*sa;e=.003
    Pt=lambda x,y,d:tuple(O+UU*x+ZZ*y+N*d)
    def uvq(x,y):b=y/h;b=1-b if flip else b;return ((var+min(max(x/w,.004),.996))/4,vv[0]+(vv[1]-vv[0])*min(max(b,.004),.996))
    def q(L,n):pol(mb,[Pt(*p) for p in L],[uvq(p[0],p[1]) for p in L],n)
    rc=lambda i,d:[(i,i,d),(w-i,i,d),(w-i,h-i,d),(i,h-i,d)]
    LV=[rc(0,0),rc(0,th-e),rc(e,th),rc(fr,th),rc(fr+.010,th-dep),rc(fr+.030,th-dep),rc(fr+.040,th-dep+.003)]
    for A,B in zip(LV,LV[1:]):
        for i in range(4):
            j=(i+1)%4;ps=[A[i],A[j],B[j],B[i]];c=V(((A[i][0]+A[j][0])/2-w/2,(A[i][1]+A[j][1])/2-h/2,0));od=(UU*c.x+ZZ*c.y).normalized() if c.length else N;lvl=LV.index(A);q(ps,od if lvl==0 else N)
    q(LV[-1],N);mb.end()
    if knob:
        kx,ky,kt=knob;c=O+UU*kx+ZZ*ky+N*th
        if kt=='k':la([(0,0),(.007,0),(.006,.010),(.013,.017),(.0155,.024),(.012,.031),(0,.033)],'kt_brs',tuple(c),16,V((0,0,1)).rotation_difference(N).to_matrix())
        else: # mušľová úchytka
            mb=Mb('kt_brs');n=10;g=[]
            for i in range(n+1):
                a=math.pi*i/n;g.append([tuple(c+UU*(.042*math.cos(a)*r)+ZZ*(.026*math.sin(a)*r-.006)+N*(.024*math.sqrt(max(0,1-r*r)))) for r in(1,.92,.75,.5,.2,0)])
            for A,B in zip(g,g[1:]):
                for k in range(5):pol(mb,[A[k],B[k],B[k+1],A[k+1]],None,N+Z*.4)
            mb.end(True);mt('kt_brs2',s('5a4422'),.5,dbl=True) if 'kt_brs2' not in MAT else None
Yd=V((0,1,0));Xm=V((-1,0,0)) # dvierka otočené k -x: šírka ide proti y -> normála (-1,0,0)
def dx(y0,y1,z0,z1,x=4.84,**k):door((x,y1,z0),(0,-1,0),y1-y0-.004,z1-z0,**k)
def dy(x0,x1,z0,z1,y=-16.42,**k):door((x1-.002,y,z0),(-1,0,0),x1-x0-.004,z1-z0,**k)
# telá skriniek
bx((3.48,-16.98,.09),(3.93,-16.42,.82),'kt_pnt',.002,L=2);bx((3.93,-16.98,.09),(4.55,-16.42,.62),'kt_pnt',.002,L=2);bx((4.55,-16.98,.09),(5.38,-16.42,.82),'kt_pnt',.002,L=2)
bx((4.84,-16.42,.09),(5.38,-15.905,.82),'kt_pnt',.002,L=2);bx((4.84,-15.295,.09),(5.38,-14.51,.82),'kt_pnt',.002,L=2)
bx((3.52,-16.95,0),(5.36,-16.47,.09),'kt_dim',0);bx((4.90,-16.47,0),(5.36,-15.905,.09),'kt_dim',0);bx((4.90,-15.295,0),(5.36,-14.55,.09),'kt_dim',0)
dy(3.485,3.925,.105,.645,var=0,knob=(.395,.49,'k'));dy(3.485,3.925,.660,.810,var=1,fr=.030,vv=(.62,.80),knob=(.218,.078,'c'))
dy(3.935,4.24,.105,.605,var=2,knob=(.03,.455,'k'));dy(4.24,4.545,.105,.605,var=1,knob=(.27,.455,'k'),ang=-.012)
dy(4.555,4.815,.105,.810,var=3,knob=(.225,.65,'k'))
dx(-16.395,-15.910,.105,.810,var=2,knob=(.45,.65,'k'))
dx(-15.290,-14.905,.105,.645,var=1,knob=(.345,.49,'k'));dx(-15.290,-14.905,.660,.810,var=0,fr=.030,vv=(.62,.80),knob=(.19,.078,'c'))
for i,(a,b) in enumerate(((.105,.330),(.345,.570),(.585,.810))):dx(-14.900,-14.525,a,b,var=(3,0,2)[i],fr=.034,vv=(.30+.2*i,.52+.2*i),knob=(.186,.118,'c'))
# doska
def top(a,b):bx(a,b,'kt_wop',.006)
for a,b in(((3.45,-16.99,.82),(3.928,-16.385,cz)),((4.552,-16.99,.82),(5.39,-16.385,cz))):top(a,b)
top((4.80,-16.385,.82),(5.39,-15.903,cz));top((4.80,-15.297,.82),(5.39,-14.49,cz));bx((3.928,-16.99,.82),(4.552,-16.945,cz),'kt_wop',.003,L=0)
# drez: starý keramický (Belfast)
sx0,sx1,sy0,sy1,sz0,sz1=3.931,4.549,-16.944,-16.352,.625,.872
def bowl(x0,x1,y0,y1,z0,z1,t,m,k=.012): # hranatá nádoba so zaoblenými rohmi
    def rr(a,b,c,d,r,n=5):
        P=[]
        for cx,cy,a0 in((b-r,d-r,0),(a+r,d-r,1),(a+r,c+r,2),(b-r,c+r,3)):
            for i in range(n+1):an=(a0+i/n)*math.pi/2;P.append((cx+r*math.cos(an),cy+r*math.sin(an)))
        return P
    L=[(0,z0,.022),(0,z1-k,.022),(.004,z1-.003,.022),(k,z1,.022),(t-k,z1,.030),(t-.004,z1-.004,.034),(t,z1-k-.004,.036),(t+.006,z0+t+.035,.040),(t+.020,z0+t+.010,.045),(t+.045,z0+t+.001,.05)]
    G=[[(x,y,z) for x,y in rr(x0+i,x1-i,y0+i,y1-i,r)] for i,z,r in L];mb=Mb(m);cx,cy_=(x0+x1)/2,(y0+y1)/2;n=len(G[0])
    for q,(A,B) in enumerate(zip(G,G[1:])):
        for i in range(n):
            j=(i+1)%n;c=V(((A[i][0]+A[j][0])/2-cx,(A[i][1]+A[j][1])/2-cy_,0)).normalized();pol(mb,[A[i],A[j],B[j],B[i]],None,c if q<3 else V((0,0,1)) if q<4 else -c+V((0,0,.6)))
    pol(mb,G[-1],None,(0,0,1));pol(mb,G[0],None,(0,0,-1));o=mb.end(True);return o
bowl(sx0,sx1,sy0,sy1,sz0,sz1,.036,'kt_enm')
la([(0,0),(.026,0),(.030,.003),(.024,.005),(.012,.002),(0,.002)],'kt_stl',(4.24,-16.66,.662),20)
# mostíková batéria
for x in(4.15,4.33):
    cy((x,-16.965,.86),(x,-16.965,.955),.011,'kt_brs',14);la([(0,0),(.022,0),(.022,.006),(.013,.012),(0,.012)],'kt_brs',(x,-16.965,.86),18);la([(.012,0),(.016,.006),(.016,.022),(.009,.030),(0,.032)],'kt_brs',(x,-16.965,.955),16)
    for a in(0,1.571):q=a+(.3 if x>4.2 else .9);c,d=math.cos(q)*.030,math.sin(q)*.030;cy((x-c,-16.965-d,.992),(x+c,-16.965+d,.992),.0045,'kt_brs',8);[la([(0,-.006),(.006,-.004),(.0075,0),(.006,.004),(0,.006)],'kt_porc',(x+k*c,-16.965+k*d,.992),10) for k in(-1,1)]
cy((4.15,-16.965,.925),(4.33,-16.965,.925),.0095,'kt_brs',14)
tb([(4.24,-16.965,.925),(4.24,-16.965,1.10),(4.24,-16.955,1.15),(4.24,-16.925,1.185),(4.24,-16.88,1.198),(4.24,-16.83,1.185),(4.24,-16.805,1.155),(4.24,-16.80,1.115)],[.012,.0105,.0105,.0105,.0105,.0105,.0105,.012],'kt_brs',14)
def plate(c,r=.115,m='kt_porc',Mx=None):la([(0,.0),(r*.58,0),(r*.64,.003),(r*.97,.014),(r,.017),(r*.96,.018),(r*.64,.007),(0,.005)],m,c,36,Mx)
for i in range(4):plate((4.36+U(-.012,.012),-16.62+U(-.012,.012),.664+i*.011),.105,Mx=Matrix.Rotation(U(-.05,.05),3,'X'))
la([(0,0),(.034,0),(.038,.004),(.040,.085),(.037,.085),(.035,.008),(0,.006)],'kt_blu',(4.12,-16.60,.70),24,Matrix.Rotation(1.35,3,'X')@Matrix.Rotation(.3,3,'Z'))
tb([(4.39,-16.56,.71),(4.42,-16.50,.80),(4.435,-16.47,.90)],[.004,.004,.007],'kt_stl',8)
# odkvapkávač na taniere
def wire(p,r=.0026,m='kt_chr'):tb(p,r,m,6)
rx0,rx1,ry0,ry1=3.52,3.88,-16.90,-16.55
for z in(.875,.955):wire([(rx0,ry0,z),(rx1,ry0,z),(rx1,ry1,z),(rx0,ry1,z),(rx0,ry0,z)],.0034)
for i in range(13):x=rx0+.015+(rx1-rx0-.03)*i/12;wire([(x,ry0,.955),(x,ry0+.004,.878),(x,ry1-.004,.878),(x,ry1,.955)],.002)
for i in range(5):wire([(rx0,ry0+.05+i*.06,.955),(rx0+.002,ry0+.05+i*.06,.875)],.002);wire([(rx1,ry0+.05+i*.06,.955),(rx1-.002,ry0+.05+i*.06,.875)],.002)
for i in range(5):plate((3.555+i*.032,-16.74,.985),.105 if i<4 else .085,('kt_porc','kt_porc','kt_blu','kt_porc','kt_porc')[i],Matrix.Rotation(1.571-.16,3,'Y'))
for x,y,m in((3.80,-16.81,'kt_red'),(3.80,-16.68,'kt_porc')):la([(0,.085),(.032,.085),(.036,.080),(.040,0),(.037,0),(.034,.076),(0,.078)],m,(x,y,.882),24)
la([(0,0),(.028,0),(.030,.004),(.030,.10),(.027,.10),(.026,.006),(0,.006)],'kt_stl',(3.845,-16.585,.88),18);[tb([(3.845+U(-.01,.01),-16.585+U(-.01,.01),.90),(3.845+U(-.024,.024),-16.585+U(-.024,.024),1.00),(3.845+U(-.03,.03),-16.585+U(-.03,.03),1.035+U(0,.02))],[.0025,.003,.0075],'kt_stl' if i<3 else 'kt_dol',7) for i in range(5)]
# saponát, hubka, handra
la([(0,0),(.028,0),(.030,.006),(.030,.11),(.012,.145),(.012,.165),(0,.165)],'kt_grn',(4.64,-16.90,cz),20);la([(0,0),(.014,0),(.014,.018),(.006,.022),(.005,.034),(0,.034)],'kt_porc',(4.64,-16.90,cz+.165),14);bx((4.70,-16.93,cz),(4.79,-16.87,cz+.028),'kt_spg',.006)
# krabica na chlieb so zámkom
def loaf(c,L,w,h,m='kt_brd',rot=0,cut=0):
    mb=Mb(m);n,k=22,18;g=[];ca,sa=math.cos(rot),math.sin(rot)
    for i in range(n+1):
        t=i/n;a=min(1,min(t,1-t)/.16) if not cut else min(1,t/.16);e=math.sqrt(max(0,1-(1-a)**2));row=[]
        for j in range(k):
            q=2*math.pi*j/k;y=.5*w*math.copysign(abs(math.cos(q))**.75,math.cos(q))*(.35+.65*e);z=h*.5+(.5*h*math.copysign(abs(math.sin(q))**.8,math.sin(q)))*(.45+.55*e);z+=.006*math.sin(t*34)*max(0,math.sin(q));x=(t-.5)*L;row.append((c[0]+x*ca-y*sa,c[1]+x*sa+y*ca,c[2]+max(0,z)))
        g.append(row)
    cc=V(c)+V((0,0,h/2))
    for A,B in zip(g,g[1:]):
        for j in range(k):l=(j+1)%k;m_=(V(A[j])+V(B[l]))/2;x_=V((ca,sa,0));d=m_-cc;pol(mb,[A[j],B[j],B[l],A[l]],None,d-x_*d.dot(x_))
    pol(mb,g[0],None,(-ca,-sa,0));mb.end(True);mb=Mb('kt_crm' if cut else m);pol(mb,g[-1],None,(ca,sa,0));mb.end()
bx0,by0,bz=4.92,-16.93,cz
bb=Mb('kt_enm');pr=[(0,0),(0,.115),(.02,.155),(.06,.182),(.11,.190),(.235,.190),(.25,.18),(.25,0)] # profil (y od prednej strany, z); predok k +y
G=[[(x,-16.68-y,cz+z) for y,z in pr] for x in(4.90,5.30)];n=len(pr)
for i in range(n-1):pol(bb,[G[0][i],G[1][i],G[1][i+1],G[0][i+1]],None,(V((0,0,0))+V((0,.11-(pr[i][0]+pr[i+1][0])/2,(pr[i][1]+pr[i+1][1])/2-.08))))
pol(bb,G[0],None,(-1,0,0));pol(bb,G[1],None,(1,0,0));bb.end()
F1([(5.225,-16.6785,cz+.028),(4.975,-16.6785,cz+.028),(4.975,-16.6785,cz+.096),(5.225,-16.6785,cz+.096)],'kt_pap',[(.508+0,.336),(.762,.336),(.762,.404),(.508,.404)])
bx((5.085,-16.682,cz+.108),(5.115,-16.668,cz+.128),'kt_irn',.002);bx((5.080,-16.668,cz+.066),(5.120,-16.652,cz+.100),'kt_brs',.004);tb([(5.088,-16.660,cz+.098),(5.088,-16.660,cz+.116),(5.094,-16.660,cz+.124),(5.106,-16.660,cz+.124),(5.112,-16.660,cz+.116),(5.112,-16.660,cz+.098)],.0028,'kt_stl',8)
# doska s chlebom, fľaše
bx((4.98,-16.33,cz),(5.29,-16.10,cz+.020),'kt_wop',.006,L=1);loaf((5.13,-16.17,cz+.02),.17,.10,.085,rot=1.45,cut=1);[bx((5.075+U(-.01,.01),-16.285-i*.016,cz+.02+i*.004),(5.175+U(-.01,.01),-16.273-i*.016,cz+.095+i*.003),'kt_crm',.004) if 0 else bx((5.08+i*.01,-16.32+i*.012,cz+.021+i*.012),(5.175+i*.01,-16.235+i*.012,cz+.031+i*.012),'kt_crm',.004) for i in range(2)]
bx((5.015,-16.325,cz+.0205),(5.019,-16.18,cz+.040),'kt_chr',0);bx((5.009,-16.18,cz+.020),(5.025,-16.085,cz+.043),'kt_dol',.003)
def bot(x,y,z,r,h,m,cap='kt_blk',lab=None):
    la([(0,0),(r*.96,0),(r,.006),(r,h*.60),(r*.86,h*.68),(r*.36,h*.80),(r*.32,h*.94),(r*.38,h*.95),(r*.38,h),(0,h)],m,(x,y,z),22);la([(r*.40,h*.955),(r*.42,h*.955),(r*.42,h*1.04),(0,h*1.04)],cap,(x,y,z),16)
    if lab is not None: # etiketa k -x (dookola pol valca)
        mb=Mb('kt_pap');n=10;u0=(210+lab*98)/1024
        for i in range(n):
            a,b=(math.pi+(-1.25+2.5*k/n) for k in(i,i+1));q=lambda a,z_:(x+(r+.0007)*math.cos(a),y+(r+.0007)*math.sin(a),z+z_);pol(mb,[q(a,h*.12),q(b,h*.12),q(b,h*.52),q(a,h*.52)],[(u0+.088*(i/n),1-790/1024),(u0+.088*((i+1)/n),1-790/1024),(u0+.088*((i+1)/n),1-690/1024),(u0+.088*(i/n),1-690/1024)],(math.cos((a+b)/2),math.sin((a+b)/2),0))
        mb.end()
bot(5.30,-15.965,cz,.034,.27,'kt_oil','kt_dol',0);bot(5.32,-16.045,cz,.031,.24,'kt_jar','kt_blk',1);bot(5.235,-15.975,cz,.029,.19,'kt_red','kt_porc',2)
# ================= sporák
A_,B_=-15.897,-15.303
bx((4.835,A_,.055),(5.38,B_,.845),'kt_enm',.006);bx((4.88,A_+.02,0),(5.34,B_-.02,.055),'kt_dim',0);[cy((x,y,0),(x,y,.06),.016,'kt_blk',10) for x in(4.86,5.35) for y in(A_+.03,B_-.03)]
bx((4.808,A_,.838),(5.385,B_,.862),'kt_enm',.009);bx((4.835,A_+.018,.8615),(5.335,B_-.018,.8640),'kt_blk',.001)
bx((5.345,A_,.86),(5.385,B_,.965),'kt_enm',.008)
bx((4.812,A_+.004,.715),(4.838,B_-.004,.832),'kt_enm',.006);bx((4.806,A_+.012,.235),(4.838,B_-.012,.700),'kt_enm',.010);bx((4.8035,A_+.085,.315),(4.8075,B_-.085,.565),'kt_gls',.002);bx((4.8050,A_+.070,.300),(4.8066,B_-.070,.580),'kt_stl',.0);bx((4.812,A_+.012,.075),(4.838,B_-.012,.220),'kt_enm',.010)
for y in(A_+.07,B_-.07):cy((4.806,y,.648),(4.770,y,.648),.006,'kt_stl',10)
cy((4.768,A_+.045,.648),(4.768,B_-.045,.648),.0105,'kt_stl',16);cy((4.812,-15.70,.148),(4.798,-15.70,.148),.004,'kt_stl',8);cy((4.812,-15.50,.148),(4.798,-15.50,.148),.004,'kt_stl',8);cy((4.796,-15.73,.148),(4.796,-15.47,.148),.006,'kt_stl',12)
QN=V((0,0,1)).rotation_difference(V((-1,0,0))).to_matrix()
for i in range(5):y=A_+.075+i*.111;la([(0,0),(.024,0),(.024,.004),(.0195,.006),(.017,.026),(.015,.029),(0,.029)],'kt_blk',(4.812,y,.775),24,QN);bx((4.780,y-.0035,.776),(4.7835,y+.0035,.795),'kt_porc',0)
BR=((5.00,-15.745),(5.00,-15.455),(5.225,-15.745),(5.225,-15.455))
for i,(x,y) in enumerate(BR):
    r=.045 if i in(1,2) else .034;la([(0,0),(r+.022,0),(r+.022,.004),(r,.006),(r,.014),(0,.014)],'kt_stl',(x,y,.864),24);la([(0,.014),(r*.9,.014),(r*.95,.018),(r*.86,.024),(0,.026)],'kt_irn',(x,y,.864),24)
for y0,y1 in((A_+.03,-15.605),(-15.595,B_-.03)): # liatinové mriežky
    for x in(4.875,5.110,5.330):bx((x-.005,y0,.888),(x+.005,y1,.900),'kt_irn',.002)
    for y in(y0,y1):bx((4.87,y-.005,.888),(5.335,y+.005,.900),'kt_irn',.002)
    ym=(y0+y1)/2;bx((4.87,ym-.004,.888),(4.97,ym+.004,.900),'kt_irn',.0015);bx((5.03,ym-.004,.888),(5.19,ym+.004,.900),'kt_irn',.0015);bx((5.26,ym-.004,.888),(5.335,ym+.004,.900),'kt_irn',.0015)
    for x in(5.0,5.225):bx((x-.004,y0,.888),(x+.004,ym-.035,.900),'kt_irn',.0015);bx((x-.004,ym+.035,.888),(x+.004,y1,.900),'kt_irn',.0015)
    for x in(4.875,5.330):
        for y in(y0,y1):bx((x-.006,y-.006,.862),(x+.006,y+.006,.89),'kt_irn',0)
gt=.9005
# hrniec, panvica, kanvica
la([(0,0),(.100,0),(.108,.008),(.108,.125),(.112,.130),(.108,.133),(.104,.128),(.103,.012),(0,.010)],'kt_red',(5.0,-15.455,gt),40);la([(.110,.131),(.106,.138),(.070,.152),(.018,.160),(.014,.163),(.012,.176),(.020,.182),(.018,.192),(0,.195)],'kt_red',(5.0,-15.455,gt),36);la([(.018,.180),(.0205,.186),(.018,.1925)],'kt_blk',(5.0,-15.455,gt),16)
for sg in(-1,1):tb([(5.0-.03,-15.455+sg*.106,gt+.098),(5.0-.032,-15.455+sg*.135,gt+.105),(5.0+.032,-15.455+sg*.135,gt+.105),(5.0+.03,-15.455+sg*.106,gt+.098)],.006,'kt_red',8)
la([(0,0),(.095,0),(.128,.040),(.131,.042),(.128,.044),(.123,.040),(.093,.007),(0,.006)],'kt_irn',(5.215,-15.745,gt),40);tb([(5.13,-15.835,gt+.036),(5.06,-15.91,gt+.055),(4.985,-15.99,gt+.062)] if 0 else [(5.12,-15.70,gt+.036),(5.03,-15.665,gt+.052),(4.90,-15.615,gt+.060),(4.865,-15.601,gt+.060)],[.007,.008,.011,.009],'kt_irn',10)
la([(0,0),(.082,0),(.092,.010),(.090,.050),(.070,.105),(.046,.128),(.042,.131),(.034,.138),(.010,.144),(.008,.152),(.014,.160),(.010,.168),(0,.170)],'kt_blu',(5.225,-15.455,gt),36);tb([(5.17,-15.505,gt+.055),(5.135,-15.535,gt+.085),(5.115,-15.552,gt+.125)],[.016,.012,.009],'kt_blu',12);tb([(5.165,-15.51,gt+.115),(5.17,-15.505,gt+.19),(5.20,-15.478,gt+.225),(5.25,-15.432,gt+.225),(5.28,-15.405,gt+.19),(5.285,-15.40,gt+.115)],[.003,.003,.007,.007,.003,.003],'kt_dol',10)
# utierka na rúre
def cloth(fn,m,nu,nv,th=0):
    mb=Mb(m);g=[[fn(i/nu,j/nv) for i in range(nu+1)] for j in range(nv+1)]
    for j in range(nv):
        for i in range(nu):q=[g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]];mb.add([p[0] for p in q],[p[1] for p in q])
    return mb.end(True)
def tow(u,v):
    y=-15.56+.22*(u-.5)*(1-.10*v)+.004*math.sin(v*9);L=.40*v-.05;w=.007*math.sin(u*15+v*2.2)*min(1,abs(L)*8)
    if L<0:p=(4.783+w*.4,y,.648+L*2.6)
    elif L<.026:a=L/.026*math.pi;p=(4.768+.0125*math.cos(a),y,.648+.0125*math.sin(a))
    else:p=(4.7545-w-.004,y,.648-(L-.026))
    return p,(u*.55,v*.95)
cloth(tow,'kt_gin',18,30)
# ================= horné skrinky, digestor
for a,b in((-16.985,-15.955),(-15.255,-14.505)):bx((5.075,a,1.45),(5.39,b,2.18),'kt_pnt',.002,L=2) if a<-16 else None;bx((5.045,a-.0,2.18),(5.395,b+.012,2.205),'kt_pnt',.005);bx((5.03,a,2.205),(5.395,b+.02,2.225),'kt_pnt',.006)
dx(-16.970,-16.470,1.455,2.175,x=5.075,var=1,flip=1,knob=(.46,.06,'k'));dx(-16.465,-15.960,1.455,2.175,x=5.075,var=0,flip=1,knob=(.04,.06,'k'))
# otvorená polica s riadom
for y in(-15.255,-14.523):bx((5.09,y,1.45),(5.39,y+.018,2.18),'kt_pnt',.003,L=2)
for z in(1.45,1.80):bx((5.09,-15.237,z),(5.39,-14.523,z+.018),'kt_pnt',.003)
bx((5.378,-15.237,1.45),(5.392,-14.523,2.18),'kt_pnt',0,L=2)
for i in range(6):plate((5.245,-15.105,1.468+i*.0095),.115)
for i in range(3):la([(0,0),(.035,0),(.070,.050),(.066,.050),(.033,.005),(0,.005)],('kt_porc','kt_yel','kt_porc')[i],(5.245,-15.105,1.528+i*.018),28)
def mug(x,y,z,m,a=2.6):
    la([(0,0),(.034,0),(.038,.004),(.039,.088),(.036,.088),(.034,.007),(0,.006)],m,(x,y,z),24);c,d=math.cos(a),math.sin(a);tb([(x+.038*c,y+.038*d,z+.072),(x+.060*c,y+.060*d,z+.068),(x+.064*c,y+.064*d,z+.044),(x+.056*c,y+.056*d,z+.022),(x+.037*c,y+.037*d,z+.016)],.0045,m,8)
for y,m,a in((-14.92,'kt_porc',3.6),(-14.82,'kt_red',2.5),(-14.72,'kt_blu',3.0),(-14.615,'kt_porc',2.8)):mug(5.20+U(-.02,.02),y,1.468,m,a)
def jar(x,y,z,r,h,m,cap='kt_stl'):la([(0,.0),(r,0),(r,h*.88),(0,h*.88)],m,(x,y,z),20);la([(r*1.02,h*.84),(r*1.04,h*.85),(r*1.04,h),(0,h)],cap,(x,y,z),20)
for y,r,h,m in((-15.17,.045,.17,'kt_crm'),(-15.065,.042,.13,'kt_brd'),(-14.97,.036,.11,'kt_dol'),(-14.885,.036,.11,'kt_yel')):jar(5.24,y,1.818,r,h,m)
def box_pap(a,b,uv,m='kt_red'): # krabica s potlačou na strane -x
    bx(a,b,m,.001);F1([(a[0]-.0008,b[1],a[2]),(a[0]-.0008,a[1],a[2]),(a[0]-.0008,a[1],b[2]),(a[0]-.0008,b[1],b[2])],'kt_pap',[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])])
ap=lambda a,b,c,d:(a/1024,1-d/1024,c/1024,1-b/1024)
box_pap((5.19,-14.835,1.818),(5.26,-14.655,2.105),ap(1,692,199,1008));box_pap((5.18,-14.630,1.818),(5.27,-14.545,1.965),ap(942,312,1022,448),'kt_porc')
la([(0,0),(.15,0),(.16,.01),(.16,.17),(.165,.175),(.158,.176),(.152,.17),(.15,.01),(0,.01)],'kt_stl',(5.21,-16.70,2.225),36) # veľký hrniec hore
# digestor: zvažujúci sa kryt
hb=Mb('kt_enm');L0=[(4.93,-15.935),(5.392,-15.935),(5.392,-15.265),(4.93,-15.265)];L1=[(5.17,-15.745),(5.392,-15.745),(5.392,-15.455),(5.17,-15.455)]
G=[[(x,y,z) for x,y in L] for L,z in((L0,1.56),(L0,1.625),(L1,1.93),(L1,H))];c0=V((5.25,-15.6,0))
for A,B in zip(G,G[1:]):
    for i in range(4):j=(i+1)%4;m_=(V(A[i])+V(A[j]))/2-c0;m_.z=0;pol(hb,[A[i],A[j],B[j],B[i]],None,m_)
pol(hb,[(4.945,-15.92,1.575),(5.39,-15.92,1.575),(5.39,-15.28,1.575),(4.945,-15.28,1.575)],None,(0,0,-1));hb.end();bx((4.926,-15.94,1.555),(4.945,-15.26,1.632),'kt_stl',.003);[bx((4.945,-15.94,1.555),(5.39,-15.925,1.632),'kt_stl',.003),bx((4.945,-15.275,1.555),(5.39,-15.26,1.632),'kt_stl',.003)]
bx((5.02,-15.88,1.566),(5.34,-15.32,1.574),'kt_stl',.002);bx((4.925,-15.38,1.583),(4.9265,-15.33,1.603),'kt_blk',0)
# lišta s náradím pod skrinkami
def tool(kind,p,m='kt_stl'):
    x,y,z=p;tb([(x,y,z+.012),(x-.006,y,z+.004),(x-.004,y,z-.010),(x,y,z-.02),(x,y,z-.20)],[.0025,.0025,.0025,.0035,.0045],m,8)
    if kind=='l':la([(0,-.036),(.022,-.030),(.036,-.012),(.040,.004),(.037,.004),(.032,-.010),(.020,-.026),(0,-.031)],m,(x-.03,y,z-.215),22)
    elif kind=='t':bx((x-.0015,y-.034,z-.30),(x+.0015,y+.034,z-.195),m,.001)
    elif kind=='w':
        for k in range(6):a=k*math.pi/6;c,d=math.cos(a),math.sin(a);tb([(x,y,z-.19),(x+.022*c,y+.022*d,z-.24),(x+.026*c,y+.026*d,z-.285),(x,y,z-.315),(x-.026*c,y-.026*d,z-.285),(x-.022*c,y-.022*d,z-.24),(x,y,z-.19)],.0011,m,4)
    else:la([(0,-.05),(.024,-.044),(.030,-.02),(.022,.006),(0,.012)],'kt_dol',(x,y,z-.21),18,Matrix.Scale(.3,3,(1,0,0)))
cy((5.352,-15.21,1.40),(5.352,-14.56,1.40),.006,'kt_brs',12);[cy((5.352,y,1.40),(5.39,y,1.40),.005,'kt_brs',8) for y in(-15.18,-14.60)]
for i,k in enumerate('ltwso'):tool('l' if k=='l' else k,(5.345,-15.12+i*.115,1.395),'kt_stl' if k!='o' else 'kt_dol')
# obklad
wall('y',KX[1]-.008,-16.99,-14.45,cz,1.45,'kt_til',-1,());wall('y',KX[1]-.007,-15.955,-15.245,1.45,1.60,'kt_til',-1)
wall('x',KY[0]+.008,3.45,5.40,cz,1.45,'kt_til',1,[(KW[0]-.08,KW[1]+.08,KW[2]-.035,1.45)]);bx((3.436,-17.0,cz),(3.452,-16.986,1.462),'kt_cre',.003);bx((3.436,-17.0,1.448),(KW[0]-.08,-16.984,1.462),'kt_cre',.003);bx((5.388,-14.462,cz),(5.40,-14.446,1.45),'kt_cre',.003)
# hriankovač, hrnčeky
tx,ty=5.17,-14.985
bx((tx-.085,ty-.14,cz+.012),(tx+.085,ty+.14,cz+.195),'kt_red',.045);bx((tx-.078,ty-.13,cz),(tx+.078,ty+.13,cz+.02),'kt_blk',.004);[bx((tx+q-.014,ty-.10,cz+.1935),(tx+q+.014,ty+.10,cz+.1965),'kt_blk',.001) for q in(-.032,.032)];bx((tx-.030,ty-.154,cz+.12),(tx+.030,ty-.138,cz+.138),'kt_blk',.004);la([(0,0),(.014,0),(.012,.012),(0,.012)],'kt_stl',(tx-.0,ty-.14,cz+.05),14,Matrix.Rotation(1.571,3,'X'));bx((tx+.018,ty-.085,cz+.15),(tx+.044,ty+.02,cz+.222),'kt_brd',.005)
tb([(tx+.05,ty+.12,cz+.03),(5.32,ty+.17,cz+.006),(5.36,ty+.20,cz+.05),(5.385,ty+.21,1.12)],.0035,'kt_blk',6)
mug(5.02,-14.74,cz,'kt_porc',3.3);mug(5.13,-14.66,cz,'kt_yel',2.2);jar(5.27,-14.60,cz,.055,.17,'kt_crm','kt_dol');jar(5.27,-14.72,cz,.045,.13,'kt_porc','kt_dol')
# ================= chladnička
fx0,fx1,fy0,fy1=4.74,5.39,-14.42,-13.76
for a,b,k in(((fx0,fy0,.03),(fx1,fy0+.035,1.84),.008),((fx0,fy1-.035,.03),(fx1,fy1,1.84),.008),((fx1-.035,fy0,.03),(fx1,fy1,1.84),.0),((fx0,fy0,.03),(fx1,fy1,.06),.0),((fx0,fy0,1.79),(fx1,fy1,1.86),.026),((fx0,fy0,.60),(fx1,fy1,.64),.0)):bx(a,b,'kt_enm',k)
for a,b in(((fx0+.02,fy0+.035,.64),(fx1-.036,fy0+.037,1.79)),((fx0+.02,fy1-.037,.64),(fx1-.036,fy1-.035,1.79)),((fx1-.038,fy0+.035,.64),(fx1-.036,fy1-.035,1.79))):bx(a,b,'kt_porc',0)
bx((fx0-.050,fy0+.004,.075),(fx0-.004,fy1-.004,.605),'kt_enm',.018);bx((fx0+.03,fy0+.03,0),(fx1-.03,fy1-.03,.03),'kt_dim',0);bx((fx0-.004,fy0+.012,.085),(fx0+.002,fy1-.012,1.80),'kt_blk',0,skip='e') if 0 else None
cy((fx0-.078,fy0+.16,.535),(fx0-.078,fy1-.16,.535),.010,'kt_chr',14);[cy((fx0-.078,y,.535),(fx0-.048,y,.535),.007,'kt_chr',10) for y in(fy0+.18,fy1-.18)]
for z in(.92,1.20,1.48):bx((fx0+.03,fy0+.037,z),(fx1-.038,fy1-.037,z+.006),'kt_jar',0);bx((fx0+.028,fy0+.037,z-.003),(fx0+.036,fy1-.037,z+.009),'kt_chr',.001)
zb=.642;bot(5.0,-14.30,zb,.040,.25,'kt_porc','kt_blu');jar(5.02,-14.18,zb,.045,.16,'kt_apl');bx((4.92,-14.06,zb),(5.10,-13.88,zb+.09),'kt_yel',.004);la([(0,0),(.06,0),(.085,.055),(.08,.055),(.057,.006),(0,.006)],'kt_porc',(4.98,-14.24,.926),28);[la([(0,-.03),(.02,-.024),(.03,0),(.02,.024),(0,.03)],'kt_grn',(4.98+.03*math.cos(i*2.1),-14.24+.03*math.sin(i*2.1),.965),14) for i in range(3)];bx((4.90,-14.06,.926),(5.04,-13.86,.975),'kt_crm',.012);jar(5.0,-14.29,1.206,.038,.12,'kt_red');jar(5.0,-14.19,1.206,.038,.12,'kt_brd');plate((5.0,-13.98,1.206),.10);la([(0,0),(.075,0),(.078,.004),(.078,.055),(.07,.062),(0,.062)],'kt_dol',(5.0,-13.98,1.215),32);la([(.079,.050),(.080,.056),(.070,.066),(0,.067)],'kt_porc',(5.0,-13.98,1.215),32);bx((4.92,-14.33,1.486),(5.08,-14.08,1.515),'kt_porc',.004);loaf((5.0,-13.95,1.486),.18,.11,.08,'kt_apl',1.5)
la([(0,0),(.022,0),(.026,.012),(.018,.026),(0,.03)],'kt_lamp',(5.2,-14.09,1.788),16,Matrix.Rotation(math.pi,3,'X'))
# škatule na chladničke
box_pap((4.86,-14.30,1.862),(4.93,-14.12,2.145),ap(1,692,199,1008));la([(0,0),(.09,0),(.13,.09),(.125,.09),(.085,.008),(0,.008)],'kt_dol',(5.05,-13.95,1.862),28)
# ================= stôl a stoličky (hra ich v 5. kapitole vyreže a presunie: krabice v c6Kit)
SC=lambda pr,c,n=16:la(pr,'kt_cre',c,n)
for i in range(5):y0=-14.32+i*.114;bx((2.85,y0+.0006,.708),(3.85,y0+.1134,.7355),'kt_wop',.004,L=0)
bx((2.90,-14.275,.625),(3.80,-14.255,.708),'kt_cre',.003);bx((2.90,-13.815,.625),(3.80,-13.795,.708),'kt_cre',.003);bx((2.895,-14.27,.625),(2.915,-13.80,.708),'kt_cre',.003);bx((3.785,-14.27,.625),(3.805,-13.80,.708),'kt_cre',.003)
for x in(2.912,3.788):
    for y in(-14.262,-13.808):bx((x-.028,y-.028,.56),(x+.028,y+.028,.707),'kt_cre',.003);SC([(0,.004),(.014,.004),(.017,.04),(.013,.07),(.021,.12),(.026,.40),(.020,.47),(.027,.49),(.019,.505),(.027,.525),(.027,.56),(0,.56)],(x,y,0))
def stol(x,y,m='kt_cre'): # operadlo k -y
    mb=[];S_=lambda a,b,r0,r1,mm=m,n=10:cy(a,b,r0,mm,n,r1)
    for sx in(-1,1):
        S_((x+sx*.185,y+.150,.005),(x+sx*.150,y+.110,.43),.0115,.017);S_((x+sx*.185,y-.190,.005),(x+sx*.150,y-.150,.43),.0115,.017)
        S_((x+sx*.173,y+.134,.17),(x+sx*.173,y-.176,.17),.0085,.0085)
        S_((x+sx*.150,y-.165,.44),(x+sx*.172,y-.205,.86),.013,.0105)
    S_((x-.172,y-.02,.17),(x+.172,y-.02,.17),.0085,.0085)
    for i in range(5):u=(i-2)*.056;S_((x+u,y-.168,.44),(x+u*1.12,y-.206,.80),.0065,.0065)
    tr=Mb(m);n=12;zz0=[(-.195+.39*i/n) for i in range(n+1)];cur=lambda u:y-.205-.018*(1-(u/.195)**2);hh=lambda u:.085-.030*abs(u/.195)**3
    for a,b in zip(zz0,zz0[1:]):
        f=lambda u,d,z:(x+u,cur(u)+d,z);z0=.79;pol(tr,[f(a,.010,z0),f(b,.010,z0),f(b,.010,z0+hh(b)),f(a,.010,z0+hh(a))],None,(0,1,0));pol(tr,[f(a,-.010,z0),f(b,-.010,z0),f(b,-.010,z0+hh(b)),f(a,-.010,z0+hh(a))],None,(0,-1,0));pol(tr,[f(a,-.010,z0+hh(a)),f(b,-.010,z0+hh(b)),f(b,.010,z0+hh(b)),f(a,.010,z0+hh(a))],None,(0,0,1));pol(tr,[f(a,-.010,z0),f(b,-.010,z0),f(b,.010,z0),f(a,.010,z0)],None,(0,0,-1))
    for u in(-.195,.195):pol(tr,[(x+u,cur(u)+.01,.79),(x+u,cur(u)-.01,.79),(x+u,cur(u)-.01,.79+hh(u)),(x+u,cur(u)+.01,.79+hh(u))],None,(u,0,0))
    tr.end()
    st=Mb(m);N_=28;rg=[];out=lambda a:(.198*math.copysign(abs(math.cos(a))**.72,math.cos(a)),.192*math.copysign(abs(math.sin(a))**.72,math.sin(a)))
    for k,z in((.94,.424),(1,.432),(1,.445),(.97,.4535),(.80,.450),(.5,.443),(.15,.441)):rg.append([(x+out(2*math.pi*i/N_)[0]*k,y+out(2*math.pi*i/N_)[1]*k,z) for i in range(N_)])
    for q,(A,B) in enumerate(zip(rg,rg[1:])):
        for i in range(N_):j=(i+1)%N_;d=V(A[i])-V((x,y,A[i][2]));pol(st,[A[i],A[j],B[j],B[i]],None,d if q<2 else (0,0,1))
    pol(st,rg[0],None,(0,0,-1));pol(st,rg[-1],None,(0,0,1));st.end(True)
stol(3.10,-14.545);stol(3.60,-14.545)
tz=.7372
la([(0,0),(.062,0),(.065,.006),(.120,.050),(.140,.075),(.136,.076),(.114,.052),(.058,.010),(0,.009)],'kt_blu',(3.35,-14.0,tz),40)
def apple(c,m,r=.037,tl=0):la([(0,-r*.72),(r*.35,-r*.84),(r*.80,-r*.52),(r,0),(r*.86,r*.55),(r*.45,r*.84),(r*.12,r*.70),(0,r*.55)],m,c,18,Matrix.Rotation(tl,3,'X'));tb([(c[0],c[1],c[2]+r*.55),(c[0]+.004,c[1]+.002,c[2]+r*1.15)],.0014,'kt_dol',5)
for i in range(5):apple((3.35+.058*math.cos(i*1.257),-14.0+.058*math.sin(i*1.257),tz+.052),('kt_apl','kt_grn','kt_apl','kt_yel','kt_apl')[i],.036,U(-.4,.4))
apple((3.35,-14.0,tz+.098),'kt_apl',.037,.2)
def sheet(cx,cy_,z,w,h,yaw,uv,nrmz=1,m='kt_pap',cu=.003):
    c,s_=math.cos(yaw),math.sin(yaw);n=6;mb=Mb(m)
    f=lambda u,v:((cx+c*(u-.5)*w-s_*(v-.5)*h,cy_+s_*(u-.5)*w+c*(v-.5)*h,z+cu*(math.sin(u*6+v*3)+1)*(abs(u-.5)+abs(v-.5))),(uv[0]+(uv[2]-uv[0])*u,uv[1]+(uv[3]-uv[1])*v))
    for i in range(n):
        for j in range(n):q=[f(i/n,j/n),f((i+1)/n,j/n),f((i+1)/n,(j+1)/n),f(i/n,(j+1)/n)];mb.add([p[0] for p in q],[p[1] for p in q])
    mb.end(True)
sheet(3.62,-14.02,tz+.001,.22,.145,.25,ap(522,702,1008,1008));mug(3.10,-13.93,tz,'kt_porc',4.0);la([(0,0),(.016,0),(.020,.03),(.014,.052),(.015,.062),(0,.064)],'kt_porc',(3.33,-13.80,tz),14);la([(0,0),(.016,0),(.020,.03),(.014,.052),(.015,.062),(0,.064)],'kt_dol',(3.375,-13.80,tz),14)
# ================= steny: tabuľa, vešiak, účty, vypínače
def frm(x0,x1,z0,z1,y,sg,m,w=.035,d=.022):
    for a in((x0,x1,z0,z0+w),(x0,x1,z1-w,z1),(x0,x0+w,z0+w,z1-w),(x1-w,x1,z0+w,z1-w)):q=sorted((y,y+sg*d));bx((a[0],q[0],a[2]),(a[1],q[1],a[3]),m,.004)
frm(3.04,3.66,1.18,1.98,KY[1],-1,'kt_wop');F1([(3.65,KY[1]-.010,1.20),(3.06,KY[1]-.010,1.20),(3.06,KY[1]-.010,1.96),(3.65,KY[1]-.010,1.96)][::-1],'kt_pap',[(.496,1-676/1024),(.004,1-676/1024),(.004,.997),(.496,.997)][::-1])
bx((3.10,KY[1]-.05,1.165),(3.60,KY[1],1.18),'kt_wop',.003);bx((3.22,KY[1]-.035,1.181),(3.28,KY[1]-.024,1.190),'kt_porc',.002);bx((3.42,KY[1]-.045,1.181),(3.52,KY[1]-.015,1.205),'kt_dol',.004)
bx((KX[0],-16.50,1.60),(KX[0]+.020,-15.60,1.69),'kt_wop',.005)
def hook(y):tb([(KX[0]+.02,y,1.655),(KX[0]+.05,y,1.650),(KX[0]+.066,y,1.662),(KX[0]+.068,y,1.68)],[.005,.004,.004,.006],'kt_irn',8);tb([(KX[0]+.022,y,1.64),(KX[0]+.035,y,1.615),(KX[0]+.050,y,1.618),(KX[0]+.054,y,1.633)],[.005,.004,.004,.005],'kt_irn',8)
for y in(-16.40,-16.17,-15.94,-15.71):hook(y)
def hang(yc,W0,W1,L,m,sd,dp=.05,tx_=1.): # visiaca látka
    def f(u,v):
        w=W0+(W1-W0)*min(1,v*1.6)**.7;q=(u-.5);fo=math.sin(q*20+sd+v*1.3)*.5+math.sin(q*33+2*sd)*.25;return (KX[0]+.022+dp*(.45+.35*math.sin(u*math.pi))*(1-.25*v)+.014*fo*min(1,.3+v*2),yc-q*w,1.645-.05*(1-math.cos(q*3))*(1-v)-L*v+.008*math.sin(q*9+sd)*v),(u*1.0*tx_,-v*L/.42*tx_*.8)
    cloth(f,m,30,24)
hang(-16.40,.10,.34,.86,'kt_gin',1.);hang(-15.94,.05,.24,.52,'kt_lin',2.4)
tb([(KX[0]+.035,-16.17,1.63),(KX[0]+.03,-16.20,1.50),(KX[0]+.03,-16.14,1.50),(KX[0]+.035,-16.17,1.63)],.003,'kt_dol',6)
la([(0,-.006),(.085,-.006),(.088,0),(.085,.006),(0,.006)],'kt_wop',(KX[0]+.030,-16.17,1.42),32,Matrix.Rotation(1.571,3,'Y'))
# metla v rohu
cy((2.255,-16.90,.02),(2.215,-16.94,1.34),.011,'kt_dol',12);bx((2.20,-16.965,.10),(2.42,-16.915,.155),'kt_red',.010);[tb([(2.21+i*.0105,-16.94+U(-.014,.014),.11),(2.205+i*.0115+U(-.006,.006),-16.935+U(-.022,.022),.012)],[.004,.0045],'kt_crm',5) for i in range(20)]
def swi(ax,p,c,z,sg,k=1):
    q=lambda a,b,d0,d1,m,bv:bx(*(((c+a[0],min(p+sg*d0,p+sg*d1),z+a[1]),(c+b[0],max(p+sg*d0,p+sg*d1),z+b[1])) if ax=='x' else((min(p+sg*d0,p+sg*d1),c+a[0],z+a[1]),(max(p+sg*d0,p+sg*d1),c+b[0],z+b[1]))),m,bv)
    q((-.040,-.040),(.040,.040),0,.009,'kt_porc',.003);q((-.012,-.018),(.012,.018),.009,.015,'kt_porc',.002) if k else [q((y-.004,-.004),(y+.004,.004),.009,.0095,'kt_blk',0) for y in(-.010,.010)]
swi('y',KX[0],-14.22,1.18,1);swi('x',KY[0],3.35,1.18,1);swi('y',KX[1]-.008,-14.77,1.12,-1,0);swi('x',KY[0]+.008,3.60,1.12,1,0)
# záclonka nad oknom, bylinky
cy((3.66,-16.955,2.045),(5.04,-16.955,2.045),.008,'kt_brs',12);[la([(0,-.016),(.012,-.010),(.016,0),(.012,.010),(0,.016)],'kt_brs',(x,-16.955,2.045),14) for x in(3.655,5.045)];[cy((x,-17,2.045),(x,-16.955,2.045),.005,'kt_brs',8) for x in(3.70,5.0)]
def val(u,v):q=math.sin(u*62+.8*math.sin(u*9))*.013+.005*math.sin(u*131);return (3.70+1.30*u,-16.950+q*(.55+.6*v)-.004*v,2.058-(.265+.012*math.sin(u*62+1)+.010*math.sin(u*7))*v),(u*4.4,-v*.62)
def val2(u,v):p,t=val(1-u,v);return p,t
cloth(val2,'kt_gin',190,8)
imp('plant.table',(3.93,-17.045,KW[2]),.6,(.72,.72,.85));la([(0,0),(.040,0),(.055,.085),(.060,.087),(.060,.100),(.052,.100),(.048,.080),(0,.080)],'kt_apl',(4.72,-17.03,KW[2]),24);la([(0,.079),(.049,.079)],'kt_soi',(4.72,-17.03,KW[2]),20)
for i in range(7):a=i*.9;l=U(.06,.15);tb([(4.72+.012*math.cos(a),-17.03+.012*math.sin(a),KW[2]+.078),(4.72+.035*math.cos(a),-17.03+.030*math.sin(a),KW[2]+.078+l),(4.72+(.05+l*.35)*math.cos(a),-17.03+(.04+l*.1)*math.sin(a),KW[2]+.078+l*.75)],[.0022,.0018,.0008],'kt_dol',5)
# behúň pri dreze
rg=Mb('kt_rag');n=16
for i in range(n):
    for j in range(8):
        f=lambda a,b:(3.86+.76*a/n+.01*math.sin(b*2),-16.26+.44*b/8+.008*math.sin(a),.009+.0025*math.sin(a*1.3+b));pol(rg,[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)],None,(0,0,1))
rg.end(True)
for a,b in(((3.86,-16.26),(4.62,-16.26)),((4.62,-16.26),(4.62,-15.82)),((4.62,-15.82),(3.86,-15.82)),((3.86,-15.82),(3.86,-16.26))):F1([(a[0],a[1],0),(b[0],b[1],0),(b[0],b[1],.009),(a[0],a[1],.009)],'kt_rag')
# svetlo: stará mliečna guľa
LX_,LY_=3.7,-15.4
la([(0,H),(.085,H),(.088,H-.012),(.060,H-.030),(.020,H-.036),(.014,H-.040),(.014,H-.10),(.060,H-.115),(.066,H-.145),(.058,H-.146)][::-1] ,'kt_brs',(LX_,LY_,0),32)
gl=la([(.050,H-.135)]+[(.150*math.sin(a),H-.245+.112*math.cos(a)) for a in np.linspace(.36,math.pi,20)],'kt_lamp',(LX_,LY_,0),48)
# ================= dvere chladničky (vlastný objekt, začiatok v pánte)
KN=len(OB);ZO=0.
bx((-.048,0,.625),(-.003,.652,1.845),'kt_enm',.020);bx((-.004,.018,.645),(.004,.634,1.825),'kt_blk',0);bx((.004,.03,.66),(.012,.622,1.81),'kt_porc',.002)
tb([(-.047,.575,1.32),(-.082,.575,1.31),(-.088,.575,1.27),(-.088,.575,1.00),(-.082,.575,.96),(-.047,.575,.95)],[.012,.011,.0105,.0105,.011,.012],'kt_chr',12)
bx((-.0505,.05,1.72),(-.048,.20,1.75),'kt_chr',.001)
for z in(.72,1.05,1.38):bx((.012,.06,z),(.095,.592,z+.008),'kt_porc',.002);bx((.090,.06,z),(.095,.592,z+.055),'kt_jar',.001)
for y,z,m,h in((.12,.728,'kt_red',.22),(.22,.728,'kt_porc',.26),(.34,.728,'kt_oil',.24),(.15,1.058,'kt_yel',.14),(.30,1.058,'kt_grn',.16)):bot(.05,y,z,.032,h,m)
def note(y,z,w,h,uv,t,mg): # papier na dverách, strana -x; y = stred
    c,s_=math.cos(t),math.sin(t);q=lambda a,b,d=0:(-.0492-d,y-(a*c-b*s_),z+a*s_+b*c);mb=Mb('kt_pap');n=5
    for i in range(n):
        for j in range(n):
            L=[(i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)];pol(mb,[q((u-.5)*w,(v-.5)*h,.0004+.006*max(0,.45-v)**1.5*(1+math.sin(u*5))) for u,v in L],[(uv[0]+(uv[2]-uv[0])*u,uv[1]+(uv[3]-uv[1])*v) for u,v in L],(-1,0,0))
    mb.end();o=q(0,h*.475,.001);la([(0,0),(.010,0),(.010,.004),(.008,.006),(0,.006)],mg,o,16,QN)
note(.20,1.53,.19,.263,ap(521,1,779,359),.03,'kt_red');note(.405,1.60,.165,.146,ap(521,371,779,599),-.05,'kt_yel');note(.42,1.385,.10,.179,ap(791,311,929,559),.06,'kt_blu');note(.165,1.21,.125,.170,ap(791,1,1009,299),-.07,'kt_grn')
FD_=OB[KN:]
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;o.name=o.data.name=n;return o
fd=join(FD_,'kufd');o=join([q for q in OB[:KN]],'kuch')
for x in list(bpy.data.objects):
    if x not in(o,fd):bpy.data.objects.remove(x)
def lm(o,mar):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;me=o.data;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=mar,area_weight=0,scale_to_bounds=False);bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
    K=dict(kt_flr=1.5,kt_pls=1.15,kt_cei=.9,kt_til=1.35,kt_dor=1.35,kt_wop=1.3,kt_enm=1.2,kt_cre=.9,kt_pnt=1.,kt_gin=.9,kt_chr=.3,kt_brs=.45,kt_irn=.5,kt_dim=.4,kt_lamp=.4,kt_rag=1.);sc=np.array([K.get(m.name,.7) for m in me.materials],np.float32)
    mi=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mi);lt=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',lt);l=me.uv_layers['LM'];uv=np.zeros(len(me.loops)*2,np.float32);l.data.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(sc[mi],lt)[:,None];l.data.foreach_set('uv',uv.ravel())
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=mar,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
if 'nolm' not in sys.argv:lm(o,.0004)
import collections
for q in(o,fd):
    ct=collections.Counter()
    for p in q.data.polygons:ct[q.data.materials[p.material_index].name]+=len(p.vertices)-2
    print('TRI',q.name,sum(ct.values()),ct.most_common(12))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/kuch.blend');print('OK')
