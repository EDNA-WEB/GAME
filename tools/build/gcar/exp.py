import bpy,numpy as np,json,gzip,base64,os
bpy.ops.wm.open_mainfile(filepath='gc.blend');H=[];B=bytearray()
def put(a):
    while len(B)%4:B.append(0)
    o=len(B);B.extend(a.tobytes());return [o,int(a.size)]
MC={m.name:[*[round(v,4) for v in m['c']],round(m['r'],2),round(m['m'],2)] for m in bpy.data.materials if 'c' in m}
for o in bpy.data.objects:
    me=o.data
    if not hasattr(me,'polygons'):continue
    me.calc_loop_triangles();nt=len(me.loop_triangles);L=np.empty(nt*3,int);me.loop_triangles.foreach_get('loops',L);mi=np.empty(nt,int);me.loop_triangles.foreach_get('material_index',mi)
    vi=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    N=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)
    U=np.empty(len(me.loops)*2,np.float32);me.uv_layers['UVMap'].data.foreach_get('uv',U);U=U.reshape(-1,2);LM='LM' in me.uv_layers
    if LM:Q=np.empty(len(me.loops)*2,np.float32);me.uv_layers['LM'].data.foreach_get('uv',Q);Q=Q.reshape(-1,2)
    P=co[vi];K=[np.round(P*2e4),np.round(N*120),np.round(U*4096)]+([np.round(Q*65535)] if LM else []);K=np.hstack(K).astype(np.int32);_,f,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1)
    mn=P.min(0);sz=np.maximum(P.max(0)-mn,1e-6);od=np.argsort(mi,kind='stable');I=inv[L.reshape(-1,3)[od].reshape(-1)].astype(np.uint32);ms=mi[od];g=[]
    for k in np.unique(ms):w=np.nonzero(ms==k)[0];g.append([int(w[0]*3),int(len(w)*3),me.materials[k].name])
    e=dict(n=o.name,p=put(np.round((P[f]-mn)/sz*65535).astype(np.uint16)),nr=put(np.hstack([np.round(N[f]*127),np.zeros((len(f),1))]).astype(np.int8)),uv=put(U[f].astype(np.float32)),i=put(I),g=g,sz=[float(v) for v in sz],mn=[float(v) for v in mn])
    if LM:e['lm']=put(np.round(np.clip(Q[f],0,1)*65535).astype(np.uint16))
    H.append(e);print(o.name,len(f),nt)
h=json.dumps(dict(mesh=H,mc=MC),separators=(',',':')).encode();h+=b' '*((-len(h))%4);raw=len(h).to_bytes(4,'little')+h+bytes(B)
open('/home/claude/repo/game/a/gcar.json','w').write(json.dumps([base64.b64encode(gzip.compress(raw,9)).decode()]));print('SIZE',os.path.getsize('/home/claude/repo/game/a/gcar.json'))
