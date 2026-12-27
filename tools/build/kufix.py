import bpy,bmesh
bpy.ops.wm.open_mainfile(filepath='kuch.blend');o=bpy.data.objects['kuch'];me=o.data
bm=bmesh.new();bm.from_mesh(me);uv=bm.loops.layers.uv['UVMap'];lm=bm.loops.layers.uv['LM'];nm=[m.name.split('.0')[0] for m in me.materials];pap=nm.index('kt_pap');pls=nm.index('kt_pls');F=-2.52
b=[f for f in bm.faces if f.material_index==pap and f.calc_area()>.4];assert len(b)==1
if b[0].normal.y>0:b[0].normal_flip()
k=0
for f in bm.faces:
    if f.material_index!=pap or f in b:continue
    c=f.calc_center_median()
    if not(c.x>5.1 and -16.1<c.y<-15.9 and c.z<F+1.2):continue
    for l in f.loops:
        u=l[uv].uv.x*1024;i=int((u-209.5)//98);a=210+98*i;l[uv].uv.x=(a+a+.088*1024-u)/1024
    k+=1
print('etikiet',k)
# chýbajúci pás steny za chladničkou; svetlo z najtmavšieho bodu susednej steny
w=min((f for f in bm.faces if f.material_index==pls and abs(f.normal.y+1)<.01),key=lambda f:f.calc_center_median().z);lp=max(w.loops,key=lambda l:(round(l.vert.co.x,2),-l.vert.co.z));t=lp[lm].uv.copy();cen=sum((l[lm].uv for l in w.loops),t*0)/len(w.loops);t=t.lerp(cen,.03)
vs=[bm.verts.new(p) for p in((5.4,-13.72,F),(4.6,-13.72,F),(4.6,-13.72,F+.97),(5.4,-13.72,F+.97))];f=bm.faces.new(vs);f.material_index=pls;f.normal_update()
if f.normal.y>0:f.normal_flip()
for l in f.loops:l[uv].uv=(l.vert.co.x/2.2,l.vert.co.z/2.2);l[lm].uv=t
bm.to_mesh(me);bm.free();bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/kuch.blend');print('OK')
