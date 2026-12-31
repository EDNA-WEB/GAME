_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
import math
from mathutils import Vector as _V
ar((-.2,-.20,1.48),1.0,1.2,130,(.82,.90,1),(0,1,-.1));ar((3.15,-.20,1.52),1.1,.95,110,(.82,.90,1),(0,1,-.1));ar((2.9,8.80,1.48),1.0,1.2,150,(.82,.90,1),(0,-1,-.1))
for x,y in((-1.9,2.3),(.2,6.0),(2.55,1.75)):pt((x,y,2.06),44,r=.07)
pt((-3.96,1.62,1.16),6,r=.04);pt((.2,8.42,.24),16,(1,.45,.16),r=.10);pt((-3.7,6.6,4.0),5,r=.1)
l=bpy.data.lights.new('sun','SUN');l.energy=6;l.angle=.012;l.color=(1,.84,.62);so=bpy.data.objects.new('sun',l);S.collection.objects.link(so);so.rotation_euler=_V((-.30,.80,-.52)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.10,.06,1)
def qd(p):me=bpy.data.meshes.new('ow');me.from_pydata(p,[],[(0,1,2,3)]);me.materials.append(bm_);o=bpy.data.objects.new('ow',me);S.collection.objects.link(o)
# vonkajší plášť, aby slnko išlo len oknami
for y,W_ in((-.145,((-.75,.35,.85,2.12),(2.55,3.75,1.02,2.02))),(8.745,((2.35,3.45,.85,2.12),))):
    xs=[-4.4]+[q for w_ in W_ for q in w_[:2]]+[4.4]
    for i in range(0,len(xs),2):qd([(xs[i],y,-.1),(xs[i+1],y,-.1),(xs[i+1],y,4.7),(xs[i],y,4.7)])
    for a,b,z0,z1 in W_:qd([(a,y,-.1),(b,y,-.1),(b,y,z0),(a,y,z0)]);qd([(a,y,z1),(b,y,z1),(b,y,4.7),(a,y,4.7)])
for x in(-4.21,4.21):qd([(x,-.2,-.1),(x,8.8,-.1),(x,8.8,4.7),(x,-.2,4.7)])
qd([(-4.3,-.2,4.6),(4.3,-.2,4.6),(4.3,8.8,4.6),(-4.3,8.8,4.6)])
qd([(-4.3,-.2,2.62),(4.3,-.2,2.62),(4.3,4.88,2.62),(-4.3,4.88,2.62)]);qd([(-3.19,4.88,2.62),(4.3,4.88,2.62),(4.3,8.8,2.62),(-3.19,8.8,2.62)])
for m in bpy.data.materials:
    if m.name.split('.')[0]=='ht_lam':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.6;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
