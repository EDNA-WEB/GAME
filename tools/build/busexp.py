import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json,shutil,os
start();bpy.ops.wm.open_mainfile(filepath='bus.blend')
for m in bpy.data.materials:
    n=m.name.split('.0')[0];m.name='_';m['n']=n
seen={}
for m in list(bpy.data.materials):
    n=m['n']
    if n in seen:m.user_remap(seen[n])
    else:seen[n]=m;m.name=n
mesh(bpy.data.objects['busi2'],['UVMap','LM'])
for n in('busg2','bsw2','busx2','busxg2','busw3','busd2'):mesh(bpy.data.objects[n],['UVMap'])
write('old/bus2.bin');pack('bus2');shutil.copy('web/a/bus2.json','/home/claude/repo/game/a/bus2.json')
for f in('by_sgn','by_vin'):shutil.copy('rt/'+f+'.jpg','/home/claude/repo/game/a/'+f+'.jpg')
print('BIN',os.path.getsize('old/bus2.bin'),{m.name for m in bpy.data.materials if m.users})
