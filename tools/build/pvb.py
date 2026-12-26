import bpy,sys,math;sys.path.insert(0,'.')
from hlb import *
V=dict(i1=('busi',(-.2,-2.9,1.55),(0,2,.75)),i2=('busi',(0,2.9,1.5),(0,-3,.9)),i3=('busi',(.0,-1.1,1.35),(-1.0,-3.0,.7)),x1=('busx',(-6,-8.5,1.9),(0,-.6,1.3)),x2=('busx',(6.5,8,2.2),(0,0,1.3)),r1=('ride',(0,30,.9),(-1,0,0)))
K=sys.argv[1].split(',') if len(sys.argv)>1 else list(V)
for k in K:
    kd,a,b=V[k];bpy.ops.wm.open_mainfile(filepath='bus.blend');S=bpy.context.scene;lights(kd);only(kd);S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=640;S.render.resolution_y=400;S.view_settings.view_transform='AgX';S.view_settings.exposure=.4
    if kd=='busx':bpy.data.objects['busi'].location=(0,0,.82);bpy.data.objects['busi'].scale=(1,1.2,.98);bpy.data.objects['busd'].location=(-1.20,-3.72,0)
    c=bpy.data.cameras.new('c');c.angle=math.radians(70);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.camera=o;S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.new('RGB',(640*3,400*-(-len(K)//3)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%3*640,i//3*400))
im.save('/tmp/pvb.png')
