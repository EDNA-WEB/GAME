# livb.py day|night|probe|view [samples] [N] – svetlo obývačky
import bpy,sys,time,math,bmesh,numpy as np;sys.path.insert(0,'.')
from mathutils import Vector
from hl5 import lights,hide
md=sys.argv[1];sm=int(sys.argv[2]) if len(sys.argv)>2 else 24;N=int(sys.argv[3]) if len(sys.argv)>3 else 2048
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene;S.render.engine='CYCLES'
with bpy.data.libraries.load('liv.blend') as(a,b):b.objects=['liv']
L=b.objects[0];S.collection.objects.link(L);D=bpy.data.objects['down'];bm=bmesh.new();bm.from_mesh(D.data)
iv=lambda v:-4.62<v.co.x<2.06 and -17.14<v.co.y<-10.95 and -2.56<v.co.z<-.04
bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(iv(v) for v in f.verts)],context='FACES');bm.to_mesh(D.data);bm.free()
nt=md=='night';lights('night' if nt else 'day');hide(('foliage','folis','tufts','tufs') if nt else ('foliage',))
F=-2.52
for o in list(S.objects):
    if o.type!='LIGHT':continue
    d=o.data;p=o.location
    if d.type=='SUN':bpy.data.objects.remove(o);continue
    if -4.7<p.x<2.05 and -17.2<p.y<-11.1 and F<p.z<0:bpy.data.objects.remove(o)
def pt(p,e,c=(1,.80,.56),r=.05):
    a=bpy.data.lights.new('p','POINT');a.energy=e;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
k=1. if nt else .22
pt((-2.3,-14,F+1.935),30*k,r=.10);pt((.45,-16.17,F+1.935),30*k,r=.10);pt((.45,-13.2,F+2.30),20*k,r=.10);pt((-1.15,-15.62,F+1.45),17*(1 if nt else .5),(1,.76,.48),.05)
if nt:pt((-4.3,-14,F+1.25),2.5,(.55,.72,1),.3)
else:
    a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=3.1;a.size_y=1.7;a.energy=200;a.color=(.80,.90,1);o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=(-2.1,-17.07,F+1.25);o.rotation_euler=Vector((0,1,-.10)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
    a=bpy.data.lights.new('s','SUN');a.energy=15;a.color=(1,.80,.56);a.angle=.012;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector((.42,.76,-.47)).to_track_quat('-Z','Y').to_euler()
    for n in('gard',):bpy.data.objects[n].visible_shadow=False
for m in bpy.data.materials: # tienidlá prepúšťajú svetlo
    if m.name.split('.')[0]=='lampshade' and m.node_tree:
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.9,.74,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.72;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
    if nt and m.name.split('.')[0] in('out','frost','outq','screen') and m.node_tree.nodes.get('Principled BSDF'):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
if md in('view','probe'):
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.cycles.use_denoising=True;S.cycles.samples=sm
    if md=='probe':
        c.type='PANO';c.panorama_type='EQUIRECTANGULAR';S.render.resolution_x=512;S.render.resolution_y=256;S.render.image_settings.file_format='OPEN_EXR';co.location=(-1.2,-14.6,F+1.25);co.rotation_euler=(1.5707963,0,0);S.render.filepath='/home/claude/g/probelv.exr';bpy.ops.render.render(write_still=True)
    else:
        S.render.resolution_x=1280;S.render.resolution_y=720;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0;c.sensor_width=36
        for i,(p,q,fv) in enumerate((((1.7,-16.5,1.65),(-2.2,-12.6,.85),72),((-3.7,-11.5,1.75),(.8,-16.2,.7),72),((1.6,-11.6,1.6),(-3.4,-15.8,.8),72),((-3.9,-15.2,1.2),(-1.6,-12.9,.7),66))):
            if len(sys.argv)>4 and str(i) not in sys.argv[4]:continue
            p=Vector((p[0],p[1],p[2]+F));q=Vector((q[0],q[1],q[2]+F));co.location=p;co.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(fv/2))*16/9);S.render.filepath=f'/tmp/lvv{i}.png';bpy.ops.render.render(write_still=True)
    sys.exit()
if 'patch' in sys.argv:
    q=L.copy();q.data=L.data.copy();q.name='patch';S.collection.objects.link(q)
    fl=lambda f:len(f.verts)==4 and all(abs(v.co.y+11.128)<.002 for v in f.verts) and f.calc_area()>3
    bm=bmesh.new();bm.from_mesh(q.data);k=[f for f in bm.faces if not fl(f)];print('ploch',len(bm.faces)-len(k));bmesh.ops.delete(bm,geom=k,context='FACES');bm.to_mesh(q.data);bm.free()
    bm=bmesh.new();bm.from_mesh(L.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if fl(f)],context='FACES');bm.to_mesh(L.data);bm.free();L=q
o=L;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM']
im=bpy.data.images.new('b',N,N,float_buffer=True)
for m in {s.material for s in o.material_slots}:
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
S.cycles.samples=sm;t=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM',use_clear=True,margin=0)
a=np.array(im.pixels[:],np.float32).reshape(N,N,4)[::-1]
if 'patch' in sys.argv:z=np.load(f'lm5_liv_{md}.npz')['a'];m=a[...,3]>0;print('patch px',m.sum(),a[m][:,:3].mean());z[m]=a[m];a=z
np.savez(f'lm5_liv_{md}.npz',a=a);print('done',md,time.time()-t,flush=True)
