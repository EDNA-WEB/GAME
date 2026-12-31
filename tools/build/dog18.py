# pes: časti 'dgB' trup s krkom, 'dgH' hlava (začiatok v krku), 'dgT' chvost, 'dgF' predná noha, 'dgR' zadná noha (začiatok v kĺbe); hľadí na +y
import bpy,math,sys
from mathutils import Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,c):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n);m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*c,1);return m
def meta(n,L,m,res=.012):
    mb=bpy.data.metaballs.new(n);mb.resolution=res;mb.threshold=.6;o=bpy.data.objects.new(n,mb);bpy.context.scene.collection.objects.link(o)
    for a,b,r0,r1 in L:
        a,b=V(a),V(b);d=(b-a).length;k=max(2,int(d/(min(r0,r1)*.42))+1)
        for i in range(k):
            t=i/(k-1);e=mb.elements.new();e.co=a.lerp(b,t);e.radius=(r0+(r1-r0)*t)*1.42
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);q=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(q);me.materials.clear();me.materials.append(mat(m,(.6,.4,.2)));return q
def ell(c,s,m,rot=(0,0,0),n=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n,ring_count=n//2,radius=1,location=c,rotation=rot,scale=s);o=bpy.context.object;o.data.materials.append(mat(m,(0,0,0)));return o
def fin(L,n,dec):
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=L[0]
    d=L[0].modifiers.new('d','DECIMATE');d.ratio=dec;bpy.ops.object.select_all(action='DESELECT');L[0].select_set(True);bpy.ops.object.modifier_apply(modifier='d')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]
    if len(L)>1:bpy.ops.object.join()
    o=bpy.context.object;o.name=o.data.name=n;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.shade_smooth()
    if not o.data.uv_layers:o.data.uv_layers.new(name='UVMap')
    o.data.uv_layers[0].name='UVMap';print(n,len(o.data.polygons))
# trup: výška v kohútiku .50
B=meta('dgB',[((0,.20,.44),(0,-.02,.43),.105,.098),((0,-.02,.43),(0,-.24,.455),.092,.082),((0,.20,.40),(0,.08,.375),.085,.075),((0,.22,.47),(0,.33,.585),.078,.062),((-.05,-.24,.42),(-.06,-.25,.33),.062,.052),((.05,-.24,.42),(.06,-.25,.33),.062,.052),((-.06,.19,.42),(-.065,.19,.32),.055,.045),((.06,.19,.42),(.065,.19,.32),.055,.045)],'dog_a')
col=[]
bpy.ops.mesh.primitive_torus_add(major_radius=.070,minor_radius=.0085,major_segments=28,minor_segments=8,location=(0,.295,.545),rotation=(-.72,0,0));o=bpy.context.object;o.data.materials.append(mat('dog_c',(0,0,0)));fin([B,o],'dgB',.55)
# hlava, začiatok v krku; ňucháč +y
H=meta('dgH',[((0,.03,.05),(0,.05,.055),.074,.074),((0,.09,.04),(0,.175,.018),.046,.034),((0,.09,.012),(0,.155,-.004),.032,.024),((-.034,.085,.055),(-.034,.09,.05),.030,.028),((.034,.085,.055),(.034,.09,.05),.030,.028)],'dog_a',.008)
P=[H,ell((0,.208,.028),(.017,.013,.013),'dog_n')]
for s in(-1,1):
    P+=[ell((s*.036,.116,.072),(.0115,.009,.0125),'dog_e',n=12),ell((s*.040,.125,.077),(.003,.002,.003),'dog_w',n=8)]
    e=ell((s*.076,.022,.050),(.013,.036,.062),'dog_b',(.15,s*.28,s*.15));P.append(e)
P.append(ell((0,.158,-.024),(.017,.030,.006),'dog_t',(-.35,0,0)));fin(P,'dgH',.6)
T=meta('dgT',[((0,0,0),(0,-.10,.05),.026,.024),((0,-.10,.05),(0,-.19,.15),.024,.015)],'dog_a',.01);fin([T],'dgT',.5)
F=meta('dgF',[((0,0,0),(0,-.012,-.15),.044,.030),((0,-.012,-.15),(0,.0,-.31),.030,.024),((0,.0,-.315),(0,.035,-.325),.028,.024)],'dog_a',.01);fin([F],'dgF',.5)
Q=meta('dgR',[((0,0,0),(0,.045,-.13),.058,.036),((0,.045,-.13),(0,-.05,-.22),.034,.024),((0,-.05,-.22),(0,-.02,-.32),.023,.022),((0,-.02,-.325),(0,.02,-.332),.027,.023)],'dog_a',.01);fin([Q],'dgR',.5)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/dog18.blend')
