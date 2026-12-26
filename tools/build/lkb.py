import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats,anim
from PIL import Image
o=Image.new('RGB',(2000,640));x=0
for w,cl,t in(('b1','g_sign',.5),('b2','g_fist',.6),('b3','g_down',.5),('b3','g_laugh',.5),('char','peek',1.6)):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');mats.go()
    for m in bpy.data.materials:
        for n in(m.node_tree.nodes if m.use_nodes else []):
            if n.type=='TEX_IMAGE' and n.image and w!='char':
                f=n.image.name.split('.')[0]
                if f in('t_skin','t_skin_n','t_shirt','t_shirt_n','t_pants','t_pants_n'):n.image=mats.img(w+'_'+f[2:]+'.jpg',n.image.colorspace_settings.name)
    anim.REST.clear();anim.init();P={};anim.apply((anim.CL.get(cl) or anim.GC[w][cl])(t),P);print(w,P)
    look('/home/claude/g/k_',[((.35,-2.7,1.0),(0,0,.72),50)] if w!='char' else [((-2.2,-1.2,1.2),(0,-.1,.8),50)],(400,640),10);o.paste(Image.open('k_.png'),(x,0));x+=400
o.save('k.png')
