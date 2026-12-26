import bpy,sys,math,os;sys.path.insert(0,'.')
from hl5 import lights,hide
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene;S.render.engine='CYCLES';M=sys.argv[3] if len(sys.argv)>3 else 'day';lights(M);hide();bpy.data.objects['labg'].hide_render=bpy.data.objects['labq'].hide_render=False;S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.resolution_x=640;S.render.resolution_y=400;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6 if M=='day' else 1.6
V=dict(lab=((-4.6,-10.4,-3.55),(-7.2,-7.4,-4.3)),lab2=((-7.0,-5.8,-3.5),(-5.3,-10.5,-4.2)),lab3=((-6.75,-8.9,-3.75),(-7.6,-8.9,-4.2)),stair=((-1.1,-10.55,-1.2),(-4.6,-10.6,-4.3)),porch=((8.4,-15.8,-1.),(4.6,-11.5,-1.6)),str1=((9.8,-14.0,-1.1),(14.5,-2,-1.7)),str2=((10.0,-9.5,-1.1),(15.5,-24,-1.6)),shop=((13.2,2.2,-1.2),(13.1,8,-1.4)),shed=((6.4,-25.4,-1.2),(6.7,-27.5,-1.8)),str3=((12.4,-3,-.9),(5,-9,-.6)),shed2=((4.9,-22.6,-1.2),(6.7,-26,-1.7)),liv=((-3.4,-14.6,-1.),(-.6,-11,-1.6)))
K=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else list(V);os.makedirs('/tmp/pv',exist_ok=True)
for k in K:
    a,b=V[k];c=bpy.data.cameras.new('c');c.angle=math.radians(74);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.camera=o;S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.new('RGB',(640*3,400*-(-len(K)//3)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%3*640,i//3*400))
im.save('/tmp/pv.png')
