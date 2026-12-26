import bpy,sys,math
from mathutils import Vector
def look(path,cams,res=(600,800),sm=24,lit=True):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=sm;s.cycles.use_denoising=True;s.render.resolution_x,s.render.resolution_y=res
    if lit:
        w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
        l=bpy.data.lights.new('k','SUN');l.energy=3;l.angle=.1;lo=bpy.data.objects.new('k',l);s.collection.objects.link(lo);lo.rotation_euler=(.9,0,-.6)
    out=[]
    for i,(a,b,f) in enumerate(cams):
        c=bpy.data.cameras.new('c');c.lens=f;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=a;o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler();s.camera=o
        s.render.filepath=f'{path}_{i}.png';bpy.ops.render.render(write_still=True);out.append(s.render.filepath)
    from PIL import Image
    im=[Image.open(p).convert('RGB') for p in out];W=sum(i.width for i in im);o=Image.new('RGB',(W,im[0].height));x=0
    for i in im:o.paste(i,(x,0));x+=i.width
    o.save(path+'.png')
