import bpy,bmesh,math,json,random
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
SC=bpy.context.scene;R=random.Random(4);MT={};GR={}
def mt(n,c,r=.6,m=0,tr=0,em=0):
    if n in MT:return MT[n]
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];c=tuple(int(c[i:i+2],16)/255 for i in(0,2,4));l=tuple(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4 for v in c)
    b.inputs['Base Color'].default_value=(*l,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if tr:b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.02
    if em:b.inputs['Emission Color'].default_value=(*l,1);b.inputs['Emission Strength'].default_value=em
    M['c']=[*l];M['r']=r;M['m']=m;MT[n]=M;return M
def ob(n,V,F,m,g=None,uv=None,sm=1,mi=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],F)
    for q in(m if isinstance(m,list) else [m]):me.materials.append(MT[q])
    if mi:
        for p,k in zip(me.polygons,mi):p.material_index=k
    me.update();o=bpy.data.objects.new(n,me);SC.collection.objects.link(o)
    if uv:
        l=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            for i in p.loop_indices:l.data[i].uv=uv[me.loops[i].vertex_index]
    for p in me.polygons:p.use_smooth=bool(sm)
    if g:GR.setdefault(g,[]).append(o)
    return o
def act(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def mod(o,t,**k):
    m=o.modifiers.new('m',t)
    for a,b in k.items():setattr(m,a,b)
    act(o);bpy.ops.object.modifier_apply(modifier=m.name);return o
def norms(o):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def boo(a,b,op='DIFFERENCE',keep=0,s='EXACT'):
    m=a.modifiers.new('b','BOOLEAN');m.operation=op;m.object=b;m.solver=s
    if s=='EXACT':m.material_mode='TRANSFER'
    act(a);bpy.ops.object.modifier_apply(modifier=m.name)
    if not keep:bpy.data.objects.remove(b)
    return a
def dup(o,n=None):
    q=o.copy();q.data=o.data.copy();SC.collection.objects.link(q);return q
XF=[Matrix()]
class at:
    def __init__(s,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)):s.m=Matrix.LocRotScale(Vector(loc),__import__('mathutils').Euler([math.radians(a) for a in rot]),Vector(sc))
    def __enter__(s):XF.append(XF[-1]@s.m)
    def __exit__(s,*a):XF.pop()
def place(o):o.data.transform(XF[-1]);(XF[-1].determinant()<0 and o.data.flip_normals());return o
def bx(a,b,m,r=.0,g='I',seg=3,sub=0):
    a,b=[min(p) for p in zip(a,b)],[max(p) for p in zip(a,b)]
    V=[(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=ob('bx',V,F,m,g,sm=r>0)
    if sub:mod(o,'SUBSURF',subdivision_type='SIMPLE',levels=sub,render_levels=sub)
    if r:mod(o,'BEVEL',width=min(r,.49*min(b[i]-a[i] for i in range(3))),segments=seg,limit_method='ANGLE')
    return place(o)
def prism(P,ax,a,b,m,g=None,r=0,seg=2):# polygón v rovine kolmej na os ax
    f={'y':lambda p,t:(p[0],t,p[1]),'x':lambda p,t:(t,p[0],p[1]),'z':lambda p,t:(p[0],p[1],t)}[ax];n=len(P)
    o=norms(ob('pr',[f(p,a) for p in P]+[f(p,b) for p in P],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,g,sm=r>0))
    if r:mod(o,'BEVEL',width=r,segments=seg,limit_method='ANGLE')
    return place(o)
def cy(a,b,r,m,g='I',n=20,r2=None,bev=0):
    a,b=Vector(a),Vector(b);d=b-a;q=d.to_track_quat('Z','Y');r2=r if r2 is None else r2;V=[];F=[]
    for k,(c,rr) in enumerate(((a,r),(b,r2))):V+=[c+q@Vector((rr*math.cos(i/n*6.28318),rr*math.sin(i/n*6.28318),0)) for i in range(n)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=ob('cy',V,F,m,g)
    if bev:mod(o,'BEVEL',width=bev,segments=2,limit_method='ANGLE')
    return place(o)
def smooth(P,n):# Catmull-Rom
    P=[Vector(p) for p in P];O=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(n):
            t=k/n;O.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return O+[P[-1]]
def tb(P,r,m,g='I',n=10,sm=0,cl=0,cap=1):
    P=smooth(P,sm) if sm else [Vector(p) for p in P];N=len(P);V=[];F=[];up=None
    for i,p in enumerate(P):
        if cl:t=(P[(i+1)%N]-P[i-1]).normalized()
        else:t=(P[min(i+1,N-1)]-P[max(i-1,0)]).normalized()
        if up is None:up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized();s=t.cross(up);rr=r(i/(N-1)) if callable(r) else r
        V+=[p+(up*math.cos(k/n*6.28318)+s*math.sin(k/n*6.28318))*rr for k in range(n)]
    for i in range(N if cl else N-1):
        j=(i+1)%N;F+=[(i*n+k,i*n+(k+1)%n,j*n+(k+1)%n,j*n+k) for k in range(n)]
    if not cl and cap:F+=[tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]
    return place(ob('tb',V,F,m,g))
def la(P,m,c=(0,0,0),ax='z',g='I',n=28,uvs=None):
    f={'z':lambda r,h,a:(c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]+h),'x':lambda r,h,a:(c[0]+h,c[1]+r*math.cos(a),c[2]+r*math.sin(a)),'y':lambda r,h,a:(c[0]+r*math.sin(a),c[1]+h,c[2]+r*math.cos(a))}[ax]
    V=[f(r,h,k/n*6.28318) for r,h in P for k in range(n)];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)]
    o=ob('la',V,F,m,g);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return place(o)
def loft(S,m,g=None,cap=1,cl=1):# zoznam rezov s rovnakym poctom bodov
    n=len(S[0]);V=[p for s in S for p in s];F=[]
    for i in range(len(S)-1):F+=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for k in range(n if cl else n-1)]
    if cap:F+=[tuple(range(n))[::-1],tuple(range((len(S)-1)*n,len(S)*n))]
    return norms(place(ob('lf',V,F,m,g)))
def li(P,x):
    if x<=P[0][0]:return P[0][1]
    for (a,b),(c,d) in zip(P,P[1:]):
        if x<=c:return b+(d-b)*(x-a)/(c-a)
    return P[-1][1]
def ls(P,x):
    if x<=P[0][0]:return P[0][1]
    for (a,b),(c,d) in zip(P,P[1:]):
        if x<=c:t=(x-a)/(c-a);t=t*t*(3-2*t);return b+(d-b)*t
    return P[-1][1]
AT={}
def pl(n,c,u,v,w,h,m='atl',g='I'):# obrazok z atlasu: stred, smer doprava, smer hore
    c,u,v=Vector(c),Vector(u).normalized(),Vector(v).normalized();a=AT[n];return place(ob('pl',[c-u*w/2-v*h/2,c+u*w/2-v*h/2,c+u*w/2+v*h/2,c-u*w/2+v*h/2],[(0,1,2,3)],m,g,uv=[(a[0],a[1]),(a[2],a[1]),(a[2],a[3]),(a[0],a[3])],sm=0))
def cush(c,s,m,g='I',r=.05,lv=2,puff=.0,**k):# vankus: box so subdiv
    a=[c[i]-s[i]/2 for i in range(3)];b=[c[i]+s[i]/2 for i in range(3)];o=bx(a,b,m,0,g);XM=XF[-1];mod(o,'BEVEL',width=r,segments=3,limit_method='NONE')
    for p in o.data.polygons:p.use_smooth=True
    return o
