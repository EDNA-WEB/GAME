import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats
from PIL import Image
o=Image.new('RGB',(1800,560));x=0
for w,c in(('f1',[((.5,-2.7,1.0),(0,0,.7),46)]),('char1',[((.25,-.7,1.32),(0,0,1.25),52),((-.6,.2,1.45),(0,0,1.25),52)]),('char2',[((.25,-.7,1.32),(0,0,1.25),52),((-.6,.2,1.45),(0,0,1.25),52)])):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');mats.go()
    if w=='f1':
        for m in bpy.data.materials:
            for n in(m.node_tree.nodes if m.use_nodes else []):
                if n.type=='TEX_IMAGE' and n.image:
                    f=n.image.name.split('.')[0]
                    if f in('t_skin','t_skin_n','t_shirt','t_shirt_n','t_pants','t_pants_n'):n.image=mats.img('f1_'+f[2:]+'.jpg',n.image.colorspace_settings.name)
    look('/home/claude/g/k_',c,(360,560),10);i=Image.open('k_.png');o.paste(i,(x,0));x+=i.width
o.save('k.png')
