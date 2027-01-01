# pivničná dielňa 'lab' (kapitola 13, spomienka spred 10 rokov): 6.2 x 5.4 m, postieľka vpredu vľavo, stoly vzadu, schody vpravo
import os
_h=open('/home/claude/g/hosn.py').read();exec(_h[:_h.index("# ---------------- obal")]);R=random.Random(13);U=R.uniform
exec(_h[_h.index("def bear("):_h.index("mt('hs_bear'")]);mt('hs_bear',s('7a5232'),.95)
_p=open('/home/claude/g/paw.py').read();exec(_p[_p.index("def shelf("):_p.index("def tv(")]);exec(_p[_p.index("def box_("):_p.index("def clockm(")])
MM('lb_brk','brick',(1.5,1.5),c='b8a698',r=.95);MM('lb_con','concr',(2.,2.),r=.95);MM('lb_cei','concr',(2.6,2.6),c='9a958c',r=.95)
for n,c,r in(('lb_blu','2f9fe0',.08),('lb_bag','cfe2ec',.18),('lb_wht','e6e2d6',.45),('lb_mat','c9b48a',.9),('lb_pla','dfe6e4',.25),('lb_bar','2f5f8a',.45),('lb_day','ffffff',.9),('lb_new','d6cdb4',.95),('lb_tnt','7a7f82',.35)):mt(n,s(c),r)
X0,X1,Y1,H=-3.1,3.1,5.4,2.45;SX0=2.05;N=12;RZ=.2;RD=.28;SY=1.70;T=H+2.2
hq(X0,X1,0,Y1,0,'lb_con')
YH=2.75
F1([(X0,0,H),(X0,Y1,H),(SX0,Y1,H),(SX0,0,H)],'lb_cei');F1([(SX0,0,H),(SX0,YH,H),(X1,YH,H),(X1,0,H)],'lb_cei')
def W_(ax,p,sg,a,b,z0,z1,ops=(),m='lb_brk'):wall(ax,p,a,b,z0,z1,m,sg,ops)
W_('x',0,1,X0,X1,0,H);W_('x',Y1,-1,X0,X1,0,H);W_('y',X0,1,0,Y1,0,H,[(3.0,4.1,1.55,2.15)]);W_('y',X1,-1,0,Y1,0,H)
W_('y',X1,-1,YH-.2,Y1,H,T);W_('y',SX0,1,YH-.2,Y1,H,T);W_('x',YH,1,SX0,X1,H,T);DO=(SX0+.10,X1-.10,2.4,4.35);W_('x',Y1,-1,SX0,X1,H,T,[DO]);F1([(SX0,YH,T),(SX0,Y1,T),(X1,Y1,T),(X1,YH,T)],'lb_cei')
F1([(SX0,YH,H),(SX0,Y1,H),(SX0,Y1,H+.12),(SX0,YH,H+.12)],'lb_cei')
# svetlo za dverami hore
F1([(DO[0]-.3,Y1+.5,2.3),(DO[1]+.3,Y1+.5,2.3),(DO[1]+.3,Y1+.5,4.5),(DO[0]-.3,Y1+.5,4.5)],'lb_day')
hq(DO[0],DO[1],Y1,Y1+.5,2.4,'tr_oak' if 'tr_oak' in MAT else 'lv_wal')
for x in(DO[0],DO[1]):bx((x-.05,Y1-.03,2.4),(x+.05,Y1+.1,4.38),'lb_wht',.006)
bx((DO[0]-.05,Y1-.03,4.33),(DO[1]+.05,Y1+.1,4.43),'lb_wht',.006)
# schody
for i in range(N):
    y=SY+i*RD;z=(i+1)*RZ
    bx((SX0+.06,y-.03,z-.045),(X1-.02,y+RD+.01,z),'lv_wal',.006,L=0);bx((SX0+.08,y+RD-.02,z-RZ),(X1-.03,y+RD,z-.04),'lv_wak',.003,L=0) if i<N-1 else None
bx((SX0+.06,SY+N*RD-.03,2.355),(X1-.02,Y1+.02,2.4),'lv_wal',.004,L=0)
for x in(SX0+.03,X1-.03):
    mb=Mb('lv_wak')
    pol(mb,[(x,SY-.05,0),(x,SY+N*RD,2.4),(x,SY+N*RD,2.1),(x,SY+.30,0)],None,(-1 if x<2.5 else 1,0,0));pol(mb,[(x+.03,SY-.05,0),(x+.03,SY+N*RD,2.4),(x+.03,SY+N*RD,2.1),(x+.03,SY+.30,0)],None,(1,0,0)) if x<2.5 else None;mb.end()
for y,z in((SY+.02,0),(SY+4*RD,4*RZ),(SY+8*RD,8*RZ)):bx((SX0+.01,y,z),(SX0+.06,y+.05,z+.95),'lv_wal',.004,L=2) if z+.95<2.6 else None
tb([(SX0+.035,SY+.04,.95),(SX0+.035,SY+4.1*RD,.95+4.05*RZ)],.022,'lv_wal',8)
# okienko zalepené novinami
bx((X0-.05,2.95,1.5),(X0+.03,4.15,1.56),'lb_wht',.005);bx((X0-.05,2.95,2.14),(X0+.03,4.15,2.2),'lb_wht',.005)
for i in range(5):y=2.98+i*.225;F1([(X0+.006+.002*i,y,1.55+U(-.02,.02)),(X0+.006+.002*i,y+.26,1.55+U(-.02,.02)),(X0+.006+.002*i,y+.26,2.16),(X0+.006+.002*i,y,2.16)],'lb_new')
# ---- postieľka
cx,cy0=-2.25,1.25;w,d=.66,1.22
def rail(p,q,z0,z1,n):
    P,Q=V(p),V(q)
    for z in(z0,z1):tb([tuple(P)+(z,) if 0 else (P.x,P.y,z),(Q.x,Q.y,z)],.021,'lb_wht',8)
    for i in range(n+1):a=P.lerp(Q,i/n);cy((a.x,a.y,z0),(a.x,a.y,z1),.0095 if 0<i<n else .024,'lb_wht',8)
C4_=[(cx-w/2,cy0-d/2,0),(cx+w/2,cy0-d/2,0),(cx+w/2,cy0+d/2,0),(cx-w/2,cy0+d/2,0)]
rail(C4_[0],C4_[1],.30,.95,7);rail(C4_[2],C4_[3],.30,.95,7);rail(C4_[3],C4_[0],.30,.95,13);rail(C4_[1],C4_[2],.30,.72,13)
for p in C4_:cy((p[0],p[1],0),(p[0],p[1],.98),.024,'lb_wht',10);la([(0,0),(.03,.01),(.03,.035),(0,.05)],'lb_wht',(p[0],p[1],.975),12)
bx((cx-w/2+.03,cy0-d/2+.03,.30),(cx+w/2-.03,cy0+d/2-.03,.42),'hs_lin',.03);cloth(lambda u,v:((cx-.27+.50*u,cy0+.05+.45*v+.02*math.sin(u*9),.435+.02*math.sin(u*13+v*9)+.015*math.sin(v*21)),(u*1.5,v*1.5)),'hs_blu' if 0 else 'hs_cur',26,22)
bear(cx-.12,cy0+.42,.43,.8)
# ---- hračky na zemi
la([(.11*math.sin(t),-.11*math.cos(t)) for t in np.linspace(.001,math.pi-.001,18)],'ch_ext',(-1.35,.75,.11),24)
for i,(x,y,m) in enumerate(((-1.05,1.15,'hs_yel'),(-1.18,1.30,'hs_blu'),(-.95,1.34,'ch_ext'))):bx((x,y,0),(x+.085,y+.085,.085),m,.008)
bx((-1.14,1.22,.085),(-1.055,1.305,.17),'hs_tr',.008)
# ---- kryštály a tácky
def cry(x,y,z,r):la([(0,0),(r,.25*r),(r*.85,.8*r),(.3*r,1.05*r),(0,r)],'lb_blu',(x,y,z),R.choice((5,6)),Matrix.Rotation(U(0,6.3),3,'Z')@Matrix.Rotation(U(-.7,.7),3,'X'))
def tray(x,y,z,w,d,n):
    bx((x-w/2,y-d/2,z),(x+w/2,y+d/2,z+.006),'cf_stl',0)
    for a,b in(((x-w/2,y-d/2),(x+w/2,y-d/2+.008)),((x-w/2,y+d/2-.008),(x+w/2,y+d/2)),((x-w/2,y-d/2),(x-w/2+.008,y+d/2)),((x+w/2-.008,y-d/2),(x+w/2,y+d/2))):bx((a[0],a[1],z),(b[0],b[1],z+.035),'cf_stl',0)
    bx((x-w/2+.015,y-d/2+.015,z+.006),(x+w/2-.015,y+d/2-.015,z+.014),'lb_blu',0)
    for _ in range(n):cry(x+U(-.44,.44)*w,y+U(-.42,.42)*d,z+.012,U(.012,.032))
def bagb(x,y,z,k=1.): # priehľadné vrecko s modrým obsahom
    la([(0,0),(.055*k,.004),(.072*k,.03*k),(.070*k,.085*k),(.05*k,.115*k),(0,.12*k)],'lb_blu',(x,y,z+.002),9,Matrix.Rotation(U(0,6),3,'Z'));la([(.050*k,.115*k),(.018*k,.15*k),(.012*k,.165*k),(.045*k,.20*k),(.035*k,.20*k),(0,.165*k)],'lb_bag',(x,y,z+.002),12)
def table(x0,x1,y0,y1,z=.80,m='cf_stl'):
    bx((x0,y0,z-.035),(x1,y1,z),m,.006,L=0);bx((x0+.06,y0+.06,.22),(x1-.06,y1-.06,.245),m,.004,L=0)
    for x in(x0+.05,x1-.05):
        for y in(y0+.05,y1-.05):cy((x,y,0),(x,y,z-.03),.02,'kt_stl',10)
table(-2.75,1.35,4.55,5.30);table(-1.05,1.05,2.75,3.50)
for i,x in enumerate((-2.35,-1.72,-.35,.28)):tray(x,4.92,.80,.52,.38,46)
# sklenené banky na vzadnom stole
for x,y,r,h,m in((-1.12,4.95,.085,.17,'hs_wat'),(-.88,5.05,.06,.13,'lb_blu'),(.78,4.95,.10,.20,'hs_wat'),(1.08,5.05,.065,.14,'lb_blu')):la([(0,0),(r,.0),(r*1.05,.02),(r*.95,h*.45),(r*.34,h*.85),(r*.32,h*1.25),(r*.42,h*1.3)],m,(x,y,.80),22);la([(0,.004),(r*.96,.006),(r*.9,h*.35),(0,h*.35)],'lb_blu',(x,y,.80),20)
tb([(-1.12,4.95,.80+.22),(-1.10,4.95,1.18),(-.95,5.0,1.22),(-.88,5.05,.99)],.007,'hs_wat',8);tb([(.78,4.95,1.06),(.80,4.97,1.24),(1.0,5.02,1.25),(1.08,5.05,1.0)],.007,'hs_wat',8)
for x in(-1.12,.78):bx((x-.11,4.84,.795),(x+.11,5.06,.80),'kt_blk',0)
# baliaci stôl: tácky, váha, vrecká, lievik
tray(-.62,3.10,.80,.58,.44,64);tray(.66,3.16,.80,.46,.40,40)
bx((-.16,2.98,.80),(.16,3.24,.86),'kt_irn',.012);la([(0,0),(.11,0),(.115,.01),(0,.008)],'cf_stl',(0,3.12,.875),26);cy((0,3.12,.86),(0,3.12,.876),.02,'kt_stl',10);bx((-.07,2.973,.815),(.07,2.981,.85),'kt_grn',0);bagb(0,3.12,.882,.9)
for i in range(9):bagb(-.28+(i%5)*.13+U(-.02,.02),2.86 if i<5 else 3.38,.80,U(.8,1.))
for i in range(6):bagb(-.9+i*.30+U(-.05,.05),3.05+U(-.2,.2),.245,1.25)
# veľké vrecia pod stolom a pri stene
for x,y,k in((-2.3,4.9,1.9),(-1.75,5.0,1.7),(-1.2,4.85,1.9),(1.72,5.05,1.9),(1.62,4.62,1.6)):bagb(x,y,0 if x>1.4 else .245,k)
# police s prepravkami, sudy
Q,b_=shelf('y',X0,1,2.15,2.85,(.10,.62,1.16)) if 0 else (None,None)
for x,y,m in((1.62,.42,'lb_bar'),(1.02,.38,'lb_bar'),(1.35,.92,'lb_tnt')):
    la([(0,0),(.28,0),(.285,.02),(.27,.05),(.27,.28),(.285,.30),(.27,.32),(.27,.55),(.285,.57),(.27,.59),(.27,.82),(.285,.85),(.27,.87),(0,.86)],m,(x,y,0),30)
la([(0,0),(.04,0),(.04,.02),(0,.022)],'kt_stl',(1.62,.55,.865),14)
for i,(x,y,z,w_,h) in enumerate(((-2.75,2.45,0,.44,.36),(-2.78,2.45,.37,.38,.30),(-2.72,2.95,0,.46,.42))):bx((x-w_/2+.02,y-.2,z),(x+w_/2,y+.2,z+h),'kt_brd',.006);bx((x-w_/2+.02,y-.03,z+h-.001),(x+w_/2,y+.03,z+h+.002),'lb_mat',0)
# igelitová plachta na šnúre, drôty, žiarovky
tb([(-2.9,4.35,2.2),(-.2,4.38,2.14),(1.9,4.35,2.2)],.005,'kt_blk',5)
cloth(lambda u,v:((-2.85+1.05*u,4.36+.03*math.sin(u*31)+.015*math.sin(u*11+v*3),2.17-1.5*v),(u,v)),'lb_pla',50,10)
LP=[]
for x,y,z in((-.1,3.05,1.92),(-1.9,1.55,2.05),(-.9,4.75,2.02)):
    tb([(x,y,H),(x+.01,y,z+.12)],.004,'kt_blk',5);cy((x,y,z+.04),(x,y,z+.12),.018,'kt_blk',12);la([(.012,.05),(.026,.02),(.030,-.01),(.020,-.035),(0,-.042)],'kt_glow' if 'kt_glow' in MAT else 'lb_day',(x,y,z),16);LP.append((x,y,z-.06))
# stolička, vedro, ventilátor
chairw(-1.55,3.2,1.5) if 'chairw' in globals() else None
la([(0,0),(.11,0),(.15,.28),(.145,.28),(.108,.01),(0,.008)],'kt_irn',(1.55,3.25,0),22);la([(0,.18),(.13,.18)],'lb_blu',(1.55,3.25,0),22)
__import__('json').dump(dict(lamps=LP),open('/home/claude/g/lab_m.json','w'))
_t=_h[_h.index("# ================= spojiť, svetelná mapa"):].replace("'hosn'","'lab13'").replace('hosn.blend','lab13.blend').replace('lm(O,.0003)','lm(O,.0005)');exec(_t)
