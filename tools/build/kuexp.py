import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='kuch.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='kt_lamp' else m.name
mesh(bpy.data.objects['kuch'],['UVMap','LM']);mesh(bpy.data.objects['kufd'],['UVMap'])
write('old/kuch.bin');pack('kuch');import shutil;shutil.copy('web/a/kuch.json','/home/claude/repo/game/a/kuch.json')
G='/home/claude/repo/game/a/'
for n in('flr','flr_n','flr_r','til','til_n','til_r','dor','pnt','pnt_n','cre','wop','wop_n','wop_r','pls','pls_n','cei','enm','gin','pap'):shutil.copy(f'rt/kt_{n}.jpg',G+f'kt_{n}.jpg')
