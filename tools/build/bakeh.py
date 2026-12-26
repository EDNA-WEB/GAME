import bpy,sys,time,numpy as np;sys.path.insert(0,'.')
from hl import lights
bpy.ops.wm.open_mainfile(filepath='house.blend');S=bpy.context.scene;S.render.engine='CYCLES';lights()
S.cycles.max_bounces=8;S.cycles.diffuse_bounces=7;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
for n in('leaf','wleaf','drawer','brush','comb'):bpy.data.objects[n].hide_render=True
if sys.argv[1]=='probe':
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=120;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR'
    for i,p in enumerate(((1.4,-4.6,1.1),(-.45,-3.0,1.05),(-.3,-5.65,1.05))):
        co.location=p;co.rotation_euler=(1.5707963,0,0);S.render.filepath=f'/home/claude/g/probe{i+2}.exr';bpy.ops.render.render(write_still=True)
    sys.exit()
N=2048;o=bpy.data.objects['house'];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=int(sys.argv[2]);t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];np.savez('lm_house.npz',a=a);print('done',time.time()-t)
