import bpy,sys,math;from mathutils import Vector
exec(open('c2l.py').read())
V=dict(K1=('c2K',(31.2,2.6,1.75),(41,-3,1.),78),K2=('c2K',(37.5,3.2,1.65),(38.4,7,1.35),75),K3=('c2K',(33.6,-3.2,1.3),(34.4,-4.2,.75),55),B1=('c2B',(-206.6,1.5,1.7),(-211,-1.4,.9),80),B2=('c2B',(-212.8,-2.2,1.6),(-207.5,.2,1.1),80),L1=('c2L',(-237,2.0,1.75),(-242,-1.6,1.0),80))
K=sys.argv[1].split(',') if len(sys.argv)>1 else list(V)
for k in K:
    nm,a,b,f=V[k];bpy.ops.wm.open_mainfile(filepath='c2.blend');S=bpy.context.scene;setup2(nm);S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=800;S.render.resolution_y=450;S.view_settings.view_transform='AgX';S.view_settings.exposure=.2
    c=bpy.data.cameras.new('c');c.angle=math.radians(f);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.new('RGB',(1600,450*-(-len(K)//2)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%2*800,i//2*450))
im.save('/tmp/pvs.png')
