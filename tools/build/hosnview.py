import bpy,sys,math
bpy.ops.wm.open_mainfile(filepath='hosn.blend');S=bpy.context.scene;exec(open('hosnlight.py').read());
S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.2
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
Vw=[((0,.8,1.6),(-5,6.5,1.0),68),((-9,1.0,1.7),(4,6,.9),68),((9.4,7,1.7),(-4,1,1.0),68),((-9.4,9.1,1.6),(4,9.1,1.3),62),((-3.0,11.0,1.7),(4,16,.8),68),((-3.9,11.0,1.7),(-9,15.5,.9),68),((6.0,11.0,1.7),(-2.5,15.6,.7),60),((8.9,11.3,1.6),(7.2,14.4,1.1),70)]
for i,(p,q,f) in enumerate(Vw):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','):continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/hsv{i}.jpg';S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
