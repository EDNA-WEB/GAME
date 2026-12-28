# IN = len nepriame slnko (priame robí hra v reálnom čase), DI = plošné svetlo z okna; night = lampy
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
F=0.;nt=md=='night';so=None
if nt:pt((.10,-.20,1.93),38,(1,.85,.64),.09);pt((-.83,1.53,.60),4,(1,.8,.55),.04);pt((.93,1.38,1.06),7,(1,.8,.55),.03)
else:
    a=bpy.data.lights.new('s','SUN');a.energy=9;a.color=(1,.86,.68);a.angle=.01;so=bpy.data.objects.new('s',a);S.collection.objects.link(so);so.rotation_euler=Vector((-.85,-.48,-.42)).to_track_quat('-Z','Y').to_euler();ar((.65,2.05,1.52),1.6,1.2,130,(.82,.91,1),(0,-1,0))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
me=bpy.data.meshes.new('blk');q=[(1.0,-1.83,0),(1.78,-1.83,0),(1.78,-1.83,2),(1.0,-1.83,2)];q2=[(-2.3,1.81,-.2),(-.15,1.81,-.2),(-.15,1.81,3),(-2.3,1.81,3),(1.45,1.81,-.2),(2.3,1.81,-.2),(2.3,1.81,3),(1.45,1.81,3),(-.15,1.81,-.2),(1.45,1.81,-.2),(1.45,1.81,.88),(-.15,1.81,.88),(-.15,1.81,2.12),(1.45,1.81,2.12),(1.45,1.81,3),(-.15,1.81,3)];me.from_pydata(q+q2,[],[tuple(range(i*4,i*4+4)) for i in range(5)]);bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.75,.72,.66,1);me.materials.append(bm_);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o)
for m in bpy.data.materials:
    if m.name.split('.')[0]=='ke_shd':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
