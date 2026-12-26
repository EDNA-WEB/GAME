import bpy,json,math
from mathutils import Vector
def setup(mode):
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open('camp.json'))
    for n in('kmP','kmF','kmT','kmC','kmB'):bpy.data.objects[n].hide_render=True
    for n,ds in(('kmW',(9,17.4)),('kmE',(9,18))):
        for d in ds:o=bpy.data.objects.new(n+'i',bpy.data.objects[n].data.copy());o.location=(0,d,0);S.collection.objects.link(o)
    def li(t,p,e,c,**k):
        a=bpy.data.lights.new(t,t);a.energy=e;a.color=c
        for q,v in k.items():setattr(a,q,v)
        o=bpy.data.objects.new(t,a);S.collection.objects.link(o);o.location=p;return o
    N=mode=='night'
    s=li('SUN',(0,0,0),(8.5 if not N else .30),((1,.88,.72) if not N else(.62,.76,1)),angle=.02);s.rotation_euler=Vector((-.52,.62,-.59)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.58,.76,1,1) if not N else(.20,.30,.55,1);b.inputs[1].default_value=.95 if not N else .13
    E={1:(0,30),2:(120,85),3:(110,190),4:(26,30),5:(60,700)};C={1:(1,.76,.46),2:(1,.80,.54),3:(1,.46,.16),4:(1,.8,.5),5:(1,.44,.14)}
    for g,x,y,z,k in J['lt']:
        e=E[k][N]
        if e:li('POINT',(x,y,z-(.12 if k in(1,2) else 0)),e,C[k],shadow_soft_size=.10 if k<5 else .28)
    if not N: # svetlo z okien dovnútra
        pass
    c=S.cycles;c.max_bounces=7;c.diffuse_bounces=5;c.transparent_max_bounces=6;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        if m.name in('bulb','ember') and not N:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.6
        if m.name=='glass':m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.06
    bm=bpy.data.materials.new('wat');bm.use_nodes=True;p=bm.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.02,.05,.05,1);p.inputs['Roughness'].default_value=.08
    me=bpy.data.meshes.new('wat');me.from_pydata([(-500,14,-.12),(-360,14,-.12),(-360,68,-.12),(-500,68,-.12)],[],[(0,1,2,3)]);me.materials.append(bm);o=bpy.data.objects.new('wat',me);S.collection.objects.link(o)
