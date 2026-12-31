import bpy,sys,math
from mathutils import Vector
md=sys.argv[1];bpy.ops.wm.open_mainfile(filepath='mil.blend');S=bpy.context.scene;exec(open('millight.py').read())
S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((-2.0,.4,1.6),(.6,7,.8),74),((3.4,8.0,1.8),(-3.2,2.0,.8),74),((1.3,3.0,1.6),(4.0,.6,.9),76),((-1.2,3.9,1.5),(4.1,5.0,.8),66),((.6,4.9,1.5),(-4,6.5,1.4),70)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/mlb{i}.png';bpy.ops.render.render(write_still=True)
