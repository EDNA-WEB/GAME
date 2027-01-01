# záložňa 'paw' (kapitola 12): 9.2 x 6.8 m, vchod y=0 v strede, pult pred y=4.2, predavač za ním
import os
_h=open('/home/claude/g/hosn.py').read();exec(_h[:_h.index("# ---------------- obal")]);R=random.Random(91);U=R.uniform
exec(_h[_h.index("def dlamp("):_h.index("DL=[]")]+"DL=[]");exec(_h[_h.index("def phone("):_h.index("def dlamp(")]);exec(_h[_h.index("def typew("):_h.index("# ---------------- lavice")]);exec(_h[_h.index("def extin("):_h.index("extin(-9.3")]);exec(_h[_h.index("def bear("):_h.index("mt('hs_bear'")]);mt('hs_bear',s('7a5232'),.95)
MM('pw_sgn','pw_sgn',(1,1),r=.6,nr=0,dbl=True);MM('pw_rug','lv_rug',(1,1),r=.95,nr=0) if os.path.exists('rt/lv_rug.jpg') else None
for n,c,r in(('pw_gol','b8893a',.28),('pw_cop','8a4a2a',.3),('pw_gui','8a4a1e',.25),('pw_gu2','26140e',.22),('pw_scr','10181a',.08),('pw_fur','3a2a20',.95),('pw_grn','3f5a46',.5),('pw_wht','d8d4c6',.4)):mt(n,s(c),r)
X0,X1,Y1,H=-4.6,4.6,6.8,2.9
hq(X0,X1,0,Y1,0,'lv_floor' if 'lv_floor' in MAT else 'ch_flr')
F1([(X0,0,H),(X0,Y1,H),(X1,Y1,H),(X1,0,H)],'kt_cei');DO=(-.5,.5,0,2.1)
def W3(ax,p,sg,a,b,ops=()):wall(ax,p,a,b,0,H,'kt_pls',sg,ops)
W3('x',0,1,X0,X1,[DO]);W3('x',Y1,-1,X0,X1);W3('y',X0,1,0,Y1);W3('y',X1,-1,0,Y1)
wain('x',0,1,X0,-.6);wain('x',0,1,.6,X1);wain('y',X0,1,0,Y1);wain('y',X1,-1,0,Y1);wain('x',Y1,-1,X0,X1);cas('x',0,(-.5,.5),2.1,1,'lv_wal',.10);rev('x',(-.5,.5),-.16,0,2.1,'lv_wal')
bx((-.49,-.12,.01),(.49,-.07,2.09),'hs_fil',.004);[bx((-.47,-.072,z),(.47,-.060,z+.05),'kt_irn',.003) for z in(.25,1.0,1.8)];bx((-.14,-.07,1.45),(.14,-.055,1.56),'kt_irn',.003);bx((-.5,-.068,1.18),(.5,-.045,1.24),'kt_stl',.005);la([(0,0),(.03,0),(.026,.05),(0,.055)],'kt_brs',(.38,-.06,1.02),14,Matrix.Rotation(-math.pi/2,3,'X'))
for y in(1.7,3.4,5.1):bx((X0,y-.09,H-.20),(X1,y+.09,H),'lv_wal',.012,L=0)
corner('x',0,1,X0,X1,H);corner('x',Y1,-1,X0,X1,H)
# koberec
bx((-1.5,1.0,0),(1.5,3.3,.012),'pw_rug' if 'pw_rug' in MAT else 'ht_c3',.003);[bx((-1.5-.07,1.0+i*.05,.0),(-1.5,1.0+i*.05+.02,.006),'kt_crm',0) for i in range(46)];[bx((1.5,1.0+i*.05,.0),(1.57,1.0+i*.05+.02,.006),'kt_crm',0) for i in range(46)]
# pult s vitrínou a mrežou
a,b,y0,y1=-2.7,2.7,3.95,4.60
bx((a,y0+.03,.0),(b,y1,.34),'lv_wal',.006,L=0);bx((a,y1-.04,.34),(b,y1,.98),'kt_pnt',0);bx((a+.02,y0+.05,.345),(b-.02,y1-.04,.36),'ht_c3',0);bx((a+.02,y0+.08,.66),(b-.02,y1-.05,.672),'glass' if 0 else 'kt_gls',0) if 0 else None
F1([(a,y0+.035,.34),(b,y0+.035,.34),(b,y0+.035,.96),(a,y0+.035,.96)],'glass');bx((a-.04,y0-.02,.96),(b+.04,y1+.05,1.02),'tr_oak',.010,L=0)
for x in np.linspace(a,b-.05,6):bx((x,y0,.34),(x+.05,y0+.06,.97),'lv_wal',.005,L=2)
bx((a,y0,.30),(b,y0+.06,.36),'lv_wal',.006,L=0);bx((a,y0-.008,.0),(b,y0+.03,.10),'lv_wak',.004,L=0)
for i,x in enumerate(np.linspace(a+.30,b-.30,22)): # tovar vo vitríne: hodinky, prstene, nože, mince
    y=y0+.20+.22*(i%2);k=i%7
    if k in(0,4):[la([(.022,0),(.026,.004),(.024,.010),(0,.010)],'pw_gol',(x,y,.362),18),la([(0,.0105),(.020,.0105)],'kt_crm',(x,y,.362),14),bx((x-.009,y-.10,.362),(x+.009,y-.024,.366),'ht_lt1' if 'ht_lt1' in MAT else 'lv_wak',0),bx((x-.009,y+.024,.362),(x+.009,y+.10,.366),'lv_wak',0)]
    elif k==1:bx((x-.05,y-.05,.36),(x+.05,y+.05,.385),'ht_c1',.006);[ring((x+q*.022,y,.387),.010,'pw_gol',.0035,.006) for q in(-1,1)]
    elif k==2:bx((x-.008,y-.12,.364),(x+.008,y-.02,.376),'lv_wak',.003);bx((x-.006,y-.02,.367),(x+.006,y+.12,.371),'cf_stl',.001)
    elif k==3:[la([(0,0),(.016,0),(.016,.003),(0,.003)],'pw_gol' if j%2 else 'cf_stl',(x+.03*math.cos(j*1.2),y+.03*math.sin(j*1.2),.362+.003*(j%3)),12) for j in range(7)]
    elif k==5:bx((x-.05,y-.035,.362),(x+.05,y+.035,.40),'kt_blk',.008);cy((x,y-.035,.382),(x,y-.055,.382),.018,'cf_stl',14)
    else:la([(0,0),(.03,.0),(.034,.02),(.02,.05),(.03,.09),(.025,.09),(0,.05)],'cf_por',(x,y,.362),16)
# mreža nad pultom s okienkom v strede
cy((a,y0+.30,2.15),(b,y0+.30,2.15),.018,'kt_irn',8)
for x in np.linspace(a+.04,b-.04,46):
    if abs(x)<.62:continue
    cy((x,y0+.30,1.02),(x,y0+.30,2.15),.0075,'kt_irn',6)
for z in(1.35,1.75):
    for u,w in((a,-.62),(.62,b)):cy((u,y0+.30,z),(w,y0+.30,z),.009,'kt_irn',6)
for x in(-.62,.62,a+.01,b-.01):bx((x-.022,y0+.278,1.02),(x+.022,y0+.322,2.15),'kt_irn',.004)
[cy((x,y0+.30,2.15),(x,y0+.30,H),.012,'kt_irn',6) for x in(a+.02,-.62,.62,b-.02)]
lab(-.60,.60,2.18,2.50,y0+.285,uv(0,0,1000,266),'pw_sgn',-1);FR_(-.60,.60,2.18,2.50,y0+.30,-1,'lv_wal',.035,.03);bx((-.6,y0+.29,2.18),(.6,y0+.31,2.5),'lv_wal',0)
# na pulte: pokladnica, váha, zvonček, lampa, papiere
x,y,z=-1.55,4.28,1.02;bx((x-.21,y-.05,z),(x+.21,y+.26,z+.12),'kt_irn',.012);mb=Mb('pw_cop')
for q in(-.19,.19):pol(mb,[(x+q,y-.02,z+.12),(x+q,y+.24,z+.12),(x+q,y+.24,z+.40),(x+q,y+.10,z+.40)],None,(1 if q>0 else -1,0,0))
pol(mb,[(x-.19,y-.02,z+.12),(x+.19,y-.02,z+.12),(x+.19,y+.10,z+.40),(x-.19,y+.10,z+.40)],None,(0,-1,.4));pol(mb,[(x-.19,y+.10,z+.40),(x+.19,y+.10,z+.40),(x+.19,y+.24,z+.40),(x-.19,y+.24,z+.40)],None,(0,0,1));pol(mb,[(x-.19,y+.24,z+.12),(x+.19,y+.24,z+.12),(x+.19,y+.24,z+.40),(x-.19,y+.24,z+.40)],None,(0,1,0));mb.end()
for r in range(4):[la([(0,0),(.011,0),(.012,.006),(0,.009)],'kt_crm',(x-.14+k*.04,y-.005+r*.022,z+.165+r*.050),10,Matrix.Rotation(.4*math.pi,3,'X')) for k in range(8)]
bx((x-.13,y+.13,z+.40),(x+.13,y+.20,z+.49),'pw_cop',.010);bx((x-.11,y+.125,z+.415),(x+.11,y+.132,z+.475),'kt_crm',0);tb([(x+.20,y+.10,z+.20),(x+.25,y+.08,z+.20),(x+.25,y+.04,z+.27)],.008,'kt_brs',7)
dlamp(1.75,4.36,1.02);phone(2.25,4.40,1.02);la([(0,0),(.045,0),(.045,.01),(.020,.012),(.046,.018),(.040,.045),(.018,.060),(.004,.064),(.004,.074),(0,.074)],'kt_brs',(.45,4.05,1.02),20)
x,y,z=1.05,4.42,1.02;bx((x-.14,y-.08,z),(x+.14,y+.08,z+.03),'lv_wal',.006);tb([(x,y,z+.03),(x,y,z+.30)],.008,'kt_brs',8);tb([(x-.15,y,z+.27),(x,y,z+.30),(x+.15,y,z+.27)],.006,'kt_brs',7)
for q in(-1,1):[tb([(x+q*.15,y,z+.27),(x+q*.15+.05*math.cos(t),y+.05*math.sin(t),z+.10)],.0015,'kt_brs',4) for t in(0,2.1,4.2)];la([(0,0),(.035,.004),(.058,.018),(.056,.02),(.034,.008),(0,.005)],'kt_brs',(x+q*.15,y,z+.088),18)
for i in range(4):bx((-.95+U(-.01,.01),4.08,1.02+i*.004),(-.74,4.37,1.0235+i*.004),'kt_crm',0)
# ---- veľké regály na bokoch a za pultom
def shelf(ax,p,sg,a,b,zs,d=.42):
    Q=(lambda u,v,z:(u,p+sg*v,z)) if ax=='x' else(lambda u,v,z:(p+sg*v,u,z))
    def b_(u0,v0,z0,u1,v1,z1,m,k=.004,L=None):P,K=Q(u0,v0,z0),Q(u1,v1,z1);bx(tuple(min(i,j) for i,j in zip(P,K)),tuple(max(i,j) for i,j in zip(P,K)),m,k,L=L)
    L=0 if ax=='x' else 1;n=max(1,round((b-a)/1.2))
    for i in range(n+1):
        u=min(max(a+(b-a)*i/n,a+.025),b-.025);b_(u-.025,.02,0,u+.025,.065,2.3,'lv_wal',L=2);b_(u-.025,d-.045,0,u+.025,d,2.3,'lv_wal',L=2)
    for z in zs:b_(a,.015,z,b,d+.01,z+.03,'tr_oak',.005,L)
    return Q,b_
def tv(Q,b_,u,z,w=.5,h=.42,m='lv_wal',on=0):
    b_(u-w/2,.06,z,u+w/2,.40,z+h,m,.022);b_(u-w/2+.035,.395,z+.05,u+w/2-.13,.408,z+h-.04,'pw_scr',.020)
    for j in range(2):c=Q(u+w/2-.065,.405,z+h-.09-j*.09);b_(u+w/2-.083,.40,z+h-.108-j*.09,u+w/2-.047,.425,z+h-.072-j*.09,'kt_crm',.008)
    b_(u+w/2-.10,.400,z+.05,u+w/2-.03,.407,z+h*.45,'kt_dim',0);b_(u-w/2+.05,.10,z-.0,u-w/2+.07,.12,z,'kt_blk',0);[tb([Q(u,.22,z+h),Q(u+q*.14,.22,z+h+.24)],.003,'kt_stl',5) for q in(-1,1)]
def radio(Q,b_,u,z,w=.42,m='lv_wal'):b_(u-w/2,.10,z,u+w/2,.34,z+.25,m,.020);b_(u-w/2+.03,.338,z+.05,u+.03,.346,z+.21,'pw_gol',.004);b_(u-w/2+.04,.344,z+.06,u+.02,.350,z+.20,'kt_dim',.002);b_(u+.06,.338,z+.14,u+w/2-.03,.346,z+.21,'kt_crm',.003);[la([(0,0),(.022,0),(.018,.02),(0,.022)],'pw_gol',Q(u+.09+q*.08,.34,z+.08),14,Matrix.Rotation(math.pi/2,3,'X') if 0 else None) for q in(0,1)] if 0 else None
def box_(Q,b_,u,z,w,h,m='kt_brd'):b_(u-w/2,.05,z,u+w/2,.38,z+h,m,.006)
def clockm(Q,b_,u,z,h=.36):b_(u-.11,.14,z,u+.11,.30,z+h*.75,'lv_wal',.012);b_(u-.13,.12,z,u+.13,.32,z+.03,'lv_wak',.006);b_(u-.08,.298,z+h*.28,u+.08,.306,z+h*.70,'kt_crm',.03);la([(0,0),(.09,.02),(.05,.06),(.012,.09),(.012,.12),(0,.13)],'pw_gol',Q(u,.22,z+h*.75),16)
def vase(Q,u,z,k=1,m='cf_por'):la([(0,0),(.05*k,0),(.085*k,.07*k),(.09*k,.14*k),(.045*k,.24*k),(.04*k,.28*k),(.06*k,.31*k),(.055*k,.31*k),(.035*k,.28*k),(0,.25*k)],m,Q(u,.22,z),22)
def horn(Q,b_,u,z): # gramofón
    b_(u-.19,.04,z,u+.19,.38,z+.15,'lv_wal',.010);la([(0,0),(.15,0),(.15,.012),(0,.014)],'kt_blk',Q(u,.21,z+.15),26);tb([Q(u-.16,.10,z+.15),Q(u-.16,.10,z+.33),Q(u-.05,.12,z+.38)],.012,'pw_gol',8);p=Q(u-.02,.14,z+.38);a_=Q(u+.10,.42,z+.60);d=V(a_)-V(p);M=d.to_track_quat('Z','Y').to_matrix();la([(.018,0),(.03,.10),(.07,.20),(.15,.29),(.22,.33),(.215,.335),(.14,.295),(.06,.20),(.02,.10)],'pw_gol',p,26,M)
Q,b_=shelf('y',X0,1,.9,5.9,(.10,.62,1.16,1.70,2.22))
for u,z,f in((1.3,.65,lambda u,z:tv(Q,b_,u,z)),(1.95,.65,lambda u,z:tv(Q,b_,u,z,.56,.44,'kt_irn')),(2.65,.65,lambda u,z:radio(Q,b_,u,z)),(3.3,.65,lambda u,z:tv(Q,b_,u,z,.48,.40,'lv_wal')),(4.0,.65,lambda u,z:box_(Q,b_,u,z,.5,.3)),(4.7,.65,lambda u,z:radio(Q,b_,u,z,.5,'kt_red')),(5.4,.65,lambda u,z:tv(Q,b_,u,z,.52)),
  (1.25,1.19,lambda u,z:clockm(Q,b_,u,z)),(1.7,1.19,lambda u,z:radio(Q,b_,u,z,.40,'pw_grn')),(2.3,1.19,lambda u,z:horn(Q,b_,u,z)),(2.9,1.19,lambda u,z:clockm(Q,b_,u,z,.44)),(3.3,1.19,lambda u,z:vase(Q,u,z,1.1)),(3.6,1.19,lambda u,z:vase(Q,u,z,.8,'hs_blu')),(4.15,1.19,lambda u,z:tv(Q,b_,u,z,.46,.38)),(4.8,1.19,lambda u,z:radio(Q,b_,u,z)),(5.45,1.19,lambda u,z:clockm(Q,b_,u,z,.40)),
  (1.35,1.73,lambda u,z:box_(Q,b_,u,z,.55,.34)),(2.0,1.73,lambda u,z:vase(Q,u,z,1.2,'pw_cop')),(2.35,1.73,lambda u,z:vase(Q,u,z,.9,'kt_grn')),(3.0,1.73,lambda u,z:tv(Q,b_,u,z,.5,.40,'kt_irn')),(3.7,1.73,lambda u,z:box_(Q,b_,u,z,.5,.28,'ht_c5')),(4.4,1.73,lambda u,z:radio(Q,b_,u,z,.46)),(5.2,1.73,lambda u,z:box_(Q,b_,u,z,.7,.36)),
  (1.4,.13,lambda u,z:box_(Q,b_,u,z,.7,.42)),(2.3,.13,lambda u,z:tv(Q,b_,u,z,.6,.45)),(3.2,.13,lambda u,z:box_(Q,b_,u,z,.6,.38,'ht_c4')),(4.1,.13,lambda u,z:box_(Q,b_,u,z,.8,.40)),(5.2,.13,lambda u,z:tv(Q,b_,u,z,.56,.44)),
  (1.6,2.25,lambda u,z:box_(Q,b_,u,z,.6,.30)),(2.5,2.25,lambda u,z:box_(Q,b_,u,z,.5,.24,'ht_c5')),(3.6,2.25,lambda u,z:vase(Q,u,z,1.2)),(4.6,2.25,lambda u,z:box_(Q,b_,u,z,.8,.28)),(5.5,2.25,lambda u,z:radio(Q,b_,u,z))):f(u,z)
# pravá stena: gitary, obrazy, sane s kabátmi
def guitar(x,y,z,m,sc=1.,sg=-1): # telo zavesené na stene x=konšt., krk hore
    mb=Mb(m);n=44
    def wd_(q): # q 0 dole .. 1 hore
        e=min(1,min(q/.16,(1-q)/.13));e=math.sqrt(max(0,1-(1-e)**2));return (.190-.075*math.exp(-((q-.60)/.16)**2)-.045*max(0,(q-.55)/.45))*e
    def P_(t,d):
        t=t%(2*math.pi);q=t/math.pi if t<=math.pi else 2-t/math.pi;s_=1 if t<=math.pi else -1;q=.5-.5*math.cos(q*math.pi);return (x+sg*d,y+s_*wd_(q)*sc,z+(-.24+.48*q)*sc)
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;pol(mb,[P_(a,.01),P_(b,.01),P_(b,.09*sc),P_(a,.09*sc)],None,(0,1 if a<math.pi else -1,0));pol(mb,[(x+sg*.09*sc,y,z),P_(a,.09*sc),P_(b,.09*sc)],None,(sg,0,0))
    mb.end();MY=Matrix.Rotation(sg*math.pi/2,3,'Y');la([(0,.0),(.042*sc,0),(.042*sc,.002)],'kt_blk',(x+sg*.0905*sc,y,z+.03*sc),22,MY);ring((x+sg*.09*sc,y,z+.03*sc),.043*sc,'kt_crm',.006,.003,M=MY)
    lo=sorted((x+sg*.075*sc,x+sg*.100*sc));bx((lo[0],y-.022*sc,z+.10*sc),(lo[1],y+.022*sc,z+.72*sc),'lv_wak',.004);bx((lo[0],y-.032*sc,z+.72*sc),(lo[1],y+.032*sc,z+.88*sc),m,.006);bx((lo[0],y-.05*sc,z-.115*sc),(lo[1]+0,y+.05*sc,z-.098*sc),'lv_wak',.002)
    [cy((x+sg*.103*sc,y+(j-2.5)*.0065*sc,z-.105*sc),(x+sg*.103*sc,y+(j-2.5)*.0065*sc,z+.80*sc),.0008,'kt_stl',4) for j in range(6)];[cy((x+sg*.088*sc,y+q*.032*sc,z+(.75+.045*j)*sc),(x+sg*.088*sc,y+q*.055*sc,z+(.75+.045*j)*sc),.006*sc,'kt_stl',6) for j in range(3) for q in(-1,1)]
guitar(X1,1.15,1.62,'pw_gui');guitar(X1,1.65,1.55,'pw_gu2');guitar(X1,2.12,1.66,'pw_gui',.82)
def frp(y0,y1,z0,z1,u,x=X1,sg=-1,m='pw_gol',w=.06):labx(y0,y1,z0,z1,x+sg*.014,u,'pw_sgn',sg);frx(y0,y1,z0,z1,x,sg,m,w,.045)
frp(2.65,3.65,1.45,2.15,uv(0,280,600,700));frp(3.0,3.5,2.3,2.62,uv(610,280,1000,530),m='lv_wal',w=.04)
Q,b_=shelf('y',X1,-1,4.9,6.5,(.10,.62,1.16,1.70))
radio(Q,b_,5.3,1.19);clockm(Q,b_,5.8,1.19);vase(Q,6.15,1.19,1.);box_(Q,b_,5.5,.65,.7,.36);tv(Q,b_,6.1,.65,.5,.42);box_(Q,b_,5.4,.13,.6,.4,'ht_c5');box_(Q,b_,6.1,.13,.5,.34);horn(Q,b_,5.4,1.73);box_(Q,b_,6.05,1.73,.5,.3)
# komoda s hodinami a soškou pod gitarami
bx((X1-.50,.85,.06),(X1-.03,2.45,.84),'lv_wal',.008);bx((X1-.53,.82,.84),(X1-.02,2.48,.88),'tr_oak',.010,L=1)
for i in range(3):
    for j in range(2):c=.88+j*.79;bx((X1-.512,c,.12+i*.24),(X1-.495,c+.76,.33+i*.24),'tr_oak',.005,L=1);[tb([(X1-.512,c+.38+q*.14-.03,.24+i*.24),(X1-.535,c+.38+q*.14-.02,.232+i*.24),(X1-.535,c+.38+q*.14+.02,.232+i*.24),(X1-.512,c+.38+q*.14+.03,.24+i*.24)],.004,'kt_brs',5) for q in(-1,1)]
Q=lambda u,v,z:(X1-v,u,z)
def b_(u0,v0,z0,u1,v1,z1,m,k=.004,L=None):P,K=Q(u0,v0,z0),Q(u1,v1,z1);bx(tuple(min(i,j) for i,j in zip(P,K)),tuple(max(i,j) for i,j in zip(P,K)),m,k,L=L)
radio(Q,b_,1.2,.88,.5);clockm(Q,b_,1.75,.88,.42);la([(0,0),(.09,0),(.09,.02),(.05,.03),(.03,.06),(.06,.12),(.07,.20),(.03,.26),(.045,.30),(.05,.35),(.03,.39),(0,.40)],'pw_cop',Q(2.2,.25,.88),20)
# bicykel opretý o ľavú prednú stenu, kufre, globus, lyže, stojan s kabátmi
def bike(x,y,ax=1.):
    for q in(-.50,.50):
        tb([(x+q+.33*math.cos(t),y,.34+.33*math.sin(t)) for t in np.linspace(0,2*math.pi,37)],.014,'kt_blk',7);tb([(x+q+.31*math.cos(t),y,.34+.31*math.sin(t)) for t in np.linspace(0,2*math.pi,37)],.006,'kt_stl',5);[tb([(x+q,y,.34),(x+q+.31*math.cos(t),y,.34+.31*math.sin(t))],.0012,'kt_stl',4) for t in np.linspace(0,2*math.pi,17)[:-1]]
    F_=[(x-.50,y,.34),(x-.06,y,.30),(x+.36,y,.86),(x-.14,y,.84)]
    for a,b in((0,1),(1,2),(2,3),(3,0),(1,3)):tb([F_[a],F_[b]],.014,'kt_red',8)
    tb([(x+.50,y,.34),(x+.36,y,.86),(x+.34,y,1.0)],.014,'kt_red',8);tb([(x+.34,y,1.0),(x+.42,y-.02,1.03),(x+.40,y-.24,1.02)],.010,'kt_stl',7);tb([(x+.34,y,1.0),(x+.42,y+.02,1.03),(x+.40,y+.10,1.02)],.010,'kt_stl',7);tb([(x-.14,y,.84),(x-.16,y,.95)],.011,'kt_stl',6);bx((x-.29,y-.06,.95),(x-.04,y+.06,.99),'hs_lth',.018);la([(0,-.006),(.085,-.006),(.085,.006),(0,.006)],'kt_stl',(x-.06,y,.30),20,RXX)
bike(-2.4,.16)
def kuf(x0,x1,y0,y1,z0,z1,m):bx((x0,y0,z0),(x1,y1,z1),m,.022);[bx((x0+(x1-x0)*q-.02,y0-.004,z0-.002),(x0+(x1-x0)*q+.02,y1+.004,z1+.003),'lv_wak',.002) for q in(.22,.78)]
kuf(3.05,3.75,.12,.50,0,.24,'ht_c5');kuf(3.1,3.7,.14,.48,.24,.44,'hs_lth');kuf(3.15,3.65,.16,.46,.44,.62,'ht_c4');bear(3.4,.32,.62,1.1)
la([(0,0),(.16,0),(.16,.02),(.03,.05),(.02,.10)],'lv_wal',(2.5,.38,0),20);la([(.15*math.sin(t),-.15*math.cos(t)) for t in np.linspace(.001,math.pi-.001,16)],'hs_blu',(2.5,.38,.29),26,Matrix.Rotation(.4,3,'Y'));ring((2.5,.38,.29),.158,'pw_gol',.010,.010,M=RXX)
# stojan s kabátmi vľavo vpredu
tb([(-3.9,.35,0),(-3.9,.35,1.75)],.014,'kt_stl',8) if 0 else None
# za pultom: regál, trezor, záves do zadnej miestnosti
Q,b_=shelf('x',Y1,-1,-4.1,-.9,(.10,.62,1.16,1.70,2.20))
for i,(u,z) in enumerate(((-3.8,.13),(-3.1,.13),(-2.3,.13),(-1.4,.13),(-3.7,.65),(-3.0,.65),(-2.2,.65),(-1.4,.65),(-3.75,1.19),(-3.15,1.19),(-2.5,1.19),(-1.85,1.19),(-1.25,1.19),(-3.6,1.73),(-2.8,1.73),(-2.1,1.73),(-1.4,1.73),(-3.3,2.23),(-2.3,2.23),(-1.4,2.23))):
    k=(i*5)%6;(box_(Q,b_,u,z,U(.45,.62),U(.24,.36),R.choice(('kt_brd','ht_c5','ht_c4','kt_brd'))) if k<2 else radio(Q,b_,u,z) if k==2 else tv(Q,b_,u,z,.46,.38) if k==3 else clockm(Q,b_,u,z,.36) if k==4 else horn(Q,b_,u,z))
bx((3.0,6.05,0),(3.85,6.76,1.25),'hs_fil',.016);bx((3.06,6.03,.08),(3.79,6.06,1.18),'hs_fil',.010);la([(0,0),(.07,0),(.07,.02),(.045,.028),(0,.03)],'kt_stl',(3.45,6.03,.75),26,RXX);tb([(3.62,6.03,.62),(3.62,5.96,.62),(3.62,5.96,.84),(3.62,6.03,.84)],.011,'kt_brs',7);[cy((3.08,6.02,z),(3.08,6.02,z+.16),.018,'kt_stl',8) for z in(.18,.90)];radio(lambda u,v,z:(u,Y1-v,z),lambda u0,v0,z0,u1,v1,z1,m,k=.004,L=None:bx((min(u0,u1),Y1-max(v0,v1),z0),(max(u0,u1),Y1-min(v0,v1),z1),m,k,L=L),3.4,1.25)
cas('x',Y1,(.55,1.65),2.1,-1,'lv_wal',.09);bx((.55,Y1-.01,0),(1.65,Y1,2.1),'kt_dim',0);cy((.5,Y1-.07,2.14),(1.7,Y1-.07,2.14),.014,'kt_brs',8);cloth(lambda u,v:((.53+1.14*u,Y1-.075+.030*math.sin(u*44)+.01*math.sin(u*17+v*4),2.13-2.10*v),(u*2,-v*2.)),'ht_c3',80,10)
FR_(1.95,2.75,1.45,2.05,Y1,-1,'pw_gol',.05,.04);lab(1.95,2.75,1.45,2.05,Y1-.012,uv(0,720,600,1140),'pw_sgn',-1)
clk=lambda x,y,z,r,m:(ring((x,y,z),r,m,M=RXX),la([(0,0),(r*1.01,0)],'kt_crm',(x,y-.028,z),28,RXX),tb([(x,y-.032,z),(x+r*.45,y-.032,z+r*.25)],.004,'kt_blk',5),tb([(x,y-.032,z),(x-r*.1,y-.032,z+r*.75)],.003,'kt_blk',5))
clk(2.35,Y1,2.42,.15,'lv_wal');clk(-.25,Y1,2.0,.13,'pw_gol');clk(.10,Y1,1.62,.10,'lv_wal');clk(-.35,Y1,1.45,.09,'pw_cop')
# tabuľky na stene pri dverách
sg_=lambda a,b,c,d,u,sg,y:(FR_(a,b,c,d,y,sg,'lv_wal',.035,.028),lab(a,b,c,d,y+sg*.012,u,'pw_sgn',sg))
sg_(.95,1.75,1.45,2.05,uv(1010,0,1610,450),1,0);sg_(-1.75,-.95,1.5,2.1,uv(1010,460,1610,910),1,0)
for p,d in((( -2.2,2.2),.62),((0.,2.2),.55),((2.2,2.2),.62),((-1.8,5.6),.50),((1.8,5.6),.50)):lamp(*p,H,.15,d)
extin(4.1,0,1);bin2(2.0,.35)
_j=__import__('json');_j.dump(dict(lamps=LP,desk=DL),open('/home/claude/g/paw_m.json','w'))
_t=_h[_h.index("# ================= spojiť, svetelná mapa"):].replace("'hosn'","'paw'").replace('hosn.blend','paw.blend').replace('lm(O,.0003)','lm(O,.0005)');exec(_t)
