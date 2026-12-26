# bake5.py mesh samples N mode
import bpy,sys,time,numpy as np;sys.path.insert(0,'.')
from hl5 import lights,hide
nm,sm,N,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene;S.render.engine='CYCLES';lights(mode);hide(('foliage','folis','tufts','tufs') if mode=='night' else ())
S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
if mode=='night':
    for m in bpy.data.materials:
        if m.name in('out','frost','outq','screen'):
            b=m.node_tree.nodes.get('Principled BSDF')
            if b:b.inputs['Emission Strength'].default_value=0
if mode=='probe':
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=100;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR'
    for i,p in enumerate(((-6.2,-8.6,-3.9),(12.5,-11.,-1.4),(6.5,-26.0,-1.5))):
        co.location=p;co.rotation_euler=(1.5707963,0,0);S.render.filepath=f'/home/claude/g/probe{i+10}.exr';bpy.ops.render.render(write_still=True)
    sys.exit()
if nm=='strt':
    for q in('house','up2','down'):bpy.data.objects[q].hide_render=True
o=bpy.data.objects[nm];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];np.savez(f'lm5_{nm}_{mode}.npz',a=a);print('done',nm,mode,time.time()-t,flush=True)
