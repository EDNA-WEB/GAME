import bpy,sys,time,numpy as np
exec(open('poll.py').read())
nm,mo,sm,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);bpy.ops.wm.open_mainfile(filepath='pol_ok.blend');S=bpy.context.scene;setup(mo)
for l in[q for q in S.objects if q.type=='LIGHT' and q.data.type!='SUN' and nm in('ptA','ptB','ptC')]: # SVF: len svetlá, ktoré do miestností naozaj svietia
    x,y=l.location.x+620,l.location.y;A=y<-1.8 and y>-11 and abs(x)<18;B=y>-1.8 and y<11 and -18<x<.5;C=y>-1.8 and y<11 and .5<x<18;c=-4<y<-1.8 and abs(x)<18
    if not dict(ptA=A,ptB=B or c,ptC=C or c)[nm]:bpy.data.objects.remove(l)
print('svetla',sum(q.type=='LIGHT' for q in S.objects))
o=bpy.data.objects[nm];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
np.savez(f'lm5_{nm}_{mo}.npz',a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]);print('done',nm,mo,round(time.time()-t),flush=True)
