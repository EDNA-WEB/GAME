# ================================================================ stromy, papraď, tráva
OX,OY,OZ,ROT=CX,0.,0.,0
def msk(x,y):i,j=px(x,y);return ms[min(max(j,0),MS-1),min(max(i,0),MS-1)]
TR_=[];near=lambda x,y,d:any((x-a)**2+(y-b)**2<d*d for a,b,*_ in TR_)
rt=random.Random(8)
KEEP=[(-21,-1,-11,16),(-43.5,-11,-36,11),(10.5,2,18,10),(-6,-3,6,10),(-41.5,-35,-24,-21),(2,13,10,24),(-12,-13,12,-5),(-44,12.5,-35.5,20),(13,17,27,26)]
def tr(x0,x1,y0,y1,n,d,ins,big=1):
    for _ in range(n*14):
        if n<=0:break
        x,y=rt.uniform(x0,x1),rt.uniform(y0,y1)
        if near(x,y,d):continue
        inn=-44<x<44 and -34<y<21
        if y>shore(x)-1.6 and y<58:continue
        if inn:
            if any(a-1.3<x<c+1.3 and b-1.3<y<e+1.3 for a,b,c,e in BLD) or any(a<x<c and b<y<e for a,b,c,e in KEEP) or msk(x,y)[:2].max()>.12:continue
        elif not ins and -36<x<-28 and y<-30:continue
        TR_.append((round(x,2),round(y,2),round(gz(x,y)-.1,2),round(rt.uniform(.78,1.28)*big,2),round(rt.uniform(0,6.28),2)));n-=1
tr(-43,43,-33,20,58,3.6,1);tr(-58,-44.5,-48,20,64,2.9,0);tr(44.5,58,-48,20,64,2.9,0);tr(-46,46,-49,-35,72,2.9,0);tr(-62,62,59,68,60,2.6,0,1.15)
TIN=[t for t in TR_ if -45<t[0]<45 and -35<t[1]<21]
for t in TIN:sol(t[0]-.2*t[3],t[1]-.2*t[3],t[0]+.2*t[3],t[1]+.2*t[3],3)
FN=[]
for _ in range(9000):
    if len(FN)>330:break
    x,y=rt.uniform(-50,50),rt.uniform(-40,18)
    if any(a-.3<x<c+.3 and b-.3<y<e+.3 for a,b,c,e in BLD) or msk(x,y)[:2].max()>.08 or any(a<x<c and b<y<e for a,b,c,e in KEEP[:7]) or y>shore(x)-3:continue
    if abs(x)<34 and y>-28 and not near(x,y,1.9):continue
    FN.append((round(x,2),round(y,2),round(gz(x,y),2),round(rt.uniform(.5,1.15),2),round(rt.uniform(0,6.28),2)))
GS=[]
for _ in range(20000):
    if len(GS)>2300:break
    x,y=rt.uniform(-45,45),rt.uniform(-35,19)
    if any(a<x<c and b<y<e for a,b,c,e in BLD) and not any(a<x<c and b<y<e and False for a,b,c,e in BLD) or msk(x,y).max()>.25:continue
    GS.append((round(x,2),round(y,2),round(gz(x,y),2),round(rt.uniform(.6,1.5),2),round(rt.uniform(0,6.28),2)))
OX=OY=0.
GG='kmP';Tb([(0,0,-.3),(0,0,.3),(.03,0,2.5),(-.03,.02,5.5),(0,0,10.4)],[.30,.215,.165,.11,.02],'bark',9)
rp=random.Random(3)
def card(p,yaw,pit,roll,L,W_,m,up): # karta od koreňa p
    d=Vector((math.cos(yaw)*math.cos(pit),math.sin(yaw)*math.cos(pit),math.sin(pit)));sd=Vector((-math.sin(yaw),math.cos(yaw),0));n=d.cross(sd);sd=sd*math.cos(roll)+n*math.sin(roll);p=Vector(p);q=[p-sd*W_/2,p+sd*W_/2,p+d*L*.55+sd*W_/2+Vector((0,0,-.03*L)),p+d*L*.55-sd*W_/2+Vector((0,0,-.03*L)),p+d*L+sd*W_/2+Vector((0,0,-.13*L)),p+d*L-sd*W_/2+Vector((0,0,-.13*L))];N=[tuple((Vector((v.x,v.y,0)).normalized()*.7+Vector((0,0,up))).normalized()) if (v.x**2+v.y**2)>1e-4 else (0,0,1) for v in q]
    face([tuple(q[i]) for i in(0,1,2,3)],m,[(0,0),(1,0),(1,.55),(0,.55)],nl=[N[i] for i in(0,1,2,3)]);face([tuple(q[i]) for i in(3,2,4,5)],m,[(0,.55),(1,.55),(1,1),(0,1)],nl=[N[i] for i in(3,2,4,5)])
nl_=13
for i in range(nl_):
    t=i/(nl_-1);z=2.9+t*7.0;L=(2.55*(1-t)**.85+.42)*rp.uniform(.92,1.08);k=7 if t<.6 else 5
    for j in range(k):a=j/k*6.283+i*2.4+rp.uniform(-.2,.2);card((0,0,z+rp.uniform(-.15,.15)),a,rp.uniform(-.30,-.05)+.55*t*t,rp.uniform(-.35,.35),L*rp.uniform(.85,1.12),L*.92,'pineb',.75)
for a in(0,1.05,2.1):card((0,0,9.35),a,1.45,0,1.5,.75,'pineb',.8)
GG='kmF'
for j in range(9):a=j/9*6.283+rp.uniform(-.2,.2);card((0,0,0),a,rp.uniform(.45,1.0),rp.uniform(-.2,.2),rp.uniform(.55,.8),.30,'fern',1.2)
GG='kmT'
for j in range(5):a=j/5*3.1416;w=.13;h=.20;q=[(-w*math.cos(a),-w*math.sin(a),-.01),(w*math.cos(a),w*math.sin(a),-.01),(w*math.cos(a)+.02,w*math.sin(a),h),(-w*math.cos(a)+.02,-w*math.sin(a),h)];face(q,'tuft',[(0,0),(1,0),(1,1),(0,1)],nl=[(0,0,1)]*4)
GG='kmC';canoe(0,0,0,'lred','y',4.4)
GG='kmB';La([(0,-.16),(.10,-.13),(.16,0),(.10,.13),(0,.16)],'orgp',(0,0,0),14)
GG='kmQ';OX=CX # náhradné koruny pre pečenie tieňov
for x,y,z,k,a in TR_:
    if abs(x)>54 or y<-44 or y>50:continue
    Cy((x,y,z),(x,y,z+9*k),.17*k,'logd',5,.03)
    for i in range(230):
        t=rp.random()**1.3;zz_=z+(2.7+t*7.2)*k;r=(2.5*(1-t)**.85+.3)*k*rp.random()**.6;b=rp.random()*6.283;p=Vector((x+r*math.cos(b),y+r*math.sin(b),zz_));u=Vector((math.cos(b),math.sin(b),-.25))*rp.uniform(.45,.9)*k;v=Vector((-math.sin(b),math.cos(b),0))*rp.uniform(.10,.24)*k;face([tuple(p-v),tuple(p+v),tuple(p+u)],'grn',[(0,0)]*3)
# ================================================================ zloženie
S.collection.objects;OBJ={}
for (g,m),d in GM.items():
    me=bpy.data.meshes.new(g+'_'+m);me.from_pydata(d['v'],[],d['f']);l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.array(d['u'],np.float32).ravel());me.materials.append(MAT[m][0]);me.polygons.foreach_set('use_smooth',[bool(q) for q in d['s']]);o=bpy.data.objects.new(g+'_'+m,me);S.collection.objects.link(o)
    if any(n for n in d['n']):me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.normals_split_custom_set_from_vertices([Vector(n) if n else me.vertices[i].normal for i,n in enumerate(d['n'])])
    OBJ.setdefault(g,[]).append(o)
for g,os_ in OBJ.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
    if len(os_)>1:bpy.ops.object.join()
    o=bpy.context.object;o.name='zz_'+g;o.name=g;o.data.calc_loop_triangles();print('TRI',g,len(o.data.loop_triangles),sorted(m.name for m in o.data.materials),flush=True)
def lm(n,mar): # rýchle rozbalenie: veľké zjednotenie podľa smeru, potom zbalenie
    o=bpy.data.objects[n];me=o.data;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0004,use_sharp_edge_from_normals=False) if 0 else None;bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=mar,area_weight=0,scale_to_bounds=False);bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=mar,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT');print('LM',n,len(me.vertices),len(me.polygons),flush=True)
import sys
if 'nolm' not in sys.argv:
    o=bpy.data.objects['kmG'];me=o.data
    for n,m in(('kmG',.0004),('kmX',.0003),('kmL',.0011),('kmS',.0011),('kmW',.0014),('kmE',.0014)):lm(n,m)
fl=lambda A:[round(v,2) for v in A]
json.dump(dict(sol=[[round(v,2) for v in q] for q in SOL],flr=FLR,rmp=RMP,lt=LTS,tr=TR_,fn=FN,gs=GS,hx=[-66.,-54.,1.,1.1,NX,NY],h=[[int(round(v*100)) for v in r] for r in Hg]),open('/home/claude/g/camp.json','w'));print('stromy',len(TR_),len(FN),len(GS),'sol',len(SOL))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/camp.blend');print('OK')
