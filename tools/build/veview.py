import bpy,sys,math
from mathutils import Vector
md=sys.argv[1];bpy.ops.wm.open_mainfile(filepath='vest.blend');S=bpy.context.scene;exec(open('velight.py').read())
S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((4.25,-13.35,F+1.65),(2.6,-11.3,F+1.0),72),((2.3,-11.3,F+1.65),(4.1,-13.4,F+.9),72),((2.3,-12.4,F+1.55),(4.4,-12.4,F+1.1),72),((4.25,-11.4,F+1.6),(2.6,-13.6,F+.8),72),((3.3,-12.0,F+1.5),(3.15,-13.6,F+.9),66),((3.2,-12.4,F+1.4),(3.2,-11.12,F+1.3),70)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/veb{i}.png';bpy.ops.render.render(write_still=True)
