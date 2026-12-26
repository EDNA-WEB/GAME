import bpy,json
from mathutils import Vector
CLS=[(-24.2,-15.2),(-15.,-6.),(6.,15.),(15.2,24.2)]
def setup(glass=True):
    S=bpy.context.scene;S.render.engine='CYCLES'
    for o in list(S.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    a=bpy.data.lights.new('s','SUN');a.energy=12.5;a.color=(1,.87,.70);a.angle=.012;o=bpy.data.objects.new('s',a);S.collection.objects.link(o);o.rotation_euler=Vector((-.62,.55,-.56)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.60,.76,1,1);b.inputs[1].default_value=.85
    for n in('scd','scdd','scdg','sclk','scst','scbn','scW'):
        if n in bpy.data.objects:bpy.data.objects[n].hide_render=True
    c=bpy.data.objects['scC']
    for i,k in enumerate(CLS):
        for f in(0,1):
            if i==1 and f==0:continue
            o=bpy.data.objects.new(f'cl{i}{f}',c.data);S.collection.objects.link(o);o.location=(k[0]+15.,0,3.5*f)
    for f,x,y,z,ax,l in json.load(open('sch.json'))['lt']:
        X=[(x,z,z)]
        P=[(x,z)]
        if -15<x<-6 and y<-2.4 and f==0:P=[(x+15+k[0],z+3.5*g) for k in CLS for g in(0,1)]
        for x_,z_ in P:
            a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=l if ax=='x' else .2;a.size_y=.2 if ax=='x' else l;a.energy=(210 if z_>6.5 and -53<x_<-30 else 78)*(1.4 if abs(y)<.1 else 1);a.color=(1,.96,.88);o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=(x_,y,z_)
    S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5;S.cycles.sample_clamp_indirect=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
