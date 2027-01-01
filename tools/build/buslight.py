import math,bpy
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes['Background'];n.inputs[0].default_value=(.80,.90,1,1);n.inputs[1].default_value=2.2
l=bpy.data.lights.new('s','SUN');l.energy=5;l.angle=.05;l.color=(1,.93,.80);o_=bpy.data.objects.new('s',l);o_.rotation_euler=(.75,.55,.2);S.collection.objects.link(o_)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,-.85));g_=bpy.context.object;m_=bpy.data.materials.new('zem');m_.use_nodes=True;m_.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.30,.31,.29,1);g_.data.materials.append(m_)
S.render.engine='CYCLES';S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5
for o_ in bpy.data.objects:
    if o_.type=='MESH' and o_.name not in('busi2',g_.name):o_.hide_render=True
