import bpy,sys,time,numpy as np
exec(open('hls.py').read())
nm,sm,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);bpy.ops.wm.open_mainfile(filepath='sch.blend');S=bpy.context.scene;setup()
if sm==0:
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=80;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR';co.location=(-8,0,1.5);co.rotation_euler=(1.5707963,0,0);S.render.filepath='/home/claude/g/probe14.exr';bpy.ops.render.render(write_still=True);sys.exit()
o=bpy.data.objects[nm];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
np.savez(f'lm5_{nm}_day.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',nm,time.time()-t,flush=True)
