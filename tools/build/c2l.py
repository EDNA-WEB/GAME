_q=open('c1l.py').read();exec(_q)
_pt=_q[_q.index("    def pt("):_q.index("    w=bpy.data.worlds")]
exec("def mk_():\n    S=bpy.context.scene\n"+_pt+"    return pt,ar,sun")
def setup2(nm):
    S=bpy.context.scene;S.render.engine='CYCLES'
    for o in list(S.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
        elif o.name.startswith('c2') and o.name!=nm:o.hide_render=True
    pt,ar,sun=mk_();w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];wc=(.60,.76,1,1);ws=.0
    L=[l for l in json.load(open('c2.json'))['lt'] if l[0]==nm]
    if nm=='c2K':
        ws=.9;sun(9.,(1,.87,.70),(-.42,.62,-.66))
        for _,x,y,z,e in L:
            if e==1:ar(x,y,z,1.8,.16,34,(1,.90,.74),(0,0,-1))
            elif e==2:ar(x,y,z,.2,.2,26,(1,.70,.38),(0,0,-1))
            elif e==3:ar(x,y,z,2.4,.05,9,(1,.92,.8),(0,1,-.45))
            else:ar(x,y,z,.05,1.2,6,(1,.9,.8),(-1,0,0))
        for i in range(5):ar(33.4+i*3.6,-9.95,2.1,2.7,2.3,60,(.85,.93,1),(0,1,-.12))
        for i in range(3):ar(49.95,-7.2+i*3.6,2.1,2.7,2.3,50,(.85,.93,1),(-1,0,-.12))
    elif nm=='c2B':
        for _,x,y,z,e in L:
            if e==0:pt(x,y,z,62,(1,.74,.44),.05)
            elif e==1:ar(x,y,z,.4,.3,16,(1,.42,.14),(0,-1,0))
            elif e==2:pt(x,y,z,14,(1,.76,.46),.05)
            else:ar(x,y,z,1.2,1.2,52,(.72,.86,1),(-.3,0,-1))
        ar(-211.05,2.95,2.2,1.05,.5,40,(.75,.88,1),(0.1,-1,-.6))
    else:
        for _,x,y,z,e in L:ar(x,y,z,1.4,.12,70 if e==0 else 26,(.94,1,.96),(0,0,-1))
        ar(-236.45,1.55,1.6,.85,.8,60,(.85,.93,1),(-1,0,-.2))
    b.inputs[0].default_value=wc;b.inputs[1].default_value=ws;S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
