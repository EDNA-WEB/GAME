import json,gzip,base64,os,re
from PIL import Image
os.chdir('/home/claude/g');sz={}
for n in('scene','gang','fire','house'):
    g=gzip.compress(open(f'old/{n}.bin','rb').read(),9);open(f'web/a/{n}.json','w').write(json.dumps([base64.b64encode(g).decode()]));sz[n]=os.path.getsize(f'web/a/{n}.json')
for n,m in(('tile',768),('tile_n',512),('tilef',768),('tilef_n',512),('carpet',512),('carpet_n',512)):Image.open(f'rt/{n}.jpg').resize((m,m),Image.LANCZOS).save(f'web/a/{n}.jpg',quality=84)
for n in('skin','skin_n','shirt','shirt_n','pants','pants_n'):Image.open(f'f1_{n}.jpg').resize((1024,1024) if n in('skin','shirt') else (512,512),Image.LANCZOS).save(f'web/a/f1_{n}.jpg',quality=84)
json.dump(sz,open('sizes.json','w'));print(sz)
