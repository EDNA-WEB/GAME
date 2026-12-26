import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats,anim
from PIL import Image
o=Image.new('RGB',(1800,450));x=0
for w,cl,t,cams in(('b2','g_fist',.6,[((-.6,-1.0,1.3),(-.2,-.25,1.2),70),((.3,-.7,.35),(0,-.05,.05),60)]),('b3','g_down',.1,[((-.3,-1.1,1.05),(-.17,-.3,.98),90)]),('b1','g_sign',.1,[((-.3,-1.1,1.15),(-.17,-.3,1.02),90)])):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');anim.REST.clear();anim.init();anim.apply(anim.GC[w][cl](t),{})
    look('/home/claude/g/k_',cams,(450,450),10);i=Image.open('k_.png');o.paste(i,(x,0));x+=i.width
o.save('k.png')
