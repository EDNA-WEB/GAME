import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='ulica.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0]
mesh(bpy.data.objects['strt'],['UVMap','LM'])
for n in('folis','tufs'):mesh(bpy.data.objects[n],['UVMap'])
write('old/ulica.bin');pack('ulica')
import shutil;shutil.copy('web/a/ulica.json','/home/claude/repo/game/a/ulica.json')
print([ (m['n'],[g[2] for g in m['g']]) for m in hd['mesh']])
