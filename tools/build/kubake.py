import bpy,sys,time,numpy as np
from mathutils import Vector
md,sm,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);bpy.ops.wm.open_mainfile(filepath='kuch.blend');S=bpy.context.scene;exec(open('kulight.py').read())
S.cycles.samples=sm;o=bpy.data.objects['kuch'];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0);np.savez(f'lm5_ku_{md}.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',md,time.time()-t,flush=True)
if md=='day': # sonda odrazov
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.cycles.use_denoising=True;S.cycles.samples=48;c.type='PANO';c.panorama_type='EQUIRECTANGULAR';S.render.resolution_x=512;S.render.resolution_y=256;S.render.image_settings.file_format='OPEN_EXR';co.location=(3.55,-15.6,F+1.25);co.rotation_euler=(1.5707963,0,0);S.render.filepath='/home/claude/g/probeku.exr';bpy.ops.render.render(write_still=True);print('sonda',flush=True)
