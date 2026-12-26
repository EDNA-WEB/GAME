import sys
exec(open('cf_l.py').read())
bpy.ops.wm.open_mainfile(filepath='cafe.blend');S=bpy.context.scene;setup();S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=800;S.render.resolution_y=450;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;X=-7000
V=dict(a=((.2,.5,1.7),(-1,9,1.3),88),b=((6.9,.6,1.9),(-3,6,1.),85),c=((-1,5.6,1.6),(-1.6,9,1.6),80),d=((-5.4,7.2,2.),(5,2.5,.8),88))
from PIL import Image;ims=[]
for k in sys.argv[1].split(','):
    a,b,f=V[k];c.angle=math.radians(f);p=Vector((X+a[0],a[1],a[2]));o.location=p;o.rotation_euler=(Vector((X+b[0],b[1],b[2]))-p).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/cf_{k}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(S.render.filepath).convert('RGB'))
im=Image.new('RGB',(1600,450*-(-len(ims)//2)))
for i,q in enumerate(ims):im.paste(q,(i%2*800,i//2*450))
im.save('/tmp/cf.png')
