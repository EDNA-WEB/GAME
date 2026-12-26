import bpy,sys;sys.path.insert(0,'.');bpy.ops.wm.open_mainfile(filepath='house.blend')
from look import look
from hl import lights
lights()
for n in('leaf','wleaf','drawer','brush','comb'):bpy.data.objects[n].hide_render=True
bpy.context.scene.view_settings.view_transform='AgX'
look('/home/claude/g/h1',[((1.4,-1.95,1.5),(1.4,-7,.7),20),((.5,-4.2,1.6),(-1.0,-2.3,.7),16),((.45,-2.1,1.6),(-1.0,-4.2,.5),16),((.45,-4.7,1.7),(-1.0,-7.6,.6),17),((.3,-7.9,1.6),(-1.2,-4.6,1.0),17),((1.4,-6.4,1.6),(1.4,-9.5,-.6),22)],(520,480),24,False)
