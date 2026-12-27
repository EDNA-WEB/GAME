import bpy,sys,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='komora.blend');S=bpy.context.scene;exec(open('klight.py').read())
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=False;S.cycles.max_bounces=6;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((-60.6,-.95,1.6),(-61.3,1.0,.5),66),((-61.6,1.2,1.0),(-60.8,-1.0,1.0),70),((-60.6,1.0,1.0),(-61.6,-.6,.9),70),((-60.55,-.3,1.55),(-61.9,.7,.8),66),((-60.9,.7,1.0),(-60.8,1.78,.5),60)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>2 and str(i) not in sys.argv[2]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/kb{i}.png';bpy.ops.render.render(write_still=True)
