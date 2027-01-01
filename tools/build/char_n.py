import bpy,json,numpy as np,math,random,os
WHO=os.environ.get('WHO','char');MOM=WHO=='mom';BU=WHO if WHO in('b1','b2','b3','f1','dad','g1','g2','k1','drv','kk','my','gr','co','by','pr','bb','hp') else None;HS=int(os.environ.get('HS','0'))
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
rnd=random.Random(4);np.random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
V=[];UV=[];F=[];FT=[];G=[];g=''
for l in open('base.obj'):
    p=l.split()
    if not p:continue
    if p[0]=='v':V.append([float(x) for x in p[1:4]])
    elif p[0]=='vt':UV.append([float(x) for x in p[1:3]])
    elif p[0]=='g':g=p[1]
    elif p[0]=='f':
        q=[a.split('/') for a in p[1:]];F.append([int(a[0])-1 for a in q]);FT.append([int(a[1])-1 for a in q]);G.append(g)
V=np.array(V);UV=np.array(UV)
z=np.load('/tmp/mh/makehuman/data/targets.npz',allow_pickle=True)
def tgt(n):
    d=np.zeros_like(V);d[z['targets/'+n+'.index'].astype(int)]=z['targets/'+n+'.vector']*1e-3;return d
M='macrodetails/'
base=V.copy()
if MOM:V=V+tgt(M+'caucasian-female-young')+tgt(M+'universal-female-young-averagemuscle-averageweight')
elif BU=='f1':V=V+tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-averagemuscle-averageweight')
elif BU in('g1','g2'):
    A_=.10 if BU=='g1' else .22;eth='caucasian' if BU=='g1' else 'asian';W_='averagemuscle-averageweight'
    V=V+(1-A_)*(tgt(M+eth+'-female-child')+tgt(M+'universal-female-child-'+W_))+A_*(tgt(M+eth+'-female-young')+tgt(M+'universal-female-young-'+W_))
elif BU=='my':V=V+.90*(tgt(M+'caucasian-female-child')+tgt(M+'universal-female-child-averagemuscle-averageweight'))+.10*(tgt(M+'caucasian-female-baby')+tgt(M+'universal-female-baby-averagemuscle-averageweight'))+.4*tgt('head/head-round')
elif BU=='gr':V=V+.92*(tgt(M+'caucasian-female-old')+tgt(M+'universal-female-old-averagemuscle-averageweight'))+.08*(tgt(M+'caucasian-female-young')+tgt(M+'universal-female-young-averagemuscle-averageweight'))
elif BU=='kk':
    V=V+.72*(tgt(M+'caucasian-male-child')+tgt(M+'universal-male-child-averagemuscle-maxweight'))+.28*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-averagemuscle-maxweight'))+.6*tgt('head/head-fat-incr')+.5*tgt('head/head-square')
elif BU=='k1':V=V+.85*(tgt(M+'african-male-child')+tgt(M+'universal-male-child-averagemuscle-averageweight'))+.15*(tgt(M+'african-male-young')+tgt(M+'universal-male-young-averagemuscle-averageweight'))
elif BU=='drv':V=V+.8*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-averagemuscle-maxweight'))+.2*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-averagemuscle-maxweight'))+.5*tgt('head/head-round')
elif BU=='hp': # učiteľka podľa fotky (súhlas majiteľky podoby)
    V=V+tgt(M+'asian-female-young')+tgt(M+'universal-female-young-averagemuscle-averageweight')
    for n_,k_ in [('head/head-oval',.6),('head/head-fat-decr',.15),('head/head-age-incr',.15),('chin/chin-width-decr',.45),('chin/chin-height-incr',.25),('chin/chin-jaw-drop-decr',.3),
      ('cheek/?-cheek-volume-incr',.10),('cheek/?-cheek-bones-incr',.55),('eyes/?-eye-scale-incr',.9),('eyes/?-eye-corner2-up',.85),('eyes/?-eye-corner1-down',.15),('eyes/?-eye-height2-incr',.05),('eyes/?-eye-height3-incr',.15),('eyes/?-eye-eyefold-down',.3),('eyes/?-eye-trans-out',.12),
      ('mouth/mouth-upperlip-volume-incr',.15),('mouth/mouth-lowerlip-volume-incr',.15),('mouth/mouth-scale-horiz-incr',.30),('mouth/mouth-scale-vert-decr',.55),('mouth/mouth-scale-depth-decr',.2),('mouth/mouth-angles-up',.75),('mouth/mouth-cupidsbow-incr',.3),('mouth/mouth-trans-up',.1),
      ('nose/nose-scale-horiz-decr',.28),('nose/nose-scale-vert-decr',.12),('nose/nose-point-up',.2),('nose/nose-flaring-decr',.3),('eyebrows/eyebrows-trans-forward',.2),('ears/?-ear-scale-decr',.7),('ears/?-ear-wing-decr',.9)]:
        for c_ in(('l','r') if '?' in n_ else ('',)):V=V+k_*tgt(n_.replace('?',c_))
elif BU=='bb':V=V+.70*(tgt(M+'caucasian-male-baby')+tgt(M+'universal-male-baby-averagemuscle-averageweight'))+.30*(tgt(M+'caucasian-male-child')+tgt(M+'universal-male-child-averagemuscle-averageweight'))+.5*tgt('head/head-round')
elif BU=='co':V=V+.55*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-maxmuscle-maxweight'))+.45*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-maxmuscle-maxweight'))+.9*tgt('head/head-square')+.8*tgt('chin/chin-width-incr')+.5*tgt('head/head-fat-incr')
elif BU=='by':V=V+.94*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-maxmuscle-averageweight'))+.06*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-averagemuscle-averageweight'))+.8*tgt('head/head-rectangular')+.7*tgt('chin/chin-prominent-incr')
elif BU=='pr':V=V+.80*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-minmuscle-minweight'))+.20*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-minmuscle-averageweight'))+.9*tgt('head/head-invertedtriangular')+.5*tgt('chin/chin-prominent-incr')
elif BU=='dad':V=V+.65*(tgt(M+'caucasian-male-young')+tgt(M+'universal-male-young-averagemuscle-maxweight'))+.35*(tgt(M+'caucasian-male-old')+tgt(M+'universal-male-old-averagemuscle-averageweight'))+.5*tgt('head/head-square')+.4*tgt('chin/chin-width-incr')
elif BU:
    A_,W_={'b1':(.42,'maxmuscle-averageweight'),'b2':(.12,'averagemuscle-maxweight'),'b3':(.28,'minmuscle-minweight')}[BU]
    yw={'b1':'universal-male-young-averagemuscle-averageweight','b2':'universal-male-young-averagemuscle-maxweight','b3':'universal-male-young-minmuscle-minweight'}[BU]
    V=V+(1-A_)*(tgt(M+'caucasian-male-child')+tgt(M+'universal-male-child-'+W_))+A_*(tgt(M+'caucasian-male-young')+tgt(M+yw))
    for n_,k_ in {'b1':[('head/head-rectangular',.6),('chin/chin-width-incr',.5)],'b2':[('head/head-round',.7),('head/head-fat-incr',.6)],'b3':[('head/head-invertedtriangular',.6),('chin/chin-prominent-incr',.5)]}[BU]:V=V+k_*tgt(n_)
else:V=V+0.88*(tgt(M+'caucasian-male-child')+tgt(M+'universal-male-child-averagemuscle-averageweight'))+0.12*(tgt(M+'caucasian-male-baby')+tgt(M+'universal-male-baby-averagemuscle-averageweight'))
body=sorted({i for f,g in zip(F,G) if g=='body' for i in f})
h=V[body,1].max()-V[body,1].min();print('height dm',h)
S=1.36/h
floor=V[body,1].min()
def conv(a,off=True):
    a=np.asarray(a)*S;o=np.stack([a[...,0],-a[...,2],a[...,1]-(floor*S if off else 0)],-1);return o
X={ # shape keys
'blink':['eye-left-closure','eye-right-closure'],
'smile':['mouth-corner-puller'],
'yawn':['mouth-open'],
'brow':['eyebrows-left-up','eyebrows-right-up'],
'frown':['eyebrows-left-down','eyebrows-right-down']}
KEYS={}
for k,l in X.items():
    print(k);KEYS[k]=conv(sum(tgt('expression/units/caucasian/'+n) for n in l),False)
P=conv(V)
if WHO=='hp' and os.path.exists('hpfit.npz'): # tvar tváre podľa zmeraných bodov z fotky
    from scipy.interpolate import RBFInterpolator
    from scipy.spatial import cKDTree
    Z_=np.load('hpfit.npz')
    for X_,D_ in zip(Z_['Xs'],Z_['Ds']):
        D_=D_.copy();D_[:,1]=np.clip(D_[:,1]*.45,-.004,.004);D_=np.clip(D_,-.009,.009)
        ok_=X_[:,1]<-.055;D_[:,1]*=ok_
        _,u_=np.unique((X_/.0012).round().astype(int),axis=0,return_index=True)
        f_=RBFInterpolator(X_[u_],D_[u_],kernel='thin_plate_spline',smoothing=2e-6,neighbors=60)
        near=np.nonzero((P[:,2]>X_[:,2].min()-.05)&(np.abs(P[:,0])<.11))[0];d_=cKDTree(X_).query(P[near])[0];w_=np.exp(-(np.maximum(d_-.012,0)/.022)**2);d3=np.clip(f_(P[near]),-.010,.010);P[near]+=d3*w_[:,None]
    V[:,0]=P[:,0]/S;V[:,2]=-P[:,1]/S;V[:,1]=P[:,2]/S+floor
if WHO=='hp':P=P-.17*KEYS['blink'];V[:,0]=P[:,0]/S;V[:,2]=-P[:,1]/S;V[:,1]=P[:,2]/S+floor
# ---- rig
sk=json.load(open('default.mhskel'));J={k:P[v].mean(0) for k,v in sk['joints'].items()}
B=sk['bones'];hd=lambda b:J[B[b]['head']];tl=lambda b:J[B[b]['tail']]
R={}
def add(n,par,a,b):R[n]=(par,a,b)
add('hips',None,hd('root'),tl('root'))
prev='hips'
for b in ['spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head']:
    add(b,prev,hd(b),tl(b));prev=b
add('jaw','head',hd('jaw'),tl('jaw'))
for s in '.L','.R':
    add('eye'+s,'head',hd('eye'+s),tl('eye'+s))
    add('clavicle'+s,'spine01',hd('clavicle'+s),tl('clavicle'+s))
    add('shoulder'+s,'clavicle'+s,hd('shoulder01'+s),tl('shoulder01'+s))
    add('upperarm'+s,'shoulder'+s,hd('upperarm01'+s),tl('upperarm02'+s))
    add('forearm'+s,'upperarm'+s,hd('lowerarm01'+s),tl('lowerarm02'+s))
    add('twist'+s,'forearm'+s,hd('lowerarm02'+s),tl('lowerarm02'+s))
    add('hand'+s,'forearm'+s,hd('wrist'+s),tl('wrist'+s))
    for i in range(1,6):
        p='hand'+s
        for j in 1,2,3:
            n=f'finger{i}-{j}'+s;add(n,p,hd(n),tl(n));p=n
    add('thigh'+s,'hips',hd('upperleg01'+s),tl('upperleg02'+s))
    add('shin'+s,'thigh'+s,hd('lowerleg01'+s),tl('lowerleg02'+s))
    add('foot'+s,'shin'+s,hd('foot'+s),tl('foot'+s))
    add('toes'+s,'foot'+s,(hd('toe1-1'+s)+hd('toe3-1'+s)+hd('toe5-1'+s))/3,tl('toe2-3'+s))
def mapb(b):
    s=b[-2:] if b[-2:] in('.L','.R') else ''
    n=b[:-2] if s else b
    if b in R:return b
    if n.startswith('finger'):return b
    d={'upperarm01':'upperarm','upperarm02':'upperarm','shoulder01':'shoulder','lowerarm01':'forearm','lowerarm02':'twist','wrist':'hand','upperleg01':'thigh','upperleg02':'thigh','lowerleg01':'shin','lowerleg02':'shin','root':'hips','pelvis':'hips','breast':'spine02'}
    if n in d:return d[n]+(s if n not in('root','pelvis','breast') else '')
    if n.startswith('metacarpal'):return 'hand'+s
    if n.startswith('toe'):return 'toes'+s
    if n.startswith('tongue') or n=='special04' or n in('oris01','oris07') :return 'jaw'
    return 'head'
W={b:np.zeros(len(P)) for b in R}
for b,l in json.load(open('default_weights.mhw'))['weights'].items():
    a=np.array(l);W[mapb(b)][a[:,0].astype(int)]+=a[:,1]
tot=sum(W.values());tot[tot==0]=1
arm=bpy.data.armatures.new('rig');rig=bpy.data.objects.new('rig',arm);bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active=rig;bpy.ops.object.mode_set(mode='EDIT')
for n,(p,a,b) in R.items():
    e=arm.edit_bones.new(n);e.head=a;e.tail=b
    if (e.tail-e.head).length<.004:e.tail=e.head+Vector((0,-.02,0))
    if p:e.parent=arm.edit_bones[p]
    e.roll=0
# consistent rolls: limb hinge axes
for n in R:
    e=arm.edit_bones[n]
    if n[:-2] in('thigh','shin'):e.align_roll(Vector((0,-1,0)))
    elif n in('hips','head','jaw') or n.startswith(('spine','neck')):e.align_roll(Vector((0,-1,0)))
    elif n[:-2] in('foot','toes'):e.align_roll(Vector((0,0,1)))
    elif n[:-2] in('eye',):e.align_roll(Vector((0,0,1)))
bpy.ops.object.mode_set(mode='OBJECT')
def mat(n,c,r=.6):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
def mk(name,faces,uvf,pos,mt,keys=None,wsrc=None,uv=UV):
    used=sorted({i for f in faces for i in f});ix={v:i for i,v in enumerate(used)}
    me=bpy.data.meshes.new(name);me.from_pydata(pos[used].tolist(),[],[[ix[i] for i in f] for f in faces]);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if uvf:
        l=me.uv_layers.new(name='UVMap');k=0
        for f in uvf:
            for t in f:l.data[k].uv=uv[t];k+=1
    me.materials.append(mt);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    ws=W if wsrc is None else wsrc;tt=tot if wsrc is None else 1
    for b,w in ws.items():
        a=(w/tt)[used];nz=np.nonzero(a>.004)[0]
        if len(nz):
            vg=o.vertex_groups.new(name=b)
            for i in nz:vg.add([int(i)],float(a[i]),'REPLACE')
    if keys:
        o.shape_key_add(name='Basis')
        for k,d in keys.items():
            kb=o.shape_key_add(name=k);co=(pos+d)[used];kb.data.foreach_set('co',co.ravel());kb.value=0
    o.parent=rig;return o
# ---- skin (only what clothes leave visible)
ankle=J[B['foot.L']['head']][2];wr=hd('wrist.L');el=hd('lowerarm01.L')
neckz=hd('neck01')[2]
fa=(wr-el)/np.linalg.norm(wr-el);SL=.085 if WHO=='hp' else 0
armW0=sum(W[b+s] for b in('upperarm','forearm','twist','hand') for s in('.L','.R'))+sum(W[b] for b in W if b.startswith('finger'))
def vis(i):
    p=P[i].copy();p[0]=abs(p[0])
    legw=(W['shin.L'][i]+W['shin.R'][i]+W['foot.L'][i]+W['foot.R'][i]+W['toes.L'][i]+W['toes.R'][i])
    if legw>.3:return p[2]<ankle+.075
    armw=sum(W[b+s][i] for b in('forearm','twist','hand','upperarm') for s in('.L','.R'))
    hand=sum(W[b][i] for b in W if b.startswith(('hand','finger')))
    if hand+armw>.3:return (p-wr)@fa>-.055-SL
    return p[2]>neckz-.075
vi={i:vis(i) for i in body}
sel=[k for k,(f,g) in enumerate(zip(F,G)) if g=='body' and all(vi[i] for i in f)]
PS=P.copy()
_vn=np.zeros_like(P)
for f,g in zip(F,G):
    if g=='body':
        a,b,c=P[f[0]],P[f[1]],P[f[2]];n=np.cross(b-a,c-a)
        for i in f:_vn[i]+=n
_vn/=np.linalg.norm(_vn,axis=1)[:,None]+1e-12
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
for i in body:
    p=P[i].copy();p[0]=abs(p[0])
    if W['head'][i]+W['jaw'][i]>.6:continue
    if p[2]>neckz-.12 and armW0[i]<.5:PS[i]-=_vn[i]*.012*ss(neckz+.012,neckz-.01,p[2])
    elif armW0[i]>.5:PS[i]-=_vn[i]*.007*ss(-.008-SL,-.03-SL,(p-wr)@fa)
    elif p[2]<.3:PS[i]-=_vn[i]*.008*ss(ankle+.03,ankle+.055,p[2])
skin=mk('skin',[F[k] for k in sel],[FT[k] for k in sel],PS,mat('skin',(.8,.55,.43),.5),KEYS)
def repack(o,big=None,smart=False):
    me=o.data
    bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True)
    old=me.uv_layers[0] if me.uv_layers else None
    if old:old.name='old'
    nw=me.uv_layers.new(name='UVMap');me.uv_layers.active=nw
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    if smart:
        bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.006)
    else:
        bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale()
    bpy.ops.object.mode_set(mode='OBJECT')
    if big:
        nw=me.uv_layers['UVMap']
        for f in me.polygons:
            k=big(f.center)
            for li in f.loop_indices:nw.data[li].uv=nw.data[li].uv*k
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.pack_islands(rotate=False,margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
teeth=[k for k,g in enumerate(G) if g in('helper-upper-teeth','helper-lower-teeth')]
mk('teeth',[F[k] for k in teeth],None,P,mat('teeth',(.85,.8,.72),.25),None)
lash=[k for k,g in enumerate(G) if 'eyelashes' in g]
mk('lashes',[F[k] for k in lash],[FT[k] for k in lash],P,mat('lashes',(.05,.03,.02)),KEYS)
_l=bpy.data.objects['lashes'].data.uv_layers[0].data
for q in _l:q.uv=((q.uv[0]-.655)/.106,(q.uv[1]-.925)/.062)
# ---- eyes
L=open('high-poly.mhclo').read().split('\n');sc=[1,1,1];rows=[];on=False
for l in L:
    p=l.split()
    if len(p)==4 and p[0] in('x_scale','y_scale','z_scale'):
        a=V[int(p[1])]-V[int(p[2])];ax='xyz'.index(p[0][0]);sc[ax]=abs(a[ax])/float(p[3])
    if l.startswith('verts'):on=True;continue
    if on and len(p)==9:rows.append([float(x) for x in p])
    elif on and rows and p:break
r=np.array(rows);ii=r[:,:3].astype(int);EP=(V[ii]*r[:,3:6,None]).sum(1)+r[:,6:9]*np.array(sc);EP=conv(EP)
if WHO=='hp' and os.path.exists('hpfit_new.npz'): # dúhovka do stredu medzi viečka
    X_=np.load('hpfit_new.npz')['X'];oz=(X_[[159,386],2].mean()*.56+X_[[145,374],2].mean()*.44);dz=float(np.clip(oz-hd('eye.L')[2],-.006,.006))*.42;print('oko posun mm',dz*1000);EP[:,2]+=dz
ef=[];eft=[];euv=[]
for l in open('high-poly.obj'):
    p=l.split()
    if not p:continue
    if p[0]=='vt':euv.append([float(p[1]),float(p[2])])
    if p[0]=='f':
        q=[a.split('/') for a in p[1:]];ef.append([int(a[0])-1 for a in q]);eft.append([int(a[1])-1 for a in q])
ew={'eye.L':(EP[:,0]>0)*1.,'eye.R':(EP[:,0]<=0)*1.}
em=mat('eyes',(1,1,1),.05)
mk('eyes',ef,eft,EP,em,None,ew,np.array(euv))
# ---- pyjamas from tights helper
tf=[k for k,g in enumerate(G) if g=='helper-tights']
tv=sorted({i for k in tf for i in F[k]})
hipz=hd('upperleg01.L')[2];waist=hipz+.085
leg=W['thigh.L']+W['thigh.R']+W['shin.L']+W['shin.R']+W['foot.L']+W['foot.R']+W['toes.L']+W['toes.R']
armW=sum(W[b+s] for b in('upperarm','forearm','twist','hand') for s in('.L','.R'))+sum(W[b] for b in W if b.startswith('finger'))
def inshirt(i):
    p=P[i].copy();p[0]=abs(p[0])
    if armW[i]>.35:return True
    return hipz-.12<p[2]<neckz+.06
def inpants(i):
    return armW[i]<.2 and P[i][2]<waist+.05
sf=[k for k in tf if all(inshirt(i) for i in F[k])]
pf=[k for k in tf if all(inpants(i) for i in F[k])]
import bmesh
from mathutils import noise
bvb=BVHTree.FromPolygons([Vector(p) for p in P],[f for f,g in zip(F,G) if g=='body'])
def garment(name,ks,offs,cuts,mt,trim):
    o=mk(name,[F[k] for k in ks],None,P,mt);o.data.materials.append(trim)
    me=o.data;bm=bmesh.new();bm.from_mesh(me)
    bm.normal_update()
    N=[v.normal.copy() for v in bm.verts]
    for _ in range(3):
        N=[(N[v.index]+sum((N[e.other_vert(v).index] for e in v.link_edges),Vector())).normalized() for v in bm.verts]
    for v,n in zip(bm.verts,N):v.co+=n*offs(v.co)
    for _ in range(4):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1,use_grid_fill=True,smooth=.6)
    bm.normal_update()
    for co,no,test,tw in cuts:
        for d,clr in((tw,False),(0,True)):
            fs=[f for f in bm.faces if test(f.calc_center_median())]
            ge=set(fs)|{e for f in fs for e in f.edges}|{v for f in fs for v in f.verts}
            bmesh.ops.bisect_plane(bm,geom=list(ge),plane_co=Vector(co)-Vector(no)*d,plane_no=no,clear_outer=clr,dist=1e-5)
        for f in bm.faces:
            c=f.calc_center_median()
            if test(c) and (c-Vector(co)).dot(Vector(no))>-tw:f.material_index=1;f.smooth=True
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bm.normal_update()
    if name=='shirt' and WHO in('co','by','pr'): # stojatý golier, aby okolo krku nebola diera
        be=[e for e in bm.edges if e.is_boundary and all(abs(v.co.x)<.10 and v.co.z>neckz-.06 for v in e.verts)];H_={'co':.020,'by':.026,'pr':.024}[WHO]
        for st,(up,gap) in enumerate([(H_*.5,.55),(H_*.5,0.)]):
            x_=bmesh.ops.extrude_edge_only(bm,edges=be)['geom'];vs=[v for v in x_ if isinstance(v,bmesh.types.BMVert)];be=[e for e in x_ if isinstance(e,bmesh.types.BMEdge)]
            for v in vs:
                q=bvb.find_nearest(v.co+Vector((0,0,up)))[0];d_=v.co+Vector((0,0,up));t_=q+(d_-q).normalized()*.0045;v.co=t_.lerp(d_,gap)
            for f in x_:
                if isinstance(f,bmesh.types.BMFace):f.material_index=1;f.smooth=True
        bm.normal_update()
    for v in bm.verts:
        c=v.co;wv=folds(c,name) if not(WHO in('co','by','pr') and name=='shirt' and abs(c.x)<.10 and c.z>neckz-.03) else 0
        v.co+=v.normal*wv
    bm.to_mesh(me);bm.free();return o
el_=Vector(el);wr_=Vector(wr);sh_=Vector(hd('upperarm01.L'));kn=Vector(hd('lowerleg01.L'))
def folds(c,name):
    a=Vector((abs(c.x),c.y,c.z));sg=1 if c.x>0 else 7
    def g(p,r):return math.exp(-((a-p).length/r)**2)
    n=lambda q,s:noise.noise(Vector(q)*s)
    if name=='shirt':
        if a.x>.16:
            t=(a-sh_).dot(Vector(fa));w=n((t*3+.6*c.y,sg,c.z*.6),9)
            return .0045*w*(.35+g(el_,.06)*1.3+g(wr_,.05)*1.1)
        w=n((c.x*2.2+c.z*.9*(1 if c.x>0 else -1),c.y*1.2+sg,c.z*1.0),7)
        return .0035*w*(.5+g(sh_-Vector((.03,0,.06)),.07)*1.2)+.0045*n((c.x*3,c.y*3,c.z*.6+3),6)*ss(hipz+.16,hipz-.03,c.z)
    w=n((c.x*1.2+sg,c.y*1.4,c.z*2.8+.5*c.y),8)
    return .004*w*(.4+g(kn,.07)*1.2+g(Vector((kn.x,kn.y,ankle+.05)),.06)*1.6+.7*ss(hipz-.12,hipz-.02,c.z))
def so(c):
    ax=abs(c.x)
    if ax>.17:return .012+.005*min(1,(ax-.17)/.2)
    t=max(0,min(1,(neckz-c.z)/.35));return .005+(.007 if WHO=='hp' else .017)*t
def po(c):
    t=max(0,min(1,(waist-c.z)/.55));return .004+(.011 if WHO=='hp' else .017)*t
def tm(n,c):
    m=mat(n,c,.9);return m
nk=(0,hd('neck01')[1],neckz+.012)
shirt=garment('shirt',sf,so,[(nk,(0,-.38,.92),lambda c:abs(c.x)<.085 and c.z>neckz-.08,.013),
  (wr_-Vector(fa)*(.004+SL),Vector(fa),lambda c:c.x>.22,.016),((-(wr_-Vector(fa)*(.004+SL)).x,(wr_-Vector(fa)*(.004+SL)).y,(wr_-Vector(fa)*(.004+SL)).z),(-fa[0],fa[1],fa[2]),lambda c:c.x<-.22,.016),
  ((0,0,hipz-.03),(0,0,-1),lambda c:abs(c.x)<.2 and c.z<hipz+.08,.012)],tm('shirt',(.10,.17,.33)),tm('trim',(.75,.76,.78)))
pants=garment('pants',pf,po,[((0,0,waist),(0,0,1),lambda c:c.z>waist-.1,.0001),((0,0,ankle+.022),(0,0,-1),lambda c:c.z<.3,.014)],tm('pants',(.10,.17,.33)),bpy.data.materials['trim'])
# ---- socks
_so=[k for k in range(len(F)) if G[k]=='body' and all(P[i][2]<ankle+.075 and (W['foot.L'][i]+W['foot.R'][i]+W['toes.L'][i]+W['toes.R'][i]+W['shin.L'][i]+W['shin.R'][i])>.5 for i in F[k])]
_ps=P+_vn*.0030
if BU:_ps=P+_vn*.0125
_sk=mk('socks',[F[k] for k in _so],[FT[k] for k in _so],_ps,mat('socks',(.8,.8,.8),.95))
if 1: # tenisky: obal okolo chodidla
    import bmesh
    if BU:bpy.data.objects.remove(_sk)
    NS_='socks' if BU else 'shoes'
    if not BU:_ps=P+_vn*.0125
    bm=bmesh.new();side=[]
    for sg in 1,-1:
        b2=bmesh.new()
        for i_ in body:
            q=P[i_]
            if q[0]*sg>0 and q[2]<ankle+.035 and (W['foot.L'][i_]+W['foot.R'][i_]+W['toes.L'][i_]+W['toes.R'][i_]+W['shin.L'][i_]+W['shin.R'][i_])>.5:
                b2.verts.new((q[0],q[1],max(q[2],.0)))
        r_=bmesh.ops.convex_hull(b2,input=b2.verts[:]);bmesh.ops.delete(b2,geom=[v for v in b2.verts if not v.link_faces],context='VERTS')
        bmesh.ops.dissolve_limit(b2,angle_limit=.12,verts=b2.verts[:],edges=b2.edges[:]);bmesh.ops.triangulate(b2,faces=b2.faces[:])
        for _ in range(2):bmesh.ops.subdivide_edges(b2,edges=[e for e in b2.edges if e.calc_length()>.018],cuts=1,use_grid_fill=False);bmesh.ops.triangulate(b2,faces=b2.faces[:])
        for _ in range(3):bmesh.ops.smooth_vert(b2,verts=b2.verts[:],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        b2.normal_update();mm=bpy.data.meshes.new('t');
        for v in b2.verts:v.co+=v.normal*.010;v.co.z=max(v.co.z,-.004)
        b2.to_mesh(mm);b2.free();n0=len(bm.verts);bm.from_mesh(mm);side+=[sg]*(len(bm.verts)-n0)
    me_=bpy.data.meshes.new(NS_);bm.to_mesh(me_);bm.free();_sk=bpy.data.objects.new(NS_,me_);bpy.context.collection.objects.link(_sk);me_.materials.append(bpy.data.materials['socks']);me_.polygons.foreach_set('use_smooth',[True]*len(me_.polygons));me_.uv_layers.new(name='UVMap');_sk.parent=rig
    for nm_,sg in(('foot.L',1),('foot.R',-1)):_sk.vertex_groups.new(name=nm_).add([k for k,q in enumerate(side) if q==sg],1,'REPLACE')
# ---- hair cards
sm=skin.data;bv=BVHTree.FromObject(skin,bpy.context.evaluated_depsgraph_get())
hc=(hd('head')+tl('head'))/2
top=max(P[body,2]);eyez=hd('eye.L')[2];hcen=Vector((0,hd('head')[1]-.012,eyez+.022));headw=P[body][P[body,2]>eyez][:,0].max()
headw=max(headw,.0735) if WHO=='hp' else headw
front=min(P[i][1] for i in body if P[i][2]>eyez+.03)
back=max(P[i][1] for i in body if P[i][2]>eyez)
print('head',top,eyez,hcen,headw,front,back)
KH=.826 if MOM else headw/.0842
HL={'b1':.42,'b2':.30,'b3':1.15,'f1':.35,'dad':.42,'k1':.22,'drv':.30,'kk':.62,'co':.10,'by':1.,'pr':.5,'bb':.34}.get(BU,1.)
def scalp(p):
    a=(p.y-front)/(back-front) # 0 front 1 back
    x=abs(p.x)/headw
    line=eyez+ KH*((.053 if MOM else .061)-.026*max(0,x-.45)/.55 if a<.32 else .03-.0*a if a<.42 else .012 if a<.52 else -.006-.022*min(1,(a-.52)/.4))
    return p.z-line
tris=[];ar=[]
for f in sm.polygons:
    c=f.center
    if scalp(c)>0 and (c-hcen).length>.06 and f.normal.dot((c-hcen).normalized())>.1:
        vs=[sm.vertices[i].co for i in f.vertices];tris.append((vs,f.normal.copy()));ar.append(f.area)
ar=np.array(ar)/sum(ar)
hv=[];hf=[];hu=[]
whorl=Vector((.012,back-.045,top-.012))
def strand(root,n,L,w,lift):
    d=(root-whorl);d-=n*d.dot(n)
    if d.length<1e-4:d=Vector((1,0,0))
    d.normalize()
    side=n.cross(d);d=(d+side*(.55+rnd.gauss(0,.28))+Vector((.25,0,0))*(1 if root.y<hcen.y else 0)).normalized()
    lay=.011*rnd.random()**1.2;p=root-n*.002;pts=[p.copy()];dirv=(d*.75+n*lift).normalized();seg=9 if MOM else 5
    cl=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)))*.055
    for k in range(seg):
        dirv=(dirv+Vector((0,0,-.30 if MOM else -.26))+cl).normalized()
        p=p+dirv*L/seg
        q,nn,_,ds=bv.find_nearest(p)
        off=.003+lay+lift*.006*(k+1)/seg
        if q is not None:
            rad=(q-hcen).normalized()
            if (p-q).dot(rad)<off:p=q+rad*off
        pts.append(p.copy());dirv=(pts[-1]-pts[-2]).normalized()
    b=len(hv);u=rnd.randrange(4)/4
    for k,q in enumerate(pts):
        t=(pts[min(k+1,seg)]-pts[max(k-1,0)]).normalized();out=(q-hcen).normalized();s=t.cross(out)
        s=(s+out*rnd.gauss(0,.12)).normalized() if s.length>1e-3 else Vector((1,0,0))
        ww=w*(1-.45*(k/seg)**2)
        hv.append(q-s*ww/2);hv.append(q+s*ww/2);hu.append((u+.005,k/seg));hu.append((u+.245,k/seg))
    for k in range(seg):hf.append((b+2*k,b+2*k+1,b+2*k+3,b+2*k+2))
BUN=MOM or WHO in('g2','gr');NH=4700 if WHO=='hp' else 1100 if WHO=='bb' else 420 if WHO=='co' else 2100 if WHO=='by' else (2600 if BUN or WHO in('g1','my') else 2300) if BU else 3600 if HS else 3300
def ribbon(pts,w,cen):
    tw_=rnd.gauss(0,.16)
    b=len(hv);u=rnd.randrange(4)/4;sg=len(pts)-1
    for k,q in enumerate(pts):
        t=(pts[min(k+1,sg)]-pts[max(k-1,0)]).normalized();out=(q-cen).normalized();sd=t.cross(out)
        sd=(sd+out*(tw_ if WHO=='hp' else rnd.gauss(0,.10))).normalized() if sd.length>1e-3 else Vector((1,0,0))
        hv.append(q-sd*w/2);hv.append(q+sd*w/2);hu.append((u+.005,k/sg*.8));hu.append((u+.245,k/sg*.8))
    for k in range(sg):hf.append((b+2*k,b+2*k+1,b+2*k+3,b+2*k+2))
if WHO=='hp':
    def _bv(o):return BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
    bvS=_bv(shirt)
def smp(P_,n):
    o=[];m=len(P_)-1
    for i in range(n):
        t=i/(n-1)*m;k=min(int(t),m-1);f=t-k;a,b,c,d=P_[max(k-1,0)],P_[k],P_[k+1],P_[min(k+2,m)]
        o.append(.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return o
def smo(pts,n=2):
    for _ in range(n):pts=[pts[0]]+[(pts[i-1]+pts[i]*2+pts[i+1])/4 for i in range(1,len(pts)-1)]+[pts[-1]]
    return pts
def hpin(): # výplň za krkom
    K=KH;a=rnd.uniform(-1,1)*1.25;r=headw*rnd.uniform(.72,1.05);x0=math.sin(a)*r;y0=hcen.y+.012*K+math.cos(a)*r;z0=eyez-rnd.uniform(.0,.03)*K;pts=[];ph=rnd.uniform(0,6);Lz=neckz-rnd.uniform(.10,.19)
    for k in range(15):
        t=k/14;z_=z0+(Lz-z0)*t;p=Vector((x0*(1+.35*t)+math.sin(t*9+ph)*.005*t,y0+.012*t+math.cos(t*9+ph)*.004*t,z_));
        if z_<neckz+.06:
            q,nn,_,ds=bvS.find_nearest(p)
            if q is not None and (p-q).dot(nn)<.007:p=q+nn*.007
        pts.append(p)
    ribbon(smo(pts,1),.0125*K,hcen)
def hpst(r0,n): # dlhé vlnité vlasy, cestička v strede, ofina do strán
    K=KH;px=-.008*K;sg=1 if r0.x+rnd.gauss(0,.003)>px else -1;lay=(.0015+.011*rnd.random()**1.1+(.004*rnd.random() if rnd.random()<.05 else 0))*K;g=lambda q:rnd.gauss(0,q)*K
    if r0.y<hcen.y-.050*K and abs(r0.x-px)<.052*K and scalp(r0)>.009*K and rnd.random()<.85:
        e=rnd.random();w=rnd.uniform(-1,1)
        q=[r0-n*.002,r0+Vector((sg*.010*K,-.012*K-lay*.5,.006*K)),Vector((sg*(.040+.010*w)*K,front-.012*K-lay*.5,eyez+(.046+.008*w)*K)),Vector((sg*(.071+.006*w)*K,front+.008*K-lay*.4,eyez+(.004+.01*w)*K)),Vector((sg*(.087+.004*w)*K,front+.030*K,eyez-(.045+.012*w)*K)),Vector((sg*(.090+.006*w)*K,front+.034*K,eyez-(.082+.05*e)*K)),Vector((sg*(.102+.006*w)*K,front+.030*K,eyez-(.108+.06*e)*K))]
        q=[a+Vector((g(.0022),g(.0022),g(.0022))) if i else a for i,a in enumerate(q)];pts=[]
        for a in smp(q,12):
            b_,nn,_,ds=bv.find_nearest(a);rad=(a-hcen).normalized()
            if (a-b_).dot(nn)<.004*K:a=b_+nn*.005*K
            pts.append(a)
        ribbon(smo(pts),.0070*K*(.6+.6*rnd.random()),hcen);return
    yc=(front+back)/2+.002;Ry=(back-front)/2*1.07+lay;rx=headw*.93+lay*1.1;cz_=eyez+.012*K;rz=top-cz_-.001+lay;st=.0150*K
    Lz=neckz-(.150+.03*rnd.gauss(0,1)+.05*rnd.random());ph=rnd.choice((0,.9,1.8))+rnd.gauss(0,.35)+(sg>0)*1.1;am=rnd.uniform(.9,1.7);yw=yc+.030*K;th0=math.radians(rnd.uniform(-9,55) if rnd.random()<.8 else rnd.uniform(-9,5));wb=rnd.gauss(0,.0012);pts=[]
    front_=rnd.random()<.62;sg=1 if rnd.random()<.5 else -1
    if front_:y0=yc-Ry*.86+(yw-yc+Ry*.86)*rnd.random();dr=(.050*rnd.uniform(.25,1)*max(0,(yc-y0)/Ry)+.006)*K
    else:fi=math.radians(rnd.uniform(-88,88));sg=1 if fi>0 else -1
    for k in range(12):
        th=th0+(math.radians(97)-th0)*k/11;sn,cs=math.sin(th),math.cos(th)
        if front_:
            y_=y0+dr*max(0,sn)**2;f=math.sqrt(max(.05,1-((y_-yc)/Ry)**2));p=Vector((px+sg*rx*f*sn,y_,cz_+rz*f**.9*cs))
        else:f=math.sqrt(1-((yw-yc)/Ry)**2);p=Vector((rx*math.sin(fi)*sn*(f+(1-f)*.3),yw+(yc+Ry-yw)*math.cos(fi)*sn,cz_+rz*f**.9*cs))
        p.y+=wb*k*.3
        q,nn,_,ds=bv.find_nearest(p);rad=(p-hcen).normalized()
        if (p-q).dot(nn)<.0025+lay*.4:p=q+nn*(.0025+lay*.4)
        pts.append(p.copy())
    fr=p.y<hcen.y-.005*K;ch=rnd.random()<(.75 if fr else .30);x_w=abs(p.x-hcen.x);p0=p.copy()
    for k in range(34):
        if p.z<Lz:break
        t=max(0,min(1,(cz_-p.z)/(.20*K)));p=p+Vector((sg*.0007*K*(1+1.5*t),.0004*K,-st))
        wv=math.sin((eyez-p.z)/K*46+ph)*am*t*.0085*K;p.x+=sg*wv*(.4+.6*t);p.y+=math.cos((eyez-p.z)/K*46+ph)*am*t*.0070*K
        if p.z<neckz+.06:p.y+=(-.0058 if ch else .0050)*K;xm=(.074+lay*1.6)*K+.012*t;p.x=sg*min(abs(p.x),max(xm,abs(p.x)*.93))
        elif ch:p.y-=.0008*K
        if p.z>neckz-.01 and p.y<hcen.y-.030*K and abs(p.x)<headw*.93:p.x=sg*(headw*.93+lay*.5);p.y=max(p.y,hcen.y-.055*K)
        if p.z<neckz+.06:
            q,nn,_,ds=bvS.find_nearest(p)
            if q is not None and (p-q).dot(nn)<.006+lay*.55 and ds<.12:p=q+nn*(.006+lay*.55)
        pts.append(p.copy())
    if len(pts)>5:
        pts=smo(pts,2)
        if len(pts)>22:pts=pts[:2]+pts[4:12:3]+pts[12:-1:2]+pts[-1:]
        ribbon(pts,1.25*.0078*K*(.6+.8*rnd.random()),Vector((hcen.x,hcen.y,hcen.z)))
bun=Vector((0,back+.014,eyez+.052))
for i in np.random.choice(len(tris),NH,p=ar):
    vs,n=tris[i];ws=np.random.dirichlet([1]*len(vs));r0=sum((v*float(a) for v,a in zip(vs,ws)),Vector())
    if WHO in('g1','my'): # dlhé rovné vlasy s cestičkou
        px=.010;sg=1 if r0.x>px else -1;p=r0-n*.002;pts=[p.copy()];lay=.002+.012*rnd.random();Lz=neckz-.045+rnd.gauss(0,.018)+.03*rnd.random()
        fr_=r0.y<hcen.y-.045;j=rnd.gauss(0,.006)
        for k in range(16):
            if p.z<Lz:break
            rd=(p-hcen).normalized();hz=max(0,min(1,(p.z-eyez)/.07))
            d=Vector((sg*(.95*hz+.02),(.42 if fr_ else .20)*hz+.03,-.35-.9*(1-hz)));d=d-rd*min(0,d.dot(rd))*1.0;d=(d.normalized()+Vector((rnd.gauss(0,.03),rnd.gauss(0,.03),0))).normalized();p=p+d*.018
            if p.z>eyez-.045:
                q,nn,_,ds=bv.find_nearest(p);rad=(q-hcen).normalized()
                dd_=(p-q).dot(rad);p=q+rad*max(lay+.003,min(dd_,lay+.007))
            hx=.066+lay*.8;ang=math.atan2(p.x-hcen.x,p.y-hcen.y);rr=math.hypot(p.x-hcen.x,p.y-hcen.y-.012);mn_=(headw*1.02+lay)*min(1,max(0,(eyez+.02-p.z)/.03))
            if rr<mn_:f_=mn_/max(rr,1e-4);p.x=hcen.x+(p.x-hcen.x)*f_;p.y=hcen.y+.012+(p.y-hcen.y-.012)*f_
            mx_=headw*1.05+.004+lay*1.5;rr=math.hypot(p.x-hcen.x,p.y-hcen.y-.012)
            if rr>mx_:f_=mx_/rr;p.x=hcen.x+(p.x-hcen.x)*f_;p.y=hcen.y+.012+(p.y-hcen.y-.012)*f_
            if p.z<eyez+.03 and p.y<hcen.y-.030 and abs(p.x)<headw*.98:p.x=sg*(headw*.98+lay*.6);p.y=max(p.y,hcen.y-.052)
            pts.append(p.copy())
        if len(pts)>4:ribbon(pts,.0115*(.7+.6*rnd.random()),Vector((hcen.x,hcen.y,min(p.z+.05,hcen.z))) if 0 else hcen)
        continue
    if WHO=='hp':hpst(r0,n);continue
    if WHO=='co' and (r0.z>eyez+.032 or r0.y<hcen.y+.022):continue
    if WHO=='by':
        if abs(r0.x)>.034 or r0.z<eyez+.045:
            continue
        p=r0-n*.002;pts=[p.copy()];lay=.004+.012*rnd.random();tie=Vector((0,back+.004,eyez+.062));L=min((tie-r0).length*1.1,.16)
        for k in range(8):
            d=(tie-p).normalized()+Vector((0,0,.55*(1-k/5) if k<5 else 0))+Vector((rnd.gauss(0,.04),rnd.gauss(0,.04),rnd.gauss(0,.03)));p=p+d.normalized()*L/8;q,nn,_,ds=bv.find_nearest(p);rad=(q-hcen).normalized();l2=lay*min(1,(k+1)/3)+.002
            if (p-q).dot(rad)<l2 or (p-q).dot(rad)<.02:p=q+rad*l2
            pts.append(p.copy())
        ribbon(pts,.011*(.7+.6*rnd.random()),hcen);continue
    if BUN: # vlasy stiahnuté do drdola
        p=r0-n*.002;pts=[p.copy()];lay=.0015+.007*rnd.random();D=(bun-r0).length;L=min(D*1.15,.10+.05*rnd.random());sw=Vector((0,0,.35+.2*rnd.random()))*min(1,max(0,(hcen.y+.02-r0.y)/.05))
        for k in range(6):
            d=(bun-p).normalized()+sw*(1-k/6)+Vector((rnd.gauss(0,.04),rnd.gauss(0,.04),rnd.gauss(0,.04)));p=p+d.normalized()*L/6
            q,nn,_,ds=bv.find_nearest(p);rad=(q-hcen).normalized();o_=(p-q).dot(rad);lay2=lay*min(1,(k+1)/2)+.0015
            if o_<lay2 or o_<.02:p=q+rad*lay2
            pts.append(p.copy())
        ribbon(pts,.010*(.7+.6*rnd.random()),hcen);continue
    if HS:
        s=scalp(r0);edge=min(1,max(.3,s/.03));px=.032;p=r0-n*.002;pts=[p.copy()];lay=.002+.011*rnd.random();sg=1 if r0.x>px else -1
        top_=max(0,min(1,(r0.z-eyez-.05)/.05))
        L=(.075 if r0.y<hcen.y+.01 else .050)*(.8+.35*rnd.random())*(.5+.5*edge)
        for k in range(6):
            rd=(p-hcen).normalized()
            if HS==1:d=Vector((sg*.95,(.10 if r0.y<hcen.y-.02 else .55)-.25*top_*(sg<0),-.30-.5*(k/6)))
            else:d=Vector((p.x*1.2,1.0,(.55 if r0.y<hcen.y-.045 else .0)*(1-k/4)-.12*k/3))
            d=d-rd*d.dot(rd);d=(d.normalized()+Vector((rnd.gauss(0,.05),rnd.gauss(0,.05),rnd.gauss(0,.05)))).normalized();p=p+d*L/6
            q,nn,_,ds=bv.find_nearest(p);rad=(q-hcen).normalized();t_=(k+1)/6
            up=lay*min(1,(k+1)/2)+.002+((.016*math.sin(math.pi*min(1,t_*.9))*top_*(1 if r0.y<hcen.y+.01 else .4)) if HS==2 else .010*top_*math.sin(math.pi*t_*.8)*(sg<0))
            if (p-q).dot(rad)<up or (p-q).dot(rad)<.03:p=q+rad*up
            pts.append(p.copy())
        ribbon(pts,.0105*(.7+.6*rnd.random()),hcen);continue
    s=scalp(r0);edge=min(1,max(.25,s/.03))
    isf=r0.y<hcen.y-.03
    L=HL*(.080 if isf else .046)*(.8+.45*rnd.random())*(.45+.55*edge)
    nn=((r0-hcen).normalized()+n).normalized()
    strand(r0,nn,L,.0115*(1.25 if BU else 1)*(.7+.6*rnd.random()),(.05+.17*rnd.random())*(.6+.4*edge))
if WHO=='hp':
    for _ in range(800):hpin()
if BUN: # pár voľných pramienkov pri spánkoch
    cand=[(v,n) for v,n in tris if v[0].y<hcen.y-.012 and abs(v[0].x)/headw>.62]
    for _ in range(90):
        v,n=rnd.choice(cand);p=v[0].copy();pts=[p.copy()];sg=1 if p.x>0 else -1;L=rnd.uniform(.05,.11)
        for k in range(6):
            p=p+Vector((sg*.004*(1-k/3)+rnd.gauss(0,.0015),.002+rnd.gauss(0,.001),-L/6));q,nn,_,ds=bv.find_nearest(p);rad=Vector((q.x-hcen.x,q.y-hcen.y,0)).normalized()
            if (p-q).dot(rad)<.004:p=q+rad*.004
            pts.append(p.copy())
        ribbon(pts,.006,hcen)
def beard(n_,zone,L0,w_=.006,dn=(0,-.25,-1.)):
    cand=[]
    for f in sm.polygons:
        c=f.center
        if zone(c) and f.normal.y<.35:cand.append(([sm.vertices[i].co for i in f.vertices],f.normal.copy(),f.area))
    a_=np.array([c[2] for c in cand]);a_/=a_.sum()
    for i in np.random.choice(len(cand),n_,p=a_):
        vs,n,_=cand[i];ws=np.random.dirichlet([1]*len(vs));p=sum((v*float(a) for v,a in zip(vs,ws)),Vector())-n*.001;pts=[p.copy()];sg=1 if p.x>0 else -1;L=L0*rnd.uniform(.6,1.15);D_=(Vector(dn)+Vector((sg*.25+rnd.gauss(0,.15),rnd.gauss(0,.1),0))+n*.55).normalized()
        for k in range(4):
            p=p+D_*L/4;D_=(D_+Vector((0,.04,-.22))).normalized();q,nn,_,ds=bv.find_nearest(p)
            if (p-q).dot(nn)<.0025:p=q+nn*.0025
            pts.append(p.copy())
        ribbon(pts,w_,Vector((0,hcen.y,p.z)))
mz_=float(np.mean([P[i][2] for k in teeth for i in F[k]]))
if WHO=='co':beard(620,lambda c:mz_+.008*KH<c.z<mz_+.026*KH and abs(c.x)<.034*KH and c.y<hcen.y-.06,.020,.007,(0,-.35,-.9))
if WHO=='by':
    beard(900,lambda c:mz_-.060*KH<c.z<mz_-.014*KH and abs(c.x)<.021*KH and c.y<hcen.y-.045,.026,.006);beard(260,lambda c:mz_+.010*KH<c.z<mz_+.022*KH and abs(c.x)<.027*KH and c.y<hcen.y-.06,.011,.005,(0,-.2,-.9))
    for _ in range(420):
        a=rnd.random()*6.283;z0=rnd.uniform(-1,1)*.85;r_=.022*(.82+.25*rnd.random());sp=rnd.uniform(-.35,.35);pts=[];bn=Vector((0,back+.016,eyez+.066))
        for k in range(6):
            t=a+k*.28;zz_=max(-.97,min(.97,z0+sp*k/6));rr=math.sqrt(1-zz_*zz_);pts.append(bn+Vector((math.cos(t)*rr*r_*1.1,zz_*r_*.9,math.sin(t)*rr*r_*1.1)))
        ribbon(pts,.008,bn)
if WHO=='g2': # vrkoč
    for _ in range(520):
        a=rnd.random()*6.283;r=.017*math.sqrt(rnd.random());p=bun+Vector((math.cos(a)*r,-.006,math.sin(a)*r));pts=[p.copy()];w_=rnd.uniform(.8,1.1);L=.19*rnd.uniform(.75,1.05)
        for k in range(8):
            t=(k+1)/8;sp=math.sin(math.pi*min(1,t*1.1))*.016*(1-t*.5);pts.append(bun+Vector((math.cos(a)*(r+sp)*w_,.030*math.sin(min(1,t*2.2)*math.pi/2)+math.sin(a)*(r+sp)*.8,-L*t**1.15+.012*math.sin(math.pi*t))))
        ribbon(pts,.010,bun+Vector((0,.01,-.08)))
if MOM or WHO=='gr':
    for _ in range(420):
        a=rnd.random()*6.283;z0=rnd.uniform(-1,1)*.85;r=.027*(.82+.25*rnd.random());sp=rnd.uniform(-.35,.35);pts=[]
        for k in range(6):
            t=a+k*.28;zz_=max(-.97,min(.97,z0+sp*k/6));rr=math.sqrt(1-zz_*zz_);pts.append(bun+Vector((math.cos(t)*rr*r*1.1,zz_*r*.8,math.sin(t)*rr*r*1.1)))
        ribbon(pts,.009,bun)
me=bpy.data.meshes.new('hair');me.from_pydata(hv,[],hf);ho=bpy.data.objects.new('hair',me);bpy.context.collection.objects.link(ho)
l=me.uv_layers.new(name='UVMap')
for lp in me.loops:l.data[lp.index].uv=hu[lp.vertex_index]
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(mat('hair',(.16,.09,.045),.5))
repack(skin,lambda c:2.3 if c.z>neckz-.05 and abs(c.x)<.2 else 1.0)
repack(shirt,smart=True);repack(pants,smart=True)
# round normals: blend toward head-sphere normals
ns=[]
for v in me.vertices:
    ns.append((v.normal*((.30 if WHO=='hp' else 0)*(1 if v.normal.dot(v.co-hcen)>0 else -1))+(v.co-(hcen if WHO!='hp' else Vector((hcen.x,hcen.y+.02,max(min(hcen.z,v.co.z+.02),neckz-.1))))).normalized()).normalized())
me.normals_split_custom_set_from_vertices(ns)
if WHO=='hp':
    g1_,g2_=ho.vertex_groups.new(name='head'),ho.vertex_groups.new(name='spine01')
    for i,q in enumerate(hv):
        t=ss(neckz+.045,neckz-.06,q[2]);g1_.add([i],1-t+1e-4,'REPLACE');g2_.add([i],t+1e-4,'REPLACE')
else:ho.vertex_groups.new(name='head').add(range(len(hv)),1,'REPLACE')
ho.parent=rig
for o in bpy.data.objects:
    if o.type=='MESH':
        m=o.modifiers.new('arm','ARMATURE');m.object=rig
DOT={}
if WHO=='hp':
    Lo=[];wr0=hd('wrist.R');ef_=(hd('lowerarm01.R')-wr0);ef_/=np.linalg.norm(ef_)
    for t_,o_ in((.022,.004),(.038,-.002),(.050,-.006)):
        q,nn,_,ds=bv.ray_cast(Vector(wr0+ef_*t_)+Vector((0,-.06,o_)),Vector((0,1,0)));Lo.append([*(q or Vector(wr0)),.0034])
    DOT={'dots':Lo,'rim':[[float(c) for c in P[i]] for i in sorted({i for k in lash for i in F[k]})]}
json.dump({**DOT,'eyez':float(eyez),'top':float(top),'front':float(front),'back':float(back),'headw':float(headw),'hcen':list(hcen),'neckz':float(neckz),'hipz':float(hipz),'ankle':float(ankle)},open(WHO+'.json','w'))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/'+WHO+(str(HS) if HS else '')+'.blend')
for o in bpy.data.objects:
    if o.type=='MESH':print(o.name,len(o.data.vertices))
