# dopečie len tabuľu do hotovej mapy
import bpy,sys,time,numpy as np,bmesh
from mathutils import Vector
md=sys.argv[1];N=2048;bpy.ops.wm.open_mainfile(filepath='kuch.blend');S=bpy.context.scene;exec(open('kulight.py').read());S.cycles.samples=160
L=bpy.data.objects['kuch'];q=L.copy();q.data=L.data.copy();S.collection.objects.link(q);pap=[m.name.split('.0')[0] for m in L.data.materials].index('kt_pap');fl=lambda f:f.material_index==pap and f.calc_area()>.4
for o,keep in((q,1),(L,0)):bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if fl(f)!=bool(keep)],context='FACES');bm.to_mesh(o.data);bm.free()
bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q;q.data.uv_layers.active=q.data.uv_layers['LM'];im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in q.material_slots}:n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0);a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];z=np.load(f'lm5_ku_{md}.npz')['a'];m=a[...,3]>0;print('patch',md,m.sum(),a[m][:,:3].mean(0));z[m]=a[m];np.savez(f'lm5_ku_{md}.npz',a=z)
