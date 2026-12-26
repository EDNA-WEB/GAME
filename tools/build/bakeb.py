import bpy,sys,time,numpy as np;sys.path.insert(0,'.')
from hlb import *
nm,sm,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);bpy.ops.wm.open_mainfile(filepath='bus.blend');S=bpy.context.scene;kd='ride' if nm=='ride' else 'busi';lights(kd);only(kd);S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6
if sm==0:
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=100;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR';co.location=(0,.3,1.25);co.rotation_euler=(1.5707963,0,0);S.render.filepath='/home/claude/g/probe13.exr';bpy.ops.render.render(write_still=True);sys.exit()
o=bpy.data.objects[nm];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
np.savez(f'lm5_{nm}_day.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',nm,time.time()-t,flush=True)
