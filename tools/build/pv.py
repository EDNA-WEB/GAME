import bpy,sys,math;sys.path.insert(0,'.')
from hl2 import lights
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene;S.render.engine='CYCLES';lights();S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.resolution_x=560;S.render.resolution_y=350;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6
for n in('leaf','wleaf','drawer','brush','comb','fdoor','gleaf','drum'):
    if n in bpy.data.objects:bpy.data.objects[n].hide_render=True
V=dict(stu=((2.35,-4.1,1.6),(4.2,-1.6,.8)),stu2=((5.0,-1.5,1.7),(3.2,-4.3,1.0)),lau=((2.3,-4.7,1.6),(4.3,-6.3,.6)),liv=((1.8,-11.4,-.9),(-2.6,-15,-1.9)),liv2=((-4.3,-16.7,-.8),(.6,-12.5,-1.7)),ves=((2.35,-13.4,-.95),(4.2,-11.8,-1.6)),kit=((2.4,-13.95,-.9),(4.9,-16.2,-1.7)),gar=((3.0,-18.2,-1.0),(-2.5,-25,-1.4)),gar2=((-1.5,-20.5,-1.1),(6.5,-26.5,-1.6)),gar3=((-3,-27,-1.),(1.2,-17,-.6)),tree=((-1.2,-20.6,-1.0),(-4.6,-23.6,-.3)),st=((1.4,-7.2,1.5),(1.3,-12,-1.6)))
import os
for k in (sys.argv[2].split(',') if len(sys.argv)>2 else V):
    a,b=V[k];c=bpy.data.cameras.new('c');c.angle=math.radians(72);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.camera=o;S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
K=sys.argv[2].split(',') if len(sys.argv)>2 else list(V);im=Image.new('RGB',(560*3,350*-(-len(K)//3)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%3*560,i//3*350))
im.save('/tmp/pv.png')
