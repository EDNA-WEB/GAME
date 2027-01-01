import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='chod.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='ht_lam' else m.name
for n in('chod','chou'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('chd','chdd','chdg','chlk'):mesh(bpy.data.objects[n],['UVMap'])
write('old/chod.bin');pack('chod');import shutil,os;shutil.copy('web/a/chod.json','/home/claude/repo/game/a/chod.json')
for n in('lkr','lkr_n','sgn'):shutil.copy(f'rt/ch_{n}.jpg','/home/claude/repo/game/a/ch_'+n+'.jpg')
print('BIN',os.path.getsize('old/chod.bin'),{m.name for m in bpy.data.materials if m.users})
