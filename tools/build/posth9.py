import numpy as np,json,os,subprocess,sys,cv2
from PIL import Image
src=open('post.py').read();exec(src[src.index('import pyoidn'):src.index("for n,sz in")])
def den(a):
    with open('/tmp/i.pfm','wb') as h:h.write(b'PF\n%d %d\n-1.0\n'%(a.shape[1],a.shape[0]));h.write(a[::-1].astype('<f4').tobytes())
    subprocess.run([OI+'/bin/oidnDenoise','-f','RTLightmap','--hdr','/tmp/i.pfm','-o','/tmp/o.pfm'],env={**os.environ,'LD_LIBRARY_PATH':OI+'/lib'},capture_output=True)
    b=open('/tmp/o.pfm','rb').read();return np.frombuffer(b[-a.size*4:],'<f4').reshape(a.shape)[::-1].copy()
GN=dict(scC=1.,house=1.,up2=1.,down=1.,gard=1.6,strt=1.6,shed=3.,shell=1.,furn=1.)
for n in sys.argv[1:]:
    nm,mode=n.split(':');z=np.load(f'lm5_{nm}_{mode}.npz')['a'];m=z[...,3]>0;a=z[...,:3];print(n,round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3))
    if mode=='night':
        a=a*np.array([1.,1/.74,1/.47],np.float32);a=np.repeat(a.mean(-1,keepdims=True),3,-1)*GN[nm]
    a=dil(np.clip(a,0,6),m,8).astype(np.float32);a=dil(den(a),m,8);e=np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8);f=f'web/a/lm_{"strtS" if nm=="scX" else nm}'+('_n' if mode=='night' else '')+'.jpg'
    if mode=='night':Image.fromarray(e[...,0]).save(f,quality=88)
    else:Image.fromarray(e).save(f,quality=92,subsampling=0)
    print(f,os.path.getsize(f))
