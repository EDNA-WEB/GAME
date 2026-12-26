import bpy,sys,json,math,numpy as np;sys.path.insert(0,'.')
import os
os.makedirs('web',exist_ok=True)
buf=bytearray();hd={'mesh':[],'mats':{}}
def put(a):
    global buf
    while len(buf)%4:buf+=b'\0'
    o=len(buf);buf+=a.tobytes();return [o,int(a.size)]
def mesh(o,uvs,skin=None,morph=None,cn=True):
    me=o.data;me.calc_loop_triangles();nl=len(me.loops);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    lv=np.zeros(nl,np.int32);me.loops.foreach_get('vertex_index',lv);nn=np.array([c.vector for c in me.corner_normals],np.float32)
    U=[]
    for u in uvs:
        a=np.zeros(nl*2,np.float32)
        if u and u in me.uv_layers:me.uv_layers[u].data.foreach_get('uv',a)
        U.append(a.reshape(-1,2))
    nt=len(me.loop_triangles);tl=np.zeros(nt*3,np.int32);me.loop_triangles.foreach_get('loops',tl);pi=np.zeros(nt,np.int32);me.loop_triangles.foreach_get('polygon_index',pi);mi=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mi);tm=mi[pi]
    key=np.hstack([lv[:,None],np.round(nn*60).astype(np.int32)]+[np.round(u*16384).astype(np.int32) for u in U]);key=np.ascontiguousarray(key)
    _,fi,inv=np.unique(key.view([('',key.dtype)]*key.shape[1]).ravel(),return_index=True,return_inverse=True);inv=inv.ravel()
    V=lv[fi];n=len(fi);order=np.argsort(tm,kind='stable');T=inv[tl].reshape(-1,3)[order];tm=tm[order]
    mn,mx=co[V].min(0),co[V].max(0);e={'n':o.name,'c':n,'mn':mn.tolist(),'sz':(mx-mn+1e-9).tolist()}
    e['p']=put(np.round((co[V]-mn)/(mx-mn+1e-9)*65535).astype(np.uint16));e['nr']=put(np.round(np.hstack([nn[fi],np.zeros((n,1))])*127).astype(np.int8));e['uv']=put(U[0][fi].astype(np.float32))
    if len(U)>1:e['lm']=put(np.round(np.clip(U[1][fi],0,1)*65535).astype(np.uint16))
    e['i']=put(T.astype(np.uint32).ravel());g=[];s=0
    for m in np.unique(tm):
        c=int((tm==m).sum());g.append([s*3,c*3,o.material_slots[int(m)].name.split('.')[0]]);s+=c
    e['g']=g
    if skin:
        W=np.zeros((len(co),len(skin)),np.float32);nm=[g.name for g in o.vertex_groups]
        for v in me.vertices:
            for q in v.groups:W[v.index,skin.index(nm[q.group])]=q.weight
        ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=w.sum(1,keepdims=True)+1e-9;e['si']=put(ix[V].astype(np.uint8));w8=np.round(w*255).astype(np.int32);w8[:,0]+=255-w8.sum(1);e['sw']=put(w8[V].astype(np.uint8))
    if morph:
        kb=me.shape_keys.key_blocks;B=np.zeros(len(co)*3,np.float32);kb['Basis'].data.foreach_get('co',B);e['mo']=[]
        for k in morph:
            a=B.copy();kb[k].data.foreach_get('co',a);e['mo'].append(put(np.round((a-B).reshape(-1,3)[V]*1e6/2).astype(np.int16)))
    hd['mesh'].append(e);print(o.name,n,len(T),g)
bpy.ops.wm.open_mainfile(filepath='room.blend')
import bmesh
f=bpy.data.objects['furn'];bm=bmesh.new();bm.from_mesh(f.data);nm=[s.name if not s.material else s.material.name for s in f.material_slots]
bmesh.ops.delete(bm,geom=[q for q in bm.faces if (nm[q.material_index]=='denim' or nm[q.material_index]=='red') and q.calc_center_median().y<-1.35 and q.calc_center_median().x>1.3 and q.calc_center_median().z<.6],context='FACES');bm.to_mesh(f.data);bm.free()
def pill(a,b,bev,mn,ob=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=[(a[i]+b[i])/2+v.co[i]*(b[i]-a[i]) for i in range(3)]
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=7,affect='EDGES',profile=.5);me=bpy.data.meshes.new('x');bm.to_mesh(me);bm.free();o=bpy.data.objects.new(mn,me);bpy.context.collection.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(bpy.data.materials[mn]);l=me.uv_layers.new(name='UVMap')
    for i,lp in enumerate(me.loops):
        c=me.vertices[lp.vertex_index].co;l.data[i].uv=(c.x*3+c.y*3,c.z*3)
    return o
bag=[pill((-.93,-1.74,.004),(-.55,-1.49,.44),.085,'denim'),pill((-.885,-1.52,.05),(-.595,-1.445,.235),.036,'denim'),pill((-.85,-1.66,.41),(-.63,-1.64,.47),.009,'red'),pill((-.90,-1.515,.30),(-.58,-1.487,.312),.005,'red')]
bpy.ops.object.select_all(action='DESELECT')
for o in bag:o.select_set(True)
bpy.context.view_layer.objects.active=bag[0];bpy.ops.object.join();bpy.context.object.name='bag'
from mathutils import Vector
def split(src,name,test,keep=True):
    o=bpy.data.objects[src];me=o.data.copy();n=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(n);mn=[s.material.name for s in o.material_slots]
    for ob,inv in((o,False),(n,True)):
        bm=bmesh.new();bm.from_mesh(ob.data);bm.faces.ensure_lookup_table()
        d=[f for f in bm.faces if bool(test(f.calc_center_median(),mn[f.material_index],f.normal))!=inv];bmesh.ops.delete(bm,geom=d,context='FACES');bm.to_mesh(ob.data);bm.free()
    return n
leaf=lambda x0,x1,hx:(lambda c,m,n:(m=='birch' and x0-.001<c.x<x1+.001 and -1.2425<c.y<-1.2215 and c.z<2.01) or (m=='metal' and abs(c.x-hx)<.012 and -1.23<c.y<-1.20 and .9<c.z<1.2))
split('furn','doorL',leaf(-2.055,-1.565,-1.60));split('furn','doorR',leaf(-1.555,-1.065,-1.52))
split('furn','_x1',lambda c,m,n:m=='white' and abs(c.y+1.24)<.002 and n.y>.9 and -2.08<c.x<-1.04)
split('furn','_x2',lambda c,m,n:m=='white' and (c-Vector((.55,-1.35,.11))).length<.125)
split('furn','_x3',lambda c,m,n:m in('walnut','dark','white','metal') and 1.42<c.x and .55<c.y<1.45 and c.z<1.34)
split('furn','toy',lambda c,m,n:m in('white','red') and (c.x-1.94)**2+(c.y-.10)**2<.0075 and c.z>1.4995)
split('furn','handle',lambda c,m,n:m=='metal' and c.y<-1.72 and 1.04<c.x<1.21)
split('shell','door',lambda c,m,n:m=='white' and 1.0005<c.x<1.7795 and c.z<1.9995 and c.y<-1.7785)
o=bpy.data.objects['shell'];bm=bmesh.new();bm.from_mesh(o.data);mn=[s.material.name for s in o.material_slots]
for co,no in(((1.0,0,0),(1,0,0)),((1.78,0,0),(1,0,0)),((0,0,2.0),(0,0,1))):
    fs=[f for f in bm.faces if mn[f.material_index]=='wall' and f.normal.y>.9 and abs(f.calc_center_median().y+1.8)<.001];ge=set(fs)|{x for f in fs for x in f.edges}|{x for f in fs for x in f.verts};bmesh.ops.bisect_plane(bm,geom=list(ge),plane_co=co,plane_no=no)
dl=[f for f in bm.faces if mn[f.material_index]=='wall' and f.normal.y>.9 and abs(f.calc_center_median().y+1.8)<.001 and 1.0<f.calc_center_median().x<1.78 and f.calc_center_median().z<2];print('hole',len(dl));bmesh.ops.delete(bm,geom=dl,context='FACES');bm.to_mesh(o.data);bm.free()
# vnútro skrine
def quad(p,mn):
    me=bpy.data.meshes.new('q');me.from_pydata(p,[],[(0,1,2,3)]);o=bpy.data.objects.new('q',me);bpy.context.collection.objects.link(o);me.materials.append(bpy.data.materials[mn]);l=me.uv_layers.new(name='UVMap')
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):l.data[i].uv=u
    return o
xa,xb,ya,yb,za,zb=-2.05,-1.07,-1.775,-1.245,.05,2.0;q=[]
q+=[quad([(xa,ya,za),(xa,ya,zb),(xb,ya,zb),(xb,ya,za)][::-1],'birch'),quad([(xa,yb,za),(xa,yb,zb),(xa,ya,zb),(xa,ya,za)][::-1],'birch'),quad([(xb,ya,za),(xb,ya,zb),(xb,yb,zb),(xb,yb,za)][::-1],'birch'),quad([(xa,ya,za),(xb,ya,za),(xb,yb,za),(xa,yb,za)],'birch'),quad([(xa,ya,zb),(xa,yb,zb),(xb,yb,zb),(xb,ya,zb)],'birch')]
q+=[pill((xa,ya,1.60),(xb,yb-.02,1.62),.004,'birch'),pill((xa,ya,.36),(xb,yb-.02,.38),.004,'birch'),pill((xa+.01,-1.525,1.505),(xb-.01,-1.505,1.525),.009,'metal')]
import random;rr=random.Random(3)
cols=['teal','red','paper','denim','yellow','paper','denim','teal','red']
for i,m in enumerate(cols):
    x=xa+.11+i*.095+rr.uniform(-.012,.012);h=rr.uniform(.52,.66);bm=bmesh.new();ro=[]
    prof=[(1.49,.035,.010),(1.475,.10,.016),(1.44,.185,.020),(1.36,.195,.022),(1.15,.175,.024),(1.46-h,.185,.026)]
    for z,wy,tx in prof:
        ro.append([bm.verts.new((x+tx*math.copysign(abs(math.cos(a))**.6,math.cos(a))+.006*math.sin(a*3+z*20+i),-1.515+wy*math.sin(a),z)) for a in [k*2*math.pi/20 for k in range(20)]])
    for u,v in zip(ro,ro[1:]):
        for k in range(20):bm.faces.new((v[k],v[(k+1)%20],u[(k+1)%20],u[k]))
    bm.faces.new(ro[0]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);me.materials.append(bpy.data.materials[m]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));l=me.uv_layers.new(name='UVMap')
    for j,lp in enumerate(me.loops):c=me.vertices[lp.vertex_index].co;l.data[j].uv=(c.y*3,c.z*3)
    q.append(o)
for i,(x,m) in enumerate(((-1.9,'denim'),(-1.9,'paper'),(-1.9,'teal'),(-1.55,'red'),(-1.55,'denim'),(-1.22,'yellow'))):
    k=i if i<3 else i-3 if i<5 else 0;q.append(pill((x-.13,-1.70,.382+k*.055),(x+.13,-1.36,.434+k*.055),.022,m))
    q.append(pill((x-.12,-1.68,1.622+k*.055),(x+.12,-1.38,1.674+k*.055),.022,m)) if i!=2 else None
for x in(-1.88,-1.75):q.append(pill((x-.045,-1.62,.052),(x+.045,-1.38,.13),.03,'red'));q.append(pill((x-.05,-1.63,.050),(x+.05,-1.37,.068),.008,'paper'))
q=[a for a in q if a];bpy.ops.object.select_all(action='DESELECT')
for a in q:a.select_set(True)
bpy.context.view_layer.objects.active=q[0];bpy.ops.object.join();bpy.context.object.name='ward'
for n in('shell','furn','doorL','doorR','handle','door'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('chair','pencil','glass','bag','ward','toy'):mesh(bpy.data.objects[n],['UVMap'])
bpy.ops.wm.open_mainfile(filepath='char.blend')
import anim;from mathutils import Matrix;anim.init()
B=list(anim.solve(anim.idle(0),{}).keys());R=anim.REST
hd['bones']=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
assert all(q[1]<i for i,q in enumerate(hd['bones']))
for n in('skin','teeth','lashes','eyes','shirt','pants','hair','socks'):
    o=bpy.data.objects[n];mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') else None)
hd['clips']={}
def clips(L):
    for n in L:
        c,P=anim.sample(n);Q=[];H=[];F=[];pv=None
        for p in P:
            O=anim.solve(p,{});q=[]
            for i,b in enumerate(B):
                D=O[b][1]
                if R[b][3]:D=O[R[b][3]][1].transposed()@D
                z=D.to_quaternion();q.append([z.x,z.y,z.z,z.w])
            q=np.array(q)
            if pv is not None:q*=np.where((q*pv).sum(1)<0,-1,1)[:,None]
            pv=q;Q.append(q);H.append(list(O['hips'][0]));F.append([p[k] for k in anim.FK])
        hd['clips'][n]={'f':len(P),'q':put(np.round(np.array(Q)*32767).astype(np.int16)),'h':put(np.array(H,np.float32)),'x':put(np.array(F,np.float32))};print(n,len(P))
clips(anim.CL)
bpy.ops.wm.open_mainfile(filepath='mom.blend');anim.REST.clear();anim.init();R=anim.REST
hd['mom']=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
k0=len(hd['mesh'])
for n in('skin','teeth','lashes','eyes','shirt','pants','hair','socks'):
    o=bpy.data.objects[n];mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') else None)
for m in hd['mesh'][k0:]:m['m']=1
clips(anim.MC)
def duv(f,key):
    z=np.load(f);f=z['f'];mn,mx=f.min((0,1)),f.max((0,1))
    hd[key]={'U':int(z['U']),'W':int(z['W']),'t':[round(float(t),4) for t in z['t']],'mn':mn.tolist(),'sz':(mx-mn).tolist(),'p':put(np.round((f-mn)/(mx-mn)*65535).astype(np.uint16))}
duv('duvet.npz','duvet');duv('duvet2.npz','duvet2')
def write(f):
    h=json.dumps(hd,separators=(',',':')).encode();h+=b' '*(-len(h)%4);open(f,'wb').write(len(h).to_bytes(4,'little')+h+bytes(buf));print(f,len(buf)/1e6)
write('old/scene.bin')
buf=bytearray();hd={'mesh':[],'clips':{},'ch':{}}
for w in('b1','b2','b3'):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');anim.REST.clear();anim.init();R=anim.REST
    hd['ch'][w]=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B];k0=len(hd['mesh'])
    for n in('skin','teeth','lashes','eyes','shirt','pants','hair','socks'):
        o=bpy.data.objects[n];mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') else None)
    for m in hd['mesh'][k0:]:m['m']=w
    clips(anim.GC[w])
write('old/gang.bin')

buf=bytearray();hd={'mesh':[],'clips':{},'ch':{}}
bpy.ops.wm.open_mainfile(filepath='f1.blend');anim.REST.clear();anim.init();R=anim.REST
hd['ch']['f1']=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
for n in('skin','teeth','lashes','eyes','shirt','pants','hair','socks'):
    o=bpy.data.objects[n];mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') else None)
clips(anim.FC);write('old/fire.bin')
buf=bytearray();hd={'mesh':[]}
bpy.ops.wm.open_mainfile(filepath='house.blend')
mesh(bpy.data.objects['house'],['UVMap','LM'])
for n in('leaf','wleaf','drawer','brush','comb'):mesh(bpy.data.objects[n],['UVMap'])
for w in('char1','char2'):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');o=bpy.data.objects['hair'];o.name='hair_'+w[-1];mesh(o,['UVMap'],B)
write('old/house.bin')
