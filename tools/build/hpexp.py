import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json,shutil,os
from PIL import Image
start();hd['ch']={}
for w in('hp',):
    rig(w);w0=w
    hd['ch'][w]=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B]
    chm(m=w)
write('old/harp.bin');pack('harp');D='/home/claude/repo/game/a/';shutil.copy('web/a/harp.json',D+'harp.json')
P=lambda a,b,m,q:Image.open(a).resize((m,m),Image.LANCZOS).save(D+b,quality=q)
for n_ in('hair','lash','eye'):
    im=Image.open(f'hp_{n_}.png');im.save(D+f'hp_{n_}.webp',quality=90,method=6)
for w in('hp',):
    P(w+'_skin.jpg',w+'_skin.jpg',2048,92);P(w+'_skin_n.jpg',w+'_skin_n.jpg',1024,86);P(w+'_shirt.jpg',w+'_shirt.jpg',1536,85);P(w+'_shirt_n.jpg',w+'_shirt_n.jpg',768,80);P(w+'_pants.jpg',w+'_pants.jpg',512,84);P(w+'_pants_n.jpg',w+'_pants_n.jpg',512,80)
print('BIN',os.path.getsize('old/harp.bin'),os.path.getsize(D+'harp.json'))
