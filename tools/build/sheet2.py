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
_z=np.load('duvet2.npz');DF=_z['f'];DT=_z['t'];U,W=int(_z['U']),int(_z['W'])
dm=bpy.data.meshes.new('d');dm.from_pydata(DF[0].tolist(),[],[(j*U+i,j*U+i+1,(j+1)*U+i+1,(j+1)*U+i) for j in range(W-1) for i in range(U-1)]);dob=bpy.data.objects.new('d',dm);s.collection.objects.link(dob);dm.polygons.foreach_set('use_smooth',[True]*len(dm.polygons))
_m=bpy.data.materials.new('dv');_m.use_nodes=True;_m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.75,.72,.6,1);dm.materials.append(_m)
_s=dob.modifiers.new('s','SOLIDIFY');_s.thickness=.03;_s.offset=0
def duv(t):
    k=float(np.interp(t,DT,np.arange(len(DT))));k=min(k,len(DF)-1.001);a=int(k);f=k-a;dm.vertices.foreach_set('co',(DF[a]*(1-f)+DF[a+1]*f).ravel());dm.update()
cam=bpy.data.cameras.new('c');cam.lens=38;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co
def shot(name,ts,a,b,out,lens=38,cols=6):
    cam.lens=lens;co.location=a;co.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();ims=[]
    P={}
    for t in ts:
        anim.apply(anim.CL[name](t),P)
        dy=anim.chairY(t) if name=='sit' else .23 if name=='desk' else 0
        ch.location.y=.64+dy;bk.location.y=.45+dy
        duv(t if name=='mkbed' else 9);s.render.filepath='/tmp/f.png';bpy.ops.render.render(write_still=True);i=Image.open('/tmp/f.png').convert('RGB');ImageDraw.Draw(i).text((5,5),f'{name} {t:.2f}',fill=(255,0,0));ims.append(i)
    print(name,P)
    r=(len(ims)+cols-1)//cols;o=Image.new('RGB',(300*cols,300*r))
    for k,i in enumerate(ims):o.paste(i,(k%cols*300,k//cols*300))
    o.save(out)

box((-2.07,-1.79,0),(-1.05,-1.24,2.02),(.8,.8,.8));sph=[]
bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(1.5-.075,.6-.36,.11))
shot('mkbed',[0,.65,1.0,1.5,2.0,2.5,3.0,3.5,3.95,4.4,4.8,5.8],(.9,.5,1.5),(-1.2,.3,.45),'q1.png',34,6)
shot('wopen',[0,.5,.9,1.2,1.65,2.3],(-.3,.2,1.3),(-1.6,-1.0,.8),'q2.png',34,6)
import mathutils
rig=anim.rig;
rig.location=(1.5,.6,0)
shot('windup',[0,.5,1.0],(3.4,.1,.8),(1.5,.4,.65),'q3.png',45,6)
shot('strike',[.10,.17,.30],(3.4,.1,.8),(1.5,.4,.65),'q4.png',45,6)
shot('scared',[.2,1.3,2.6],(1.9,-1.4,1.0),(1.5,.6,.75),'q5.png',45,6)
from PIL import Image
o=Image.new('RGB',(1800,1500));y=0
for n in('q1','q2'):
    i=Image.open(n+'.png');o.paste(i,(0,y));y+=i.height
o.paste(Image.open('q3.png').crop((0,0,900,300)),(0,y));o.paste(Image.open('q4.png').crop((0,0,900,300)),(900,y));o.paste(Image.open('q5.png').crop((0,0,900,300)),(0,y+300));o.save('q.png')
