import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json,shutil,os
start();bpy.ops.wm.open_mainfile(filepath='lab13.blend')
for m in bpy.data.materials:
    n=m.name.split('.0')[0];n={'ht_lam':'lampshade'}.get(n,n);m.name='_';m['n']=n
seen={}
for m in list(bpy.data.materials):
    n=m['n']
    if n in seen:m.user_remap(seen[n])
    else:seen[n]=m;m.name=n
mesh(bpy.data.objects['lab13'],['UVMap','LM'])
write('old/lab13.bin');pack('lab13');shutil.copy('web/a/lab13.json','/home/claude/repo/game/a/lab13.json')
print('BIN',os.path.getsize('old/lab13.bin'),{m.name for m in bpy.data.materials if m.users})
