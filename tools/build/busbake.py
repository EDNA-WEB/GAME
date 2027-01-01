import bpy,sys,time,numpy as np
nm,sm,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);bpy.ops.wm.open_mainfile(filepath='bus.blend');S=bpy.context.scene;exec(open('buslight.py').read())
S.cycles.samples=sm;o=bpy.data.objects[nm]
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0);np.savez(f'lm5_{nm}.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',nm,time.time()-t,flush=True)
