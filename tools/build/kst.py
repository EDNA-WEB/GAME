# kuchyňa starej panej 'kst' (kapitola 14): nábytok z funkcií kuch.py, otočený, iné farby, vlastné steny a doplnky; súradnice domu bez gx
import json as _j,ast
KS=open('kuch.py').read();KA=KS.index('# ================= obal');exec(KS[:KA])
WC=.98;cz=.86
for _n in ast.parse(KS).body:
    if isinstance(_n,(ast.FunctionDef,)) and _n.name not in('lm','note','join'):exec(ast.get_source_segment(KS,_n))
    elif isinstance(_n,ast.Assign) and _n.lineno>KS[:KA].count('\n') and any(getattr(t,'id','') in('Yd','QN','gt','BR','Xm','ap','SC') or (isinstance(t,ast.Tuple) and any(getattr(e,'id','').startswith(('fx','fy','A_','B_','bx0','sx0','rx0')) for e in t.elts)) for t in _n.targets):
        try:exec(ast.get_source_segment(KS,_n))
        except Exception as e:print('preskoc',_n.lineno,e)
LK=KS.split('\n');hd=[i for i,l in enumerate(LK) if l.startswith('# =================')];nm={LK[i].split('=================')[1].strip()[:8]:i for i in hd};print(list(nm))
def seg(k):i=nm[k];j=[h for h in hd if h>i][0];return '\n'.join(LK[i:j])
print([x for x in globals() if x in('zz','ZO','GG')],ZO,zz((0,0,0)))
b0=set(bpy.data.objects);CB={k:v for k,v in globals().items() if callable(v)}
for KEYY in list(nm):
    if KEYY.startswith(('linka','sporák','horné','chladn','stôl')):
        b1=set(bpy.data.objects);exec(seg(KEYY))
        if KEYY.startswith('stôl'):STO=[o for o in bpy.data.objects if o not in b1]
NWO=[o for o in bpy.data.objects if o not in b0]
print('prepisane',[k for k,v in CB.items() if globals().get(k) is not v]);globals().update(CB)
bpy.context.view_layer.update()
mn=min((o.matrix_world@V(c)).z for o in NWO for c in o.bound_box);print('dno',mn,len(NWO))
print('fr',fx0,fx1,fy0,fy1);TR=Matrix.Translation((10.1,3.7,-mn if abs(mn)>.5 else 0))@Matrix.Rotation(-math.pi/2,4,'Z')
for o in NWO:o.matrix_world=(Matrix.Translation((-.75,.5,0)) if o in STO else Matrix())@TR@o.matrix_world
ZF=0.;ZO=0.;zz=lambda p:tuple(p)
# farby
MM('ks_dor','kt_dor',(1,1),'e0b45a',r=.55,nr=0);MM('ks_pnt','kt_pnt',(1.1,1.1),'d8a850',r=.6);MM('ks_enm','kt_enm',(.9,.9),'dfe8c8',r=.28,nr=0);MM('ks_cre','kt_cre',(1.3,1.3),'c98a4a',r=.6,nr='kt_pnt_n');MM('ks_wop','kt_wop',(1.,1.),'e6d2b8',r=1,rt='kt_wop_r')
MM('ks_wal','kt_pls',(2.2,2.2),'f0d79a',r=.95);MM('ks_til','kt_til',(.9,.9),'d9c08a',r=1,rt='kt_til_r');MM('ks_flr','kt_flr',(1.2,1.2),'c8a888',r=1,rt='kt_flr_r')
GM=lambda n:MAT[n][0] if isinstance(MAT[n],(tuple,list)) else (MAT[n] if hasattr(MAT[n],'use_nodes') else bpy.data.materials[n])
RM={k:GM(v) for k,v in (('kt_dor','ks_dor'),('kt_pnt','ks_pnt'),('kt_enm','ks_enm'),('kt_cre','ks_cre'),('kt_wop','ks_wop'))}
for o in NWO:
    for sl in o.material_slots:
        n=sl.material.name.split('.0')[0]
        if n in RM:sl.material=RM[n]
for n,c,r in(('ks_wht','ece6d6',.9),('ks_grn','3f6a34',.8),('ks_flw','c8402e',.7),('ks_ter','a8583a',.85),('ks_sky','dfeaf5',1.),('ks_lmp','fff0d0',.6),('ks_pas','d8b460',.7),('ks_sau','a8281a',.5)):mt(n,globals()['s'](c),r)
# ---- obal
X0,X1,Y0,Y1,H=-6.9,-3.14,-1.7,2.4,2.5;WN=(-1.25+.0,-.05,1.02,2.02);WN=(3.7-4.95,3.7-3.75,1.02,2.02);DO=(.35,1.25)
wall('y',X0,Y0,Y1,0,1.45,'ks_til',1,[(WN[0],WN[1],WN[2],1.45)]);wall('y',X0,Y0,Y1,1.45,H,'ks_wal',1,[(WN[0],WN[1],1.45,WN[3])]);wall('x',Y0,X0,X1,0,1.45,'ks_til',1);wall('x',Y0,X0,X1,1.45,H,'ks_wal',1)
wall('x',Y1,X0,X1,0,H,'ks_wal',-1);wall('y',X1,Y0,Y1,0,H,'ks_wal',-1,[(*DO,0,2.1)])
hq(X0,X1,Y0,Y1,0,'ks_flr');F1([(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],'kt_cei')
def sk(ax,p,sg,a,b):q=sorted((p,p+sg*.018));bx(*(((a,q[0],0),(b,q[1],.11)) if ax=='x' else((q[0],a,0),(q[1],b,.11))),'lv_wal' if 'lv_wal' in MAT else 'ks_cre',.004)
sk('x',Y1,-1,X0,X1);sk('y',X1,-1,Y0,DO[0]-.09);sk('y',X1,-1,DO[1]+.09,Y1);sk('y',X0,1,1.45,Y1)
for sg,p in((-1,X1),(1,-2.999)): # obložka z oboch strán
    for a,b,z0,z1 in((DO[0]-.09,DO[0],0,2.19),(DO[1],DO[1]+.09,0,2.19),(DO[0],DO[1],2.1,2.19)):q=sorted((p,p+sg*.022));bx((q[0],a,z0),(q[1],b,z1),'ks_cre',.005)
mb=Mb('ks_cre');[pol(mb,[(X1,y,0),(-2.999,y,0),(-2.999,y,2.1),(X1,y,2.1)],None,(0,n,0)) for y,n in((DO[0],1),(DO[1],-1))];pol(mb,[(X1,DO[0],2.1),(-2.999,DO[0],2.1),(-2.999,DO[1],2.1),(X1,DO[1],2.1)],None,(0,0,-1));mb.end()
bx((X1-.01,DO[0],0),(-2.985,DO[1],.014),'ks_cre',.004)
# okno: ostenie, rám, obloha, parapet s kvetmi, háčkovaná záclona
a,b,z0,z1=WN;mb=Mb('ks_wht');[pol(mb,[(X0-.16,y,z0),(X0,y,z0),(X0,y,z1),(X0-.16,y,z1)],None,(0,n,0)) for y,n in((a,1),(b,-1))];[pol(mb,[(X0-.16,a,z),(X0,a,z),(X0,b,z),(X0-.16,b,z)],None,(0,0,n)) for z,n in((z0,1),(z1,-1))];mb.end()
F1([(X0-.9,a-1.2,.2),(X0-.9,b+1.2,.2),(X0-.9,b+1.2,2.9),(X0-.9,a-1.2,2.9)],'ks_sky')
for u0,u1,q0,q1 in((a,a+.05,z0,z1),(b-.05,b,z0,z1),(a,b,z0,z0+.05),(a,b,z1-.05,z1),((a+b)/2-.03,(a+b)/2+.03,z0,z1)):bx((X0-.13,u0,q0),(X0-.085,u1,q1),'ks_wht',.004)
bx((X0-.08,a-.06,z0-.03),(X0+.10,b+.06,z0),'ks_wht',.006)
for i,y in enumerate((a+.2,b-.22)):
    la([(0,0),(.055,0),(.072,.11),(.08,.11),(.08,.13),(.068,.13),(.066,.10),(0,.10)],'ks_ter',(X0+.02,y,z0),24)
    for k in range(34):
        t=U(0,6.28);r=U(.01,.10);z=z0+.15+U(0,.14);la([(0,-.018),(.022,0),(0,.004)],'ks_grn',(X0+.03+r*math.cos(t)*.7,y+r*math.sin(t),z),7,Matrix.Rotation(U(-.7,.7),3,'X')@Matrix.Rotation(U(-.7,.7),3,'Y'))
    for k in range(9):t=U(0,6.28);r=U(.02,.08);la([(0,-.014),(.017,-.006),(.019,.006),(0,.016)],'ks_flw',(X0+.03+r*math.cos(t)*.7,y+r*math.sin(t),z0+.29+U(0,.05)),9)
cloth(lambda u,v:((X0+.03+.016*math.sin(u*58)*(.5+.5*v),a-.10+(b-a+.2)*u,2.10-.34*v-.018*abs(math.sin(u*29))*v),(u*3,v)),'ks_wht',90,10);cy((X0+.03,a-.16,2.11),(X0+.03,b+.16,2.11),.009,'kt_brs',10)
for sgn,y0 in((1,a-.12),(-1,b+.12)):cloth(lambda u,v:((X0+.045+.02*math.sin(u*26+v),y0+sgn*(.30*u*(1-.35*math.sin(v*3.1))),2.09-.98*v),(u,v*2)),'kt_gin',34,16)
# lampa nad stolom (stôl: x -4.0.., y)
lx,ly=-4.70,.85;la([(.03,0),(.05,-.01),(.19,-.15),(.21,-.20),(.205,-.20),(.18,-.15),(.04,-.015)],'ks_flw',(lx,ly,1.98),36);la([(0,0),(.045,.02),(.05,.055),(.03,.10),(0,.11)],'ks_lmp',(lx,ly,1.80),18);cy((lx,ly,1.97),(lx,ly,H),.005,'kt_blk',8);la([(0,0),(.05,0),(.05,-.02),(0,-.03)],'kt_brs',(lx,ly,H),18)
# hodiny, taniere na stene, kalendár, rádio, kredenc pri severnej stene
la([(0,0),(.15,0),(.16,.012),(.15,.03),(.135,.03),(.13,.018),(0,.018)],'ks_cre',(-5.3,Y1-.001,1.85),40,Matrix.Rotation(math.pi/2,3,'X'));la([(0,.019),(.128,.019)],'ks_wht',(-5.3,Y1-.001,1.85),40,Matrix.Rotation(math.pi/2,3,'X'))
for an,l,w in((.9,.075,.008),(-.35,.105,.005)):
    q=(-5.3+l*math.sin(an),Y1-.024,1.85+l*math.cos(an));cy((-5.3,Y1-.024,1.85),q,w/2,'kt_blk',6)
for k in range(12):t=k*math.pi/6;bx((-5.3+.108*math.sin(t)-.004,Y1-.0215,1.85+.108*math.cos(t)-.009),(-5.3+.108*math.sin(t)+.004,Y1-.0195,1.85+.108*math.cos(t)+.009),'kt_blk',0)
for i,(x,z,r,m) in enumerate(((-6.35,1.75,.13,'kt_porc'),(-6.0,1.95,.10,'kt_blu'),(-5.85,1.66,.11,'kt_porc'))):plate((x,Y1-.03,z),r,m,Matrix.Rotation(math.pi/2,3,'X'))
cx0,cx1=-6.75,-5.35
bx((cx0,Y1-.50,.06),(cx1,Y1-.01,.86),'ks_cre',.008);bx((cx0-.02,Y1-.53,.86),(cx1+.02,Y1-.005,.89),'ks_wop',.006);bx((cx0+.04,Y1-.46,0),(cx1-.04,Y1-.04,.06),'kt_dim',0)
w_=(cx1-cx0)/3
for i in range(3):door((cx0+i*w_+.006,Y1-.50,.10),(1,0,0),w_-.012,.52,'ks_dor',var=i,knob=(.06,.36,'k'));door((cx0+i*w_+.006,Y1-.50,.64),(1,0,0),w_-.012,.19,'ks_dor',var=3-i,fr=.03,vv=(.3,.5),knob=(w_/2,.09,'c'))
fq=[V((TR@V((x,y,z)))[:]) for x,y,z in((fx0,fy0,.62),(fx0,fy1,1.84))];xa,xb=sorted((fq[0].x,fq[1].x));ya=fq[0].y
bx((xa+.003,ya-.004,.625-ZF),(xb-.003,ya+.052,1.845-ZF),'ks_enm',.018);cy((xa+.07,ya+.09,1.0),(xa+.07,ya+.09,1.35),.011,'kt_chr',14);[cy((xa+.07,ya+.045,z),(xa+.07,ya+.09,z),.008,'kt_chr',10) for z in(1.03,1.32)]
def radio(x,y,z):
    bx((x-.17,y-.07,z),(x+.17,y+.07,z+.21),'ks_cre',.022);bx((x-.15,y-.074,z+.03),(x+.03,y-.069,z+.18),'kt_gin',.002)
    for k in range(9):bx((x-.145,y-.078,z+.04+k*.016),(x+.025,y-.073,z+.046+k*.016),'kt_dol' if 'kt_dol' in MAT else 'kt_dim',0)
    for k in(0,1):la([(0,0),(.022,0),(.020,.018),(0,.02)],'kt_brs',(x+.10,y-.07,z+.06+k*.075),20,Matrix.Rotation(math.pi/2,3,'X'))
radio(-5.72,Y1-.20,.89);jar(-6.55,Y1-.16,.89,.055,.17,'ks_pas');jar(-6.40,Y1-.17,.89,.05,.14,'ks_flw');jar(-6.27,Y1-.15,.89,.045,.12,'kt_crm')
cloth(lambda u,v:((cx0+.35+.55*u,Y1-.40+.34*v+.004*math.sin(u*40),.8915),(u*2,v)),'ks_wht',24,8)
# včerajší hrniec a tanier so špagetami na stole
def noodles(x,y,z,r,n=34):
    for k in range(n):
        t=U(0,6.28);q=U(.2,1)*r;P_=[(x+q*math.cos(t+j*.7)*(1-.06*j),y+q*math.sin(t+j*.7)*(1-.06*j),z+U(0,.018)) for j in range(6)];tb(P_,.0022,'ks_pas',5)
tx,ty=-4.62,1.26;plate((tx,ty,.736),.12);noodles(tx,ty,.744,.07)
la([(0,.0),(.045,.001),(.05,.006),(.03,.017),(0,.019)],'ks_sau',(tx+.01,ty-.01,.758),18);tb([(tx-.13,ty-.05,.750),(tx-.02,ty-.01,.772),(tx+.05,ty+.02,.768)],[.003,.003,.008],'kt_stl',8)
la([(0,0),(.034,0),(.040,.10),(.037,.10),(.032,.006),(0,.006)],'kt_jar',(tx+.22,ty+.14,.736),20)
for q in(0,1):la([(0,0),(.07,0),(.09,.035),(.085,.035),(.066,.006),(0,.006)],'ks_flw',(-3.45,-1.25+q*.22,0),24) # misky pre mačku
# rohožka a handrový koberec
cloth(lambda u,v:((-5.9+.75*u,-1.0+1.3*v,.006+.003*math.sin(v*80)),(u*1.5,v*3)),'kt_rag',10,60)
_j.dump({'lamps':[[lx,ly,1.72]]},open('kst_m.json','w'))
ob=[o for o in bpy.data.objects if o.type=='MESH' and o.data.polygons];bpy.ops.object.select_all(action='DESELECT')
for o in ob:
    if o.data.users>1:o.data=o.data.copy()
    o.select_set(True)
bpy.context.view_layer.objects.active=ob[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();o=bpy.context.view_layer.objects.active;o.name='kst';me=o.data
# vyhodiť, čo trčí cez steny
import bmesh
for k in [l.name for l in me.uv_layers if l.name not in('UVMap',)][:0]:pass
exec(ast.get_source_segment(KS,[n for n in ast.parse(KS).body if isinstance(n,ast.FunctionDef) and n.name=='lm'][0]))
lm(o,.0005);print('UV',[l.name for l in me.uv_layers],'TRI',sum(len(p.vertices)-2 for p in me.polygons),[m.name for m in me.materials])
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/kst.blend')
