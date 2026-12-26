import bpy,json,math
from mathutils import Vector
def setup():
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open('cafe.json'))
    for o in S.objects:
        if o.name[:2]=='md':o.hide_render=True
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.74,.86,1,1);b.inputs[1].default_value=2.2
    for g,x,y,z,k in J['lt']:
        a=bpy.data.lights.new('L','POINT' if k==1 else 'SPOT' if k==3 else 'AREA');a.energy={1:20,2:26,3:60,4:34}[k];a.color=(1,.80,.55) if k!=3 else(1,.72,.45)
        if k==1:a.shadow_soft_size=.045
        o=bpy.data.objects.new('L',a);S.collection.objects.link(o);o.location=(x,y,z)
        if k==2:a.shape='DISK';a.size=.35
        if k==3:a.spot_size=1.3;a.spot_blend=.7;o.rotation_euler=Vector((0,.5,-1)).to_track_quat('-Z','Y').to_euler()
        if k==4:a.shape='RECTANGLE';a.size=2.4;a.size_y=.2;o.rotation_euler=Vector((0,1,-.5 if z>2 else .4)).to_track_quat('-Z','Y').to_euler()
    c=S.cycles;c.max_bounces=6;c.diffuse_bounces=4;c.transparent_max_bounces=6;c.sample_clamp_indirect=5;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if b and m.name in('bulb','litw'):b.inputs['Emission Strength'].default_value=.8
