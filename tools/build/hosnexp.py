import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json,shutil,os
start();bpy.ops.wm.open_mainfile(filepath='hosn.blend')
for m in bpy.data.materials:
    n=m.name.split('.0')[0];n={'ht_lam':'lampshade'}.get(n,n);m.name='_';m['n']=n
seen={}
for m in list(bpy.data.materials):
    n=m['n']
    if n in seen:m.user_remap(seen[n])
    else:seen[n]=m;m.name=n
mesh(bpy.data.objects['hosn'],['UVMap','LM'])
write('old/hosn.bin');pack('hosn');shutil.copy('web/a/hosn.json','/home/claude/repo/game/a/hosn.json')
shutil.copy('rt/hs_sgn.jpg','/home/claude/repo/game/a/hs_sgn.jpg')
print('BIN',os.path.getsize('old/hosn.bin'),{m.name for m in bpy.data.materials if m.users})
