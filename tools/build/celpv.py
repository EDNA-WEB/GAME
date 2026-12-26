import bpy,sys,math
from mathutils import Vector
from PIL import Image
exec(open('cell_l.py').read())
L=[('day',(3.9,.4,1.5),(.3,3.,1.0),75),('day',(.4,.5,1.5),(3.8,3.2,1.),75),('day',(-1.1,-1.,1.6),(-1.0,6,1.),75),('day',(-2.6,6.6,1.7),(-7.6,3.4,.9),75),('day',(-7.6,6.8,1.7),(-2.8,3.0,.8),75),('day',(-2.5,1.4,1.7),(-7.5,-1.,.8),75),('day',(-7.4,7.9,1.7),(-3.,11,1.),75),('day',(9,27,3.6),(-2,6,4.),70),('night',(3.,36,3.3),(2,10,3.),60),('night',(3.9,.4,1.5),(.3,3.,1.0),75)]
ims=[]
for i,(m,a,b,f) in enumerate(L):
    bpy.ops.wm.open_mainfile(filepath='cel.blend');S=bpy.context.scene;setup(m)
    for n,p,r in(('cdE',(3.22,1.95,0),0),('cdQ',(3.22,1.95,0),0),('cdD',(-.1,1.41,0),0),('cdV',(3.2,11.5,1.6),1.5708),('cdR',(1.3,.42,0),0),('cdG',(-3.2,11,1.48),0)):
        o=bpy.data.objects[n];o.hide_render=False;o.location=(-4500+p[0],p[1],p[2]);o.rotation_euler=(0,0,r)
    c=bpy.data.cameras.new('c');c.angle=math.radians(f);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=(-4500+a[0],a[1],a[2]);o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.resolution_x=560;S.render.resolution_y=340;S.cycles.samples=24;S.cycles.use_denoising=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=1.2 if m=='day' and i!=7 else 2.6 if m=='night' else 0;S.render.filepath=f'/tmp/cv{i}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(f'/tmp/cv{i}.png').convert('RGB'))
o=Image.new('RGB',(1680,340*4))
for i,m in enumerate(ims):o.paste(m,(i%3*560,i//3*340))
o.save('/tmp/cv.png')
