import bpy,math
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='/home/claude/g/cafood.blend');S=bpy.context.scene
o=[x for x in bpy.data.objects if x.type=='MESH'];T=[x for x in o if x.name.startswith('cf')];Pp=[x for x in o if x.name.startswith('cp')]
for i,x in enumerate(T):x.location=((i%3)*.47,-(i//3)*.36,0)
for i,x in enumerate(Pp):x.location=(3+(i%4)*.60,-(i//4)*.66,0)
me=bpy.data.meshes.new('f');me.from_pydata([(-2,-4,-.07),(8,-4,-.07),(8,3,-.07),(-2,3,-.07)],[],[(0,1,2,3)]);f=bpy.data.objects.new('f',me);S.collection.objects.link(f);m=bpy.data.materials.new('f');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.15,.08,.04,1);me.materials.append(m)
def ar(p,q,s,e,c):l=bpy.data.lights.new('a','AREA');l.size=s;l.energy=e;l.color=c;k=bpy.data.objects.new('a',l);S.collection.objects.link(k);k.location=p;k.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
for cx in(.5,3.9):ar((cx-1.2,1.0,1.6),(cx,-.3,0),.9,45,(1,.88,.72));ar((cx+1.6,-2.,1.2),(cx,-.3,0),1.4,22,(.75,.86,1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.35
S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='JPEG'
c=bpy.data.cameras.new('c');c.clip_start=.01;k=bpy.data.objects.new('c',c);S.collection.objects.link(k);S.camera=k;S.render.resolution_x=1400;S.render.resolution_y=880
for i,(p,q,l) in enumerate((((.47,-.95,.85),(.47,-.19,0),45),((3.9,-2.2,1.55),(3.9,-.62,0),40),((3.3,-1.75,.55),(3.3,-.9,0),45),((.43,-.62,.22),(.43,-.36,.03),60),((.90,-.26,.20),(.90,0,.04),60),((-.06,-.62,.24),(-.05,-.34,.03),60))):
    k.location=p;k.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();c.lens=l;S.render.filepath=f'/tmp/ed/fd{i}.jpg';bpy.ops.render.render(write_still=True)
