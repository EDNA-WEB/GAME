import bpy,sys,gzip,base64,json,cv2,numpy as np
exec(open('c1l.py').read());O=b''
for nm,mo,p in(('c1A','day',(-60.95,.1,1.2)),('c1B','day',(-75,-.4,1.2)),('c1C','n',(-100,-.3,1.4)),('c1D','day',(-130,0,1.5)),('c1E','night',(-158,-8,1.7))):
    bpy.ops.wm.open_mainfile(filepath='c1.blend');S=bpy.context.scene;setup(nm,mo)
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=48;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR';co.location=p;co.rotation_euler=(1.5707963,0,0);f='/tmp/pr6.exr';S.render.filepath=f;bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(f);im.colorspace_settings.name='Linear Rec.709';w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3];print('mean',nm,a.mean((0,1)));bpy.data.images.remove(im)
    a=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);a=np.roll(a,-64,1);M=a.max(-1);ex=np.where(M>1e-6,np.ceil(np.log2(np.maximum(M,1e-6))),-128);s=255/2.0**ex;O+=np.dstack([np.clip(np.round(a*s[...,None]),0,255),np.clip(ex+128,0,255)[...,None]]).astype(np.uint8).tobytes()
json.dump([base64.b64encode(gzip.compress(O,9)).decode()],open('web/a/probes6.json','w'));print('PR OK')
