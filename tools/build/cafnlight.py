import math,json,bpy
from mathutils import Vector
from mathutils import Vector as _V
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
CJ=json.load(open('/home/claude/g/cafn_m.json'));C1=(.80,.90,1)
for i in range(5):ar((33.4+i*3.6,-10.33,2.05),2.7,2.4,150,C1,(0,1,-.12))
for i in range(3):ar((50.33,-7.2+i*3.6,2.05),2.7,2.4,120,C1,(-1,0,-.12))
ar((30.05,0,1.2),1.9,2.1,20,(1,.9,.75),(1,0,0))
for p in CJ['lamps']:pt(tuple(p),40 if p[1]<1 else 48,r=.16)
for p in CJ['heat']:pt(tuple(p),7,r=.03)
ar((38.,7.6,4.0),4.,1.,70,(1,.86,.66),(0,0,-1));ar((44.,7.6,4.0),4.,1.,60,(1,.86,.66),(0,0,-1))
l=bpy.data.lights.new('sun','SUN');l.energy=5.5;l.angle=.012;l.color=(1,.80,.55);so=bpy.data.objects.new('sun',l);S.collection.objects.link(so);so.rotation_euler=_V((-.42,.80,-.62)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
def inst():
    for t,x,y,z,a in CJ['meals']:
        o=bpy.data.objects.new('i',bpy.data.objects[t].data);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,0,a)
inst()
def bq(q):me=bpy.data.meshes.new('bk');me.from_pydata(q,[],[tuple(range(len(q)))]);o=bpy.data.objects.new('bk',me);S.collection.objects.link(o)
bq([(29,-11,4.25),(51,-11,4.25),(51,10,4.25),(29,10,4.25)])
for m in bpy.data.materials:
    n=m.name.split('.')[0]
    if n in('ht_lam','glass'):
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1) if n=='ht_lam' else(1,1,1,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7 if n=='ht_lam' else .93;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
