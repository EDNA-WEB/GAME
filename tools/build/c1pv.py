import bpy,sys,math;from mathutils import Vector
exec(open('c1l.py').read())
V=dict(A=('c1A','day',(-60.55,-.95,1.45),(-61.6,1.0,.6),80),A2=('c1A','day',(-60.6,1.2,1.0),(-61.5,-1.1,.9),85),B=('c1B','day',(-74.0,-1.5,1.7),(-75.6,1.2,.8),82),B2=('c1B','day',(-76.6,1.4,1.7),(-73.6,-.8,.9),82),C1=('c1C','n',(-101.5,-12.5,1.7),(-99.6,-2,1.6),65),C2=('c1C','n',(-97.4,-2.2,1.8),(-103,1.5,1.0),80),C3=('c1C','n',(-98.0,2.8,1.6),(-97.8,9,3.6),80),C4=('c1C','n',(-98.9,8.2,4.5),(-102.4,10.6,3.2),80),C5=('c1C','n',(-101.8,11.6,4.4),(-99.8,7.9,3.4),75),D=('c1D','day',(-126,-3.2,1.9),(-132,1.2,.8),75),E=('c1E','day',(-157,-11.5,1.8),(-161,0,2.0),62),E2=('c1E','night',(-157,-11.5,1.8),(-161,0,2.0),62))
K=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else list(V)
for k in K:
    nm,mo,a,b,f=V[k];bpy.ops.wm.open_mainfile(filepath='c1.blend');S=bpy.context.scene;setup(nm,mo);S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=640;S.render.resolution_y=400;S.view_settings.view_transform='AgX';S.view_settings.exposure=.3
    c=bpy.data.cameras.new('c');c.angle=math.radians(f);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.new('RGB',(640*3,400*-(-len(K)//3)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%3*640,i//3*400))
im.save('/tmp/pvs.png')
