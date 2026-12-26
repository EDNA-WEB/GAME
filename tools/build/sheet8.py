import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats,anim
from PIL import Image
L=['f_jab','f_cross','f_hook','f_kick','f_hold','f_held','f_hurl','f_parry','f_hitl','f_hitr','f_gut','f_stum','f_dizzy','f_taunt','f_shout','f_cower','f_menace','f_look']
G={k:getattr(anim,k) for k in L}
bpy.ops.wm.open_mainfile(filepath='char.blend');mats.go();anim.REST.clear();anim.init()
w,h=170,220;o=Image.new('RGB',(w*12,h*9))
for i,n in enumerate(L):
    f=G[n]
    for k in range(6):
        anim.apply(f(f.end*(k+.35)/6),{});look('/tmp/s7',[((-1.9,-1.9,1.0),(0,-.02,.66),47)],(w,h),4);o.paste(Image.open('/tmp/s7.png'),((i%2*6+k)*w,i//2*h))
o.save('/tmp/s7all.png')
