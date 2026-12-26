import bpy,json,math
from mathutils import Vector
def setup():
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open('mkt.json'))
    for o in S.objects:
        if o.name[:2]=='md':o.hide_render=True
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.80,.90,1,1);b.inputs[1].default_value=1.6
    for g,x,y,z,k in J['lt']:
        a=bpy.data.lights.new('L','AREA');a.shape='RECTANGLE';a.energy=58 if k==1 else 40;a.color=(1,.965,.90) if k==1 else(.86,.95,1);a.size=.3 if k==1 else .9;a.size_y=1.5 if k==1 else .25
        o=bpy.data.objects.new('L',a);S.collection.objects.link(o);o.location=(x,y,z)
    c=S.cycles;c.max_bounces=6;c.diffuse_bounces=4;c.transparent_max_bounces=6;c.sample_clamp_indirect=5;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if b and m.name in('bulb','litw'):b.inputs['Emission Strength'].default_value=.6
