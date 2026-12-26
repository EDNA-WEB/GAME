import bpy,json,math
from mathutils import Vector
WARM=(1,.70,.40)
LK=dict(church={1:('P',16,WARM,.05),2:('P',95,(1,.76,.48),.5),3:('P',9,WARM,.05),5:('W',150,(1,.80,.62),(1,0,-.55)),6:('W',55,(.62,.74,1),(-1,0,-.4)),7:('W',80,(.8,.72,1),(0,-1,-.5)),8:('A',30,(1,.8,.55),1.6)},
 museum={1:('S',150,(1,.90,.76),1.0),2:('A',85,(.86,.92,1),1.2),3:('S',90,(1,.62,.32),.8),4:('A',420,(.80,.89,1),4.4),5:('P',14,(.45,.75,1),.1),6:('W2',130,(.45,.55,1),0)})
LK['townhall']={1:('P',130,(1,.80,.55),.35),2:('A',60,(1,.84,.64),.8),3:('A',55,(1,.86,.68),.7),4:('A',26,(1,.80,.56),.45),5:('P',9,(1,.74,.42),.06),6:('W',95,(.92,.95,1),(0,1,-.45)),7:('W',60,(.92,.95,1),(0,1,-.4)),8:('W',85,(.80,.89,1),(0,-1,-.35)),9:('W',24,(.80,.88,1),(0,-1,-.35)),10:('P',26,(1,.74,.42),.05),11:('P',20,(1,.74,.42),.05)}
ZN=dict(thA=(-9,20),thF=(-9,20),thU=(28,42),thC=(48,70))
W1=(.92,.95,1);CO=(.92,.97,1)
LK['hosp']={2:('A',42,CO,.9),3:('A',30,CO,.8),5:('P',10,(.8,.9,1),.15),6:('W',90,W1,(0,1,-.4)),7:('W',45,W1,(0,-1,-.4))}
LK['cine']={1:('A',46,(1,.80,.55),.55),3:('P',14,(1,.82,.56),.08),4:('P',9,(1,.76,.44),.06),5:('P',16,(.75,.7,1),.15),6:('A',26,(1,.72,.46),.6),7:('P',15,(1,.62,.32),.08),8:('P',1.6,(1,.62,.3),.03),9:('P',8,(.8,.88,1),.1)}
LK['libr']={2:('P',95,(1,.80,.55),.25),5:('P',10,(1,.76,.44),.06),6:('W',170,W1,(0,1,-.5)),7:('W',120,(1,.86,.66),(-1,0,-.5))}
LK['gara']={1:('A',70,(.93,.97,1),1.2),5:('P',12,(1,.74,.42),.06),6:('A2',330,(.96,.97,1),0),7:('W',60,W1,(0,-1,-.5)),8:('W',60,W1,(1,0,-.5))}
def setup(nm,ob=None):
    S=bpy.context.scene;S.render.engine='CYCLES';J=json.load(open(nm+'.json'))
    for o in S.objects:
        if o.name[:2] in('cd','ud','hd','xd'):o.hide_render=True
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.74,.86,1,1);b.inputs[1].default_value=1.3 if nm=='museum' else .9 if nm in('townhall','hosp','libr','gara') else .3 if nm=='cine' else .25
    for g,x,y,z,k in J['lt']:
        if ob in ZN and not ZN[ob][0]<y<ZN[ob][1]:continue
        t,e,c,q=LK[nm][k];a=bpy.data.lights.new('L',{'P':'POINT','S':'SPOT'}.get(t,'AREA'));a.energy=e;a.color=c;o=bpy.data.objects.new('L',a);S.collection.objects.link(o);o.location=(x,y,z)
        if t=='P':a.shadow_soft_size=q
        if t=='A':
            a.shape='DISK';a.size=q
            if nm=='church':o.rotation_euler=Vector((0,1,.45)).to_track_quat('-Z','Y').to_euler()
        if t=='S':a.spot_size=q;a.spot_blend=.7;a.shadow_soft_size=.06
        if t=='W':a.shape='RECTANGLE';a.size=1.0;a.size_y=2.6;d=Vector(q);o.location=Vector((x,y,z))+Vector((d.x,d.y,0))*.14;o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();a.spread=1.9
        if t=='A2':a.shape='RECTANGLE';a.size=3.6;a.size_y=3.0;o.location=(x,-.4,1.7);o.rotation_euler=Vector((0,1,-.25)).to_track_quat('-Z','Y').to_euler()
        if t=='W2':a.shape='RECTANGLE';a.size=9;a.size_y=.3;o.rotation_euler=Vector((0,1,-.7)).to_track_quat('-Z','Y').to_euler()
    c=S.cycles;c.max_bounces=6;c.diffuse_bounces=4;c.transparent_max_bounces=6;c.sample_clamp_indirect=5;c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if not b:continue
        if m.name in('bulb','litw'):b.inputs['Emission Color'].default_value=(1,.72,.42,1) if nm=='church' else(1,1,1,1);b.inputs['Emission Strength'].default_value=2.5 if m.name=='bulb' else 1.2
        if m.name=='glw':
            l=b.inputs['Base Color'].links
            if l:m.node_tree.links.new(l[0].from_socket,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.3
