import math,json,bpy
from mathutils import Vector
from mathutils import Vector as _V
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
CJ=json.load(open('/home/claude/g/hosn_m.json'));C1=(.80,.90,1)
for a,b in((-9.2,-6.4),(-5.6,-2.4),(2.4,5.6),(6.4,9.2)):ar(((a+b)/2,-.33,1.8),b-a-.1,1.7,120,C1,(0,1,-.12))
for a,b in((-8.6,-5.4),(-2.6,-.4),(1.6,4.6)):ar(((a+b)/2,16.73,1.8),b-a-.1,1.5,75,C1,(0,-1,-.12))
ar((0,-.25,1.4),2.0,2.5,70,C1,(0,1,-.1))
for p in CJ['lamps']:pt(tuple(p),30 if p[1]<7 else 26 if p[1]<10.4 else 30 if p[0]<6.5 else 26,r=.14)
for p in CJ['desk']:pt(tuple(p),5,r=.03)
ar((-9.90,15.0,1.65),1.7,.8,14,(.45,.72,1),(1,0,0))
ar((9.3,13.2,1.0),.9,1.6,16,(.75,.9,1),(-1,0,0))
l=bpy.data.lights.new('sun','SUN');l.energy=4.6;l.angle=.012;l.color=(1,.80,.55);so=bpy.data.objects.new('sun',l);S.collection.objects.link(so);so.rotation_euler=_V((.36,.80,-.52)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
def bq(q):me=bpy.data.meshes.new('bk');me.from_pydata(q,[],[tuple(range(len(q)))]);o=bpy.data.objects.new('bk',me);S.collection.objects.link(o)
bq([(-11,-.4,3.34),(11,-.4,3.34),(11,17,3.34),(-11,17,3.34)])
for m in bpy.data.materials:
    n=m.name.split('.')[0]
    if n in('ht_lam','glass','hs_wat'):
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1) if n=='ht_lam' else(1,1,1,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7 if n=='ht_lam' else .93 if n=='glass' else .5;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
