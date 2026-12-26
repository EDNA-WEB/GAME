import bpy,sys,json,gzip,base64,os
src=open('export.py').read();exec(src[:src.index("bpy.ops.wm.open_mainfile(filepath='room.blend')")])
import anim
a=src.index("def clips(L):");exec(src[a:src.index("clips(anim.CL)")]);a=src.index("def write(f):");exec(src[a:src.index("write('old/scene.bin')")])
buf=bytearray();hd={'mesh':[],'clips':{}}
_mesh=dict(anim.L5)
bpy.ops.wm.open_mainfile(filepath='char.blend');anim.init();B=list(anim.solve(anim.idle(0),{}).keys())
for w,f in(('boy','char'),('mom','mom'),('dad','dad'),('b1','b1'),('b2','b2'),('b3','b3')):
    bpy.ops.wm.open_mainfile(filepath=f+'.blend');anim.REST.clear();anim.init();R=anim.REST;clips(list(anim.L5[w]))
if len(sys.argv)<2:
    bpy.ops.wm.open_mainfile(filepath='home.blend')
    for n in('strt','lab','shed'):mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in('folis','fleaf','sleaf','mower','labg','labq'):mesh(bpy.data.objects[n],['UVMap'])
write('old/life.bin')
g=gzip.compress(open('old/life.bin','rb').read(),9);open('web/a/life.json','w').write(json.dumps([base64.b64encode(g).decode()]));print('SIZE life',os.path.getsize('web/a/life.json'))
from PIL import Image
for n,m in(('asph',1024),('asph_n',1024),('concr',1024),('concr_n',1024),('brick',1024),('brick_n',512),('ptab',1024),('chalk',1024),('shop',1024),('det',1024)):
    im=Image.open(f'rt/{n}.jpg');k=m/im.width
    if k<1:im=im.resize((m,int(im.height*k)),Image.LANCZOS)
    im.save(f'web/a/{n}.jpg',quality=84)
