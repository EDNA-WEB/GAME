import bpy,math
from mathutils import Vector
import hl2
SL=((9.15,-26.,1),(9.15,-16.,1),(9.15,-6.,1),(9.15,4.,1),(17.5,-21.,-1),(17.5,-9.,-1),(17.5,1.,-1))
def lights(mode='day'):
    hl2.lights();S=bpy.context.scene;F=-2.52;L=-5.10;G=-2.67
    N=mode=='night'
    if N:
        for o in list(S.objects):
            if o.type=='LIGHT':
                d=o.data
                if d.type in('SUN','AREA'):bpy.data.objects.remove(o)
        S.world.node_tree.nodes['Background'].inputs[1].default_value=0
    def pt(p,e,c=(1,.84,.64),r=.12):
        a=bpy.data.lights.new('p','POINT');a.energy=e*.55;a.color=c;a.shadow_soft_size=r;o=bpy.data.objects.new('p',a);S.collection.objects.link(o);o.location=p
    def ar(p,sx,sy,e,c=(1,.97,.9),d=(0,0,-1)):
        a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e*.55;a.color=c;o=bpy.data.objects.new('a',a);S.collection.objects.link(o);o.location=p;o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    for y in(-9.6,-7.2):ar((-6.1,y,L+2.15),1.2,.14,75)
    pt((-6.95,-8.6,L+1.45),7,(1,.8,.55),.05);pt((-2.6,-10.56,F+1.88),16,(1,.8,.55),.05);pt((-4.0,-10.55,L+2.0),7,(1,.85,.65),.08)
    pt((6.55,-26.4,G+2.24),26 if N else 14,(1,.80,.55),.045)
    for x in(10.8,13.1,15.6):pt((x,8.4,G+2.45),60,(1,.95,.86),.12)
    pt((5.0,-12.38,G+2.28),30 if N else 3,(1,.82,.58),.07)
    if N:
        for x,y,s in SL:ar((x+s*1.23,y,G+4.56),.42,.14,150,(1,.78,.50))
        for x,y,z in((20.0,-20,1.6),(20.0,-9,1.6),(19.9,0,1.6),(19.9,-27,1.6)):pt((x-.35,y,G+z),7,(1,.75,.45),.25)
        pt((-1.0,-17.6,F+1.9),28,(1,.8,.55),.08)
    for q in([(-1.44,-11.06,F),(-.66,-11.06,F),(-.66,-11.06,F+2),(-1.44,-11.06,F+2)],[(4.46,-12.82,F),(4.46,-11.94,F),(4.46,-11.94,F+2.04),(4.46,-12.82,F+2.04)]):
        me=bpy.data.meshes.new('blk');me.from_pydata(q,[],[(0,1,2,3)]);o=bpy.data.objects.new('blk',me);S.collection.objects.link(o)
MV=('leaf','wleaf','drawer','brush','comb','fdoor','gleaf','drum','panes','fleaf','sleaf','labg','labq','duv2')
def hide(extra=()):
    for n in MV+tuple(extra):
        if n in bpy.data.objects:bpy.data.objects[n].hide_render=True
    if 'mower' in bpy.data.objects:bpy.data.objects['mower'].location=(1.0,-21.9,-2.67)
