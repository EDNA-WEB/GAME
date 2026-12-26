import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats,anim
from PIL import Image
W=sys.argv[1].split(',');o=Image.new('RGB',(420*len(W),1100))
for x,w in enumerate(W):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');mats.go()
    for m in bpy.data.materials:
        for n in(m.node_tree.nodes if m.use_nodes else []):
            if n.type=='TEX_IMAGE' and n.image and w not in('char',):
                f=n.image.name.split('.')[0];q='m_' if w=='mom' else w+'_'
                if f in('t_skin','t_skin_n','t_shirt','t_shirt_n','t_pants','t_pants_n'):n.image=mats.img(q+f[2:]+'.jpg',n.image.colorspace_settings.name)
                if w=='char' and f in('t_shirt','t_pants'):n.image=mats.img({'t_shirt':'t_tee','t_pants':'t_jeans'}[f]+'.jpg',n.image.colorspace_settings.name)
    anim.REST.clear();anim.init();anim.apply(anim.idle(.5),{})
    look('/home/claude/g/k_',[((.35,-2.7,1.0),(0,0,.70),50)],(420,640),12);o.paste(Image.open('k_.png'),(x*420,0))
    look('/home/claude/g/k_',[((.16,-.85,1.22),(0,0,1.19),50)],(420,460),12);o.paste(Image.open('k_.png'),(x*420,640))
o.save('/tmp/k.png')
