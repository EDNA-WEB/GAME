import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();bpy.ops.wm.open_mainfile(filepath='msx.blend');MC={}
for m in list(bpy.data.materials):
    b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
    if not b or m.name in('bulb','litw','glass','brick','concr','fwsg') or b.inputs['Base Color'].is_linked:continue
    c=b.inputs['Base Color'].default_value;MC[m.name]=[round(c[0],4),round(c[1],4),round(c[2],4),round(b.inputs['Roughness'].default_value,2)];m.name='x_'+m.name
mesh(bpy.data.objects['msX'],['UVMap','LM']);hd['mc']=MC;write('old/msx.bin');pack('msx')
