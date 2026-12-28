import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='vest.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='ht_lam' else m.name
mesh(bpy.data.objects['vest'],['UVMap','LM'])
write('old/vest.bin');pack('vest');import shutil;shutil.copy('web/a/vest.json','/home/claude/repo/game/a/vest.json')
for n in('flr','flr_n','flr_r','wpp','wpp_n','mat','pap','mir','mir_r','mir_m'):shutil.copy(f'rt/ht_{n}.jpg','/home/claude/repo/game/a/ht_'+n+'.jpg')
