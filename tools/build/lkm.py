import bpy,sys;sys.path.insert(0,'.')
from look import look;import mats
from PIL import Image
for w in('mom','char'):
    bpy.ops.wm.open_mainfile(filepath=w+'.blend');mats.go()
    for m in bpy.data.materials:
        for n in(m.node_tree.nodes if m.use_nodes else []):
            if n.type=='TEX_IMAGE' and n.image:
                f=n.image.name
                if w=='mom' and f.split('.')[0] in('t_skin','t_skin_n','t_shirt','t_shirt_n','t_pants','t_pants_n'):n.image=mats.img('m_'+f[2:].split('.')[0]+'.jpg',n.image.colorspace_settings.name)
                if w=='char' and f.startswith('t_shirt.'):n.image=mats.img('t_tee.jpg')
                if w=='char' and f.startswith('t_pants.'):n.image=mats.img('t_jeans.jpg')
    look(f'/home/claude/g/k_{w}',[((.5,-2.7,1.0),(0,0,.7),50),((.2,-.62,1.27),(0,0,1.25),50)],(520,700),12)
o=Image.new('RGB',(2080,700));o.paste(Image.open('k_mom.png'),(0,0));o.paste(Image.open('k_char.png'),(1040,0));o.save('k.png')
