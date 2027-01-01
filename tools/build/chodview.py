import bpy,sys,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='chod.blend');S=bpy.context.scene;exec(open('chodlight.py').read())
S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.3
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((-29,.6,1.6),(-10,-.2,1.2),62),((-20,-1.2,1.55),(-15.5,2.2,1.3),66),((4,.6,1.6),(24,0,1.2),62),((3.4,-3.4,1.6),(-3,-9,1.2),66),((0,1.6,1.7),(0,-11,1.2),66),((-3.4,-9.6,1.6),(3,1.0,1.4),70),((14,1.2,1.55),(8.5,-2.2,1.2),60),((1.4,-1.6,1.6),(.6,8,2.2),70),((-12,-.6,5.1),(-30,.2,4.8),62),((-1.4,2.4,5.2),(1.6,8.5,3.2),76),((8,1,5.1),(-6,-1.4,4.7),66),((12,1.2,1.5),(12.6,-2.2,1.1),60)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','):continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/chv{i}.jpg';S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
