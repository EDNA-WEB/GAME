import bpy,sys;sys.path.insert(0,'.');bpy.ops.wm.open_mainfile(filepath='char.blend')
from look import look;import mats;mats.go()
bpy.data.objects['skin'].data.shape_keys.key_blocks['smile'].value=.25
look('/home/claude/g/o1',[((0,-.7,1.25),(0,0,1.25),70),((.22,-.62,1.25),(0,0,1.23),50),((.8,.3,1.4),(0,0,1.23),50)],(560,760),16)
