# Edwardova komora pod schodmi (nová): objekt 'cupn' so svetelnou mapou, 'cupw' pavučiny; rozmery ako v c1.py
_s=open('/home/claude/g/ulica.py').read();exec(_s[:_s.index("# ================= stena s otvormi")])
GG='K';ZO=0.;zz=lambda p:tuple(p);R=random.Random(11);U=R.uniform
from mathutils import noise as NZ
def MM(n,t,sc,c=None,r=.9,nr=None,ns=1,dbl=False):mt(n,s(c) if c else (1,1,1),r,tex=t+'.jpg',nrm=(nr or t+'_n')+'.jpg',scale=sc,ns=ns,dbl=dbl)
MM('k_brd','k_brd',(.95,.95),'c9bfb4',.88);MM('k_bdk','k_brd',(.95,.95),'8d8379',.9);MM('k_bdr','k_brd',(.95,.95),'97806a',.8);MM('k_flr','k_flr',(1.5,1.5),None,.8);MM('k_wal','k_wal',(1.55,1.55),None,.95);MM('k_mat','k_mat',(.72,.72),None,.95,'k_lin_n');MM('k_sht','k_lin',(.7,.7),'d9d0bd',.95);MM('k_pil','k_lin',(.6,.6),'c9c2b2',.95);MM('k_blk','k_blk',(.36,.36),None,1.)
for n,c in(('k_c1','8f3d31'),('k_c2','3a5474'),('k_c3','b8a884'),('k_c4','55643f'),('k_c5','2b2e36'),('k_c6','7c6a55')):MM(n,'k_lin',(.4,.4),c,.95)
MM('k_met','u_met',(.55,.55),'8f9498',.45);MM('k_pip','u_met',(.4,.4),'8a5f45',.6);mt('k_crd',(1,1,1),.95,tex='k_crd.jpg',scale=(.5,.5));mt('k_pap',(1,1,1),.9,tex='k_pap.jpg',dbl=True)
mt('k_blk1',s('17161a'),.6);mt('k_brs',s('8a6a34'),.4);mt('k_irn',s('2e2c2b'),.6);mt('k_red',s('a5352a'),.55);mt('k_wht',s('dcd8cc'),.6);mt('k_grn',s('4d6a4a'),.5);mt('k_glw',s('ffffff'),.5,emit=(1,.86,.62));mt('k_gap',s('ffffff'),.5,emit=(1,.62,.30));mt('k_gls',s('5a7a62'),.12)
ox=-60.;x0,x1,y0,y1=ox-2.02,ox-.42,-1.10,1.78
def cz(y):return 2.42-(y-y0)/(y1-y0)*1.32
CB=((.05,.206),(.216,.375),(.385,.537),(.547,.70),(.708,.866)) # dosky v textúre (os U), vlákna = V
def dos(p0,ax,wd,ln,th,m='k_brd',w=.13,L=2.,t=.02,jag=0,top=None,bot=None,n=7):
    """doska: p0 roh, ax=smer dĺžky, wd=smer šírky, ln=normála von (Vektory); mierne pokrivená, zrazené hrany; top/bot(u)=úprava konca"""
    p0,A,B,C=Vector(p0),Vector(ax),Vector(wd),Vector(ln);c=R.choice(CB);sc=.95;of=R.random();bw=R.uniform(-.0035,.0035);e=.004;tw=R.uniform(-.002,.002);mb=Mb(m)
    wv=[R.uniform(-.0018,.0018) for _ in range(n+1)]
    K=[(0,t-e),(e,t),(w-e,t),(w,t-e)] # prierez: bok, líc, bok
    rows=[]
    for i in range(n+1):
        a=i/n;r=[]
        for (u,h) in K:
            l=L*a
            if i==0 and bot:l=bot(u)
            if i==n and top:l=top(u)
            r.append(tuple(p0+A*l+B*(u+wv[i])+C*(h+bw*math.sin(a*math.pi)+tw*(u/w-.5)*a)))
        rows.append(r)
    U_=[c[0]+.006,c[0]+.010,c[1]-.010,c[1]-.006];fl=A.cross(B).dot(C)<0
    ctr=p0+A*(L/2)+B*(w/2)+C*(t*.4)
    def P(ps,uv):
        q=[Vector(x) for x in ps];nr=(q[1]-q[0]).cross(q[2]-q[1]);nr=nr if nr.length>1e-12 else (q[2]-q[1]).cross(q[3]-q[2]);d=sum(q,Vector())/len(q)-ctr;d=Vector((d.dot(A)*1e-3 if abs(nr.normalized().dot(A))<.7 else d.dot(A),d.dot(B),d.dot(C)));e_=nr.dot(A)*d.x+nr.dot(B)*d.y+nr.dot(C)*d.z
        mb.add(ps if e_>0 else ps[::-1],uv if e_>0 else uv[::-1])
    bk=[tuple(p0+A*(0 if not bot else bot(0))+B*0),tuple(p0+A*L*1.)]
    for i in range(n):
        v0,v1=of+L*i/n/sc,of+L*(i+1)/n/sc
        for j in range(3):P([rows[i][j+1],rows[i][j],rows[i+1][j],rows[i+1][j+1]][::-1],[(U_[j+1],v0),(U_[j],v0),(U_[j],v1),(U_[j+1],v1)][::-1])
        for j,u in((0,0),(3,w)): # hrany dozadu
            q=[rows[i][j],rows[i+1][j]];g=[tuple(Vector(x)-C*(t-e)) for x in q];ps=[q[0],q[1],g[1],g[0]];P(ps if j==0 else ps[::-1],[(U_[j],v0),(U_[j],v1),(U_[j]+.004,v1),(U_[j]+.004,v0)] if j==0 else [(U_[j]-.004,v0),(U_[j]-.004,v1),(U_[j],v1),(U_[j],v0)])
    for i in(0,n): # čelá
        r=rows[i];g=[tuple(Vector(r[3])-C*(t-e)),tuple(Vector(r[0])-C*(t-e))];ps=r+g;uv=[(U_[0]+(U_[3]-U_[0])*k,of+.01*q) for k,q in((0,1),(.05,1.2),(.95,1.2),(1,1),(1,0),(0,0))];P(ps if i==n else ps[::-1],uv if i==n else uv[::-1])
    return mb.end()
X_,Y_,Z_=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
def nail(p,d,r=.0045):cy(p,tuple(Vector(p)+Vector(d)*.0025),r,'k_irn',6)
def grid(f,nu,nv,m,cl=False,sm=True): # plocha z funkcie f(u,v)->(bod,uv)
    bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');V=[[f(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)];K=[[bm.verts.new(zz(p[0])) for p in r] for r in V]
    for i in range(nu):
        for j in range(nv):
            I=((i,j),(i+1,j),(i+1,j+1),(i,j+1));fa=bm.faces.new([K[a][b] for a,b in I]);fa.smooth=sm
            for l,(a,b) in zip(fa.loops,I):l[uv].uv=V[a][b][1]
    o=new(m,bm);return fin(o,m,GG,None)
nn=lambda x,y,z=0.,k=1.:NZ.noise(Vector((x*k,y*k,z)))
# ================= podlaha, steny
F1([(x0-.05,y0-.1,0),(x1+.05,y0-.1,0),(x1+.05,y1+.05,0),(x0-.05,y1+.05,0)],'k_flr')
for sg,x in((1,x0),):  # stena pri posteli: surové dosky
    y=y0
    while y<y1-.01:
        w=min(U(.105,.17),y1-y);w=y1-y if y1-y-w<.05 else w
        dos((x-.012+U(0,.006),y+.002,0),Z_,Y_,X_,0,'k_brd' if R.random()<.7 else 'k_bdk',w-.004,cz(y),.02,top=lambda u,y=y:cz(y+u)+.01);
        for z in(.12,.95,1.7):
            if z<cz(y)-.1:
                for q in(.25,.75):nail((x+.012,y+w*q,z+U(-.012,.012)),X_)
        y+=w
    F1([(x-.008,y0,0),(x-.008,y1,0),(x-.008,y1,cz(y1)+.1),(x-.008,y0,cz(y0)+.1)],'k_blk1')
# náprotivná stena: omietka, dole ošúchaný sokel z dosky
F1([(x1,y1,0),(x1,y0,0),(x1,y0,cz(y0)+.02),(x1,y1,cz(y1)+.02)],'k_wal',[(p[0]/1.55+.12,p[1]/1.55+.55) for p in((y1,0),(y0,0),(y0,cz(y0)),(y1,cz(y1)))])
dos((x1,y1,0),-Y_,Z_,-X_,0,'k_bdk',.135,y1-y0,.016,n=10)
F1([(x0,y1,0),(x1,y1,0),(x1,y1,cz(y1)+.05),(x0,y1,cz(y1)+.05)][::1],'k_wal',[(p[0]/1.55,p[1]/1.55+.30) for p in((x0,0),(x1,0),(x1,1.15),(x0,1.15))])
# stena s dverami: dvere ox-1.10..ox-.50, výška 1.52
W0=lambda a,b,c,d:F1([(b,y0,c),(a,y0,c),(a,y0,d),(b,y0,d)],'k_wal',[(p/1.55+.31,q/1.55+.02) for p,q in((b,c),(a,c),(a,d),(b,d))])
W0(x0,ox-1.10,0,2.45);W0(ox-.50,x1,0,2.45);W0(ox-1.10,ox-.50,1.52,2.45)
for a,b,c,d in((ox-1.175,ox-1.10,0,1.585),(ox-.50,ox-.425,0,1.585)):dos((a,y0-.002,c),Z_,X_,Y_,0,'k_bdk',b-a,d-c,.03)
dos((ox-1.175,y0,1.515),X_,Z_,Y_,0,'k_bdk',.075,.75,.034)
x=ox-1.095
for i,w in enumerate((.118,.105,.128,.110,.129)):dos((x,y0-.032,.022),Z_,X_,Y_,0,'k_bdr',w-.004,1.49,.022);x+=w
for z in(.20,1.21):
    dos((ox-1.085,y0-.012,z),X_,Z_,Y_,0,'k_bdr',.095,.57,.022)
    for i in range(5):
        for q in(.025,.07):nail((ox-1.045+i*.122,y0+.0105,z+q),Y_,.005)
a=Vector((ox-1.03,0,.30));b=Vector((ox-.58,0,1.20));d=(b-a);L=d.length;d.normalize();w=d.cross(Y_);dos((a.x-w.x*.045,y0-.0135,a.z-w.z*.045),d,w,Y_,0,'k_bdr',.09,L,.021,bot=lambda u:-.02,top=lambda u:L+.02)
for z in(.245,1.255): # pásové pánty (vľavo z pohľadu zvnútra = pri skrini nie, na strane x1)
    bx((ox-.52,y0+.0105,z-.016),(ox-.86,y0+.0135,z+.016),'k_irn');la([(0,0),(.022,0),(.022,.003),(0,.003)],'k_irn',(ox-.87,y0+.0105,z),14,Matrix.Rotation(-math.pi/2,3,'X'));cy((ox-.508,y0+.016,z-.035),(ox-.508,y0+.016,z+.035),.0075,'k_irn',8)
    for q in(.07,.17,.27):nail((ox-.52-q,y0+.0135,z),Y_,.005)
bx((ox-1.075,y0-.010,.70),(ox-1.005,y0-.004,.86),'k_irn',.002);cy((ox-1.04,y0-.005,.80),(ox-1.04,y0+.05,.80),.008,'k_brs',10);la([(0,0),(.018,.002),(.026,.012),(.024,.026),(.012,.034),(0,.035)],'k_brs',(ox-1.04,y0+.03,.80),16,Matrix.Rotation(-math.pi/2,3,'X'));cy((ox-1.04,y0-.004,.74),(ox-1.04,y0-.002,.74),.006,'k_blk1',8)
F1([(ox-.51,y0-.02,.001),(ox-1.09,y0-.02,.001),(ox-1.09,y0-.02,.021),(ox-.51,y0-.02,.021)],'k_gap') # svetlo popod dvere
F1([(ox-1.10,y0-.034,0),(ox-1.10,y0+.0,0),(ox-1.10,y0+.0,1.52),(ox-1.10,y0-.034,1.52)][::-1],'k_blk1')
# ================= schody zospodu: bočnice, stupnice, podstupnice, klinky
n=9;sl=1.32/(y1-y0)
for i in range(n):
    a=y0+(y1-y0)*i/n;b=y0+(y1-y0)*(i+1)/n;h=cz((a+b)/2);hn=cz((a+b)/2+(b-a))
    d1=(b-a)/2;dos((x0,b+.012,h),X_,-Y_,-Z_,0,'k_brd',d1+.012,x1-x0,.004,n=8);dos((x0,b-d1,h),X_,-Y_,-Z_,0,'k_bdk' if i%2 else 'k_brd',d1+.004,x1-x0,.004,n=8)
    dos((x0,b,hn-.03),X_,Z_,-Y_,0,'k_bdk',h-hn+.03,x1-x0,.004,n=6)
    for x in(x0+.10,x1-.10,(x0+x1)/2):nail((x,b-.001,h-.05),-Y_)
    for x in(x0+.055,x1-.055,ox-1.22): # klinky
        p=[(b-.002,h-.005),(b-.07,h-.005),(b-.002,h-.075)];mb=Mb('k_brd')
        for s_,q in((-1,x-.022),(1,x+.022)):
            ps=[(q,*k) for k in p];nm=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));mb.add(ps if nm.x*s_>0 else ps[::-1])
        ps=[(x-.022,*p[1]),(x-.022,*p[2]),(x+.022,*p[2]),(x+.022,*p[1])];nm=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));mb.add(ps if nm.z<0 else ps[::-1]);mb.end()
dv=Vector((0,y1-y0,-1.32)).normalized();up=Vector((0,1.32,y1-y0)).normalized()
for x,sg in((x0,1),(x1,-1)):dos((x,y0,cz(y0)-.155),dv,up,X_*sg,0,'k_bdk',.17,Vector((0,y1-y0,1.32)).length,.034,n=10)
# ================= posteľ: dve palety, matrac, plachta, vankúš, deka
bx0,bx1,by0,by1=ox-1.99,ox-1.24,-.28,1.70
for z in(0,.107):
    for y in(by0+.03,by0+.93,by1-.12):
        dos((bx0,y,z+.068),X_,Y_,Z_,0,'k_brd',.095,bx1-bx0,.018)if 0 else None
        for x in(bx0+.0,(bx0+bx1)/2-.045,bx1-.09):bx((x,y,z+.0),(x+.09,y+.09,z+.082),'k_brd',.003)
    for i in range(4):
        x=bx1-.0-.175*i if i<3 else bx0+.10;dos((x,by0,z+.080),Y_,-X_,Z_,0,R.choice(('k_brd','k_bdk')),.10,by1-by0,.020)
    dos((bx1,by0,z+.004),Y_,Z_,X_,0,'k_bdk',.075,by1-by0,.010)
    dos((bx1,by0,z+.005),-X_,Z_,-Y_,0,'k_brd',.075,bx1-bx0,.012)
mz0,mz1=.213,.343
def ram(a,k=.10): # plynulé zaoblenie k okraju 0..1
    d=min(a,1-a)/k;return 1 if d>=1 else math.sqrt(max(0,1-(1-d)**2))
def kus(m,xa,xb,ya,yb,za,zb,nu,nv,hf,rx,ry,sc,bul=.0,rot=0): # čalúnený kus: vrch s funkciou výšky, boky vyduté
    cx,cy_=(xa+xb)/2,(ya+yb)/2
    def T(x,y,z):
        if rot:c,s_=math.cos(rot),math.sin(rot);x,y=cx+(x-cx)*c-(y-cy_)*s_,cy_+(x-cx)*s_+(y-cy_)*c
        return (x,y,z)
    def f(sd):
        def g(u,v):
            x=xa+(xb-xa)*u;y=ya+(yb-ya)*v;e=min(ram(u,rx/(xb-xa)),ram(v,ry/(yb-ya)));e=ram(u,rx/(xb-xa))*ram(v,ry/(yb-ya));zm=(za+zb)/2
            z=zm+sd*(zb-zm if sd>0 else zm-za)*e+(hf(x,y)*min(1,e*1.4) if sd>0 else 0);return T(x,y,z),(x/sc,y/sc)
        return g
    grid(f(1),nu,nv,m);b=grid(lambda u,v:f(-1)(v,u),nv,nu,m)
bt=[(x,y) for x in(bx0+.14,bx0+.375,bx0+.61) for y in(-.02,.36,.74,1.12,1.50)]
kus('k_mat',bx0-.005,bx1+.012,by0,by1,mz0,mz1-.006,34,80,lambda x,y:-.016*sum(math.exp(-((x-a)**2+(y-b)**2)/.0022) for a,b in bt)-.012*math.exp(-((x-bx0-.38)**2/.05+(y-.5)**2/.35))+.003*nn(x,y,0,9),.045,.045,.72)
for z in(mz0+.012,mz1-.026):tb([(bx1+.008,by0+.03,z),(bx1+.008,by1-.03,z)],.0045,'k_c2',6);tb([(bx0+.03,by0+.001,z),(bx1-.025,by0+.001,z)],.0045,'k_c2',6)
# pokrčená plachta cez hornú časť, stiahnutá nakrivo
def pl(u,v):
    x=bx0+.005+(bx1+.028-bx0)*u;y=.30+.10*math.sin(u*3+.4)+(by1-.005-.30)*v;w=.0065*math.sin((x*13+y*31)+3*nn(x,y,1,5))*(.4+abs(nn(x,y,3,3)))+.0095*max(0,nn(x*1.4,y*3.2,5,4))+.012*math.exp(-(v/.05)**2)*abs(math.sin(x*22+1))
    z=mz1+.005+w-.012*math.exp(-((x-bx0-.38)**2/.05+(y-.5)**2/.35));d=x-(bx1-.028)
    if d>0:z=mz1+.005-min(d,.028)**2*18-max(0,d-.02)*2.6+w*.5;x=bx1-.028+min(d,.036)+.006*math.sin(y*26+2*nn(y,0,0,4))*(d/.05)
    return (x,y,z),(x/.7+.004*w,y/.7)
grid(pl,40,72,'k_sht')
# cíp plachty visí cez okraj
def cip(u,v):
    y=.62+(1.52-.62)*u;H=(.055+.075*math.sin(u*3.1)**2+.02*nn(u*4,0,2));z=mz1-.030-H*v;x=bx1+.022+.010*math.sin(u*34+2.2*nn(u*3,0,0))*v+.004*v;return (x,y,z),(y/.7,(z+v*.02)/.7)
grid(lambda u,v:cip(1-u,v),60,8,'k_sht')
kus('k_pil',ox-1.95,ox-1.31,1.255,1.675,.322,.462,34,26,lambda x,y:-.034*math.exp(-((x-ox+1.62)**2/.022+(y-1.45)**2/.010))+.008*nn(x,y,2,14)*1.+.006*math.sin(x*48+8*nn(x,y,0,4))*math.exp(-((y-1.30)/.06)**2),.22,.17,.6,rot=.07)
# deka zhrnutá k nohám, prepadnutá cez kraj
def dk(u,v):
    x=bx0+.01+(bx1+.17-bx0-.01)*u;y=by0-.012+(.40+.09*math.sin(u*2.6+.5)+.05*nn(u*3,0,4))*v
    f=.020+.024*(.5+.5*math.sin(y*46+2.6*math.sin(x*5)+2.5*nn(x,y,1,3)))+.022*max(0,nn(x*1.3,y*2.2,7,4));f*=.35+.65*min(1,v*5)*min(1,(1-v)*6);z=mz1-.002+f;ov=x-(bx1+.004)
    if ov>0:
        q=min(1,ov/.03);z=mz1+f*(1-q*.6)-ov*1.02;x=bx1+.004+.030*math.sin(q*1.57)+.010*math.sin(y*30+3*nn(y,0,0,3))*min(1,ov*8)
    if v<.05:z-=(.05-v)*1.6*.4
    return (x,y,z),(u*.93/.36,(v*.55)/.36)
o=grid(dk,60,64,'k_blk')
# ================= skriňa (krídla sa v hre vyrezávajú podľa súradníc)
def panel(a,b,m,L=2,bev=.002):return bx(a,b,m,bev,L=L)
XS=ox-1.50
panel((ox-2.0,-1.06,0),(XS-.02,-1.04,1.98),'k_bdr');panel((ox-2.0,-.52,0),(XS-.02,-.50,1.98),'k_bdr');panel((ox-2.0,-1.04,1.955),(XS-.02,-.52,1.98),'k_bdr',0);panel((ox-2.0,-1.04,.045),(XS-.02,-.52,.06),'k_bdr',0);panel((ox-2.0,-1.04,.06),(ox-1.985,-.52,1.955),'k_bdk');panel((ox-2.01,-1.07,1.98),(XS-.012,-.49,2.0),'k_bdr',0)
panel((XS-.02,-1.06,0),(XS-.0125,-.50,.06),'k_bdr',1,0);panel((XS-.02,-1.06,1.945),(XS-.0125,-.50,1.98),'k_bdr',1,0);panel((XS-.02,-1.06,.06),(XS-.0125,-1.04,1.945),'k_bdr',2,0);panel((XS-.02,-.52,.06),(XS-.0125,-.50,1.945),'k_bdr',2,0)
panel((ox-1.985,-1.04,.30),(XS-.022,-.52,.315),'k_bdr',0) if 0 else None
def kr(a,b): # krídlo: tri dosky + dve lišty
    w=(b-a)/2;xs=XS-.005
    for i in range(2):dos((xs-.0,a+i*w,.062),Z_,Y_,X_,0,'k_bdr',w-.0025,1.876,.015,n=5)
    for z in(.16,1.02,1.76):dos((XS+.0095,a+.012,z),Y_,Z_,X_,0,'k_bdr',.075,b-a-.024,.012,n=3)
def krs(a,b): # rovné, aby presne sadli
    w=(b-a)/2
    for i in range(2):bx((XS-.005,a+i*w+.0008,.062),(XS+.010,a+(i+1)*w-.0008,1.938),'k_bdr',.0015,L=2)
    for z in(.16,1.02,1.76):bx((XS+.0105,a+.014,z),(XS+.021,b-.014,z+.075),'k_bdr',.0015,L=1)
krs(-1.040,-.785);krs(-.773,-.518)
for y in(-.812,-.746):cy((XS+.012,y,.95),(XS+.022,y,.95),.006,'k_irn',8);la([(0,0),(.007,0),(.007,.004),(.014,.010),(.014,.015),(0,.019)],'k_wht' if y<-.78 else 'k_brs',(XS+.0195,y,.95),12,Matrix.Rotation(math.pi/2,3,'Y'))
cy((ox-1.74,-1.04,1.72),(ox-1.74,-.52,1.72),.011,'k_met',10)
def sat(y,m,ls=.30,L=.56,w=.185,sh=1.0): # kus oblečenia na vešiaku
    xc=ox-1.745;z0=1.665;ph=U(0,6)
    tb([(xc,y,z0-.005),(xc,y,z0+.03),(xc+.012,y,z0+.05),(xc+.016,y,z0+.068),(xc,y,z0+.079),(xc-.014,y,z0+.07)],.0022,'k_irn',5);tb([(xc-w*.92,y,z0-.075),(xc,y,z0-.004),(xc+w*.92,y,z0-.075)],.008,'k_brd',6)
    def f(u,v):
        a=u*2*math.pi;t=v;d=min(1,t/.16);hw=.055+(w-.055)*math.sin(d*1.57)**.9+.012*t;th=.016+.020*d+.010*t;fo=1+.38*t*math.sin(a*5+ph)+.18*t*math.sin(a*9+1.7*ph)
        px=xc+hw*math.copysign(abs(math.cos(a))**.8,math.cos(a));py=y+th*math.sin(a)*fo;z=z0-.002-L*t-.07*(abs(math.cos(a))**1.4)*d*(1-t*.7)+.008*math.sin(a*3+ph)*t;return (px,py,z),(u*hw*4/.4,z/.4)
    grid(f,44,26,m)
    for sg in(-1,1):
        def g(u,v):
            a=u*2*math.pi;r=.052-.018*v+.004*math.sin(v*21+ph);cxx=xc+sg*(w*.90+.040*math.sin(min(1,v*2)*1.57));z=z0-.095-ls*v*1.25+r*.6*math.cos(a)*(1-min(1,v*4));return (cxx+r*.72*math.cos(a)*sg,y+r*.50*math.sin(a)*(1+.2*math.sin(v*17+a)),z),(u*.3/.4,z/.4)
        grid(g,14,12,m) if sg>0 else grid(lambda u,v:g(1-u,v),14,12,m)
for i,(m,l) in enumerate((('k_c5',.42),('k_c1',.16),('k_c2',.40),('k_c3',.15),('k_c4',.38))):sat(-.965+i*.093,m,l,.50+.05*(i%2))
# ================= debnička, polička, drobnosti
cx0,cx1,cy0,cy1=ox-1.16,ox-.86,1.24,1.54
for x in(cx0,cx1-.022):
    for y in(cy0,cy1-.022):bx((x,y,0),(x+.022,y+.022,.42),'k_brd',.001,L=2)
for i,z in enumerate((.012,.118,.224,.33)):
    h=.082
    bx((cx0,cy1,z),(cx1,cy1+.009,z+h),'k_brd',.001,L=0);bx((cx0-.009,cy0,z),(cx0,cy1,z+h),'k_brd',.001,L=1);bx((cx1,cy0,z),(cx1+.009,cy1,z+h),'k_brd',.001,L=1)
    if i in(0,3):bx((cx0,cy0-.009,z),(cx1,cy0,z+h),'k_brd',.001,L=0)
bx((cx0,cy0,.205),(cx1,cy1,.215),'k_bdk',0,L=0)
for i in range(3):bx((cx0-.012,cy0-.014+i*.112,.42),(cx1+.012,cy0-.014+i*.112+.108,.444),'k_brd',.002,L=0)
AT={'rak':(0,0,360,512),'hv':(360,0,300,400),'plan':(660,0,364,260),'kal':(660,260,364,300),'mag':(360,400,300,400),'zoz':(0,512,360,288),'cia':(660,560,364,240),'kom':(0,800,512,224),'pas':(512,800,512,224)}
def uvA(n):x,y,w,h=AT[n];return((x+2)/1024,1-(y+h-2)/1024,(x+w-2)/1024,1-(y+2)/1024)
def comic(z,k,x,y,yaw,w=.17,d=.24,t=.006,top='mag'): # zošit naležato
    u=uvA(top);v=1-(800+k*16+8)/1024;c,s_=math.cos(yaw),math.sin(yaw);T=lambda a,b,q:(x+a*c-b*s_,y+a*s_+b*c,z+q);w,d=w/2,d/2;F1([T(-w,-d,t),T(w,-d,t),T(w,d,t),T(-w,d,t)],'k_pap',[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])])
    for p,q in(((-w,-d),(w,-d)),((w,-d),(w,d)),((w,d),(-w,d)),((-w,d),(-w,-d))):F1([T(*p,0),T(*q,0),T(*q,t),T(*p,t)],'k_pap',[(.01,v),(.48,v),(.48,v+.006),(.01,v+.006)])
for i in range(7):comic(.215+i*.0062,i,cx0+.14+U(-.012,.012),cy0+.14+U(-.01,.01),U(-.09,.09))
# papiere na doskách (ľavá stena) + lepiaca páska
def pap(n,y,z,w,h,rot=0,curl=.012,x=x0+.0205):
    u=uvA(n);c,s_=math.cos(rot),math.sin(rot)
    def f(a,b):
        p,q=(a-.5)*w,(b-.5)*h;k=curl*(max(0,abs(a-.5)*2-.55)*max(0,.5-b)*2.2+(.5-b)*.25*max(0,.5-b))+.0012;return (x+k,y+(p*c-q*s_),z+p*s_+q*c),(u[0]+(u[2]-u[0])*a,u[1]+(u[3]-u[1])*b)
    grid(f,10,10,'k_pap');t=uvA('pas')
    for a in((-.5,.5),(.5,.5)) if n!='kal' else((0,.5),):
        p,q=a[0]*w*.93,a[1]*h*.97;Y,Z=y+(p*c-q*s_),z+p*s_+q*c;r=rot-a[0]*1.3+U(-.2,.2);cc,ss=math.cos(r)*.028,math.sin(r)*.028;c2,s2=-math.sin(r)*.009,math.cos(r)*.009;k0=U(.05,.4)
        ps=[(x+.0032,Y+cc+c2*i,Z+ss+s2*i) for i in(-1,1)]+[(x+.0032,Y-cc+c2*i,Z-ss+s2*i) for i in(1,-1)];nm=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));F1(ps if nm.x>0 else ps[::-1],'k_pap',[(t[0]+k0,t[1]+.05),(t[0]+k0,t[1]+.08),(t[0]+k0+.06,t[1]+.08),(t[0]+k0+.06,t[1]+.05)])
pap('rak',.80,.86,.255,.362,.03);pap('hv',.47,.98,.225,.30,-.05);pap('plan',.13,.80,.27,.193,.04);pap('kal',.10,1.17,.25,.206,-.02,.006);pap('zoz',1.12,.80,.19,.152,-.06);pap('mag',-.17,1.05,.16,.213,.07)
# čiarky vyryté do dosky pri vankúši
u=uvA('cia');F1([(x0+.0135,1.44,.56),(x0+.0135,1.24,.56),(x0+.0135,1.24,.692),(x0+.0135,1.44,.692)][::-1],'k_pap',[(u[2],u[1]),(u[0],u[1]),(u[0],u[3]),(u[2],u[3])][::-1]) if 0 else None
# polička na zadnej stene: plechovky, raketa z rúrky, pohár
sz=.60;dos((ox-1.02,y1,sz),X_,-Y_,Z_,0,'k_brd',.135,.54,.018)
for x in(ox-.96,ox-.56):tb([(x,y1-.003,sz-.10),(x,y1-.003,sz-.002),(x,y1-.115,sz-.002)],.005,'k_irn',6);tb([(x,y1-.003,sz-.095),(x,y1-.10,sz-.004)],.004,'k_irn',6)
def plech(x,y,z,r,h,m,rim='k_met'):la([(0,.002),(r,.002),(r+.001,.004),(r,.008),(r,h-.006),(r+.001,h-.003),(r-.001,h),(r-.003,h-.002),(r-.003,.01),(0,.01)],rim,(x,y,z),24);la([(r+.0007,.012),(r+.0007,h-.012)],m,(x,y,z),24)
plech(ox-.945,y1-.07,sz+.018,.036,.10,'k_red');plech(ox-.86,y1-.055,sz+.018,.033,.085,'k_grn')
for i,(a,b,m,l) in enumerate(((.012,.004,'k_red',.17),(-.01,.008,'k_brd',.16),(0,-.012,'k_grn',.18),(.004,.012,'k_blk1',.15))):p=(ox-.945+a,y1-.07+b,sz+.03);cy(p,(p[0]+a*2.0,p[1]+b*2.0,p[2]+l-.02),.0034,m,6);cy((p[0]+a*2.0,p[1]+b*2.0,p[2]+l-.02),(p[0]+a*2.2,p[1]+b*2.2,p[2]+l),.0034,'k_brd',6,.0006)
rx,ry,rz=ox-.655,y1-.072,sz+.018 # papierová raketa
la([(.026,.035),(.027,.036),(.027,.27),(.026,.271)],'k_crd',(rx,ry,rz),20);la([(.0275,.271),(.0275,.274),(.022,.31),(.012,.342),(.004,.356),(0,.358)],'k_red',(rx,ry,rz),20);la([(.0276,.09),(.0276,.105)],'k_red',(rx,ry,rz),20);la([(.0276,.235),(.0276,.243)],'k_wht',(rx,ry,rz),20);la([(0,.03),(.02,.03),(.024,.012),(.021,.012),(.017,.03)],'k_blk1',(rx,ry,rz),14)
la([(0,0),(.011,0),(.011,.003),(.008,.004),(0,.0035)],'k_wht',(rx-.004,ry-.0268,rz+.20),14,Matrix.Rotation(math.pi/2,3,'X'))
for k in range(4):
    a=.5+k*math.pi/2;c,s_=math.cos(a),math.sin(a);p=[(.026,.15),(.026,.045),(.066,.0),(.066,.05)];t=.0012;mb=Mb('k_crd')
    for sg in(-1,1):
        ps=[(rx+r*c-s_*t*sg,ry+r*s_+c*t*sg,rz+z) for r,z in p];nm=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));mb.add(ps if nm.dot(Vector((-s_,c,0)))*sg>0 else ps[::-1])
    for i in range(4):
        q,w=p[i],p[(i+1)%4];ps=[(rx+q[0]*c-s_*t,ry+q[0]*s_+c*t,rz+q[1]),(rx+q[0]*c+s_*t,ry+q[0]*s_-c*t,rz+q[1]),(rx+w[0]*c+s_*t,ry+w[0]*s_-c*t,rz+w[1]),(rx+w[0]*c-s_*t,ry+w[0]*s_+c*t,rz+w[1])];mb.add(ps)
    mb.end()
la([(0,0),(.026,0),(.030,.006),(.030,.062),(.026,.072),(.024,.074),(.024,.08),(.022,.08),(.022,.07),(.027,.06),(.027,.008),(0,.006)],'k_gls',(ox-.77,y1-.06,sz+.018),20);la([(.0255,.076),(.0255,.092),(0,.093)],'k_brs',(ox-.77,y1-.06,sz+.018),20)
# vedro s handrou
bx_,by_=ox-.62,1.52;la([(0,.006),(.098,.006),(.102,0),(.105,0),(.134,.25),(.140,.252),(.140,.258),(.133,.260),(.130,.254),(.101,.016),(0,.014)],'k_met',(bx_,by_,0),36);la([(.121,.14),(.1235,.143),(.1235,.149),(.1215,.152)],'k_met',(bx_,by_,0),36)
tb([(bx_+.139*math.cos(a),by_+.10*math.sin(a)*.2-.06*math.sin(a),.235-.13*math.sin(a)+.02) for a in [math.pi*k/14 for k in range(15)]],.0028,'k_irn',5)
def hd(u,v):
    a=.6+2.1*u;r=.128+.018*math.sin(v*3.14)+.006*math.sin(a*17);z=.262+.012*math.sin(a*11)-(v-.35)*.20 if v>.35 else .262-(.35-v)*.12;r=r-.03*(1-v/.35) if v<.35 else r+.012*(v-.35);return (bx_-r*math.cos(a),by_-r*math.sin(a),z),(u*.5,v*.4)
# rúra pozdĺž omietky a káblik so žiarovkou
rz_=lambda y:cz(y)-.21
tb([(x1-.045,y0+.02,rz_(y0+.02)-.0),(x1-.045,.2,rz_(.2)),(x1-.045,y1-.05,rz_(y1-.05)),(x1-.045,y1-.02,rz_(y1)-.05),(x1-.045,y1-.02,.30),(x1-.045,y1-.02,0)],.021,'k_pip',12)
for y in(-.55,.25,1.05):
    la([(.021,-.012),(.025,-.012),(.025,.012),(.021,.012)],'k_irn',(x1-.045,y,rz_(y)),16,Matrix.Rotation(math.pi/2+math.atan(sl),3,'X'));bx((x1-.03,y-.012,rz_(y)-.006),(x1,y+.012,rz_(y)+.006),'k_irn')
bxl,byl=ox-1.0,.15;h=cz(byl)-.025
tb([(x1-.004,y0+.12,.0+1.18),(x1-.004,y0+.12,cz(y0+.12)-.24),(x1-.02,y0+.16,cz(y0+.16)-.05)],.0035,'k_blk1',6);bx((x1-.022,y0+.085,1.10),(x1,y0+.155,1.19),'k_wht',.004);cy((x1-.022,y0+.12,1.145),(x1-.034,y0+.12,1.150),.006,'k_blk1',8)
tb([(x1-.02,y0+.16,cz(y0+.16)-.045),(x1-.18,-.55,cz(-.55)-.06),(ox-.80,-.12,cz(-.12)-.055),(bxl+.02,byl-.02,h-.012),(bxl,byl,h-.03),(bxl,byl,1.60)],.0038,'k_blk1',6);la([(0,0),(.03,0),(.032,-.012),(.012,-.028),(0,-.028)],'k_brs',(bxl,byl,h+.004),16)
la([(0,.052),(.012,.05),(.016,.043),(.018,.03),(.018,.0),(.021,-.004),(.021,-.010),(0,-.010)],'k_brs',(bxl,byl,1.565),18);GG='G';la([(.0135,-.010),(.0135,-.018),(.017,-.03),(.027,-.048),(.0305,-.064),(.028,-.08),(.018,-.092),(0,-.097)],'k_glw',(bxl,byl,1.567),24);GG='K'
tb([(bxl+.019,byl,1.572),(bxl+.021,byl,1.50),(bxl+.021,byl,1.36)],.0011,'k_wht',4);la([(0,0),(.005,.002),(.006,.010),(.003,.018),(0,.019)],'k_brs',(bxl+.021,byl,1.345),10)
# kufor pod posteľou a topánky, prach
dos((ox-1.245,.18,.0),Y_,Z_,X_,0,'k_bdk',.01,.1,.004) if 0 else None
# ================= pavučiny
GG='W';mt('k_web',(1,1,1),1.,tex='k_web.webp',dbl=True);_T=MAT['k_web'][0].node_tree;_T.links.new([k for k in _T.nodes if k.type=='TEX_IMAGE'][0].outputs[1],_T.nodes['Principled BSDF'].inputs['Alpha'])
def web(p,a,b):p,a,b=map(Vector,(p,a,b));quad([tuple(p),tuple(p+a),tuple(p+a+b),tuple(p+b)],'k_web','W',uv=((0,1),(1,1),(1,0),(0,0)))
web((x0+.03,y1-.02,cz(y1)-.01),(0,-.34,.10),(.30,0,-.0)) if 0 else None
web((x0+.036,y1-.004,1.07),(.42,-.03,.0),(0,-.10,-.36));web((x1-.036,y0+.004,2.24),(-.36,.05,0),(0,.14,-.40));web((x1-.004,.62,1.60),(-.05,-.34,.1),(-.02,.0,-.30)) if 0 else None;web((x0+.035,-.50,1.985),(.22,.05,.02),(0,.32,.13))
# ================= spojenie + svetelná mapa
hr=open('/home/claude/g/home5.py').read()
LL={g:[o for o in OB if o['g']==g] for g in 'KWG'}
for g,n in(('K','cupn'),('W','cupw'),('G','cupg')):
    L=LL[g];bpy.ops.object.select_all(action='DESELECT')
    for o in L:
        o.select_set(True)
        for l in o.data.uv_layers:l.name='UVMap'
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();L[0].name=n;L[0].data.name=n
o=bpy.data.objects['cupn'];me=o.data;print('TRI',sum(len(p.vertices)-2 for p in me.polygons),len(bpy.data.objects['cupw'].data.polygons))
if 'nolm' not in sys.argv:
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.001,area_weight=0,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=.0012);bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/komora.blend');print('OK')
