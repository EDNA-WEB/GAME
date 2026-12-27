# ulbake.py day|night|pos|nor vzorky N
import bpy,sys,time,numpy as np;sys.path.insert(0,'.')
import hl5
from hl5 import hide
hl5.SL=hl5.SL[:-1]+((17.5,-4.4,-1),)
md,sm,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene
for n in('strt','folis','tufs'):bpy.data.objects.remove(bpy.data.objects[n])
with bpy.data.libraries.load('ulica.blend') as(a,b):b.objects=['strt','folis','tufs']
for o in b.objects:S.collection.objects.link(o)
with bpy.data.libraries.load('msx.blend') as(a,b):b.objects=['msX']
for o in b.objects:S.collection.objects.link(o) # supermarket vrhá tieň
for y in(-17.5,-9.8,-26.5): # zaparkované autá
    for a_,b_ in(((-.80,-2.0,.20),(.80,2.0,.80)),((-.68,-1.1,.8),(.68,1.0,1.35))):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(15.15,y,-2.77+(a_[2]+b_[2])/2));q=bpy.context.object;q.scale=(b_[0]-a_[0],b_[1]-a_[1],b_[2]-a_[2])
S.render.engine='CYCLES';hl5.lights('night' if md=='night' else 'day');hide(('foliage','folis','tufts','tufs') if md=='night' else ('tufs','tufts'))
S.cycles.max_bounces=6;S.cycles.diffuse_bounces=4;S.cycles.transparent_max_bounces=12;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
if md=='night':
    for m in bpy.data.materials:
        if m.name.split('.')[0] in('out','frost','outq','screen'):
            b=m.node_tree.nodes.get('Principled BSDF')
            if b:b.inputs['Emission Strength'].default_value=0
for q in('house','up2','down'):bpy.data.objects[q].hide_render=True
o=bpy.data.objects['strt'];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time()
if md=='pos':bpy.ops.object.bake(type='POSITION',uv_layer='LM',use_clear=True,margin=0)
elif md=='nor':bpy.ops.object.bake(type='NORMAL',normal_space='OBJECT',uv_layer='LM',use_clear=True,margin=0)
else:bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
np.savez(f'lm5_ulica_{md}.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',md,time.time()-t,flush=True)
