import numpy as np,cv2,os,subprocess
from PIL import Image
import pyoidn;OI=os.path.dirname(pyoidn.__file__)+'/oidn'
for f in os.listdir(OI+'/bin'):os.chmod(OI+'/bin/'+f,0o755)
def dil(img,m,n):
    inv=(1-m).astype(np.uint8);_,lab=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.nonzero(m);lut=np.zeros(lab.max()+1,int);lut[lab[ys,xs]]=np.arange(len(ys));k=lut[lab];return img[ys[k],xs[k]]
def den(a):
    with open('/tmp/i.pfm','wb') as h:h.write(b'PF\n%d %d\n-1.0\n'%(a.shape[1],a.shape[0]));h.write(a[::-1].astype('<f4').tobytes())
    subprocess.run([OI+'/bin/oidnDenoise','-f','RTLightmap','--hdr','/tmp/i.pfm','-o','/tmp/o.pfm'],env={**os.environ,'LD_LIBRARY_PATH':OI+'/lib'},capture_output=True);b=open('/tmp/o.pfm','rb').read();return np.frombuffer(b[-a.size*4:],'<f4').reshape(a.shape)[::-1].copy()
for n,o,k in(('I','i5A',7.),('Id','i5D',7.),('J','i5K',3.)):
    a=np.load(f'lm_{n}.npz')['a'];m=a[...,3]>0;a=a[...,:3]*k;a=dil(np.clip(a,0,6),m,8).astype(np.float32);a=dil(den(a),m,8);e=np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8);f=f'/home/claude/repo/game/a/lm_{o}.jpg';Image.fromarray(e).save(f,quality=92,subsampling=0);print(f,m.mean(),os.path.getsize(f))
for f in('gcsg','velr','croc'):Image.open(f+'.jpg').save(f'/home/claude/repo/game/a/{f}.jpg',quality=88)
