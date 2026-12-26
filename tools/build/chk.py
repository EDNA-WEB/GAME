import bpy,sys;from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/claude/g/camp.blend');dg=bpy.context.evaluated_depsgraph_get()
# otočené plochy: z ťažiska plochy nad zemou lúč nahor/nadol pre strechy; tu štatistika podľa materiálu
for n in('kmX','kmL','kmS','kmW','kmC'):
    me=bpy.data.objects[n].data;S={}
    for p in me.polygons:
        m=me.materials[p.material_index].name;e=S.setdefault(m,[0,0]);e[0]+=max(0,p.normal.z)*p.area;e[1]+=max(0,-p.normal.z)*p.area
    print(n,{k:(round(a,1),round(b,1)) for k,(a,b) in S.items() if k in('roofk','pnl','plank','lred','flo','canv','ston','birch','cream')})
