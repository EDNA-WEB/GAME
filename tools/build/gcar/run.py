exec(open('car.py').read())
def box_uv(o,s=2.4):
    me=o.data;l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        n=p.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for i in p.loop_indices:
            c=me.vertices[me.loops[i].vertex_index].co;l.data[i].uv=((c.y,c.z),(c.x,c.z),(c.x,c.y))[a][0]*s,((c.y,c.z),(c.x,c.z),(c.x,c.y))[a][1]*s
# vnútorné steny karosérie patria k interiéru
bd=GR['gxB'][0];act(bd);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT');ix=[i for i,m in enumerate(bd.data.materials) if m.name in('vnd','hdl')]
for p in bd.data.polygons:p.select=p.material_index in ix
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.separate(type='SELECTED');bpy.ops.object.mode_set(mode='OBJECT');q=[o for o in bpy.context.selected_objects if o!=bd][0];GR['I'].append(q);print('dnu',len(q.data.polygons))
OB={}
for g,L in GR.items():
    L=[o for o in L if o.name in bpy.data.objects]
    for o in L:
        if not o.data.uv_layers:box_uv(o)
        else:o.data.uv_layers[0].name='UVMap'
    act(L[0]);[o.select_set(True) for o in L]
    if len(L)>1:bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;o.name=g;OB[g]=o;print(g,len(o.data.vertices),sum(len(p.vertices)-2 for p in o.data.polygons))
for o in list(SC.objects):
    if o.name not in GR:bpy.data.objects.remove(o)
for n in('I','J','Id'):
    o=OB[n];act(o);bpy.ops.mesh.customdata_custom_splitnormals_clear() if 0 else None
    o.data.uv_layers.new(name='LM');o.data.uv_layers.active=o.data.uv_layers['LM'];bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0025 if n=='I' else .006);bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/gc/gc.blend')
