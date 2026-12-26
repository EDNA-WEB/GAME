import bpy,sys,gzip,base64,json,cv2,numpy as np
exec(open('poll.py').read());O=b''
for mo,p in(('day',(-620.,-19.,1.5)),('night',(-620.,-19.,1.5)),('day',(-631.,4.6,1.9)),('day',(-613.7,3.1,1.75))):
    bpy.ops.wm.open_mainfile(filepath='pol_ok.blend');S=bpy.context.scene;setup(mo)
    if p[1]>0: # obloha z panorámy
        w=S.world;nt=w.node_tree
    c=bpy.data.cameras.new('c');c.type='PANO'
    try:c.panorama_type='EQUIRECTANGULAR'
    except Exception:c.cycles.panorama_type='EQUIRECTANGULAR'
    co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;S.render.resolution_x=512;S.render.resolution_y=256;S.cycles.samples=40;S.cycles.use_denoising=True;S.render.image_settings.file_format='OPEN_EXR';co.location=p;co.rotation_euler=(1.5707963,0,0);f='/tmp/pr9.exr';S.render.filepath=f;bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(f);im.colorspace_settings.name='Linear Rec.709';w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[...,:3];print('mean',mo,a.mean((0,1)));bpy.data.images.remove(im)
    a=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);a=np.roll(a,-64,1);M=a.max(-1);ex=np.where(M>1e-6,np.ceil(np.log2(np.maximum(M,1e-6))),-128);s=255/2.0**ex;O+=np.dstack([np.clip(np.round(a*s[...,None]),0,255),np.clip(ex+128,0,255)[...,None]]).astype(np.uint8).tobytes()
json.dump([base64.b64encode(gzip.compress(O,9)).decode()],open('web/a/probes9.json','w'));print('PR OK')
