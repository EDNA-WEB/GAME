import bpy,gzip,base64,json,cv2,numpy as np
im=bpy.data.images.load('/home/claude/g/probech.exr');im.colorspace_settings.name='Linear Rec.709';w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3];print('mean',a.mean((0,1)))
a=np.minimum(a,40.);a=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);a=np.roll(a,-64,1);M=a.max(-1);ex=np.where(M>1e-6,np.ceil(np.log2(np.maximum(M,1e-6))),-128);s=255/2.0**ex;O=np.dstack([np.clip(np.round(a*s[...,None]),0,255),np.clip(ex+128,0,255)[...,None]]).astype(np.uint8).tobytes()
json.dump([base64.b64encode(gzip.compress(O,9)).decode()],open('/home/claude/repo/game/a/probech.json','w'))
