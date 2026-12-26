import bpy,json,math
from mathutils import Vector
def setup(mode,blend='cel.blend'):
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open('cel.json'))
    for o in list(S.objects):
        if o.name[:2]=='cd':o.hide_render=True
    def li(t,p,e,c,**k):
        a=bpy.data.lights.new(t,t);a.energy=e;a.color=c
        for q,v in k.items():setattr(a,q,v)
        o=bpy.data.objects.new(t,a);S.collection.objects.link(o);o.location=p;return o
    N=mode=='night';s=li('SUN',(0,0,0),(7. if not N else .9),((1,.90,.76) if not N else(.62,.76,1)),angle=.02)
    d=Vector((.30,-1.,-.62)) # svetlo padá cez okno do cely (zo severu)
    s.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.60,.77,1,1) if not N else(.20,.29,.52,1);b.inputs[1].default_value=1.0 if not N else .16
    E={3:(24,0),4:(8,10),5:(16,16),6:(5,5),7:(16,16),8:(5,5),9:(0,60),10:(0,170)};C={3:(1,.76,.46),4:(1,.72,.42),5:(1,.82,.58),6:(1,.66,.32),7:(1,.42,.14),8:(.55,.68,1),9:(1,.78,.48),10:(.86,.94,1)}
    for g,x,y,z,k in J['lt']:
        e=E[k][N]
        if k==3 and (x<-4500.3):e=22
        if k==3 and x>-4500 and N:e=0
        if not e:continue
        li('POINT',(x,y,z-.04),e,C[k],shadow_soft_size=.07)
    c=S.cycles;c.max_bounces=7;c.diffuse_bounces=5;c.transparent_max_bounces=8;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if b and m.name=='bulb':b.inputs['Emission Strength'].default_value=.5
    bu=[o for o in S.objects if o.name=='cdE'];
