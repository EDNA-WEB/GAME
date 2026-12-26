import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='gc.blend');S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=20;S.cycles.use_denoising=True;S.render.resolution_x=800;S.render.resolution_y=500;S.view_settings.view_transform='AgX';O=bpy.data.objects
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.7,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
W=O['gxW']
for x in(1.32,-1.28):
    for s in(1,-1):q=W.copy();S.collection.objects.link(q);q.location=(x,s*.72,.312);q.rotation_euler=(0,0,0 if s>0 else math.pi)
W.location=(0,30,0)
def pl(n,p,r=(0,0,0)):O[n].location=p;O[n].rotation_euler=[math.radians(a) for a in r]
pl('gxA',(.434,0,.629));pl('gxV',(.40,.37,.775),(0,-66,0));pl('gxC',(-.62,0,.562));pl('gxS',(.262,-.36,1.335),(0,-62,0));pl('gxN',(.592,-.33,1.0),(0,0,190));pl('gxK',(-1.72,.12,.42))
for i,n in enumerate(('gpC','gpR','gpP','gpK','gpS','gpN','gpM','gpE','gpH','gpJ','gxF')):pl(n,(0,40+i,0))
if 'trunk' in sys.argv:pass
g=bpy.data.meshes.new('f');g.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]);S.collection.objects.link(bpy.data.objects.new('f',g))
l=bpy.data.lights.new('l','AREA');l.energy=500;l.size=4;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=(4,-5,6);o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
l=bpy.data.lights.new('d','POINT');l.energy=6;l.color=(1,.8,.55);l.shadow_soft_size=.05;o=bpy.data.objects.new('d',l);S.collection.objects.link(o);o.location=(-.03,0,1.32)
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.clip_start=.01
V=dict(a=((4.6,3.4,1.7),(0,0,.6),36,0),b=((-4.4,2.9,1.9),(-.3,0,.6),36,1),c=((-.28,.36,1.10),(.6,-.12,.76),80,0),d=((-2.9,.5,1.75),(-1.72,0,.45),52,1),e=((.35,-.1,1.12),(-1.0,0,.75),85,0),f=((5.2,1.6,1.0),(0,0,.65),34,0),g=((-.02,.37,1.07),(.5,.37,.86),60,0))
from PIL import Image;I=[]
for k in (sys.argv[1] if len(sys.argv)>1 else 'abcdef'):
    p,t,f,op=V[k];O['gxT'].matrix_world=__import__('mathutils').Matrix.Translation((-1.46,0,.965))@__import__('mathutils').Matrix.Rotation(math.radians(68*op),4,'Y')@__import__('mathutils').Matrix.Translation((1.46,0,-.965));c.angle=math.radians(f);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/tmp/gc_{k}.png';bpy.ops.render.render(write_still=True);I.append(Image.open(S.render.filepath).convert('RGB'))
m=Image.new('RGB',(1600,500*-(-len(I)//2)))
for i,q in enumerate(I):m.paste(q,(i%2*800,i//2*500))
m.save('/tmp/gc.jpg',quality=90)
