_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
import math
from mathutils import Vector as _V
for i in range(3):
    a=-15+.6+i*2.75;ar((a+1.15,-9.72,1.85),2.2,1.75,165,(.80,.90,1),(0,1,-.12))
for x in(-13,-10.25,-7.6):
    for y in(-7.55,-4.05):pt((x,y,2.52),13,r=.10)
l=bpy.data.lights.new('sun','SUN');l.energy=5.5;l.angle=.012;l.color=(1,.80,.55);so=bpy.data.objects.new('sun',l);S.collection.objects.link(so);so.rotation_euler=_V((-.42,.80,-.52)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
me=bpy.data.meshes.new('blk');q=[(-14.3,-2.28,0),(-13.35,-2.28,0),(-13.35,-2.28,2.15),(-14.3,-2.28,2.15)];me.from_pydata(q,[],[(0,1,2,3)])
bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.10,.06,1);me.materials.append(bm_);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o)
# vonkajší múr, aby slnko nešlo ponad strop
for (x0,x1,z0,z1) in((-16,-5,3.2,6),(-16,-5,-1,.93),(-16,-14.4,.9,3.3),(-6.6,-5,.9,3.3),(-12.1,-11.65,.9,2.8),(-9.35,-8.9,.9,2.8),(-16,-5,2.76,3.3)):
    me=bpy.data.meshes.new('ow');me.from_pydata([(x0,-9.71,z0),(x1,-9.71,z0),(x1,-9.71,z1),(x0,-9.71,z1)],[],[(0,1,2,3)]);me.materials.append(bm_);o=bpy.data.objects.new('ow',me);S.collection.objects.link(o)
me=bpy.data.meshes.new('ro');me.from_pydata([(-16,-10,3.22),(-5,-10,3.22),(-5,-2,3.22),(-16,-2,3.22)],[],[(0,1,2,3)]);me.materials.append(bm_);o=bpy.data.objects.new('ro',me);S.collection.objects.link(o)
for m in bpy.data.materials:
    if m.name.split('.')[0]=='ht_lam':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
