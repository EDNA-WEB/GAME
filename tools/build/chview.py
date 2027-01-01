import bpy,sys,math
from mathutils import Vector
a=sys.argv[1:]
out=[]
for w in a:
    bpy.ops.wm.open_mainfile(filepath=w+'.blend')
    P=w+'_'
    def tex(mn,f,alpha=False,nm=None):
        m=bpy.data.materials.get(mn)
        if not m:return
        nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/home/claude/g/'+f);nt.links.new(t.outputs[0],b.inputs['Base Color']);u=nt.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap';nt.links.new(u.outputs[0],t.inputs[0])
        if alpha:nt.links.new(t.outputs[1],b.inputs['Alpha'])
        return m
    tex('skin',P+'skin.jpg')
    for n,f in(('shirt','shirt'),('pants','pants')):tex(n,P+f+'.jpg')
    tex('trim',P+'shirt.jpg')
    tex('hair','hp_hair.png' if w=='hp' else 't_hair.png',True);tex('eyes','hp_eye.png' if w=='hp' else 't_eye.png',True);tex('lashes','hp_lash.png' if w=='hp' else 't_lash.png',True)
    hc={'co':(1.5,.8,.4),'by':(.35,.3,.28),'pr':(1.5,2.2,3.3),'bb':(.5,.45,.42)}.get(w,(1,1,1))
    m=bpy.data.materials['hair'];nt=m.node_tree;t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0];b=nt.nodes['Principled BSDF'];x=nt.nodes.new('ShaderNodeVectorMath');x.operation='MULTIPLY';x.inputs[1].default_value=hc;nt.links.new(t.outputs[0],x.inputs[0]);nt.links.new(x.outputs[0],b.inputs['Base Color'])
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=False;sc.render.resolution_x=420;sc.render.resolution_y=640
    wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.7,.75,.8,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.8
    l=bpy.data.lights.new('s','SUN');l.energy=2.5;lo=bpy.data.objects.new('s',l);sc.collection.objects.link(lo);lo.rotation_euler=(.9,0,.5)
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
    for k,(p,t,f) in enumerate([((.6,-2.6,1.),(0,0,.69),34),((.16,-.75,1.25),(0,-.04,1.2),28),((-1.2,2.3,1.),(0,0,.69),34)]):
        p,t=Vector(p),Vector(t);co.location=p;co.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(f*1.5 if k!=1 else f);o=f'/tmp/cv_{w}{k}.png';sc.render.filepath=o;bpy.ops.render.render(write_still=True);out.append(o)
from PIL import Image
n=len(a);I=Image.new('RGB',(1260,640*n))
for i,o in enumerate(out):I.paste(Image.open(o).convert('RGB'),((i%3)*420,i//3*640))
I.save('/tmp/cv.jpg',quality=88)
