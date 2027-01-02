import math,json,bpy
from mathutils import Vector
from mathutils import Vector as _V
_k=open('/home/claude/g/kulight.py').read();exec(_k[_k.index('def pt('):_k.index("nt=md==")])
for p in json.load(open('/home/claude/g/kst_m.json'))['lamps']:pt(tuple(p),16,r=.05)
ar((-6.98,-.65,1.5),1.2,1.0,150,(.92,.96,1),(1,0,-.35));ar((-3.0,.8,1.3),.8,1.8,7,(1,.8,.55),(-1,0,-.1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
_h=open('/home/claude/g/hosnlight.py').read();exec(_h[_h.index("for m in bpy.data.materials"):])
for m in bpy.data.materials:
    if m.name.startswith('ks_sky') and m.use_nodes:b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.85,.93,1,1);b.inputs['Emission Strength'].default_value=2.2
    if m.name.startswith('ks_lmp') and m.use_nodes:b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.8,.5,1);b.inputs['Emission Strength'].default_value=6
