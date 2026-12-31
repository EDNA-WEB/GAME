import bpy,sys,math
from mathutils import Vector
md=sys.argv[1];bpy.ops.wm.open_mainfile(filepath='trie.blend');S=bpy.context.scene;exec(open('trilight.py').read())
S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.0
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((-6.5,-2.9,1.75),(-13,-7.2,.95),72),((-14.4,-2.9,1.75),(-7.5,-8.2,.9),72),((-9.2,-5.9,1.55),(-15,-6.1,1.5),66),((-13.9,-6.4,1.55),(-6,-6.2,1.2),72),((-11.6,-7.1,1.45),(-12.6,-8.6,.62),50),((-10.5,-8.9,1.6),(-11.2,-2.4,1.4),72)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/trb{i}.png';bpy.ops.render.render(write_still=True)
