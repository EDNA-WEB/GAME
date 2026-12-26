import numpy as np,cv2,os,shutil,sys
from PIL import Image
sys.argv;os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
os.makedirs('web/a',exist_ok=True)
import pyoidn;OI=os.path.dirname(pyoidn.__file__)+'/oidn'
import stat
for _f in os.listdir(OI+'/bin'):os.chmod(OI+'/bin/'+_f,0o755)
def dil(img,m,n):
    inv=(1-m).astype(np.uint8);_,lab=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.nonzero(m);lut=np.zeros(lab.max()+1,int);lut[lab[ys,xs]]=np.arange(len(ys));k=lut[lab];return img[ys[k],xs[k]]
for n,sz in(('shell',1024),('furn',2048)):
    if not os.path.exists(f'lm_{n}.npz'):continue
    z=np.load(f'lm_{n}.npz');a=z['a'][...,:3]+z['b'][...,:3];m=(z['b'][...,3]>0)|(z['a'][...,3]>0);print(n,m.mean(),np.percentile(a[m],[5,50,95,99.5]))
    a=dil(np.clip(a,0,6),m,8).astype(np.float32)
    def pfm(f,x):
        with open(f,'wb') as h:h.write(b'PF\n%d %d\n-1.0\n'%(x.shape[1],x.shape[0]));h.write(x[::-1].astype('<f4').tobytes())
    pfm('/tmp/i.pfm',a);import subprocess
    r=subprocess.run([OI+'/bin/oidnDenoise','-f','RTLightmap','--hdr','/tmp/i.pfm','-o','/tmp/o.pfm'],env={**os.environ,'LD_LIBRARY_PATH':OI+'/lib'},capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-200:])
    b=open('/tmp/o.pfm','rb').read();a=np.frombuffer(b[-a.size*4:],'<f4').reshape(a.shape)[::-1].copy();a=dil(a,m,8)
    e=np.sqrt(np.clip(a,0,6)/6).astype(np.float32)
    Image.fromarray(np.clip(e*255+.5,0,255).astype(np.uint8)).save(f'web/a/lm_{n}.jpg',quality=95,subsampling=0)
OI=None
import bpy
out=b''
for i in 0,1:
    im=bpy.data.images.load(f'/home/claude/g/probe{i}.exr');im.colorspace_settings.name='Linear Rec.709';w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3]
    a=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);print(a.max(),a.mean());a=np.roll(a,-64,1) # row 0 = bottom
    M=a.max(-1);ex=np.where(M>1e-6,np.ceil(np.log2(np.maximum(M,1e-6))),-128);s=255/2.0**ex
    out+=np.dstack([np.clip(np.round(a*s[...,None]),0,255),np.clip(ex+128,0,255)[...,None]]).astype(np.uint8).tobytes()
open('web/a/probes.bin','wb').write(out)
shutil.copy('web/scene.bin','web/a/scene.bin')
for n in 'floor floor_n floor_r birch birch_n walnut plaster_n linen_n rug rug_n blueprint poster1 poster2 mat books card out duvet duvet_n'.split():shutil.copy(f'rt/{n}.jpg','web/a/')
shutil.copy('rt/clock.png','web/a/')
for n in 't_skin t_skin_n t_shirt t_shirt_n t_pants t_pants_n'.split():shutil.copy(n+'.jpg','web/a/')
for n in 't_hair t_eye t_lash'.split():shutil.copy(n+'.png','web/a/')
