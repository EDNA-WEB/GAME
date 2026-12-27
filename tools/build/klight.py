def pt(x,y,z,e,c,r=.03):
    a=bpy.data.lights.new('p','POINT');a.energy=e;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=(x,y,z)
def ar(x,y,z,sx,sy,e,c,d):
    a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
pt(-61.0,.15,1.505,50,(1,.80,.56));ar(-60.8,-1.085,.015,.56,.02,2.2,(1,.66,.36),(0,1,.15));ar(-60.8,-1.0,1.3,.5,.8,3.0,(.8,.9,1),(0,1,-.1))
ar(-61.53,-.78,1.0,.46,1.7,4.0,(1,.80,.58),(-1,0,-.05)) # vnútro skrine (za krídlami)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
for m in bpy.data.materials:
    if m.name.startswith(('k_glw','k_gap')):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.
S.cycles.sample_clamp_indirect=6
for o in S.objects:
    if o.name=='cupn':
        # žiarovka nesmie tieniť vlastné svetlo
        pass

bpy.data.objects['cupg'].visible_shadow=False;bpy.data.objects['cupg'].visible_diffuse=False
