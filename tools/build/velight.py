F=-2.52
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
nt=md=='night';pt((3.3,-12.35,F+2.36),46*(1. if nt else .34),r=.08)
if nt:ar((2.10,-12.4,F+1.1),.85,1.9,5,(1,.80,.56),(1,0,0)) # z obývačky
else:ar((4.46,-12.38,F+1.45),.62,.95,60,(.80,.90,1),(-1,0,-.10));ar((2.10,-12.4,F+1.1),.85,1.9,22,(1,.90,.76),(1,0,-.1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
me=bpy.data.meshes.new('blk');q=[(4.46,-12.82,F),(4.46,-11.94,F),(4.46,-11.94,F+2.04),(4.46,-12.82,F+2.04)];me.from_pydata(q,[],[(0,1,2,3)]) # zatvorené vchodové dvere
bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.03,.06,.055,1);me.materials.append(bm_);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o);o.location.x=.02
for m in bpy.data.materials:
    if m.name.split('.')[0]=='ht_lam':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
