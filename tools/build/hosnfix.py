import bpy
bpy.ops.wm.open_mainfile(filepath='hosn.blend');o=bpy.data.objects['hosn'];me=o.data;u=me.uv_layers['UVMap'].data;mi={m.name.split('.')[0]:i for i,m in enumerate(me.materials)};n=0;vs=set()
for p in me.polygons:
    c=p.center;m=p.material_index
    if m==mi['hs_sgn'] and abs(c.x+6.8)<.12 and abs(c.y-10.388)<.03 and c.z>2.4:
        for l in p.loop_indices:
            if u[l].uv.x<.226:u[l].uv.x+=466/2048;n+=1
    if m in(mi['hs_blk'],mi['hs_bl2'],mi['hs_lin']):
        for x in(-2.6,-.5,3.4,5.5):
            if abs(c.x-x)<.56 and 14.1<c.y<15.8 and abs(c.x-x)>.44 and .15<c.z<.575:vs.update((v,x) for v in p.vertices)
for v,x in vs:q=me.vertices[v].co;s=1 if q.x>x else -1;q.x+=s*.028*min(1,max(0,(.59-q.z)/.05))
print('uv',n,'v',len(vs));bpy.ops.wm.save_as_mainfile(filepath='hosn.blend')
