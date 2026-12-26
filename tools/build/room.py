import bpy,bmesh,math,random,numpy as np,sys,json
from mathutils import Vector,Matrix
sys.path.insert(0,'.')
bpy.ops.wm.read_factory_settings(use_empty=True)
R=random.Random(5);S=bpy.context.scene;MAT={}
def img(n,cs):
    i=bpy.data.images.load('/home/claude/g/rt/'+n,check_existing=True);i.colorspace_settings.name=cs;return i
def mt(n,c=(1,1,1),r=.6,tex=None,nrm=None,rt=None,ns=1,metal=0,scale=1,emit=None,dbl=False,alpha=1):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    if tex:
        x=t.nodes.new('ShaderNodeTexImage');x.image=img(tex,'sRGB')
        if c!=(1,1,1):
            mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;t.links.new(x.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*c,1);t.links.new(mx.outputs[2],b.inputs['Base Color'])
        else:t.links.new(x.outputs[0],b.inputs['Base Color'])
    if nrm:
        x=t.nodes.new('ShaderNodeTexImage');x.image=img(nrm,'Non-Color');k=t.nodes.new('ShaderNodeNormalMap');k.inputs[0].default_value=ns;t.links.new(x.outputs[0],k.inputs[1]);t.links.new(k.outputs[0],b.inputs['Normal'])
    if rt:
        x=t.nodes.new('ShaderNodeTexImage');x.image=img(rt,'Non-Color');sp=t.nodes.new('ShaderNodeSeparateColor');t.links.new(x.outputs[0],sp.inputs[0]);t.links.new(sp.outputs[1],b.inputs['Roughness'])
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=1
    if alpha<1:b.inputs['Alpha'].default_value=alpha
    m.use_backface_culling=not dbl
    MAT[n]=(m,scale);return n
s=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
mt('floor',tex='floor.jpg',nrm='floor_n.jpg',rt='floor_r.jpg',scale=(2.4,1.44));mt('wall',s('e9e4d8'),.92,nrm='plaster_n.jpg',ns=.5,scale=(1.3,1.3));mt('blue',s('5b7690'),.92,nrm='plaster_n.jpg',ns=.5,scale=(1.3,1.3))
mt('ceil',s('f1efe9'),.95);mt('white',s('ebe9e3'),.45);mt('birch',tex='birch.jpg',nrm='birch_n.jpg',r=.5,scale=(1.5,.75));mt('walnut',tex='walnut.jpg',r=.5,scale=(1.2,.6))
mt('linen',s('e6e4de'),.95,nrm='linen_n.jpg',scale=(1.1,1.1));mt('rug',tex='rug.jpg',nrm='rug_n.jpg',r=1.);mt('blueprint',tex='blueprint.jpg',r=.85);mt('poster1',tex='poster1.jpg',r=.6);mt('poster2',tex='poster2.jpg',r=.5);mt('mat',tex='mat.jpg',r=.8)
mt('clock',tex='clock.png',r=.2);mt('dark',s('26282c'),.45);mt('metal',s('b9bcc0'),.3,metal=1);mt('books',tex='books.jpg',r=.7);mt('paper',s('e8e2d2'),.9);mt('card',tex='card.jpg',r=.85,scale=(.3,.3))
mt('balsa',tex='birch.jpg',c=(1,.96,.85),r=.7,scale=(.5,.25));mt('red',s('b4412f'),.42);mt('yellow',s('dba23a'),.5);mt('teal',s('3c7f86'),.5);mt('curtain',s('ccd3d6'),.95,nrm='linen_n.jpg',scale=(.8,.8),dbl=True);mt('lampshade',s('f2e6cc'),.9);mt('glass',(1,1,1),.05,alpha=.18);mt('denim',s('3b4a63'),.9,nrm='linen_n.jpg',scale=(.3,.3))
OB=[]
def fin(o,m,g,uv='box',bev=None):
    o.data.materials.clear();o.data.materials.append(MAT[m][0]);o['g']=g;OB.append(o)
    sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1)
    me=o.data;me.transform(o.matrix_world);o.matrix_world=Matrix()
    if uv=='box':
        if not me.uv_layers:me.uv_layers.new(name='UVMap')
        l=me.uv_layers[0];l.name='UVMap';cs=[v.co for v in me.vertices];mn=Vector(map(min,zip(*cs)));mx=Vector(map(max,zip(*cs)));d=mx-mn;ax=sorted(range(3),key=lambda i:-d[i])
        of=(R.random(),R.random()) if m!='floor' else(0,0)
        for p in me.polygons:
            n=p.normal;k=max(range(3),key=lambda i:abs(n[i]));a=[i for i in ax if i!=k]
            for li in p.loop_indices:
                c=me.vertices[me.loops[li].vertex_index].co;l.data[li].uv=(c[a[0]]/sc[0]+of[0],c[a[1]]/sc[1]+of[1])
    return o
def new(n,bm):
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(n,me);S.collection.objects.link(o);return o
def smooth(o,ang=.6):
    me=o.data
    for p in me.polygons:p.use_smooth=True
    bm=bmesh.new();bm.from_mesh(me)
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>ang:e.smooth=False
    bm.to_mesh(me);bm.free()
def box(a,b,m,g='F',bev=.004,seg=2,rot=None,piv=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);a,b=Vector(a),Vector(b)
    for v in bm.verts:v.co=Vector(((a[i]+b[i])/2+v.co[i]*(b[i]-a[i])) for i in range(3))
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(b-a)*.45),segments=seg,affect='EDGES',profile=.5)
    if rot:
        p=Vector(piv) if piv else (a+b)/2;bmesh.ops.transform(bm,matrix=Matrix.Translation(p)@rot.to_4x4()@Matrix.Translation(-p),verts=bm.verts[:])
    o=new(m,bm);smooth(o,.9) if bev else None;return fin(o,m,g)
def quad(pts,m,g='F',uv=((0,0),(1,0),(1,1),(0,1)),off=0):
    me=bpy.data.meshes.new(m);me.from_pydata(pts,[],[(0,1,2,3)]);l=me.uv_layers.new(name='UVMap')
    for i in range(4):l.data[i].uv=uv[i]
    o=bpy.data.objects.new(m,me);S.collection.objects.link(o);return fin(o,m,g,None)
def lathe(prof,m,g='F',c=(0,0,0),n=32,M=None,uv='box'):
    bm=bmesh.new();rs=[]
    for r,z in prof:rs.append([bm.verts.new((r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z)) for k in range(n)] if r>1e-5 else [bm.verts.new((0,0,z))])
    for a,b in zip(rs,rs[1:]):
        for k in range(n):
            q=[a[k%len(a)],a[(k+1)%len(a)],b[(k+1)%len(b)],b[k%len(b)]];q=list(dict.fromkeys(q))
            if len(q)>2:bm.faces.new(q)
    M=Matrix.Translation(Vector(c))@(M.to_4x4() if M else Matrix());bmesh.ops.transform(bm,matrix=M,verts=bm.verts[:]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    o=new(m,bm);smooth(o,.7);return fin(o,m,g,uv)
def cyl(a,b,r,m,g='F',n=16,r2=None):
    a,b=Vector(a),Vector(b);L=(b-a).length;q=Vector((0,0,1)).rotation_difference((b-a).normalized()).to_matrix();r2=r if r2 is None else r2;e=min(.002,r*.2)
    return lathe([(0,0),(r-e,0),(r,e),(r2,L-e),(r2-e,L),(0,L)],m,g,a,n,q)
def sph(c,r,m,g='F',n=24,sc=(1,1,1)):
    return lathe([(r*math.sin(math.pi*k/14)*1.0,-r*math.cos(math.pi*k/14)) for k in range(15)],m,g,c,n,Matrix.Diagonal(sc))
X0,X1,Y0,Y1,H=-2.1,2.1,-1.8,1.8,2.55;wx0,wx1,wz0,wz1=-.15,1.45,.92,2.12
# --- shell
def plane(pts,m,g='S'):
    me=bpy.data.meshes.new(m);me.from_pydata(pts,[],[(0,1,2,3)]);o=bpy.data.objects.new(m,me);S.collection.objects.link(o);return fin(o,m,g)
plane([(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],'floor')
plane([(X0,Y1,H),(X1,Y1,H),(X1,Y0,H),(X0,Y0,H)],'ceil')
plane([(X0,Y0,0),(X0,Y1,0),(X0,Y1,H),(X0,Y0,H)],'blue');plane([(X1,Y1,0),(X1,Y0,0),(X1,Y0,H),(X1,Y1,H)],'wall')
plane([(X1,Y0,0),(X0,Y0,0),(X0,Y0,H),(X1,Y0,H)],'wall')
D=.24
for a,b,c,d in((X0,wx0,0,H),(wx1,X1,0,H),(wx0,wx1,0,wz0),(wx0,wx1,wz1,H)):plane([(a,Y1,c),(b,Y1,c),(b,Y1,d),(a,Y1,d)],'wall')
plane([(wx0,Y1,wz0),(wx0,Y1+D,wz0),(wx0,Y1+D,wz1),(wx0,Y1,wz1)],'white');plane([(wx1,Y1+D,wz0),(wx1,Y1,wz0),(wx1,Y1,wz1),(wx1,Y1+D,wz1)],'white');plane([(wx0,Y1,wz1),(wx0,Y1+D,wz1),(wx1,Y1+D,wz1),(wx1,Y1,wz1)],'white')
box((wx0-.05,Y1-.05,wz0-.035),(wx1+.05,Y1+D,wz0),'white','S',.008)
# window frame
fy=Y1+.13;f=.06
for a,b in(((wx0,fy,wz0),(wx0+f,fy+.06,wz1)),((wx1-f,fy,wz0),(wx1,fy+.06,wz1)),((wx0+f,fy,wz0),(wx1-f,fy+.06,wz0+f)),((wx0+f,fy,wz1-f),(wx1-f,fy+.06,wz1)),(((wx0+wx1)/2-.05,fy-.004,wz0+f),((wx0+wx1)/2+.05,fy+.064,wz1-f))):box(a,b,'white','S',.006)
xm=(wx0+wx1)/2
box((xm-.012,fy-.05,1.45),(xm+.012,fy-.004,1.475),'metal','S',.003);box((xm-.011,fy-.055,1.36),(xm+.011,fy-.038,1.475),'metal','S',.004)
# baseboards
for a,b in(((X0,Y1-.016,0),(X1,Y1,.08)),((X1-.016,Y0,0),(X1,Y1,.08)),((X0,Y0,0),(X0+.016,Y1,.08)),((X0,Y0,0),(.92,Y0+.016,.08)),((1.86,Y0,0),(X1,Y0+.016,.08))):box(a,b,'white','S',.005)
# door
box((1.0,Y0-.03,0),(1.78,Y0+.012,2.0),'white','S',.004)
for a,b in(((.93,Y0,0),(1.0,Y0+.03,2.07)),((1.78,Y0,0),(1.85,Y0+.03,2.07)),((.93,Y0,2.0),(1.85,Y0+.03,2.07))):box(a,b,'white','S',.006)
for z0,z1 in((.18,.85),(1.0,1.85)):box((1.12,Y0+.008,z0),(1.66,Y0+.020,z1),'white','S',.008)
cyl((1.08,Y0+.012,1.0),(1.08,Y0+.06,1.0),.011,'metal');cyl((1.075,Y0+.055,1.0),(1.19,Y0+.055,1.0),.009,'metal');box((1.055,Y0+.010,.90),(1.105,Y0+.018,1.08),'metal',bev=.004)
# --- bed
bx0,bx1,by0,by1=-2.08,-1.16,-.27,1.77
box((bx0,by1-.04,0),(bx1,by1,.88),'birch',bev=.012);box((bx0,by0-.035,0),(bx1,by0,.50),'birch',bev=.012);box((bx1-.028,by0,.13),(bx1,by1-.04,.315),'birch',bev=.006);box((bx0,by0,.13),(bx0+.028,by1-.04,.315),'birch',bev=.006)
def soft(a,b,m,seg,puff,bev,noise,sub=1,g='F'):
    from mathutils import noise as N
    a,b=Vector(a),Vector(b);bm=bmesh.new();bmesh.ops.create_cube(bm,size=2);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=seg,use_grid_fill=True)
    c=(a+b)/2;d=(b-a)/2
    for v in bm.verts:
        p=v.co.copy();e=6 if puff is None else 2.6;q=(abs(p.x)**e+abs(p.y)**e)**(1/e) if max(abs(p.x),abs(p.y))>0 else 0;mx=max(abs(p.x),abs(p.y))
        if puff is None:
            v.co=Vector((c.x+d.x*p.x,c.y+d.y*p.y,c.z+d.z*p.z))
        else:
            th=max(0,(1-abs(p.x)**puff))**.45*max(0,(1-abs(p.y)**puff))**.45
            pin=1-.05*abs(p.x)*(1-abs(p.x))*2; v.co=Vector((c.x+d.x*p.x*(1-.07*(1-p.y*p.y)*0-.05*(1-abs(p.y))*abs(p.x)),c.y+d.y*p.y*(1-.08*(1-abs(p.x))*abs(p.y)),c.z+d.z*p.z*(.06+.94*th)))
        n=N.noise(v.co*9)*.6+N.noise(v.co*21)*.3;v.co.z+=noise*n
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-4)
    if puff is None:bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>1],offset=bev,segments=4,affect='EDGES',profile=.6)
    o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return fin(o,m,g)
box((bx0+.03,by0+.005,.17),(bx1-.03,by1-.045,.36),'linen',bev=.035,seg=5)
o=soft((-2.03,1.20,.352),(-1.24,1.70,.50),'linen',22,3.2,0,.006)
for v in o.data.vertices: # head dent
    d=math.hypot((v.co.x+1.60)/.15,(v.co.y-1.44)/.16);
    if v.co.z>.40:v.co.z-=.045*math.exp(-d*d)
# --- nightstand
nx0,nx1,ny0,ny1=-1.10,-.72,1.34,1.77
box((nx0,ny0,.40),(nx1,ny1,.42),'birch',bev=.005);box((nx0,ny0+.01,.05),(nx0+.018,ny1,.40),'birch');box((nx1-.018,ny0+.01,.05),(nx1,ny1,.40),'birch');box((nx0+.018,ny1-.01,.05),(nx1-.018,ny1,.40),'birch');box((nx0+.018,ny0+.01,.05),(nx1-.018,ny1-.01,.068),'birch');box((nx0+.02,ny0+.002,.245),(nx1-.02,ny0+.02,.395),'white',bev=.004);box((nx0+.02,ny0+.02,.235),(nx1-.02,ny1-.01,.243),'birch',bev=0)
cyl((-.91,ny0-.02,.32),(-.91,ny0+.004,.32),.011,'metal')
for i,(m,w) in enumerate((('red',.24),('teal',.22))):box((-1.04,ny0+.06,.068+i*.028),(-1.04+w,ny0+.24,.094+i*.028),m,bev=.003)
# alarm clock
M=Matrix.Rotation(-.32,3,'Z')
c=(-1.005,1.405,.0);box((-1.062,1.375,.421),(-.948,1.435,.488),'dark',bev=.012,seg=4,rot=M)
cyl((-1.005,1.405,.487),(-1.005,1.405,.4935),.017,'red')
cy=[M@Vector(p) for p in((-.047,-.0308,-.024),(.047,-.0308,-.024),(.047,-.0308,.024),(-.047,-.0308,.024))]
quad([tuple(Vector((-1.005,1.405,.455))+p) for p in cy],'clock')
# bedside lamp + glass
lathe([(0,0),(.055,0),(.055,.012),(.012,.02),(.010,.16),(0,.16)],'dark',c=(-.83,1.63,.42));lathe([(.085,.13),(.058,.27),(.056,.27),(.083,.13)],'lampshade',c=(-.83,1.63,.42),n=40)
lathe([(0,.0),(.028,0),(.032,.085),(.030,.085),(.0265,.006),(0,.006)],'glass','D',(-.80,1.43,.42))
# --- desk
dx0,dx1,dy0,dy1,dz=-.12,1.36,1.12,1.77,.60
box((dx0,dy0,dz-.026),(dx1,dy1,dz),'birch',bev=.006,seg=3)
for x in dx0+.05,1.02:
    for y in dy0+.05,dy1-.05:
        if x<1:cyl((x,y,0),(x,y,dz-.026),.016,'white')
box((.98,dy0+.03,.03),(1.33,dy1-.02,dz-.026),'white',bev=.004)
for k in range(3):
    z=.05+k*.172;box((.992,dy0+.012,z),(1.318,dy0+.032,z+.162),'white',bev=.005);cyl((1.11,dy0+.0,z+.12),(1.20,dy0+.0,z+.12),.005,'metal');cyl((1.12,dy0+.0,z+.12),(1.12,dy0+.014,z+.12),.004,'metal');cyl((1.19,dy0+.0,z+.12),(1.19,dy0+.014,z+.12),.004,'metal')
box((dx0+.05,dy1-.06,.36),(.98,dy1-.045,.50),'white',bev=.003)
# desk stuff
def flat(cx,cy,w,h,a,m,z):
    q=Matrix.Rotation(a,3,'Z');return quad([tuple(Vector((cx,cy,z))+q@Vector(p)) for p in((-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0))],m)
box((.10,1.150,.6002),(.60,1.480,.6030),'teal',bev=0) if 0 else None
flat(.555,1.335,.42,.30,.0,'blueprint',.6012)
flat(.075,1.33,.33,.22,.12,'mat',.6015)
def tube(a,b,r,m,th=.0015):
    a,b=Vector(a),Vector(b);L=(b-a).length;q=Vector((0,0,1)).rotation_difference((b-a).normalized()).to_matrix();return lathe([(r,0),(r,L),(r-th,L),(r-th,0),(r,0)],m,'F',a,32,q)
tube((-.03,1.55,.6205),(.28,1.60,.6205),.020,'card')
nose=[(.0195*math.sin(k/12*math.pi/2)**.8,.07*(1-k/12)) for k in range(13)]+[(.018,0),(.018,-.02),(0,-.02)]
lathe(nose,'balsa',c=(.36,1.60,.621),n=32)
for i,(x,y,a) in enumerate(((.02,1.36,.3),(.10,1.32,1.4),(.15,1.38,2.6))):
    q=Matrix.Rotation(a,3,'Z');bm=bmesh.new();vs=[Vector(p) for p in((0,0,0),(.055,0,0),(.045,.04,0),(.012,.045,0))];lo=[bm.verts.new(Vector((x,y,.602+i*.0002))+q@v) for v in vs];hi=[bm.verts.new(Vector((x,y,.6045+i*.0002))+q@v) for v in vs]
    bm.faces.new(lo[::-1]);bm.faces.new(hi)
    for k in range(4):bm.faces.new((lo[k],lo[(k+1)%4],hi[(k+1)%4],hi[k]))
    fin(new('balsa',bm),'balsa','F')
box((.30,1.515,.601),(.66,1.545,.6035),'metal',bev=.001)
# glue bottle, pencil cup
lathe([(0,0),(.022,0),(.024,.004),(.024,.075),(.010,.092),(.010,.10)],'white',c=(.79,1.56,.6));lathe([(.0105,.0),(.0105,.016),(.004,.034),(0,.034)],'red',c=(.79,1.56,.70))
lathe([(0,0),(.036,0),(.036,.095),(.033,.095),(.033,.004),(0,.004)],'teal',c=(.90,1.62,.6))
for i,m in enumerate(('yellow','red','dark','yellow','teal','white')):
    a=i*1.1;p=Vector((.90+.014*math.cos(a),1.62+.014*math.sin(a),.606));q=p+Vector((.020*math.cos(a),.020*math.sin(a),.165+.012*(i%3)));cyl(p,q,.0036,m,n=6);lathe([(.0036,0),(.0008,.012),(0,.012)],'balsa',c=q,n=6)
# desk lamp
lx,ly=1.18,1.60
lathe([(0,0),(.075,0),(.075,.012),(.02,.022),(.012,.04),(0,.04)],'red',c=(lx,ly,.6))
a=Vector((lx,ly,.63));b=Vector((lx+.05,ly+.02,.93));c=Vector((lx-.16,ly-.09,1.13));cyl(a,b,.006,'metal');cyl(b,c,.006,'metal');sph(b,.014,'dark',n=16);sph(c,.013,'dark',n=16)
q=Vector((0,0,1)).rotation_difference(Vector((.45,.2,.85)).normalized()).to_matrix();lathe([(.070,-.09),(.050,-.03),(.024,.01),(.018,.03),(0,.03),(0,.028),(.016,.026),(.022,.008),(.048,-.032),(.068,-.09),(.070,-.09)],'red',c=c,M=q,n=40);sph(c+q@Vector((0,0,-.05)),.022,'lampshade',n=16)
# parachute folded + string
lathe([(.0,.012),(.03,.011),(.05,.006),(.056,0),(0,0)],'red',c=(.80,1.40,.6005),n=9)
# --- shelf right wall
sx0,sx1,sy0,sy1=1.80,2.085,-.75,.35;zs=[.06,.42,.78,1.14,1.50]
for y in sy0,sy1-.02:box((sx0,y,0),(sx1,y+.02,1.52),'birch')
for z in zs:box((sx0+.002,sy0+.02,z-.02),(sx1,sy1-.02,z),'birch')
box((sx1-.008,sy0+.01,.04),(sx1,sy1-.01,1.5),'white',bev=0)
def books(y0,y1,z,hm):
    y=y0
    while y<y1-.03:
        w=R.uniform(.016,.040);h=R.uniform(.19,hm);dp=R.uniform(.15,.20);k=R.randrange(16);x=sx0+.02+R.uniform(0,.02);tl=0
        o=box((x,y,z),(x+dp,y+w,z+h),'books',bev=.002,seg=1);l=o.data.uv_layers[0]
        for p in o.data.polygons:
            for li in p.loop_indices:
                v=o.data.vertices[o.data.loops[li].vertex_index].co
                if p.normal.x<-.7:u=((v.y-y)/w*.96+.02+k)/16;t=(v.z-z)/h
                else:u=(k+.5)/16;t=.02
                l.data[li].uv=(1/16*0+u,t)
        if R.random()<.0:pass
        y+=w+.0012
    return y
books(sy0+.03,-.20,.78,.30);books(-.05,sy1-.05,.42,.31);books(sy0+.03,-.45,1.14,.27);books(.05,sy1-.03,1.14,.29)
# pages: tops are covered by spine colour sample -> fine
# globe
gc=(1.94,-.18,1.14);lathe([(0,0),(.055,0),(.05,.012),(.01,.02),(.008,.05),(0,.05)],'walnut',c=gc);sph((gc[0],gc[1],gc[2]+.155),.095,'teal',n=36)
# storage boxes
for y,m in((-.70,'card'),(-.36,'yellow'),(-.02,'teal')):box((sx0+.03,y,.061),(sx1-.03,y+.30,.27),m,bev=.008)
# toy blocks + astronaut-ish lamp ball
for i in range(9):
    a=R.uniform(0,1);y=-.68+i*.055;box((1.86,y,.42),(1.86+.038,y+.038,.458),('red','yellow','teal','white','balsa')[i%5],bev=.003,rot=Matrix.Rotation(a,3,'Z'))
box((1.865,-.62,.458),(1.903,-.582,.496),'yellow',bev=.003)
# small display rocket on top shelf (wooden toy)
bz=1.50;lathe([(0,.02),(.024,.02),(.036,.09),(.037,.16),(.028,.23),(.010,.285),(0,.30)],'white',c=(1.94,.10,bz));lathe([(.0287,.228),(.0105,.286),(0,.302)],'red',c=(1.94,.10,bz))
for k in range(3):
    q=Matrix.Rotation(k*2.094+.4,3,'Z');box((1.94+.028,.10-.004,bz),(1.94+.075,.10+.004,bz+.10),'red',bev=.003,rot=q,piv=(1.94,.10,bz))
# basket ball on top, box
sph((1.95,-.52,1.50+.105),.105,'yellow',n=32)
# --- wardrobe back wall
box((-2.07,-1.79,.0),(-1.05,-1.24,2.02),'white',bev=.006)
for x in(-2.055,-1.555):box((x,-1.242,.08),(x+.49,-1.222,2.0),'birch',bev=.005)
for x in(-1.60,-1.52):cyl((x,-1.215,.95),(x,-1.215,1.15),.006,'metal')
# --- rug
lathe([(.0,.010),(.80,.010),(.808,.006),(.808,0)],'rug',c=(.10,-.42,.0),n=96,uv=None)
o=OB[-1];l=o.data.uv_layers.new(name='UVMap')
for i,lp in enumerate(o.data.loops):
    v=o.data.vertices[lp.vertex_index].co;l.data[i].uv=((v.x-.10)/1.63+.5,(v.y+.42)/1.63+.5)
# --- posters
def poster(cy,cz,w,h,m,x=X0+.004):quad([(x,cy-w/2,cz-h/2),(x,cy+w/2,cz-h/2),(x,cy+w/2,cz+h/2),(x,cy-w/2,cz+h/2)],m)
poster(.95,1.55,.62,.875,'poster1');poster(.10,1.62,.52,.52,'poster2')
for (cy,cz,w,h) in((.95,1.55,.62,.875),(.10,1.62,.52,.52)):
    for a,b in(((cy-w/2-.018,cz-h/2-.018),(cy-w/2,cz+h/2+.018)),((cy+w/2,cz-h/2-.018),(cy+w/2+.018,cz+h/2+.018)),((cy-w/2,cz-h/2-.018),(cy+w/2,cz-h/2)),((cy-w/2,cz+h/2),(cy+w/2,cz+h/2+.018))):box((X0,a[0],a[1]),(X0+.018,b[0],b[1]),'walnut',bev=.002)
# wall shelf by window right with plant
box((1.55,1.60,1.35),(2.09,1.795,1.372),'birch');lathe([(0,0),(.045,0),(.058,.09),(.052,.09),(.045,.075),(0,.075)],'white',c=(1.72,1.69,1.372))
mt('leaf',s('4f7a45'),.6,dbl=True)
for i in range(22):
    a=i*2.4;L=R.uniform(.10,.19);el=R.uniform(.5,1.35);bm=bmesh.new();row=[]
    for k in range(6):
        t=k/5;r=L*t;w=.013*math.sin(math.pi*min(1,t*.9+.08));z=r*math.sin(el)-.55*r*r/L*(1.5-el);p=Vector((1.72+math.cos(a)*r*math.cos(el),1.69+math.sin(a)*r*math.cos(el),1.45+z));sd=Vector((-math.sin(a),math.cos(a),0));row.append((bm.verts.new(p-sd*w),bm.verts.new(p+Vector((0,0,-.003))),bm.verts.new(p+sd*w)))
    for u,v in zip(row,row[1:]):bm.faces.new((u[0],u[1],v[1],v[0]));bm.faces.new((u[1],u[2],v[2],v[1]))
    o=new('leaf',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'leaf','F')
box((1.86,1.64,1.372),(1.90,1.78,1.55),'red',bev=.002);box((1.902,1.64,1.372),(1.932,1.78,1.53),'paper',bev=.002);box((1.934,1.64,1.372),(1.975,1.78,1.56),'denim',bev=.002)
# telescope
T=Vector((1.72,.98,.92));d=Vector((-.25,.75,.42)).normalized()
for k in range(3):
    a=k*2.094+.5;cyl(T-Vector((0,0,.03)),(T.x+.30*math.cos(a),T.y+.30*math.sin(a),.0),.011,'walnut')
sph(T,.028,'dark',n=20);c0=T+Vector((0,0,.055));cyl(c0-d*.32,c0+d*.34,.036,'white',n=28);cyl(c0+d*.33,c0+d*.42,.043,'dark',n=28);cyl(c0-d*.40,c0-d*.31,.020,'dark',n=20);cyl(c0-d*.44,c0-d*.40,.015,'metal',n=20)
# backpack
o=soft((1.42,-1.72,.0),(1.80,-1.46,.46),'denim',10,None,.07,.012);box((1.46,-1.49,.05),(1.76,-1.43,.24),'red',bev=.03,seg=5)
# football
sph((.55,-1.35,.11),.11,'white',n=36)
# ceiling lamp
sph((0.1,-.2,2.20),.19,'lampshade',n=40);cyl((.1,-.2,2.38),(.1,-.2,2.55),.004,'dark');lathe([(0,0),(.05,0),(.05,-.02),(0,-.03)],'white',c=(.1,-.2,2.55))
# curtains
cyl((wx0-.28,Y1-.07,2.26),(wx1+.28,Y1-.07,2.26),.010,'dark')
for x in(wx0-.29,wx1+.29):sph((x,Y1-.07,2.26),.02,'dark',n=16)
for a,b,sd in((wx0-.27,wx0+.05,1),(wx1-.05,wx1+.27,2)):
    bm=bmesh.new();nu,nv=64,26;g=[]
    for j in range(nv+1):
        t=j/nv;row=[]
        for i in range(nu+1):
            u=i/nu;am=.026*(.55+.45*t);ph=u*2*math.pi*6+sd;x=a+(b-a)*u+.012*math.sin(ph*2+1)*t;y=Y1-.07+am*math.sin(ph+.5*math.sin(t*3+u*5))+.006*math.sin(u*9+t*4);row.append(bm.verts.new((x,y,2.25-t*1.52)))
        g.append(row)
    for j in range(nv):
        for i in range(nu):bm.faces.new((g[j+1][i],g[j+1][i+1],g[j][i+1],g[j][i]))
    o=new('curtain',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'curtain','F')
# --- chair (dynamic)  origin at x=.55 y=.64
cx,cyy=.55,.64
box((cx-.19,cyy-.18,.325),(cx+.19,cyy+.18,.347),'birch','C',.010,3)
for sx in-1,1:
    cyl((cx+sx*.185,cyy+.17,0),(cx+sx*.155,cyy+.14,.33),.013,'walnut','C',r2=.016);cyl((cx+sx*.185,cyy-.20,0),(cx+sx*.160,cyy-.155,.33),.013,'walnut','C',r2=.016);cyl((cx+sx*.160,cyy-.155,.33),(cx+sx*.165,cyy-.215,.70),.015,'walnut','C',r2=.011)
cyl((cx-.165,cyy-.02,.17),(cx+.165,cyy-.02,.17),.008,'walnut','C')
for z in(.50,.64):
    bm=bmesh.new();n=14;ro=[]
    for i in range(n+1):
        u=i/n*2-1;x=cx+u*.175;y=cyy-.185-(z-.33)*.16+.0-.022*(1-u*u);ro.append([bm.verts.new((x,y+dy,z+dzz)) for dy,dzz in((-.006,-.045),(.006,-.045),(.006,.045),(-.006,.045))])
    for p,q in zip(ro,ro[1:]):
        for k in range(4):bm.faces.new((p[k],p[(k+1)%4],q[(k+1)%4],q[k]))
    bm.faces.new(ro[0]);bm.faces.new(ro[-1][::-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new('birch',bm);smooth(o,.8);fin(o,'birch','C')
# pencil for right hand (dynamic, origin at tip along +z)
cyl((0,0,.014),(0,0,.150),.0036,'yellow','P',n=6);lathe([(0,0),(.0036,.014),(0,.014)],'dark','P',n=6)
# ---- join by group
GR={}
for o in OB:GR.setdefault(o['g'],[]).append(o)
def join(g,name,split=True):
    os=GR[g];bpy.ops.object.select_all(action='DESELECT')
    for o in os:o.select_set(True)
    bpy.context.view_layer.objects.active=os[0];bpy.ops.object.join();o=bpy.context.object;o.name=name
    # merge duplicate slots
    return o
for g,n in(('S','shell'),('F','furn'),('C','chair'),('P','pencil'),('D','glass')):join(g,n)
def lm(n,ang,mar):
    o=bpy.data.objects[n];me=o.data;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=ang,island_margin=mar,area_weight=0,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
    A=[];l=me.uv_layers['LM'].data
    for p in me.polygons:
        ls=list(p.loop_indices)
        for i,j in zip(ls,ls[1:]):
            d=l[i].uv-l[j].uv;L=(me.vertices[me.loops[i].vertex_index].co-me.vertices[me.loops[j].vertex_index].co).length;A.append((d.x**2,d.y**2,L*L))
    A=np.array(A);w=1/np.sqrt(A[:,2]+1e-6);x=np.linalg.lstsq(A[:,:2]*w[:,None],A[:,2]*w,rcond=None)[0];x=np.sqrt(np.abs(x));print('scale',x)
    for q in l:q.uv=(q.uv[0]*x[0]*.1,q.uv[1]*x[1]*.1)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=mar*.8)
    bpy.ops.object.mode_set(mode='OBJECT');print(n,len(me.vertices),len(me.polygons))
lm('shell',1.15,.003);lm('furn',1.15,.0012)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/room.blend')
