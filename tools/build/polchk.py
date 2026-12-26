import bpy,sys,math;from mathutils import Vector
exec(open('poll.py').read());md=sys.argv[1];X=-620.;z0=.45
def chk():
    for m in bpy.data.materials:
        t=m.node_tree
        if not t or m.name.split('.')[0] in('glass','canv','leaf','foliage'):continue
        o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'];b=t.nodes.get('Principled BSDF')
        if not o or not b:continue
        g=t.nodes.new('ShaderNodeNewGeometry');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,0,1,1);e.inputs[1].default_value=3;x=t.nodes.new('ShaderNodeMixShader');t.links.new(g.outputs['Backfacing'],x.inputs[0]);t.links.new(b.outputs[0],x.inputs[1]);t.links.new(e.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o[0].inputs[0])
V=dict(A=((-9,-30,1.8),(1,-11,4.),68),B=((16,-28,2.2),(4,-10,3.6),66),L=((3.4,-10.4,2.05),(-2,-5,1.2),80),L2=((-3.6,-4.6,2.1),(3,-10,1.3),80),D=((-5.6,-10.4,2.1),(-10,-6.5,1.6),82),R=((-10.9,-10.5,2.1),(-16.5,-5,1.5),82),E=((7.7,-4.5,2.),(7.7,-10,1.2),85),O=((17.4,-4.6,2.1),(12,-9.5,1.4),82),K=((-17.4,-2.4,2.),(0,-3.2,1.5),70),U=((-6.6,10.3,2.3),(-15,1,1.2),80),U2=((-17.2,.0,2.2),(-7,6,1.5),78),S=((-5.6,-1.2,2.),(-.6,2.4,1.1),82),F=((-5.4,3.4,2.),(-1.8,9.6,1.2),84),F2=((-.2,10.2,2.),(-4.5,4.,1.3),84),P=((.8,3.9,2.),(4.2,.6,1.5),84),I=((5.,-1.2,2.),(8.2,3.2,1.2),84),I2=((8.9,3.6,1.9),(4.2,.6,1.5),84),T=((.9,5.,2.),(6,9.5,1.3),82),C=((13.75,-1.2,2.05),(13.9,9,1.2),76),C2=((15.3,1.95,2.),(17.6,3.4,1.),88),Y=((9.,12.2,2.4),(21,24.5,1.8),72),Z=((-17,13,2.),(-6,22,1.6),72))
K=sys.argv[2].split(',') if len(sys.argv)>2 else list(V)
bpy.ops.wm.open_mainfile(filepath='pol.blend');S=bpy.context.scene;setup(md);S.cycles.samples=3;S.cycles.use_denoising=False;S.render.resolution_x=480;S.render.resolution_y=270;chk();S.view_settings.view_transform='AgX';S.view_settings.exposure=-.1 if md=='day' else .7;S.render.use_persistent_data=True
c=bpy.data.cameras.new('c');c.clip_start=.03;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o
for k in K:
    a,b,f=V[k];h=0 if k in 'ABYZ' else z0;a=(a[0]+X,a[1],a[2]+h);b=(b[0]+X,b[1],b[2]+h);c.angle=math.radians(f);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/pv/{k}.png';bpy.ops.render.render(write_still=True)
from PIL import Image
w=3;im=Image.new('RGB',(480*w,270*-(-len(K)//w)))
for i,k in enumerate(K):im.paste(Image.open(f'/tmp/pv/{k}.png').convert('RGB'),(i%w*480,i//w*270))
im.save('/tmp/pvs.png')
