# náhľad: ulview.py [vzorky] [indexy]
import bpy,sys,math;sys.path.insert(0,'.')
from mathutils import Vector
from hl5 import lights,hide
bpy.ops.wm.open_mainfile(filepath='home.blend');S=bpy.context.scene
for n in('strt','folis','tufs'):bpy.data.objects.remove(bpy.data.objects[n])
with bpy.data.libraries.load('ulica.blend') as(a,b):b.objects=['strt','folis','tufs']
for o in b.objects:S.collection.objects.link(o)
lights('day');hide();S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[1]);S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.transparent_max_bounces=16
S.render.resolution_x=960;S.render.resolution_y=540;S.view_settings.view_transform='AgX';S.view_settings.exposure=-1.6
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
V=[((13.3,-24,-1.0),(13.0,0,-1.3),60),((13.3,2,-1.0),(12.5,-30,-1.2),60),((13.2,-13,-1.2),(4,-11,-.6),62),((12.2,-17,-1.2),(22,-9,-.2),66),((12.5,-14,-1.3),(13.4,-33,-.4),62),((11.2,-10,-1.4),(8.7,-6.2,-2.3),55),((13.2,-3,-1.9),(16.6,-8,-2.55),60),((15,1,-.9),(32,.8,-1.0),62)]
for i,(p,q,f) in enumerate(V):
    if len(sys.argv)>2 and str(i) not in sys.argv[2]:continue
    co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=18/(math.tan(math.radians(f/2))*16/9);S.render.filepath=f'/tmp/ed/uv{i}.png';bpy.ops.render.render(write_still=True)
