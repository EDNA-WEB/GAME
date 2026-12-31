import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='mil.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='ht_lam' else m.name
mesh(bpy.data.objects['mil'],['UVMap','LM']);mesh(bpy.data.objects['mild'],['UVMap']);mesh(bpy.data.objects['milz'],['UVMap'])
write('old/mil.bin');pack('mil');import shutil;shutil.copy('web/a/mil.json','/home/claude/repo/game/a/mil.json')
for n in('pap',):shutil.copy(f'rt/ml_{n}.jpg','/home/claude/repo/game/a/ml_'+n+'.jpg')
