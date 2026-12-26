src=open('export.py').read();exec(src[:src.index("bpy.ops.wm.open_mainfile(filepath='room.blend')")])
import anim
a=src.index("def clips(L):");exec(src[a:src.index("clips(anim.CL)")]);a=src.index("def write(f):");exec(src[a:src.index("write('old/scene.bin')")])
bpy.ops.wm.open_mainfile(filepath='char.blend');anim.init();R=anim.REST;B=list(anim.solve(anim.idle(0),{}).keys())
hd={'mesh':[],'clips':{},'ch':{}};clips(['cuff','cuffw'])
bpy.ops.wm.open_mainfile(filepath='dad.blend');anim.REST.clear();anim.init();R=anim.REST
hd['ch']['dad']=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
for n in('skin','teeth','lashes','eyes','shirt','pants','hair','socks'):
    o=bpy.data.objects[n];mesh(o,['UVMap'] if 'UVMap' in o.data.uv_layers else [o.data.uv_layers[0].name if o.data.uv_layers else None],B,anim.FK if n in('skin','lashes') else None);hd['mesh'][-1]['m']='dad'
clips(anim.DC)
bpy.ops.wm.open_mainfile(filepath='home.blend')
for n in('up2','down','gard'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('fdoor','gleaf','drum','panes','foliage','tufts'):mesh(bpy.data.objects[n],['UVMap'])
write('old/home.bin')
buf=bytearray();hd={'mesh':[]}
mesh(bpy.data.objects['house'],['UVMap','LM'])
for n in('leaf','wleaf','drawer','brush','comb'):mesh(bpy.data.objects[n],['UVMap'])
for w in('char1','char2'):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');o=bpy.data.objects['hair'];o.name='hair_'+w[-1];mesh(o,['UVMap'],B)
write('old/house.bin')
import json,gzip,base64
from PIL import Image
sz=json.load(open('sizes.json'))
for n in('house','home'):
    g=gzip.compress(open(f'old/{n}.bin','rb').read(),9);open(f'web/a/{n}.json','w').write(json.dumps([base64.b64encode(g).decode()]));sz[n]=os.path.getsize(f'web/a/{n}.json')
json.dump(sz,open('sizes.json','w'));print(sz)
for n,m in(('grass',1024),('grass_n',512),('bark',512),('bark_n',512),('plank',768),('plank_n',512),('roof',768),('roof_n',512),('slab',768),('slab_n',512)):
    im=Image.open(f'rt/{n}.jpg');im.resize((m//2,m) if n[:4]=='bark' else (m,m),Image.LANCZOS).save(f'web/a/{n}.jpg',quality=82)
im=Image.open('rt/sky.jpg');im.resize((2048,512),Image.LANCZOS).save('web/a/sky.jpg',quality=84);Image.open('rt/leafc.png').quantize(128).save('web/a/leafc.png');Image.open('rt/tuft.png').quantize(96).save('web/a/tuft.png')
for n in('skin','skin_n','shirt','shirt_n','pants','pants_n'):Image.open(f'dad_{n}.jpg').resize((1024,1024) if n in('skin','shirt') else (512,512),Image.LANCZOS).save(f'web/a/d1_{n}.jpg',quality=82)
