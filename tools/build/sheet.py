import bpy,sys,math;sys.path.insert(0,'.')
bpy.ops.wm.open_mainfile(filepath='char.blend')
import anim,mats;from mathutils import Vector;mats.go();anim.init()
from PIL import Image,ImageDraw
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True;s.render.resolution_x=s.render.resolution_y=300;s.render.use_persistent_data=True
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.85,.9,1)
l=bpy.data.lights.new('k','SUN');l.energy=2;lo=bpy.data.objects.new('k',l);s.collection.objects.link(lo);lo.rotation_euler=(.6,.5,0)
def box(a,b,c):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(x+y)/2 for x,y in zip(a,b)]);o=bpy.context.object;o.scale=[y-x for x,y in zip(a,b)];m=bpy.data.materials.new('b');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*c,1);o.data.materials.append(m);return o
box((-2.1,-1.8,-.05),(2.1,1.8,0),(.5,.4,.3));box((-2.08,-.25,0),(-1.18,1.72,.355),(.7,.7,.7));box((-1.1,1.33,0),(-.72,1.75,.42),(.4,.3,.2));box((-1.05,1.38,.42),(-.95,1.43,.51),(.7,.1,.1))
box((-.1,1.12,.57),(1.3,1.77,.60),(.6,.45,.3));ch=box((.36,.46,.32),(.74,.82,.35),(.6,.3,.2));bk=box((.36,.44,.35),(.74,.46,.70),(.6,.3,.2))
box((-2.0,1.2,.36),(-1.25,1.68,.41),(.9,.9,.9))
import numpy as np
_z=np.load('duvet.npz');DF=_z['f'];U,W=int(_z['U']),int(_z['W'])
dm=bpy.data.meshes.new('d');dm.from_pydata(DF[0].tolist(),[],[(j*U+i,j*U+i+1,(j+1)*U+i+1,(j+1)*U+i) for j in range(W-1) for i in range(U-1)]);dob=bpy.data.objects.new('d',dm);s.collection.objects.link(dob);dm.polygons.foreach_set('use_smooth',[True]*len(dm.polygons))
_m=bpy.data.materials.new('dv');_m.use_nodes=True;_m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.75,.72,.6,1);dm.materials.append(_m)
_s=dob.modifiers.new('s','SOLIDIFY');_s.thickness=.03;_s.offset=0
def duv(t):
    k=min(max(t*6,0),len(DF)-1.001);a=int(k);f=k-a;dm.vertices.foreach_set('co',(DF[a]*(1-f)+DF[a+1]*f).ravel());dm.update()
cam=bpy.data.cameras.new('c');cam.lens=38;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co
def shot(name,ts,a,b,out,lens=38,cols=6):
    cam.lens=lens;co.location=a;co.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();ims=[]
    P={}
    for t in ts:
        anim.apply(anim.CL[name](t),P)
        dy=anim.chairY(t) if name=='sit' else .23 if name=='desk' else 0
        ch.location.y=.64+dy;bk.location.y=.45+dy
        duv(t if name=='wake' else 0 if name=='sleep' else 15);s.render.filepath='/tmp/f.png';bpy.ops.render.render(write_still=True);i=Image.open('/tmp/f.png').convert('RGB');ImageDraw.Draw(i).text((5,5),f'{name} {t:.2f}',fill=(255,0,0));ims.append(i)
    print(name,P)
    r=(len(ims)+cols-1)//cols;o=Image.new('RGB',(300*cols,300*r))
    for k,i in enumerate(ims):o.paste(i,(k%cols*300,k//cols*300))
    o.save(out)
which=sys.argv[1:]
if 'wake' in which:shot('wake',[0,.95,1.6,2.15,2.38,3.0,3.7,5.05,5.4,5.7,6.05,6.4,7.0,7.9,8.25,9.25,9.9,10.15,10.45,10.75,11.05,11.35,11.75,13.2],(.3,-.6,1.5),(-1.45,.75,.5),'s_wake.png',36)
if 'stand' in which:shot('stand',[0,.45,.7,.95,1.2,1.5,1.75,2.4],(.6,-1.2,1.1),(-1.1,.8,.6),'s_stand.png',42,4)
if 'walk' in which:shot('walk',[i*.98/8 for i in range(8)],(2.6,-.4,.9),(0,0,.68),'s_walk.png',60,4)
if 'sit' in which:shot('sit',[0,.35,.7,1.05,1.4,1.75,2.05,2.35,2.75,3.2,3.95,5.2],(-1.2,-.5,1.35),(.45,.95,.5),'s_sit.png',45,4)
if 'desk' in which:shot('desk',[0.5,4.6],(1.9,.5,1.1),(.5,1.0,.7),'s_desk.png',55,2)
