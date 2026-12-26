import bpy,json,math
from mathutils import Vector
def setup(mode):
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open('pol.json'));X=-620.
    for o in list(S.objects):
        if o.name[:3] in('plM','plN','plD','plH','plB','plS','ptT'):o.hide_render=True
    def li(t,p,e,c,**k):
        a=bpy.data.lights.new(t,t);a.energy=e;a.color=c
        for q,v in k.items():setattr(a,q,v)
        o=bpy.data.objects.new(t,a);S.collection.objects.link(o);o.location=p;return o
    N=mode=='night';s=li('SUN',(0,0,0),(8.5 if not N else .22),((1,.90,.76) if not N else(.62,.76,1)),angle=.02);s.rotation_euler=Vector((-.45,.66,-.60)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.60,.77,1,1) if not N else(.20,.29,.52,1);b.inputs[1].default_value=.95 if not N else .10
    E={2:62,3:58,4:9,5:52,6:24,7:30,8:(8,60),9:(14,60),10:(0,520)};C={2:(.94,.98,1),3:(1,.82,.56),4:(1,.86,.62),5:(1,.88,.66),6:(1,.62,.40),7:(.92,.98,.94),8:(.25,.5,1),9:(1,.88,.68),10:(1,.80,.52)}
    for g,x,y,z,k in J['lt']:
        e=E[k];e=e[N] if isinstance(e,tuple) else e
        if not e:continue
        if k in(2,):o=li('AREA',(x,y,z+.02),e,C[k],shape='RECTANGLE',size=1.1,size_y=.35)
        elif k==5:o=li('SPOT',(x,y,z+.06),e*5,C[k],shadow_soft_size=.08,spot_size=2.5,spot_blend=.5);li('POINT',(x,y,z),16,C[k],shadow_soft_size=.1)
        elif k==10:o=li('SPOT',(x,y,z),e*4,C[k],shadow_soft_size=.12,spot_size=2.5,spot_blend=.6)
        else:o=li('POINT',(x,y,z-.04),e,C[k],shadow_soft_size=.09)
    c=S.cycles;c.max_bounces=7;c.diffuse_bounces=5;c.transparent_max_bounces=8;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if not b:continue
        if m.name in('glass','glas1'):b.inputs['Alpha'].default_value=.05
        if m.name=='bulb':b.inputs['Emission Strength'].default_value=.5
        if m.name in('litw','blug') and not N:b.inputs['Emission Strength'].default_value=.15
