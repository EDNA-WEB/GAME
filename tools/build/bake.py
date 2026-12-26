import bpy,sys,time,numpy as np;from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='room.blend');S=bpy.context.scene;S.render.engine='CYCLES'
sun=bpy.data.lights.new('k','SUN');sun.energy=9;sun.color=(1,.86,.68);sun.angle=.01;so=bpy.data.objects.new('k',sun);S.collection.objects.link(so);so.rotation_euler=Vector((-.85,-.48,-.42)).to_track_quat('-Z','Y').to_euler()
a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=1.6;a.size_y=1.2;a.energy=130;a.color=(.82,.91,1);ao=bpy.data.objects.new('a',a);S.collection.objects.link(ao);ao.location=(.65,2.05,1.52);ao.rotation_euler=Vector((0,-1,0)).to_track_quat('-Z','Y').to_euler()
S.cycles.max_bounces=8;S.cycles.diffuse_bounces=7;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
for n in('chair','pencil','glass'):bpy.data.objects[n].hide_render=True
mode=sys.argv[1]
if mode=='probe':
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=200;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR'
    m=bpy.data.materials.new('sky');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.8,.9,1,1);b.inputs['Emission Strength'].default_value=16;b.inputs[0].default_value=(0,0,0,1)
    me=bpy.data.meshes.new('s');me.from_pydata([(-.3,2.1,.8),(1.6,2.1,.8),(1.6,2.1,2.3),(-.3,2.1,2.3)],[],[(0,1,2,3)]);o=bpy.data.objects.new('s',me);S.collection.objects.link(o);me.materials.append(m);o.visible_diffuse=False;o.visible_shadow=False;o.visible_glossy=False
    for i,p in enumerate(((-1.0,.6,.95),(.3,.7,1.0))):
        co.location=p;co.rotation_euler=(1.5707963,0,0);S.render.filepath=f'/home/claude/g/probe{i}.exr';bpy.ops.render.render(write_still=True)
    sys.exit()
name=mode;N=int(sys.argv[2]);sm=int(sys.argv[3]);o=bpy.data.objects[name]
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.render.bake.use_clear=True;S.render.bake.margin=0
def go(flt,s):
    S.cycles.samples=s;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter=flt,uv_layer='LM',use_clear=True,margin=0);a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1];print(name,flt,time.time()-t,flush=True);return a.copy()
A=go({'INDIRECT'},sm);so.hide_render=True;B=go({'DIRECT'},sm)
np.savez(f'lm_{name}.npz',a=A,b=B)
