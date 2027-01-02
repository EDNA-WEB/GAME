import bpy,sys,math
bpy.ops.wm.open_mainfile(filepath='kst.blend');S=bpy.context.scene;exec(open('kstlight.py').read());
S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.2
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
Vw=[((-3.25,.8,1.6),(-6.9,-.6,1.1),74),((-6.7,1.9,1.7),(-3.6,-1.2,.9),74),((-5.9,-1.0,1.6),(-4.6,2.4,1.0),80),((-6.4,.6,1.6),(-3.6,-1.5,1.1),66)]
for i,(p,q,f) in enumerate(Vw):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','):continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/ksv{i}.jpg';S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
