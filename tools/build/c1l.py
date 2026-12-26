import bpy,json
from mathutils import Vector
def setup(nm,mode='day'):
    S=bpy.context.scene;S.render.engine='CYCLES'
    for o in list(S.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
        elif o.name.startswith('c1') and o.name!=nm:o.hide_render=True
    def pt(x,y,z,e,c=(1,.72,.42),r=.05):
        a=bpy.data.lights.new('p','POINT');a.energy=e;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=(x,y,z)
    def ar(x,y,z,sx,sy,e,c,d):
        a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    def sun(e,c,d,an=.012):
        a=bpy.data.lights.new('s','SUN');a.energy=e;a.color=c;a.angle=an;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];wc=(.5,.6,.8,1);ws=.0
    L=[l for l in json.load(open('c1.json'))['lt'] if l[0]==nm]
    if nm=='c1A':
        for _,x,y,z,e in L:pt(x,y,z,50,(1,.80,.56))
        ar(-60.8,-1.0,.9,.5,1.3,5,(.8,.9,1),(0,1,-.1))
    elif nm=='c1B':
        for _,x,y,z,e in L:pt(x,y,z,30,(1,.86,.72),.12)
        ar(-76.75,0,1.5,1.4,1.2,80,(1,.95,.88),(1,0,-.25));ar(-76.75,0,1.5,1.4,1.2,26,(.8,.9,1),(1,0,.3));pt(-76.4,-1.08,1.0,3)
    elif nm=='c1C':
        wc=(.20,.30,.55,1);ws=.16;sun(.42,(.62,.76,1),(-.45,.62,-.62),.03)
        E={0:46,1:46,2:34,3:16}
        for k,(_,x,y,z,e) in enumerate(L):pt(x,y,z,E.get(k,10),r=.08)
        pt(-100.55,8.6,3.9,1.2,(.5,.8,1),.1)
    elif nm=='c1D':
        for _,x,y,z,e in L:ar(x,y,z,1.2,.2,95,(.92,1,.94),(0,0,-1))
        ar(-130,3.5,2.45,7,.6,60,(.8,.9,1),(0,-1,-.5))
    elif nm=='c1E':
        if mode=='day':
            wc=(.60,.76,1,1);ws=.85;sun(12.5,(1,.87,.70),(-.55,.62,-.56));L=[l for l in L if l[0]=='c1E']
            for _,x,y,z,e in L:ar(x,y,z,.8,.8,120,(1,.9,.75),(0,0,-1))
        else:
            wc=(.20,.30,.55,1);ws=.15;sun(.35,(.62,.76,1),(-.45,.62,-.62),.03)
            for _,x,y,z,e in L:ar(x,y,z,.8,.8,150,(1,.78,.5),(0,0,-1))
            for x,e in((-156.65,420),(-169,320)):ar(x,-6.6,4.5,.4,.3,e,(1,.74,.44),(0,0,-1))
            ar(-158.2,-.45,2.4,.3,.3,45,(1,.8,.5),(0,-.4,-1))
    b.inputs[0].default_value=wc;b.inputs[1].default_value=ws
    S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
