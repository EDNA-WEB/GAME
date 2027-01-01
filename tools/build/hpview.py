
import bpy,sys,math
from mathutils import Vector
src=open('chview.py').read();i=src.index("    sc=bpy.context.scene");h=src[:i].replace("a=sys.argv[1:]","a=['hp']")
exec(h)
for n in('hair','lashes'):
    m=bpy.data.materials[n];b_=m.node_tree.nodes['Principled BSDF'];b_.inputs['Roughness'].default_value=.5;b_.inputs['Specular IOR Level'].default_value=.18
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.shape_keys and 'smile' in o.data.shape_keys.key_blocks:o.data.shape_keys.key_blocks['smile'].value=.10;o.data.shape_keys.key_blocks['blink'].value=.03
from mathutils import Matrix
rg=bpy.data.objects['rig']
for n,a in(('upperarm.L',34),('upperarm.R',-34)):
    b=rg.pose.bones[n];H=b.head.copy();b.matrix=Matrix.Translation(H)@Matrix.Rotation(math.radians(a),4,'Y')@Matrix.Translation(-H)@b.matrix
m=bpy.data.materials.get('socks')
if m:m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.02,.018,.02,1)
N_=int(sys.argv[1]) if len(sys.argv)>1 else 24
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=N_;sc.cycles.transparent_max_bounces=40;sc.render.resolution_x=560;sc.render.resolution_y=700;sc.view_settings.view_transform='Standard'
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.55,.52,.5,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.55
def L(loc,e,s,c):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1.2))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
L((1.1,-1.6,1.9),26,.9,(1,.94,.86));L((-1.6,-.9,1.3),7,1.2,(.8,.88,1));L((-.3,1.5,1.9),22,.8,(1,.95,.9))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
V_=[((.0,-1.1,1.27),(0,-.04,1.235),17),((-.50,-.95,1.31),(0,-.04,1.235),17),((.55,-2.9,1.05),(0,0,.70),27)]
from PIL import Image
I=Image.new('RGB',(1680,700))
for k,(p,t,f) in enumerate(V_):
    p,t=Vector(p),Vector(t);co.location=p;co.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(f);sc.render.filepath=f'/tmp/hpv{k}.png';bpy.ops.render.render(write_still=True);I.paste(Image.open(f'/tmp/hpv{k}.png').convert('RGB'),(k*560,0))
import cv2,numpy as np
q=np.array(I);q=cv2.fastNlMeansDenoisingColored(q,None,3,3,5,9) if N_<60 else q;Image.fromarray(q).save('/tmp/hpv.jpg',quality=92)
