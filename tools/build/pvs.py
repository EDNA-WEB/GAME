import bpy,sys,math;from mathutils import Vector
exec(open('hls.py').read())
V=dict(cor=((-28,0,1.6),(0,0,1.4)),hall=((0,2,1.6),(0,-11,1.4)),hall2=((-4.6,-10.4,1.7),(3,3,1.2)),cls=((-6.6,-3.0,1.75),(-15,-7,1.1)),gym=((-31.2,10.5,2.2),(-48,-6,2)),caf=((31,8,1.9),(46,-6,1)),boys=((-3.8,2.8,1.6),(-11,8.5,.9)),prin=((-12.8,2.8,1.6),(-18.5,8,.8)),lib=((3.8,3,5.2),(20,8,4.3)),lab=((-3.8,2.9,5.2),(-18,7,4.3)),front=((14,-33,2.2),(-6,-9,3)),front2=((0,-27,1.2),(0,-11,3.0)),back=((-22,14,1.6),(8,30,1)),bins=((26,18,1.4),(35,11,.8)),air=((-55,-48,26),(0,5,0)),up=((28,0,5.1),(0,0,4.8)),st=((1.6,-1.5,1.7),(.2,8,2)),gal=((-5,-3,5.2),(3,-11,4.2)))
K=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else list(V);sm=int(sys.argv[2]) if len(sys.argv)>2 else 20
bpy.ops.wm.open_mainfile(filepath='sch.blend');S=bpy.context.scene;setup();S.cycles.samples=sm;S.cycles.use_denoising=True;S.render.resolution_x=640;S.render.resolution_y=400;S.view_settings.view_transform='AgX';S.view_settings.exposure=.3
c=bpy.data.cameras.new('c');c.angle=math.radians(75);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o
for k in K:
    a,b=V[k];o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
im=Image.new('RGB',(640*3,400*-(-len(K)//3)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%3*640,i//3*400))
im.save('/tmp/pvs.png')
