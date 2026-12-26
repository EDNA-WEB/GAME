import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats,anim
from PIL import Image
L=['f_st','f_shove','f_trip','f_dodge','f_block','f_hit','f_fall','f_up','f_punch','f_miss','f_yield','f_cough','f_cheer','f_sling','f_loose','f_throw']
G={**anim.L7['char'],'f_punch':anim.f_punch,'f_miss':anim.f_miss,'f_yield':anim.f_yield,'f_cough':anim.f_cough,'f_cheer':anim.f_cheer}
bpy.ops.wm.open_mainfile(filepath='char.blend');mats.go();anim.REST.clear();anim.init()
w,h=170,220;o=Image.new('RGB',(w*12,h*8))
for i,n in enumerate(L):
    f=G[n]
    for k in range(6):
        anim.apply(f(f.end*(k+.35)/6),{});look('/tmp/s7',[((-1.9,-1.9,1.0),(0,-.02,.66),47)],(w,h),4);o.paste(Image.open('/tmp/s7.png'),((i%2*6+k)*w,i//2*h))
o.save('/tmp/s7all.png')
