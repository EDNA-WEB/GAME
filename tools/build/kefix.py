# otočí ciferník hodín a dopečie ho do hotových máp
import bpy,sys,time,numpy as np,bmesh
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='kelko.blend');o=bpy.data.objects['kelk'];nm=[m.name.split('.0')[0] for m in o.data.materials];wh=nm.index('ke_whi')
fl=lambda f:f.material_index==wh and abs(f.calc_center_median().y-.92)<.14 and abs(f.calc_center_median().z-1.95)<.14 and f.calc_center_median().x>2.07
bm=bmesh.new();bm.from_mesh(o.data);k=0
for f in bm.faces:
    if fl(f):
        k+=1
        if f.normal.x>0:f.normal_flip()
bm.to_mesh(o.data);bm.free();print('FLIP',k);bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/kelko.blend')
N=2048
for md in('day','night'):
    bpy.ops.wm.open_mainfile(filepath='kelko.blend');S=bpy.context.scene;exec(open('kelight.py').read());S.cycles.samples=200;L=bpy.data.objects['kelk'];q=L.copy();q.data=L.data.copy();S.collection.objects.link(q)
    for ob,keep in((q,1),(L,0)):bm=bmesh.new();bm.from_mesh(ob.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if bool(fl(f))!=bool(keep)],context='FACES');bm.to_mesh(ob.data);bm.free()
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q;q.data.uv_layers.active=q.data.uv_layers['LM'];im=bpy.data.images.new('b',N,N,float_buffer=True)
    for m in {s.material for s in q.material_slots}:n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0);a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];z=np.load(f'lm5_ke_{md}.npz')['a'];m=a[...,3]>0;print('patch',md,m.sum(),a[m][:,:3].mean(0));z[m]=a[m];np.savez(f'lm5_ke_{md}.npz',a=z)
