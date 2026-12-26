import bpy,sys;sys.path.insert(0,'.');bpy.ops.wm.open_mainfile(filepath='room.blend')
from mathutils import Vector
from look import look
l=bpy.data.lights.new('k','SUN');l.energy=9;l.color=(1,.86,.68);l.angle=.01;o=bpy.data.objects.new('k',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=Vector((-.75,-.58,-.47)).to_track_quat('-Z','Y').to_euler()
a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=1.6;a.size_y=1.2;a.energy=120;a.color=(.8,.9,1);o=bpy.data.objects.new('a',a);bpy.context.scene.collection.objects.link(o);o.location=(.65,2.05,1.52);o.rotation_euler=Vector((0,-1,0)).to_track_quat('-Z','Y').to_euler()
bpy.context.scene.view_settings.view_transform='AgX';bpy.context.scene.view_settings.exposure=.2
look('/home/claude/g/r1',[((1.7,-1.6,1.65),(-.7,.8,.6),18),((-1.0,-.9,1.4),(.8,1.5,.7),22),((.2,.7,1.35),(.45,1.5,.6),24)],(700,560),40,False)
