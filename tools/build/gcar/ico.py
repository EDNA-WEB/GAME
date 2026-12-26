import bpy,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='gc.blend');S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;S.render.resolution_x=S.render.resolution_y=160;S.render.film_transparent=True;S.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.88,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
l=bpy.data.lights.new('l','SUN');l.energy=3.5;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.rotation_euler=(.6,.5,0)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.type='ORTHO'
for k,L,d in(('revo',['gpR'],(.25,-1,.35)),('crow',['gpC'],(.3,-1,.8)),('hsaw',['gpS'],(.2,-1,.35)),('plie',['gpN','gpM'],(.1,-.35,1)),('cata',['gpE'],(.5,-1,.7)),('ckey',['gpK'],(.1,-.4,1))):
    for q in bpy.data.objects:
        if q.type=='MESH':q.hide_render=q.name not in L
    P=[v.co for n in L for v in bpy.data.objects[n].data.vertices];mn=Vector([min(p[i] for p in P) for i in range(3)]);mx=Vector([max(p[i] for p in P) for i in range(3)]);m=(mn+mx)/2;c.ortho_scale=(mx-mn).length*.98;d=Vector(d).normalized()*3;co.location=m+d;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'/home/claude/repo/game/a/ic_{k}.png';bpy.ops.render.render(write_still=True)
