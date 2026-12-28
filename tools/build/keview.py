import bpy,sys,math
from mathutils import Vector
md=sys.argv[1];bpy.ops.wm.open_mainfile(filepath='kelko.blend');S=bpy.context.scene;exec(open('kelight.py').read())
S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((1.75,-1.6,1.6),(-1.6,1.6,.9),72),((-1.75,1.6,1.6),(1.6,-1.4,.8),72),((1.6,.9,1.6),(-1.6,-1.6,.9),72),((-.6,-.9,1.5),(2.0,.1,.9),64),((0,-.6,1.5),(0,2,1.0),75),((.6,0,1.45),(-2,.1,1.2),75)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/keb{i}.png';bpy.ops.render.render(write_still=True)
