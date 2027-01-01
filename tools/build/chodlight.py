import math,json,bpy
from mathutils import Vector
from mathutils import Vector as _V
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
C1=(.80,.90,1);H1=3.5
for a,b in((-5.,-2.9),(2.9,5.)):ar(((a+b)/2,-11.72,1.8),2.,1.7,120,C1,(0,1,-.12))
ar((0,-11.75,1.35),4.,2.3,150,C1,(0,1,-.10));ar((0,9.12,4.85),3.1,2.4,240,C1,(0,-1,-.25));ar((26.3,8.9,1.2),1.3,2.1,20,C1,(0,-1,0))
for x,s_ in((-30.33,1),(30.33,-1)):ar((x,0,H1+1.75),1.9,1.6,120,C1,(s_,0,-.1))
for x in(-3.,3.):ar((x,-2.6,H1+1.3),2.6,2.2,60,C1,(0,1,-.05))
for x in(-30.25,30.25):ar((x,0,1.2),1.9,2.1,12,(.95,.93,.88),(1 if x<0 else -1,0,0))
for p in json.load(open('/home/claude/g/chodlp.json')):
    if p[1]>4:e=34
    elif p[1]<-3:e=24
    else:e=38
    pt(tuple(p),e,r=.13)
l=bpy.data.lights.new('sun','SUN');l.energy=5.5;l.angle=.012;l.color=(1,.80,.55);so=bpy.data.objects.new('sun',l);S.collection.objects.link(so);so.rotation_euler=_V((-.42,.80,-.52)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
bm_=bpy.data.materials.new('blkm');bm_.use_nodes=True;bm_.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.10,.06,1)
def bq(q):me=bpy.data.meshes.new('bk');me.from_pydata(q,[],[tuple(range(len(q)))]);me.materials.append(bm_);o=bpy.data.objects.new('bk',me);S.collection.objects.link(o)
xw=lambda y,a,b,z0,z1:bq([(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)])
for c in(-24.2,-15.,6.,15.2):
    for z in(0,H1):xw(-2.3,c+.7,c+1.65,z,z+2.15)
for a,b in((-22.4,-21.45),(-13.6,-12.65),(-6.2,-5.25),(4.4,5.35),(9.,9.95),(17.2,18.15)):xw(2.3,a,b,0,2.15)
for a,b,h in((-27.6,-26.65,2.15),(-10.6,-9.65,2.15),(6.4,8.2,2.3)):xw(2.3,a,b,H1,H1+h)
xw(-11.71,-6.2,-5.,-1,4);xw(-11.71,5.,6.2,-1,4);xw(-11.71,-2.9,-2.1,-1,4);xw(-11.71,2.1,2.9,-1,4);xw(-11.71,-5,5,2.72,4);xw(-11.71,-5,-2.9,-1,.88);xw(-11.71,2.9,5,-1,.88)
bq([(-6.2,-11.8,3.23),(6.2,-11.8,3.23),(6.2,-2,3.23),(-6.2,-2,3.23)]);bq([(-31,-2.4,6.72),(31,-2.4,6.72),(31,2.4,6.72),(-31,2.4,6.72)]);bq([(-3.1,2.1,6.82),(3.1,2.1,6.82),(3.1,9,6.82),(-3.1,9,6.82)])
for x,sg in((-5.83,1),(5.83,-1)):bq([(x,-11.8,-1),(x,-2,-1),(x,-2,3.3),(x,-11.8,3.3)])
for m in bpy.data.materials:
    if m.name.split('.')[0]=='ht_lam':
        t=m.node_tree;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];x=t.nodes.new('ShaderNodeBsdfTransparent');x.inputs[0].default_value=(1,.92,.8,1);b=t.nodes['Principled BSDF'];mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.7;t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(x.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
for n in('chd','chdd','chdg','chlk'):bpy.data.objects[n].hide_render=True
S.render.engine='CYCLES';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
