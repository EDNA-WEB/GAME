import bpy
bpy.ops.wm.open_mainfile(filepath='char.blend')
for b in bpy.data.objects['rig'].data.bones:
    if not b.name.endswith('.R') :print(b.name,[round(v,3) for v in b.head_local],[round(v,3) for v in b.tail_local])
import numpy as np
for n in('shirt','pants','skin'):
    a=np.array([v.co for v in bpy.data.objects[n].data.vertices]);print(n,a.min(0).round(3),a.max(0).round(3))
a=np.array([v.co for v in bpy.data.objects['pants'].data.vertices]);h=a[(a[:,2]>.66)&(a[:,2]<.74)];print('butt',h.max(0),h.min(0))
