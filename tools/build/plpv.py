import sys
exec(open('pl_l.py').read())
nm=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=nm+'.blend');S=bpy.context.scene;setup(nm);S.cycles.samples=16;S.cycles.use_denoising=True;S.render.resolution_x=800;S.render.resolution_y=450;S.view_settings.view_transform='AgX';S.view_settings.exposure=.6
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;X={'church':-8000,'museum':-9000,'townhall':-10000,'hosp':-11000,'cine':-12000,'libr':-13000,'gara':-14000}[nm]
V=dict(hosp=dict(a=((.8,.7,1.9),(-3,7,1.0),88),b=((-9.2,1.0,2.4),(6,7,.8),85),c=((-9.6,9.2,1.9),(6,8.9,1.),80),d=((-4.2,10.9,2.2),(-9,15.5,.8),88),e=((1.0,10.9,2.0),(3.4,16,.7),90),f=((6.1,11.2,2.2),(-3,16,.6),85)),
 cine=dict(a=((.6,.6,1.8),(-1.5,8,1.6),90),b=((-6.6,7.4,2.4),(6,1.6,1.0),88),c=((-4.0,8.8,1.8),(2,22,2.4),85),d=((7.5,21.6,2.4),(-4,9,1.2),88)),
 libr=dict(a=((-.4,.7,1.9),(1,14,1.6),88),b=((8.4,1.0,2.6),(-5,12,1.2),85),c=((0,9.8,1.8),(-8.6,8,1.6),80),d=((7.8,15.6,2.4),(0,6,1.0),88)),
 gara=dict(a=((.6,.7,1.9),(-1,11,1.4),92),b=((7.0,7.6,2.5),(-6,5,1.0),88),c=((-6.8,2.4,2.4),(6,9.5,1.),88),d=((2.0,7.4,1.9),(6.5,11.8,1.),85)),
church=dict(a=((.3,.6,1.8),(-.2,20,2.6),82),b=((-5.0,17.6,2.4),(3.5,3,1.),85),c=((1.6,12.6,1.9),(5.4,16.4,1.3),75),d=((-1.6,13.6,1.8),(-5.4,17.6,1.2),80)),
 townhall=dict(a=((.6,.7,1.9),(-.6,14,2.4),85),b=((7.2,12.6,2.9),(-7,2,1.3),85),c=((8.6,11.8,2.6),(18,4,1.3),85),d=((-11.6,30.5,1.8),(8,32,1.4),80),e=((-4.6,34.2,2.0),(-11,39,1.0),88),f=((3.4,33.6,1.9),(-2.6,38.6,1.0),88),g=((4.6,33.6,2.0),(11,39,1.0),88),h=((5.8,50.6,1.9),(-5,60,1.1),85)),
 museum=dict(a=((1.5,.8,1.8),(-1,14,2.8),88),b=((-13.8,1.4,2.6),(6,14,1.4),88),c=((3,9.4,1.8),(13,8,1.4),80),d=((13.8,20.4,3.2),(-7,8,1.),88)))[nm]
from PIL import Image;ims=[]
for k in (sys.argv[2] if len(sys.argv)>2 else 'a,b,c,d,e,f,g,h' if nm=='townhall' else 'a,b,c,d,e,f' if nm=='hosp' else 'a,b,c,d').split(','):
    a,b,f=V[k];c.angle=math.radians(f);p=Vector((X+a[0],a[1],a[2]));o.location=p;o.rotation_euler=(Vector((X+b[0],b[1],b[2]))-p).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pl_{k}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(S.render.filepath).convert('RGB'))
im=Image.new('RGB',(1600,450*-(-len(ims)//2)))
for i,q in enumerate(ims):im.paste(q,(i%2*800,i//2*450))
im.save(f'/tmp/pv_{nm}.png')
