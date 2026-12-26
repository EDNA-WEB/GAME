import bpy,numpy as np,cv2,json,gzip,base64,os,subprocess,sys
from PIL import Image
P=open('old/probes.bin','rb').read()[:256*128*4*2];Q=b''
for i in range(2,10):
    im=bpy.data.images.load(f'/home/claude/g/probe{i}.exr');im.colorspace_settings.name='Linear Rec.709';w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3]
    a=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);print(i,a.max(),a.mean());a=np.roll(a,-64,1);M=a.max(-1);ex=np.where(M>1e-6,np.ceil(np.log2(np.maximum(M,1e-6))),-128);s=255/2.0**ex
    b=np.dstack([np.clip(np.round(a*s[...,None]),0,255),np.clip(ex+128,0,255)[...,None]]).astype(np.uint8).tobytes()
    if i<5:P+=b
    else:Q+=b
for n,o in(('probes',P),('probes2',Q)):open(f'web/a/{n}.json','w').write(json.dumps([base64.b64encode(gzip.compress(o,9)).decode()]))
src=open('post.py').read();exec(src[src.index('import pyoidn'):src.index("for n,sz in")])
for n in('house','up2','down','gard'):
    f=f'lm_{n}.npz'
    if not os.path.exists(f) or (n=='house' and os.path.getmtime(f)<os.path.getmtime('home.blend')):print('skip',n);continue
    a=np.load(f)['a'];m=a[...,3]>0;a=a[...,:3];print(n,m.mean(),np.percentile(a[m],[5,50,95,99.5]))
    a=dil(np.clip(a*float(os.environ.get('K_'+n,'1')),0,6),m,8).astype(np.float32)
    with open('/tmp/i.pfm','wb') as h:h.write(b'PF\n%d %d\n-1.0\n'%(a.shape[1],a.shape[0]));h.write(a[::-1].astype('<f4').tobytes())
    subprocess.run([OI+'/bin/oidnDenoise','-f','RTLightmap','--hdr','/tmp/i.pfm','-o','/tmp/o.pfm'],env={**os.environ,'LD_LIBRARY_PATH':OI+'/lib'},capture_output=True)
    b=open('/tmp/o.pfm','rb').read();a=np.frombuffer(b[-a.size*4:],'<f4').reshape(a.shape)[::-1].copy();a=dil(a,m,8);e=np.sqrt(np.clip(a,0,6)/6)
    Image.fromarray(np.clip(e*255+.5,0,255).astype(np.uint8)).save(f'web/a/lm_{n}.jpg',quality=92,subsampling=0);print(os.path.getsize(f'web/a/lm_{n}.jpg'))
