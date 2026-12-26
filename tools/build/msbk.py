import bpy,sys,time,numpy as np,bmesh;sys.path.insert(0,'.')
from hl5 import lights,hide
from mathutils import Vector
mode,sm=sys.argv[1],int(sys.argv[2]);N=1024
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene;S.render.engine='CYCLES';lights(mode);hide(('foliage','folis','tufts','tufs') if mode=='night' else ())
for q in('house','up2','down'):bpy.data.objects[q].hide_render=True
o=bpy.data.objects['strt'];b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[f for f in b.faces if all(8.8<v.co.x<17.7 and v.co.y>7.0 and v.co.z>-2.755 for v in f.verts)],context='FACES');b.to_mesh(o.data);b.free()
if mode=='pv' or 1:
    with bpy.data.libraries.load('msx.blend') as (a,c):c.objects=['msX']
    o=c.objects[0];S.collection.objects.link(o)
for l in list(S.objects): # staré svetlá v obchodíku
    if l.type=='LIGHT' and abs(l.location.y-8.4)<.05 and 10<l.location.x<16:bpy.data.objects.remove(l)
def ar(p,sx,sy,e,c,d):
    a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e;a.color=c;q=bpy.data.objects.new('a',a);S.collection.objects.link(q);q.location=p;q.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
Z=-2.77
if mode=='night':
    for x in(8.6,11.8,15.,18.2):ar((x,7.75,Z+8.95),.5,.2,70,(1,.93,.8),(0,1.25,-2.2))
    for x in(10.2,12.2,14.4,16.4):ar((x,8.05,Z+3.1),1.,.3,34,(1,.95,.86),(0,0,-1))
    ar((13.3,6.4,Z+3.12),7,.5,60,(1,.95,.86),(0,0,-1));ar((19.12,5.0,Z+4.4),1.4,1.,26,(1,.95,.86),(0,1,0))
else:
    for x in(10.2,12.2,14.4,16.4):ar((x,8.05,Z+3.1),1.,.3,22,(1,.95,.86),(0,0,-1))
for m in bpy.data.materials:
    q=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
    if q and m.name[:4] in('bulb','litw') :q.inputs['Emission Strength'].default_value=.4
    if q and mode=='night' and m.name in('out','frost','outq','screen'):q.inputs['Emission Strength'].default_value=0
S.cycles.max_bounces=6;S.cycles.diffuse_bounces=4;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
np.savez(f'lm5_msX_{mode}.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done msX',mode,round(time.time()-t),flush=True)
