import bpy,sys,math
bpy.ops.wm.open_mainfile(filepath='cafn.blend');S=bpy.context.scene;exec(open('cafnlight.py').read());bpy.data.objects['prox'].hide_render=True
S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.2
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
Vw=[((31.2,.3,1.7),(44,1.5,1.0),66),((36.5,3.2,1.6),(39.8,7.5,1.0),62),((39.4,4.9,1.62),(39.4,6.4,.95),60),((48.8,-8.6,2.0),(34,2,.9),66),((38.3,-5.6,1.35),(38.6,-4.2,.75),60),((45.5,4.5,1.6),(36,8,1.3),62),((40,5,1.7),(40,-9,1.3),70),((49,3.5,1.7),(31,-2,1.3),68),((39,7.4,1.6),(38.5,9,1.2),75),((44,7.4,1.6),(44,9,1.3),75)]
for i,(p,q,f) in enumerate(Vw):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','):continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/cfv{i}.jpg';S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
