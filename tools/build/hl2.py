import bpy
from mathutils import Vector
from hl import lights as L1
def lights():
    L1();S=bpy.context.scene;F=-2.52
    def area(p,d,sx,sy,e,c):
        a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e*.55;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=p;o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    def pt(p,e,c,r=.12):
        a=bpy.data.lights.new('p','POINT');a.energy=e*.55;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
    sky=(.82,.91,1);warm=(1,.84,.64)
    area((5.29,-2.9,1.5),(-1,0,-.08),1.25,1.05,150,sky);pt((3.7,-2.9,2.2),40,warm);pt((4.52,-1.45,.92),5,warm,.05)
    area((3.35,-7.08,1.55),(0,1,-.1),.85,.75,90,sky);pt((3.3,-5.6,2.22),55,(1,.93,.84))
    area((-2.1,-17.07,F+1.25),(0,1,-.06),3.1,1.7,330,sky);pt((-2.3,-14,F+2.1),62,warm);pt((.4,-14.6,F+2.1),62,warm);pt((-1.15,-15.62,F+1.45),9,warm,.06)
    pt((3.3,-12.35,F+2.15),42,warm);area((4.36,-12.38,F+1.5),(-1,0,-.1),.5,.7,36,sky)
    area((4.35,-17.07,F+1.52),(0,1,-.1),1.15,.95,120,sky);area((2.84,-17.07,F+1.2),(0,1,-.1),.55,1.3,60,sky);pt((3.7,-15.4,F+2.12),58,(1,.90,.78))
    a=bpy.data.lights.new('s','SUN');a.energy=12.5;a.color=(1,.87,.70);a.angle=.012;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector((-.85,-.48,-.42)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.60,.76,1,1);b.inputs[1].default_value=.85
    # uzáver dverí detskej izby
    me=bpy.data.meshes.new('blk');me.from_pydata([(.9,-1.79,-.1),(1.9,-1.79,-.1),(1.9,-1.79,2.2),(.9,-1.79,2.2)],[],[(0,1,2,3)]);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o)
