# svetlo kuchyne: day | night (globálne md)
F=-2.52
def pt(p,e,c=(1,.80,.56),r=.05):
    a=bpy.data.lights.new('p','POINT');a.energy=e;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
def ar(p,sx,sy,e,c,d):
    a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=p;o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
nt=md=='night';k=1. if nt else .30
pt((3.7,-15.4,F+2.21),52*k,r=.09)
pt((5.12,-14.4+.3,F+1.74),0.8 if nt else .5,(.9,.95,1),.03);pt((5.15,-15.6,F+1.54),2.5*(1 if nt else .4),(1,.82,.6),.05)
if not nt:
    ar((4.35,-17.045,F+1.52),1.05,.85,75,(.80,.90,1),(0,1,-.12));ar((2.84,-17.09,F+1.25),.60,1.45,34,(.80,.90,1),(0,1,-.08))
    a=bpy.data.lights.new('s','SUN');a.energy=15;a.color=(1,.80,.56);a.angle=.012;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector((-.30,.76,-.55)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
me=bpy.data.meshes.new('blk') # okolie domu: slnko len cez okno a zadné dvere, dvere do obývačky sú zavreté
Q=[]
def qd(*p):Q.append([tuple(x) for x in p])
qd((1.9,-17.13,F-1),(2.45,-17.13,F-1),(2.45,-17.13,F+4),(1.9,-17.13,F+4));qd((3.23,-17.13,F-1),(3.75,-17.13,F-1),(3.75,-17.13,F+4),(3.23,-17.13,F+4));qd((4.95,-17.13,F-1),(6,-17.13,F-1),(6,-17.13,F+4),(4.95,-17.13,F+4))
qd((3.75,-17.13,F-1),(4.95,-17.13,F-1),(4.95,-17.13,F+1.02),(3.75,-17.13,F+1.02));qd((3.75,-17.13,F+2.02),(4.95,-17.13,F+2.02),(4.95,-17.13,F+4),(3.75,-17.13,F+4));qd((2.45,-17.13,F+2.04),(3.23,-17.13,F+2.04),(3.23,-17.13,F+4),(2.45,-17.13,F+4));qd((2.45,-17.10,F),(3.23,-17.10,F),(3.23,-17.10,F+.62),(2.45,-17.10,F+.62))
qd((2.12,-15.25,F),(2.12,-14.38,F),(2.12,-14.38,F+2.05),(2.12,-15.25,F+2.05));qd((1.9,-17.2,F+2.5),(6,-17.2,F+2.5),(6,-13.6,F+2.5),(1.9,-13.6,F+2.5));qd((5.45,-17.2,F-1),(5.45,-13.6,F-1),(5.45,-13.6,F+3),(5.45,-17.2,F+3));qd((2.1,-17.2,F-1),(2.1,-15.2,F-1),(2.1,-15.2,F+3),(2.1,-17.2,F+3))
if nt:Q=[q for q in Q]+[[(3.75,-17.13,F+1.02),(4.95,-17.13,F+1.02),(4.95,-17.13,F+2.02),(3.75,-17.13,F+2.02)],[(2.45,-17.10,F),(3.23,-17.10,F),(3.23,-17.10,F+2.04),(2.45,-17.10,F+2.04)]]
v=[p for q in Q for p in q];me.from_pydata(v,[],[tuple(range(i*4,i*4+4)) for i in range(len(Q))]);bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.25,.22,.17,1);me.materials.append(bm_);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o)
for m in bpy.data.materials:
    if m.name.split('.')[0]=='kt_lamp':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
bpy.data.objects['kufd'].location=(4.74,-14.416,F)
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
