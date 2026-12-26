import bpy,sys,json,gzip,base64,os
src=open('export.py').read();exec(src[:src.index("bpy.ops.wm.open_mainfile(filepath='room.blend')")]);import anim
a=src.index("def clips(L):");exec(src[a:src.index("clips(anim.CL)")]);a=src.index("def write(f):");exec(src[a:src.index("write('old/scene.bin')")])
CH=('skin','teeth','lashes','eyes','shirt','pants','hair','socks')
def start(f=None,drop=lambda m:False):
    global buf,hd,hd0,b0,OF
    buf=bytearray();hd={'mesh':[],'clips':{}}
    if not f:return
    b=open(f,'rb').read();n=int.from_bytes(b[:4],'little');h=json.loads(b[4:4+n]);b0=b[4+n:]
    refs=set()
    def walk(x):
        if isinstance(x,list):
            if len(x)==2 and all(isinstance(v,int) for v in x):refs.add(x[0])
            else:[walk(v) for v in x]
        elif isinstance(x,dict):
            for k,v in x.items():
                if k not in('mn','sz','g','bones','mom','ch','t','c','U','W','f'):walk(v)
    walk(h);OF=sorted(refs)+[len(b0)];import bisect
    def carry(x):
        if isinstance(x,list):
            if len(x)==2 and all(isinstance(v,int) for v in x):
                i=bisect.bisect_right(OF,x[0]);o=put(np.frombuffer(b0[x[0]:OF[i]],np.uint8));return [o[0],x[1]]
            return [carry(v) for v in x]
        if isinstance(x,dict):return {k:(v if k in('mn','sz','g','bones','mom','ch','t','c','U','W','f') else carry(v)) for k,v in x.items()}
        return x
    hd={k:(v if k in('bones','mom','ch') else carry([m for m in v if not drop(m)]) if k=='mesh' else carry(v)) for k,v in h.items()}
def rig(f):
    global R,B
    bpy.ops.wm.open_mainfile(filepath=f+'.blend');anim.REST.clear();anim.init();R=anim.REST;B=list(anim.solve(anim.idle(0),{}).keys())
def chm(names=CH,m=None,low=False,extra=()):
    for n in(*names,*extra):
        o=bpy.data.objects[n]
        if low:
            for md in list(o.modifiers):o.modifiers.remove(md)
            if n=='hair':
                me=o.data;seg=None;bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table()
                # každý druhý prameň preč, zvyšok širší
                seen=set();isl=[]
                for v in bm.verts:
                    if v.index in seen:continue
                    st=[v];g=[]
                    while st:
                        q=st.pop()
                        if q.index in seen:continue
                        seen.add(q.index);g.append(q);st+=[e.other_vert(q) for e in q.link_edges]
                    isl.append(g)
                kill=[]
                for i,g in enumerate(isl):
                    if i%5>1:kill+=g
                    else:
                        g.sort(key=lambda v:v.index)
                        for a,b in zip(g[::2],g[1::2]):c=(a.co+b.co)/2;a.co=c+(a.co-c)*1.75;b.co=c+(b.co-c)*1.75
                cn=[tuple(l.normal) for l in me.corner_normals] if 0 else None
                bmesh.ops.delete(bm,geom=kill,context='VERTS');bm.to_mesh(me);bm.free();h_=json.load(open((w0)+'.json'))['hcen'];from mathutils import Vector
                me.normals_split_custom_set_from_vertices([(v.co-Vector(h_)).normalized() for v in me.vertices])
            else:
                kb=o.data.shape_keys
                if n!='skin' and kb:o.shape_key_clear()
                ratio={'skin':.0,'shirt':.42,'pants':.42,'eyes':.35}.get(n,0)
                if ratio:
                    bpy.context.view_layer.objects.active=o;d=o.modifiers.new('d','DECIMATE');d.ratio=ratio;bpy.ops.object.modifier_apply(modifier='d')
        mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') and o.data.shape_keys else None)
        if m is not None:hd['mesh'][-1]['m']=m
import bmesh
def pack(n):
    g=gzip.compress(open(f'old/{n}.bin','rb').read(),9);open(f'web/a/{n}.json','w').write(json.dumps([base64.b64encode(g).decode()]));print('SIZE',n,os.path.getsize(f'web/a/{n}.json'))
W=sys.argv[1].split(',')
C2D=('c2wc','c2t0','c2t1','c2t2','c2t3','c2cp','c2bg')
isch=lambda m:m['n'] in CH or m['n']=='shoes'
if 'scene' in W:
    start('old5/scene.bin',isch);rig('char');chm(extra=('shoes',));rig('mom');chm(m=1);write('old/scene.bin');pack('scene')
if 'gang' in W:
    start('old5/gang.bin',lambda m:True)
    for w in('b1','b2','b3'):rig(w);chm(m=w)
    write('old/gang.bin');pack('gang')
if 'house' in W:
    start('old5/house.bin',lambda m:m['n'].startswith('hair_'))
    for w in('char1','char2'):
        rig(w);o=bpy.data.objects['hair'];o.name='hair_'+w[-1];mesh(o,['UVMap'],B)
    write('old/house.bin');pack('house')
if 'home' in W:
    start('old5/home.bin',lambda m:m.get('m')=='dad');rig('dad');chm(m='dad');write('old/home.bin');pack('home')
if 'life' in W:
    start('old5/life.bin',lambda m:m['n'] in('strt','folis'));bpy.ops.wm.open_mainfile(filepath='home.blend');mesh(bpy.data.objects['strt'],['UVMap','LM'])
    for n in('folis','tufs'):mesh(bpy.data.objects[n],['UVMap'])
    write('old/life.bin');pack('life')
if 'bus' in W:
    start();hd['ch']={}
    for w in('char','g1','g2','k1','b3','drv'):
        rig(w);clips(list(anim.L6[w]));w0=w
        if w=='char':continue
        hd['ch'][w]=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
        chm(m=w,low=True)
    bpy.ops.wm.open_mainfile(filepath='bus.blend')
    for n in('busi','ride'):mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in('busg','busx','busxg','busd','busw','busw2','ridf'):mesh(bpy.data.objects[n],['UVMap'])
    write('old/bus.bin');pack('bus')
if 'fight' in W:
    start();hd['ch']={}
    for w in anim.L7:rig(w);clips(list(anim.L7[w]))
    write('old/fight.bin');pack('fight')
if 'c1c' in W:
    start();hd['ch']={}
    for w in anim.L10:
        rig(w);w0=w;clips(list(anim.L10[w]))
        if w not in('kk','my','gr'):continue
        hd['ch'][w]=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
        chm(m=w,low=True)
    write('old/c1c.bin');pack('c1c')
if 'c2c' in W:
    start();hd['ch']={}
    for w in anim.L11:rig(w);clips(list(anim.L11[w]))
    write('old/c2c.bin');pack('c2c')
if 'c2' in W:
    start();bpy.ops.wm.open_mainfile(filepath='c2.blend')
    for n in('c2K','c2B','c2L'):mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in C2D:mesh(bpy.data.objects[n],['UVMap'])
    write('old/c2.bin');pack('c2')
if 'c1' in W:
    start();bpy.ops.wm.open_mainfile(filepath='c1.blend')
    for n in('c1A','c1B','c1C','c1D','c1E'):mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in('c1dm','c1dk','c1bn','c1tb','c1gt','c1pc','c1cl','c1vt','c1td','c1st','c1tr','c1hc'):mesh(bpy.data.objects[n],['UVMap'])
    write('old/c1.bin');pack('c1')
if 'schc' in W:
    start();hd['ch']={}
    for w in anim.L9:rig(w);clips(list(anim.L9[w]))
    write('old/schc.bin');pack('schc')
if 'school' in W:
    start();bpy.ops.wm.open_mainfile(filepath='sch.blend')
    for n in('scA','scB','scC','scG','scK','scX'):mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in('scL','scW','scd','scdd','scdg','sclk','scst','scbn'):mesh(bpy.data.objects[n],['UVMap'])
    write('old/school.bin');pack('school')
if 'tex' in W:
    from PIL import Image
    P=lambda a,b,m,q=86:Image.open(a).resize((m,m),Image.LANCZOS).save('web/a/'+b,quality=q)
    P('t_skin.jpg','t_skin.jpg',2048);P('t_skin_n.jpg','t_skin_n.jpg',1536);P('t_tee.jpg','t_tee.jpg',1536);P('t_shirt.jpg','t_shirt.jpg',1024);P('t_shirt_n.jpg','t_shirt_n.jpg',1024);P('t_jeans.jpg','t_jeans.jpg',1024);P('t_pants.jpg','t_pants.jpg',1024);P('t_pants_n.jpg','t_pants_n.jpg',1024)
    for w,o,a in(('m','m',1),('dad','d1',1),('b1','b1',1),('b2','b2',1),('b3','b3',1),('g1','g1',0),('g2','g2',0),('k1','k1',0),('drv','drv',0)):
        P(w+'_skin.jpg',o+'_skin.jpg',1536 if a else 1024,85);P(w+'_skin_n.jpg',o+'_skin_n.jpg',1024 if a else 512,82);P(w+'_shirt.jpg',o+'_shirt.jpg',1536 if a else 1024,85);P(w+'_shirt_n.jpg',o+'_shirt_n.jpg',1024 if a else 512,82);P(w+'_pants.jpg',o+'_pants.jpg',768,84);P(w+'_pants_n.jpg',o+'_pants_n.jpg',512,82)
    Image.open('t_eye.png').save('web/a/t_eye.png')
