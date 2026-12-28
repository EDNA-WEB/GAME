import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='kelko.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='ke_shd' else m.name
mesh(bpy.data.objects['kelk'],['UVMap','LM'])
mesh(bpy.data.objects['kedl'],['UVMap']);mesh(bpy.data.objects['kedr'],['UVMap'])
write('old/kelk.bin');pack('kelk');import shutil;shutil.copy('web/a/kelk.json','/home/claude/repo/game/a/kelk.json')
for n in('flr','flr_n','flr_r','wpp','wpp_n','wpp_r','rug','fur','fur_n','cur','pap','scr'):shutil.copy(f'rt/ke_{n}.jpg','/home/claude/repo/game/a/ke_'+n+'.jpg')
