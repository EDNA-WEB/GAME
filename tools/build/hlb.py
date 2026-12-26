import bpy,math
from mathutils import Vector
def lights(kind):
    S=bpy.context.scene;S.render.engine='CYCLES'
    a=bpy.data.lights.new('s','SUN');a.energy=12.5;a.color=(1,.87,.70);a.angle=.012;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector((-.85,-.48,-.42)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.60,.76,1,1);b.inputs[1].default_value=.85
    if kind=='busi':
        for i in range(4):
            a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=.14;a.size_y=1.1;a.energy=10;a.color=(1,.97,.9);o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=(0,-1.55+i*1.34,2.04)
SHOW={'busi':('busi',),'busx':('busx','busxg','busi','busd'),'ride':('ride','ridf')}
def only(k):
    for o in bpy.data.objects:
        if o.type=='MESH':o.hide_render=o.name not in SHOW[k]
