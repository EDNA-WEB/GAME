import bpy,sys,math;from mathutils import Vector
exec(open('campl.py').read());md=sys.argv[1];X=-430.
V=dict(A=((-31,-41,2.),(-20,-14,2.),62),B=((-3,-7,2.2),(3,30,.6),70),C=((8,31,2.4),(-6,0,1.4),62),D=((-.5,-15.4,2.1),(-3,-24,1.6),80),D2=((3.6,-15.2,2.2),(-8,-20,1.5),75),E=((-25.3,-11.2,1.95),(-24.6,-16.5,1.1),80),F=((-19.6,-11.2,1.95),(-22.4,-16.3,1.),80),G=((22.6,-17.8,1.75),(21.4,-24,1.1),85),H=((30.6,-23.2,1.9),(37.5,-27.5,1.),80),I=((21.8,13.8,1.95),(18.4,24,.9),80),K=((-29.4,-3.9,1.95),(-34.2,-2.2,1.1),80),L=((-24.,-6.5,1.8),(-32,0,1.7),62),M=((4.2,-1.6,1.7),(-4,7,.7),65),N=((20,-2,2.),(13,8,2.8),62),O=((-36,-6,1.7),(-41,14,1.),62),P_=((14,-13,2.),(22,-20,1.7),65))
K=sys.argv[2].split(',') if len(sys.argv)>2 else list(V)
bpy.ops.wm.open_mainfile(filepath='camp.blend');S=bpy.context.scene;setup(md);S.cycles.samples=20;S.cycles.use_denoising=True;S.render.resolution_x=640;S.render.resolution_y=360;S.view_settings.view_transform='AgX';S.view_settings.exposure=-.2 if md=='day' else .9;S.render.use_persistent_data=True
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o
for k in K:
    a,b,f=V[k];a=(a[0]+X,*a[1:]);b=(b[0]+X,*b[1:]);c.angle=math.radians(f);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
w=3;im=Image.new('RGB',(640*w,360*-(-len(K)//w)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%w*640,i//w*360))
im.save('/tmp/pvs.png')
