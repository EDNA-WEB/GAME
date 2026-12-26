import bpy,sys,time,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='room.blend');S=bpy.context.scene;S.render.engine='CYCLES'
f=bpy.data.objects['furn'];ix=[i for i,s in enumerate(f.material_slots) if s.material.name=='lampshade']
P=[f.matrix_world@f.data.vertices[v].co for p in f.data.polygons if p.material_index in ix for v in p.vertices];lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)]);print('SHADE',lo,hi)
def pt(p,e,c,r):
    a=bpy.data.lights.new('p','POINT');a.energy=e;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
pt((.10,-.20,1.93),30,(1,.85,.64),.08);pt((-.83,1.52,.60),4,(1,.8,.55),.04);pt((.93,1.38,1.06),7,(1,.8,.55),.03)
if S.world:S.world.color=(0,0,0)
if S.world and S.world.use_nodes:
    b=S.world.node_tree.nodes.get('Background')
    if b:b.inputs[1].default_value=0
S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6
for n in('chair','pencil','glass'):bpy.data.objects[n].hide_render=True
for nm,N in(('shell',1024),('furn',1024)):
    o=bpy.data.objects[nm];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
    im=bpy.data.images.new('b',N,N,float_buffer=True)
    for m in {s.material for s in o.material_slots}:
        n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
        b=m.node_tree.nodes.get('Principled BSDF')
        if b:b.inputs['Emission Strength'].default_value=0
    S.cycles.samples=60;bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
    np.savez(f'lm5_{nm}_night.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',nm,flush=True)
