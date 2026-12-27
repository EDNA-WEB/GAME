import bpy,sys,math
from mathutils import Vector
md=sys.argv[1];bpy.ops.wm.open_mainfile(filepath='kuch.blend');S=bpy.context.scene;exec(open('kulight.py').read())
S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((2.35,-16.8,F+1.65),(4.8,-14.6,F+.95),68),((2.35,-13.9,F+1.65),(4.9,-16.4,F+.9),68),((4.55,-14.75,F+1.6),(2.7,-17.0,F+1.0),68),((3.9,-15.6,F+1.6),(3.3,-13.8,F+.7),66),((3.9,-15.1,F+1.55),(4.3,-16.9,F+.95),60),((3.3,-15.6,F+1.5),(5.3,-15.4,F+1.0),64)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/kub{i}.png';bpy.ops.render.render(write_still=True)
