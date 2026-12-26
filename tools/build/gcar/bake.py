import bpy,math,sys,numpy as np,time
from mathutils import Vector,Matrix
from PIL import Image
n,N,sm=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.open_mainfile(filepath='gc.blend');S=bpy.context.scene;S.render.engine='CYCLES';O=bpy.data.objects;S.cycles.samples=sm;S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=3
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.25,.42,1,1);b.inputs[1].default_value=.10
def pl(n,p,r=(0,0,0)):O[n].location=p;O[n].rotation_euler=[math.radians(a) for a in r]
pl('gxA',(.434,0,.629));pl('gxV',(.40,.37,.775),(0,-66,0));pl('gxC',(-.62,0,.562));pl('gxS',(.262,-.36,1.335),(0,-62,0))
for o in O:
    if o.name.startswith('gp') or o.name in('gxW','gxP','gxN','gxF','gxL','gxK','gxG','gxE','gxd'):o.hide_render=True
def L(t,p,e,c,s,d=None):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c
    if t=='POINT':l.shadow_soft_size=s
    else:l.size=s
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p
    if d:o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
if n=='J':
    O['gxT'].hide_render=True;L('POINT',(-1.46,0,.86),3.2,(1,.80,.56),.03);L('AREA',(-3.2,.6,2.6),26,(1,.72,.42),.8,(1.4,-.5,-1.7))
else:
    L('POINT',(-.03,0,1.325),5.2,(1,.78,.50),.05);L('AREA',(1.6,3.2,3.2),34,(.55,.68,1),1.0,(-1.8,-3,-2.2));L('POINT',(.52,-.42,.725),.05,(1,.75,.45),.02)
o=O[n];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True);im.generated_color=(0,0,0,0)
for m in {s.material for s in o.material_slots}:
    q=m.node_tree.nodes.new('ShaderNodeTexImage');q.image=im;m.node_tree.nodes.active=q
t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];np.savez(f'lm_{n}.npz',a=a);print(n,time.time()-t,np.percentile(a[a[...,3]>0][:,:3],[5,50,95,99.5]))
