import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json,shutil,os
start();bpy.ops.wm.open_mainfile(filepath='cafn.blend')
for o in list(bpy.data.objects): # jedlo vždy čerstvé z cafood.blend
    if o.name[:2] in('cf','cp') and o.name!='cafn':bpy.data.objects.remove(o)
bpy.ops.outliner.orphans_purge(do_recursive=True)
with bpy.data.libraries.load('cafood.blend') as(a,b):b.objects=[n for n in a.objects if n[:2] in('cf','cp')]
for o in b.objects:bpy.context.scene.collection.objects.link(o)
for m in bpy.data.materials:
    n=m.name.split('.0')[0];n={'ht_lam':'lampshade'}.get(n,n);m.name='_';m['n']=n
seen={}
for m in list(bpy.data.materials):
    n=m['n']
    if n in seen:m.user_remap(seen[n])
    else:seen[n]=m;m.name=n
mesh(bpy.data.objects['cafn'],['UVMap','LM'])
F=sorted(o.name for o in bpy.data.objects if o.name[:2] in('cf','cp') and o.name not in('cafn',))
for n in F:o=bpy.data.objects[n];o.location=(0,0,0);bpy.context.view_layer.update();mesh(o,['UVMap','LM'])
write('old/cafn.bin');pack('cafn');shutil.copy('web/a/cafn.json','/home/claude/repo/game/a/cafn.json')
C=json.load(open('cafn_m.json'));json.dump([[t,round(x,3),round(y,3),round(z,4),round(a,3)] for t,x,y,z,a in C['meals']],open('/home/claude/repo/game/a/cafn_m.json','w'),separators=(',',':'));print('POTS',C['pots'])
for n in('fd','fd_n','sgn'):shutil.copy(f'rt/cf_{n}.jpg','/home/claude/repo/game/a/cf_'+n+'.jpg')
print('BIN',os.path.getsize('old/cafn.bin'),os.path.getsize('web/a/cafn.json'),F,{m.name for m in bpy.data.materials if m.users})
