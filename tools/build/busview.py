import bpy,sys,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='bus.blend');S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=.2
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.
l=bpy.data.lights.new('s','SUN');l.energy=3;l.angle=.03;lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.7,-.5,.3);S.collection.objects.link(lo)
for m in bpy.data.materials:
    if m.name.startswith('by_gls'):
        b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Alpha'].default_value=.15
bpy.ops.mesh.primitive_plane_add(size=60)
c=bpy.data.cameras.new('c');c.clip_start=.01;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
D=bpy.data.objects
W0=D['busw3']
def ex(on):
    for n in('busx2','busxg2'):D[n].hide_render=not on
    for n in('busi2','busg2'):D[n].hide_render=False
    for o in(D['busi2'],D['busg2'],D['bsw2']):
        o.scale=(1,1.2,.98) if on else(1,1,1);o.location.z=.82 if on else 0
    D['bsw2'].location=(.61,-2.8*(1.2 if on else 1),(.82+.98*.97) if on else .97);D['bsw2'].rotation_euler=(-.95,0,0);D['bsw2'].hide_render=False
    D['busd2'].hide_render=not on;D['busd2'].location=(-1.2,-3.72,0)
ex(True)
for x,y,s in((-1.06,-4.98,0),(1.06,-4.98,1),(-1.06,2.45,0),(1.06,2.45,1)):
    o=W0.copy();S.collection.objects.link(o);o.hide_render=False;o.location=(x,y,.5);o.rotation_euler=(0,0,math.pi*s)
W0.hide_render=True;d2=D['busd2'].copy();S.collection.objects.link(d2);d2.scale=(1,-1,1);d2.location=(-1.2,-2.7,0);d2.hide_render=False;D['busd2'].hide_render=False
Vw=[((-5.5,-10.5,2.0),(-.2,-2.2,1.4),50,1),((6,-9,2.4),(0,-1,1.4),55,1),((4.6,8.5,2.1),(0,1.5,1.5),52,1),((0,2.6,1.55),(0,-3,1.1),72,0),((.1,-2.9,1.55),(0,3,.95),72,0),((-.3,-1.9,1.5),(.5,-3.2,.9),70,0)]
for i,(p,q,f,e) in enumerate(Vw):
    if len(sys.argv)>2 and str(i) not in sys.argv[2].split(','):continue
    ex(bool(e));co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/bus/v{i}.jpg';S.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
