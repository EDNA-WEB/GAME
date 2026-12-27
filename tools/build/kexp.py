import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='komora.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0]
mesh(bpy.data.objects['cupn'],['UVMap','LM'])
for n in('cupw','cupg'):mesh(bpy.data.objects[n],['UVMap'])
write('old/komora.bin');pack('komora');import shutil;shutil.copy('web/a/komora.json','/home/claude/repo/game/a/komora.json');print([(m['n'],[g[2] for g in m['g']]) for m in hd['mesh']])
