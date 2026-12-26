# vonkajšok supermarketu Freshway na konci domácej ulice (miesto malého obchodu)
import sys
_c=open('/home/claude/g/pol.py').read();_c=_c[:_c.index("exec(open('pol_b.py')")].replace('"ptsg.json"','"fwsg.json"').replace('"CX=-620."','"CX=0."').replace("mt('ptsg',tex='ptsg.jpg'","mt('fwsg',tex='fwsg.jpg'").replace("],'ptsg',[","],'fwsg',[").replace('H=3.0;fz=.45','H=3.4;fz=0.');exec(_c)
OX=0;OY=0;OZ=-2.77
def hs(n):return n in MAT
for n_,c_,r_ in(('fgr','145c32',.55),('fpan','d9dcd6',.6),('fpad','bfc4be',.65),('fdrk','23272b',.5),('fyel','f2c432',.5),('ruby','c03024',.4),('whit','f4f4f0',.35),('grnf','5e9a34',.6),('orgf','ec8a24',.55),('redf','c8342a',.45),('woo','b98a58',.7),('dkin','3a4038',.9)):mt(n_,s(c_),r_)
if not hs('brick'):mt('brick',tex='brick.jpg',nrm='brick_n.jpg',r=.9,scale=(1.92,1.28))
if not hs('concr'):mt('concr',tex='concr.jpg',nrm='concr_n.jpg',r=.9,scale=(2.,2.))
GG='msX';X0_,X1_,YF,YB,HT=-5.2,20.1,9.0,15.9,7.6
def fc(ps,m):face(ps,m,[(0,0)]*len(ps))
# veľká hala: sokel z tehál, nad ním plechové panely
for a,b in((X0_,9.2),(17.4,X1_)):Bx((a,YF,0),(b,YF+.2,1.3),'brick')
Bx((X0_,YF+.02,1.3),(X1_,YF+.2,HT),'fpan')
n=int((X1_-X0_)/1.15)
for k in range(n+1):x=X0_+(X1_-X0_)*k/n;Bx((x-.03,YF-.035,1.3),(x+.03,YF+.03,HT-.5),'fpad')
for x,sg in((X0_,-1),(X1_,1)):Bx((min(x,x-sg*.2),YF,0),(max(x,x-sg*.2),YB,HT),'fpan');[Bx((x-.02,YF+.5+k*1.2,.2),(x+.02+sg*.03,YF+.56+k*1.2,HT-.5),'fpad') for k in range(6)]
Bx((X0_,YB-.2,0),(X1_,YB,HT),'fpan');Bx((X0_+.1,YF+.1,HT-.5),(X1_-.1,YB-.1,HT-.35),'concr');Bx((X0_-.12,YF-.12,HT-.55),(X1_+.12,YF+.25,HT+.12),'fgr');Bx((X0_-.12,YF,HT-.55),(X0_+.2,YB+.1,HT+.12),'fgr');Bx((X1_-.2,YF,HT-.55),(X1_+.12,YB+.1,HT+.12),'fgr');Bx((X0_,YB-.1,HT-.55),(X1_,YB+.12,HT+.12),'fgr')
# štít s veľkým nápisom
Bx((6.9,YF-.42,4.15),(19.9,YF+.1,HT+1.15),'fgr',.03);Sg('big',(13.4,YF-.43,6.45),'s',12.4,2.006);Bx((6.9,YF-.46,4.05),(19.9,YF-.36,4.2),'fyel');Bx((6.9,YF-.46,HT+1.1),(19.9,YF-.36,HT+1.22),'fyel')
for x in(8.6,11.8,15.,18.2):Tb([(x,YF-.42,HT+1.2),(x,YF-1.25,HT+1.55)],.03,'fdrk',6);Bx((x-.28,YF-1.42,HT+1.42),(x+.28,YF-1.12,HT+1.56),'fdrk',.02)
for x,y in((1.5,12.6),(6.5,13.2),(16.6,13.)):Bx((x-.9,y-.7,HT-.4),(x+.9,y+.7,HT+.95),'stl',.03);[Bx((x-.8,y-.72,HT+.05+k*.14),(x+.8,y-.7,HT+.12+k*.14),'fdrk') for k in range(5)]
# presklené závetrie 9.2–17.4, y 7.2–9
yv=7.2
Bx((9.05,yv-1.25,3.18),(17.55,YF,3.42),'fgr',.02);Bx((9.05,yv-1.27,3.16),(17.55,yv-1.2,3.44),'fyel');[Cy((x,yv-1.05,0),(x,yv-1.05,3.2),.055,'fdrk',12) for x in(9.35,17.25)]
fc([(9.2,YF-.02,0),(17.4,YF-.02,0),(17.4,YF-.02,3.2),(9.2,YF-.02,3.2)],'dkin');fc([(9.2,yv,.012),(17.4,yv,.012),(17.4,YF,.012),(9.2,YF,.012)],'concr');fc([(9.2,yv-1.2,3.175),(9.2,YF,3.175),(17.4,YF,3.175),(17.4,yv-1.2,3.175)],'whit')
for x0,x1 in((9.2,9.32),(11.1,11.2),(15.4,15.5),(17.28,17.4)):Bx((x0,yv,0),(x1,yv+.1,3.18),'fdrk')
for a,b in((11.2,12.5),(12.5,13.1),(13.1,13.7),(13.7,14.1),(14.1,15.4)):Bx((b-.03,yv,0),(b+.03,yv+.06,2.55),'chr')
Bx((11.2,yv,2.5),(15.4,yv+.1,3.18),'fgr');Sg('ent',(13.3,yv-.008,2.84),'s',1.45,.572);Bx((11.2,yv+.02,.0),(15.4,yv+.08,.10),'fdrk');fc([(11.2,yv+.03,.1),(15.4,yv+.03,.1),(15.4,yv+.03,2.5),(11.2,yv+.03,2.5)],'glass')
for x0,x1 in((9.2,9.24),(17.36,17.4)):Bx((x0,yv,0),(x1,YF,.5),'brick');fc([(x0,yv,.5),(x0,YF,.5),(x0,YF,3.1),(x0,yv,3.1)],'glass');fc([(x0,yv,.5),(x0,yv,3.1),(x0,YF,3.1),(x0,YF,.5)],'glass')
# vnútro závetria: dvere do haly, svetlá, ovocie, vozíky
Bx((12.0,YF-.10,0),(14.6,YF-.03,2.5),'chr');fc([(12.1,YF-.11,.1),(14.5,YF-.11,.1),(14.5,YF-.11,2.4),(12.1,YF-.11,2.4)],'litw');Bx((13.27,YF-.13,0),(13.33,YF-.10,2.5),'fdrk')
for x in(10.2,12.2,14.4,16.4):Bx((x-.5,yv+.7,3.12),(x+.5,yv+1.0,3.17),'bulb')
for k in range(6): # vozíky
    y=7.45+k*.22;[Bx((x-.012,y,.12),(x+.012,y+.55,.2),'chr') for x in(9.75,10.45)];Bx((9.72,y,.45),(10.48,y+.02,.95),'chr');Bx((9.72,y,.93),(10.48,y+.03,.98),'ruby');[Cy((x,y+.02,.05),(x+.02,y+.02,.05),.05,'blk',9) for x in(9.74,10.44)];Bx((9.72,y,.12),(9.74,y+.02,.95),'chr');Bx((10.46,y,.12),(10.48,y+.02,.95),'chr')
for i,(m,r) in enumerate((('redf',.05),('orgf',.055),('grnf',.055))):
    x0=15.65+i*.55;Bx((x0,7.45,.55),(x0+.5,8.3,.75),'woo',.01);[Bx((x0+a,b,0),(x0+a+.04,b+.04,.55),'woo') for a in(.02,.44) for b in(7.5,8.2)]
    for q in range(5):
        for w in range(8):La([(r*.85,-r*.4),(r*.96,r*.15),(r*.6,r*.75),(0,r*.86)],m,(x0+.06+q*.095,7.51+w*.102,.79+R.uniform(0,.015)),6)
# plagáty, stojany, kamery, bočné okná
for n,x in(('q1',18.55),('q2',7.9)):Bx((x-.62,YF-.06,1.45),(x+.62,YF,3.25),'fdrk');Sg(n,(x,YF-.065,2.35),'s',1.14,1.68)
Bx((16.0,5.75,0),(16.9,5.85,1.5),'fdrk',.01) if 0 else None
for x,n in((18.75,'q3'),):Bx((x-.42,6.95,.05),(x+.42,7.02,1.3),'fdrk',.01);Sg(n,(x,6.944,.70),'s',.76,1.12)
for x in(9.0,17.6):Bx((x-.06,yv-.35,2.75),(x+.06,yv-.05,2.87),'whit',.01)
# stĺp s logom
Bx((19.02,5.95,0),(19.22,6.15,5.6),'fdrk');Bx((18.32,5.92,3.0),(19.92,6.18,5.9),'fgr',.03);Sg('pyl',(19.12,5.914,4.45),'s',1.5,2.0);Sg('pyl',(19.12,6.186,4.45),'n',1.5,2.0);Bx((18.30,5.9,2.95),(19.94,6.2,3.05),'fyel');Bx((18.8,5.8,0),(19.45,6.3,.35),'concr')
# predný chodník, stĺpiky
for x in(9.6,11.0,12.4,14.2,15.6,17.0):Cy((x,5.62,-.05),(x,5.62,.85),.06,'fyel',10);Cy((x,5.62,.6),(x,5.62,.7),.063,'fdrk',10)
_e=open('/home/claude/g/camp_e.py').read();_z=_e[_e.index("S.collection.objects;OBJ={}"):];_z=_z[:_z.index("import sys\nif 'nolm'")];exec(_z);lm('msX',.0008)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/msx.blend');print('OK',[round(v,2) for v in bpy.data.objects['msX'].bound_box[0]])
