src=open('/home/claude/g/room.py').read();exec(src.split("# --- shell")[0])
a=src.index("def soft(a,b");exec(src[a:src.index("box((bx0+.03,by0+.005,.17)",a)])
OB.clear()
mt('tile',tex='tile.jpg',nrm='tile_n.jpg',r=.18,scale=(.8,.8));mt('tilef',tex='tilef.jpg',nrm='tilef_n.jpg',r=.35,scale=(1.2,1.2));mt('carpet',tex='carpet.jpg',nrm='carpet_n.jpg',r=1.,scale=(1.,1.))
mt('porc',s('f2f2ef'),.10);mt('hallw',s('dfe3dd'),.92,nrm='plaster_n.jpg',ns=.5,scale=(1.3,1.3));mt('warm',s('d8cbb8'),.92,nrm='plaster_n.jpg',ns=.5,scale=(1.3,1.3));mt('stair',s('f0efea'),.4);mt('towel',s('5f8a94'),1.,nrm='carpet_n.jpg',scale=(.4,.4))
mt('bedgrey',s('8d99a6'),.95,nrm='linen_n.jpg',scale=(1.1,1.1));mt('frost',s('dfeefa'),.5,emit=(.8,.92,1));mt('outq',tex='out.jpg',r=1.,emit=(.7,.8,.9));mt('leather',s('5a3a26'),.55)
GG='H';ZO=0.
zz=lambda p:(p[0],p[1],p[2]+ZO)
def P(pts,m,g=None):
    g=g or GG;pts=[zz(p) for p in pts]
    me=bpy.data.meshes.new(m);me.from_pydata(pts,[],[(0,1,2,3)]);o=bpy.data.objects.new(m,me);S.collection.objects.link(o);return fin(o,m,g)
def hq(x0,x1,y0,y1,z,m,up=True):p=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];return P(p if up else p[::-1],m)
def wy(x,y0,y1,z0,z1,m,sg): # stena v rovine x, normála sg*x
    p=[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)];return P(p if sg>0 else p[::-1],m)
def wx(y,x0,x1,z0,z1,m,sg):
    p=[(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1)];return P(p if sg>0 else p[::-1],m)
def wyo(x,y0,y1,z0,z1,m,sg,ops):
    c=y0
    for a,b,za,zb in sorted(ops):
        if a>c:wy(x,c,a,z0,z1,m,sg)
        if za>z0:wy(x,a,b,z0,za,m,sg)
        if zb<z1:wy(x,a,b,zb,z1,m,sg)
        c=b
    if c<y1:wy(x,c,y1,z0,z1,m,sg)
B=lambda a,b,m,**k:box(zz(a),zz(b),m,GG,**k)
CY=lambda a,b,r,m,**k:cyl(zz(a),zz(b),r,m,GG,**k)
def LA(p,m,c=(0,0,0),n=32,M=None):return lathe(p,m,GG,zz(c),n,M) if M is not None else lathe(p,m,GG,zz(c),n)
hx0,hx1,hy1,hy0,HH=.75,2.05,-1.92,-7.2,2.5;ye=-11.0
D1=(-3.50,-2.72);D2=(-6.04,-5.26)
# ---- chodba
hq(hx0,hx1,hy0,hy1,0,'floor');hq(hx0,hx1,ye,hy1,HH,'ceil',False)
wyo(hx0,hy0,hy1,0,HH,'hallw',1,[(*D1,0,2.0),(*D2,0,2.0)]);wyo(hx1,hy0,hy1,0,HH,'hallw',-1,[(*D1,0,2.0),(*D2,0,2.0)])
wy(hx0,ye,hy0,-2.8,HH,'hallw',1);wy(hx1,ye,hy0,-2.8,HH,'hallw',-1)
wx(hy1,hx0,1.0,0,HH,'hallw',-1);wx(hy1,1.78,hx1,0,HH,'hallw',-1);wx(hy1,1.0,1.78,2.0,HH,'hallw',-1)
sw=(1.0,1.8,.15,1.75);wx(ye,hx0,hx1,-.45,sw[2],'hallw',1);wx(ye,hx0,hx1,sw[3],HH,'hallw',1);wx(ye,hx0,sw[0],sw[2],sw[3],'hallw',1);wx(ye,sw[1],hx1,sw[2],sw[3],'hallw',1);wx(ye-.02,sw[0],sw[1],sw[2],sw[3],'frost',1)
for a,b in(((sw[0]-.05,ye,sw[2]-.05),(sw[1]+.05,ye+.03,sw[2])),((sw[0]-.05,ye,sw[3]),(sw[1]+.05,ye+.03,sw[3]+.05)),((sw[0]-.05,ye,sw[2]),(sw[0],ye+.03,sw[3])),((sw[1],ye,sw[2]),(sw[1]+.05,ye+.03,sw[3])),((1.38,ye,sw[2]),(1.42,ye+.02,sw[3]))):B(a,b,'white',bev=.004)
for i in range(14):
    z=-(i+1)*.18;y=hy0-i*.27
    B((hx0,y-.27,z-.03),(hx1,y+.022,z),'stair',bev=.006);B((hx0,y-.012,z),(hx1,y,z+.15),'stair',bev=0)
hq(hx0,hx1,ye,hy0-14*.27,-2.52,'floor') if ye<hy0-14*.27 else None
B((hx0,hy0-.0,-.03),(hx1,hy0+.10,.004),'stair',bev=.003)
CY((hx1-.075,-7.0,.92),(hx1-.075,-10.85,.92-3.85*.18/.27),.022,'stair')
for y in(-7.1,-8.6,-10.1):CY((hx1-.075,y,.92-(-7.0-y)*.18/.27),(hx1,y,.88-(-7.0-y)*.18/.27),.009,'metal')
B((hx0+.0,hy0-.05,0),(hx0+.075,hy0+.025,1.02),'stair',bev=.008);sph((hx0+.037,hy0-.012,1.05),.035,'stair','H')
def base_(a,b):B(a,b,'white',bev=.005)
for a,b in((hy0,D2[0]-.07),(D2[1]+.07,D1[0]-.07),(D1[1]+.07,hy1)):base_((hx0,a,0),(hx0+.014,b,.08));base_((hx1-.014,a,0),(hx1,b,.08))
base_((hx0,hy1-.014,0),(.93,hy1,.08));base_((1.85,hy1-.014,0),(hx1,hy1,.08))
def frame_y(x,d,sg): # zárubňa na stene x
    a,b=d;x0,x1=(x,x+.03) if sg>0 else(x-.03,x)
    B((x0,a-.07,0),(x1,a,2.07),'white',bev=.005);B((x0,b,0),(x1,b+.07,2.07),'white',bev=.005);B((x0,a,2.0),(x1,b,2.07),'white',bev=.005)
for d in(D1,D2):
    frame_y(hx0,d,1);frame_y(.63,d,-1);frame_y(hx1,d,-1)
    wx(d[0],.63,.75,0,2.0,'white',1);wx(d[1],.63,.75,0,2.0,'white',-1);hq(.63,.75,d[0],d[1],2.0,'white',False);hq(.63,.75,d[0],d[1],.002,'walnut')
    frame_y(2.17,d,1);wx(d[0],2.05,2.17,0,2.0,'white',1);wx(d[1],2.05,2.17,0,2.0,'white',-1);hq(2.05,2.17,d[0],d[1],2.0,'white',False);hq(2.05,2.17,d[0],d[1],.002,'walnut')
# dvere detskej izby: ostenie + rám z chodby
B((.93,hy1-.03,0),(1.0,hy1,2.07),'white',bev=.005);B((1.78,hy1-.03,0),(1.85,hy1,2.07),'white',bev=.005);B((1.0,hy1-.03,2.0),(1.78,hy1,2.07),'white',bev=.005)
wy(1.0,hy1,-1.80,0,2.0,'white',1);wy(1.78,hy1,-1.80,0,2.0,'white',-1);hq(1.0,1.78,hy1,-1.80,2.0,'white',False);hq(1.0,1.78,hy1,-1.80,.002,'walnut')
B((1.04,-6.75,.0),(1.76,-2.35,.012),'carpet',bev=.005)
for y in(-3.9,-6.4):LA([(0,0),(.16,0),(.17,-.05),(.13,-.10),(0,-.115)],'lampshade',c=(1.4,y,HH),n=40)
def pic(x,y,z,w,h,sg,uv,m='outq'):
    q=[(x,y-w/2,z-h/2),(x,y+w/2,z-h/2),(x,y+w/2,z+h/2),(x,y-w/2,z+h/2)];u=[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])]
    if sg<0:q=[q[1],q[0],q[3],q[2]]
    o=quad(q,'poster2' if m=='m' else 'pict','H',uv=u);t=.016*sg
    for a,b in(((y-w/2-.02,z-h/2-.02),(y-w/2,z+h/2+.02)),((y+w/2,z-h/2-.02),(y+w/2+.02,z+h/2+.02)),((y-w/2,z-h/2-.02),(y+w/2,z-h/2)),((y-w/2,z+h/2),(y+w/2,z+h/2+.02))):B((min(x-.002*sg,x+t),a[0],a[1]),(max(x-.002*sg,x+t),b[0],b[1]),'walnut',bev=.002)
mt('pict',tex='out.jpg',r=.4)
pic(hx1-.004,-4.38,1.5,.62,.42,-1,(.05,.05,.45,.55));pic(hx0+.004,-4.38,1.5,.42,.56,1,(.55,.1,.75,.6));pic(hx1-.004,-6.65,1.5,.5,.36,-1,(.3,.2,.7,.7))
# ---- kúpeľňa
bx,by0_,by1_=(-2.1,.63),-4.33,-1.92
hq(*bx,by0_,by1_,0,'tilef');hq(*bx,by0_,by1_,HH,'ceil',False)
wz=(-3.55,-2.75,1.40,2.05)
wyo(bx[0],by0_,by1_,0,HH,'hallw',1,[wz]);wx(by0_,*bx,0,HH,'hallw',1);wx(by1_,*bx,0,HH,'hallw',-1);wyo(bx[1],by0_,by1_,0,HH,'hallw',-1,[(*D1,0,2.0)])
wy(bx[0]-.10,wz[0],wz[1],wz[2],wz[3],'frost',1)
for a,b in(((-2.2,wz[0],wz[2]-.02),(-2.07,wz[1],wz[2])),((-2.2,wz[0],wz[3]),(-2.09,wz[1],wz[3]+.02)),((-2.2,wz[0]-.02,wz[2]),(-2.09,wz[0],wz[3])),((-2.2,wz[1],wz[2]),(-2.09,wz[1]+.02,wz[3])),((-2.19,-3.17,wz[2]),(-2.16,-3.13,wz[3]))):B(a,b,'white',bev=.003)
T=1.32
for f in(lambda:wx(by0_+.010,*bx,0,T,'tile',1),lambda:wx(by1_-.010,*bx,0,T,'tile',-1),lambda:wy(bx[0]+.010,by0_,by1_,0,T,'tile',1),lambda:wyo(bx[1]-.010,by0_,by1_,0,T,'tile',-1,[(*(D1[0]-.07,D1[1]+.07),0,T)])):f()
B((bx[0],by0_,T),(bx[1],by0_+.014,T+.02),'white',bev=.003);B((bx[0],by1_-.014,T),(bx[1],by1_,T+.02),'white',bev=.003);B((bx[0],by0_,T),(bx[0]+.014,by1_,T+.02),'white',bev=.003)
# vaňa
def tub(a,b,m):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);A_,B_=Vector(a),Vector(b)
    for v in bm.verts:v.co=Vector([(A_[i]+B_[i])/2+v.co[i]*(B_[i]-A_[i]) for i in range(3)])
    top=[f for f in bm.faces if f.normal.z>.9][0];bmesh.ops.inset_individual(bm,faces=[top],thickness=.065)
    r=bmesh.ops.extrude_face_region(bm,geom=[top]);vs=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)];c=sum((v.co for v in vs),Vector())/len(vs)
    for v in vs:v.co=Vector((c.x+(v.co.x-c.x)*.80,c.y+(v.co.y-c.y)*.88,A_.z+.12))
    if top.is_valid:bmesh.ops.delete(bm,geom=[top],context='FACES_ONLY')
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.028,segments=4,affect='EDGES',profile=.5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new(m,bm);smooth(o,1.2);return fin(o,m,'H')
tub((-2.085,-4.315,0),(-1.36,-2.60,.54),'porc')
CY((-1.72,-4.30,.70),(-1.72,-4.20,.70),.022,'metal');CY((-1.72,-4.21,.70),(-1.72,-4.14,.66),.014,'metal');CY((-1.80,-4.31,.74),(-1.80,-4.25,.74),.018,'metal');CY((-1.64,-4.31,.74),(-1.64,-4.25,.74),.018,'metal');CY((-1.72,-4.30,1.75),(-1.72,-4.12,1.80),.011,'metal');LA([(0,0),(.05,0),(.045,.02),(.012,.035),(0,.035)],'metal',c=(-1.72,-4.10,1.765))
B((-1.28,-3.9,.0),(-.92,-3.0,.016),'towel',bev=.007) if 0 else B((-1.30,-3.55,.0),(-.95,-2.75,.016),'towel',bev=.007)
# toaleta
tx=-.62
B((tx-.19,-4.315,.40),(tx+.19,-4.155,.78),'porc',bev=.025,seg=4);B((tx-.20,-4.32,.775),(tx+.20,-4.145,.80),'porc',bev=.010,seg=3);CY((tx,-4.235,.80),(tx,-4.235,.812),.022,'metal')
E_=Matrix.Diagonal((1,1.28,1))
lathe([(0,0),(.105,0),(.11,.02),(.095,.12),(.12,.24),(.175,.34),(.183,.385),(.172,.392),(.150,.385),(.135,.33),(.07,.22),(0,.20)],'porc','H',(tx,-3.95,0),40,E_)
lathe([(.128,.0),(.186,.0),(.189,.012),(.182,.022),(.132,.022),(.126,.012),(.128,0)],'porc','H',(tx,-3.95,.393),40,E_)
o=lathe([(0,.0),(.184,.0),(.187,.010),(.178,.020),(0,.024)],'porc','H',(tx,-4.150,.60),40,Matrix.Rotation(math.radians(84),3,'X')@E_)
CY((tx+.36,-4.32,.72),(tx+.36,-4.24,.72),.008,'metal');CY((tx+.31,-4.24,.72),(tx+.43,-4.24,.72),.048,'paper',n=28)
# umývadlo a skrinka
vx0,vx1,vy=-.78,-.02,-2.36
B((vx0,vy+.015,.12),(vx1,by1_-.012,.575),'birch',bev=.006)
for a,b in((vx0+.008,-.404),(-.396,vx1-.008)):B((a,vy,.13),(b,vy+.017,.655),'white',bev=.005);CY(((a+b)/2-.05,vy-.018,.60),((a+b)/2+.05,vy-.018,.60),.005,'metal')
bm=bmesh.new();n=48;out=[];mid=[];inn=[];bot=[];low=[]
for k in range(n):
    a=2*math.pi*k/n;c_,s_=math.cos(a),math.sin(a);u=max(abs(c_)/.40,abs(s_)/.225);out.append((-.40+c_/u,-2.145+s_/u));mid.append((-.40+.235*c_,-2.165+.150*s_));inn.append((-.40+.20*c_,-2.165+.122*s_));bot.append((-.40+.10*c_,-2.165+.06*s_))
V_=[[bm.verts.new((x,y,z)) for x,y in L] for L,z in((out,.665),(out,.700),(mid,.704),(inn,.66),(bot,.585))]
for a,b in zip(V_,V_[1:]):
    for k in range(n):bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k]))
bm.faces.new(V_[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new('porc',bm);smooth(o,.75);fin(o,'porc','H');CY((-.40,-2.165,.586),(-.40,-2.165,.590),.022,'metal')
CY((-.40,-1.985,.70),(-.40,-1.985,.865),.016,'metal');CY((-.40,-1.985,.855),(-.40,-2.115,.848),.011,'metal');CY((-.40,-2.108,.852),(-.40,-2.108,.830),.012,'metal');B((-.408,-2.02,.868),(-.392,-1.95,.880),'metal',bev=.004)
LA([(0,0),(.032,0),(.035,.09),(.032,.09),(.029,.006),(0,.006)],'teal',c=(-.115,-2.03,.702));LA([(0,0),(.028,0),(.030,.01),(.030,.09),(.012,.105),(.010,.125),(0,.125)],'yellow',c=(-.70,-2.02,.702));CY((-.70,-2.02,.826),(-.70,-2.065,.830),.005,'white')
for a,b in(((-.83,-1.936,.96),(-.80,-1.915,1.72)),((0,-1.936,.96),(.03,-1.915,1.72)),((-.83,-1.936,.93),(.03,-1.915,.96)),((-.83,-1.936,1.72),(.03,-1.915,1.75))):B(a,b,'birch',bev=.004)
B((-.62,-1.985,1.83),(-.18,-1.92,1.88),'metal',bev=.006);CY((-.60,-1.99,1.84),(-.20,-1.99,1.84),.022,'lampshade')
CY((.600,-2.52,1.32),(.600,-2.06,1.32),.008,'metal') if 0 else None
CY((.56,-2.56,1.22),(.56,-2.08,1.22),.008,'metal')
for y in(-2.56,-2.08):CY((.56,y,1.22),(.625,y,1.22),.007,'metal')
B((.545,-2.50,.72),(.575,-2.14,1.232),'towel',bev=.012,seg=4)
LA([(0,0),(.15,0),(.18,.46),(.185,.47),(.17,.47),(.145,.02),(0,.02)],'balsa',c=(.38,-4.08,0),n=36);LA([(0,.36),(.10,.40),(.165,.37),(.165,.34),(0,.34)],'white',c=(.38,-4.08,0),n=20)
LA([(0,0),(.17,0),(.18,-.04),(.13,-.08),(0,-.09)],'lampshade',c=(-.75,-3.1,HH),n=40)
# ---- spálňa rodičov
ry0,ry1=-8.2,-4.45
hq(*bx,ry0,ry1,0,'floor');hq(*bx,ry0,ry1,HH,'ceil',False);wz=(-6.95,-5.65,.90,2.10)
wyo(bx[0],ry0,ry1,0,HH,'warm',1,[wz]);wx(ry0,*bx,0,HH,'warm',1);wx(ry1,*bx,0,HH,'warm',-1);wyo(bx[1],ry0,ry1,0,HH,'warm',-1,[(*D2,0,2.0)])
quad([(-3.4,-8.4,.0),(-3.4,-4.2,.0),(-3.4,-4.2,2.9),(-3.4,-8.4,2.9)],'outq','H',uv=((.1,0),(.9,0),(.9,1),(.1,1)))
for a,b in(((-2.30,wz[0],wz[2]-.03),(-2.04,wz[1],wz[2])),((-2.30,wz[0],wz[3]),(-2.1,wz[1],wz[3]+.02)),((-2.30,wz[0]-.02,wz[2]),(-2.1,wz[0],wz[3])),((-2.30,wz[1],wz[2]),(-2.1,wz[1]+.02,wz[3])),((-2.26,wz[0],wz[2]),(-2.21,wz[0]+.06,wz[3])),((-2.26,wz[1]-.06,wz[2]),(-2.21,wz[1],wz[3])),((-2.26,wz[0],wz[2]),(-2.21,wz[1],wz[2]+.06)),((-2.26,wz[0],wz[3]-.06),(-2.21,wz[1],wz[3])),((-2.26,-6.34,wz[2]),(-2.21,-6.26,wz[3]))):B(a,b,'white',bev=.004)
CY((-2.03,wz[0]-.25,2.24),(-2.03,wz[1]+.25,2.24),.010,'dark')
for a,b,sd in((wz[0]-.24,wz[0]+.05,1),(wz[1]-.05,wz[1]+.24,2)):
    bm=bmesh.new();nu,nv=64,24;g=[]
    for j in range(nv+1):
        t=j/nv;row=[]
        for i in range(nu+1):
            u=i/nu;ph=u*2*math.pi*6+sd;row.append(bm.verts.new((-2.03+(.024*(.6+.4*t))*math.sin(ph+.5*math.sin(t*3+u*5)),a+(b-a)*u+.012*math.sin(ph*2)*t,2.23-t*2.12)))
        g.append(row)
    for j in range(nv):
        for i in range(nu):bm.faces.new((g[j+1][i],g[j+1][i+1],g[j][i+1],g[j][i]))
    o=new('curtain',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'curtain','H')
bx0,bx1=-1.55,.05
B((bx0-.03,ry0+.005,0),(bx1+.03,ry0+.06,1.02),'walnut',bev=.014);B((bx0-.02,-6.16,.06),(bx1+.02,-6.12,.34),'walnut',bev=.008)
for x in(bx0-.02,bx1-.012):B((x,ry0+.06,.10),(x+.032,-6.14,.30),'walnut',bev=.006)
for x in bx0+.04,bx1-.09:
    for y in(-8.05,-6.25):B((x,y,0),(x+.05,y+.05,.12),'dark',bev=.004)
B((bx0+.02,ry0+.06,.24),(bx1-.02,-6.165,.46),'linen',bev=.04,seg=5)
from mathutils import noise as N
bm=bmesh.new();nx,ny=60,64;g=[]
for j in range(ny+1):
    row=[]
    for i in range(nx+1):
        u=i/nx;v=j/ny;x=bx0-.10+(bx1-bx0+.20)*u;y=-7.50+1.38*v;ex=min(1,max(0,(abs(u-.5)-.42)/.08));ey=min(1,max(0,(v-.93)/.07));z=.505+.030*N.noise(Vector((x*3.2,y*3.2,1)))+.014*N.noise(Vector((x*9,y*8,4)));z-=(.26*ex**1.5+.22*ey**1.5)
        if v<.10:z+=.022*math.sin(v/.10*math.pi)
        row.append(bm.verts.new((x-(.03*ex*(1 if u>.5 else -1)),y-.02*ey,z)))
    g.append(row)
for j in range(ny):
    for i in range(nx):bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
o=new('bedgrey',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'bedgrey','H')
for x0,m,dy,dz in((-1.50,'linen',0,0),(-.70,'linen',0,0),(-1.44,'bedgrey',.10,.10),(-.64,'bedgrey',.10,.10)):
    o=soft((x0,-8.10+dy,.455+dz),(x0+.70,-7.66+dy,.62+dz),m,16,3.2,0,.006,g='H')
for nx0 in(-2.05,.12):
    nx1=nx0+.44;y0,y1=-8.17,-7.77
    B((nx0,y0,.50),(nx1,y1+.01,.52),'walnut',bev=.005);B((nx0,y0,.10),(nx0+.018,y1,.50),'walnut');B((nx1-.018,y0,.10),(nx1,y1,.50),'walnut');B((nx0,y0,.10),(nx1,y0+.01,.50),'walnut');B((nx0,y0,.10),(nx1,y1,.12),'walnut');B((nx0+.018,y0,.315),(nx1-.018,y1-.01,.327),'walnut',bev=0)
    for a in(nx0+.03,nx1-.06):
        for b in(y0+.03,y1-.06):B((a,b,0),(a+.03,b+.03,.10),'dark',bev=.003)
    c=(nx0+.14,-8.03,.52);LA([(0,0),(.05,0),(.055,.02),(.03,.09),(.05,.15),(.012,.20),(0,.20)],'teal',c=c);LA([(.10,.18),(.065,.33),(.063,.33),(.098,.18)],'lampshade',c=c,n=40)
B((.33,-7.98,.52),(.50,-7.86,.548),'red',bev=.003);B((-1.80,-7.97,.52),(-1.66,-7.84,.545),'denim',bev=.003)
# skriňa
q0,q1,yb,yf,zt=-2.06,-.26,-4.462,-5.0,2.14
for a,b in(((q0,yf,0),(q0+.02,yb,zt)),((q1-.02,yf,0),(q1,yb,zt)),((q0,yf,zt-.02),(q1,yb,zt)),((q0,yf,0),(q1,yb,.07)),((q0,yb-.01,0),(q1,yb,zt)),((q0+.60,yf+.03,.07),(q0+.618,yb,zt)),((q1-.618,yf+.03,.07),(q1-.60,yb,zt)),((q0,yf+.03,1.78),(q1,yb,1.80)),((q0,yf+.03,.42),(q0+.6,yb,.44))):B(a,b,'walnut',bev=.003)
for z in(.42,.76,1.10,1.44):B((q1-.60,yf+.03,z),(q1,yb,z+.018),'walnut',bev=.003)
for x0,x1 in((q0+.02,q0+.60),(q0+.618,q1-.618)):CY((x0,-4.73,1.70),(x1,-4.73,1.70),.010,'metal')
def garm(x,m,L,rr=R):
    bm=bmesh.new();ro=[];top=1.68
    for z,wy_,tx in((top,.035,.010),(top-.015,.10,.016),(top-.05,.19,.022),(top-.13,.205,.024),(top-.35,.185,.026),(top-L,.20,.030)):
        ro.append([bm.verts.new((x+tx*math.copysign(abs(math.cos(a))**.6,math.cos(a))+.007*math.sin(a*3+z*20+x*30),-4.73+wy_*math.sin(a),z)) for a in [k*2*math.pi/20 for k in range(20)]])
    for u,v in zip(ro,ro[1:]):
        for k in range(20):bm.faces.new((v[k],v[(k+1)%20],u[(k+1)%20],u[k]))
    bm.faces.new(ro[0]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,m,'H')
mt('suit',s('2c3442'),.85);mt('bluesh',s('a9bfd6'),.9);mt('rose',s('b77a7a'),.9)
for i,m in enumerate(('suit','bluesh','paper','suit','bluesh','denim')):garm(q0+.09+i*.088,m,.78 if m!='suit' else .92)
for i,m in enumerate(('rose','red','paper','teal','rose','yellow')):garm(q0+.70+i*.086,m,(1.15,1.0,.9,1.2,.95,.8)[i])
cols=['towel','linen','bedgrey','rose','bluesh','paper','denim','teal']
for i,z in enumerate((.438,.778,1.118,1.458)):
    for k in range(3):B((q1-.55,-4.90,z+k*.055),(q1-.10,-4.52,z+.05+k*.055),cols[(i*3+k)%8],bev=.02,seg=4)
for k in range(3):B((q0+.08+k*.17,-4.93,.44),(q0+.20+k*.17,-4.60,.55),('dark','walnut','red')[k],bev=.035,seg=4)
B((q0+.75,-4.92,1.80),(q0+1.15,-4.55,2.03),'card',bev=.006);B((q0+.10,-4.92,1.80),(q0+.5,-4.55,1.98),'denim',bev=.04,seg=4)
lathe([(.0,.010),(.80,.010),(.808,.006),(.808,0)],'carpet','H',(-1.0,-5.55,0),80,Matrix.Diagonal((1.05,.42,1)))
quad([(-1.15,ry0+.006,1.30),(-.35,ry0+.006,1.30),(-.35,ry0+.006,1.80),(-1.15,ry0+.006,1.80)][::1][1::-1]+[(-1.15,ry0+.006,1.80),(-.35,ry0+.006,1.80)],'pict','H',uv=((1,.0),(0,0),(0,1),(1,1)))
for a,b in(((-1.17,1.28),(-1.15,1.82)),((-.35,1.28),(-.33,1.82)),((-1.15,1.28),(-.35,1.30)),((-1.15,1.80),(-.35,1.82))):B((a[0],ry0,a[1]),(b[0],ry0+.02,b[1]),'walnut',bev=.002)
LA([(0,0),(.22,0),(.23,-.06),(.17,-.12),(0,-.14)],'lampshade',c=(-.75,-6.3,HH),n=48)
for a,b in((ry0,D2[0]-.07),(D2[1]+.07,ry1)):B((bx[1]-.014,a,0),(bx[1],b,.08),'white',bev=.005)
B((bx[0],ry0,0),(bx[0]+.014,ry1,.08),'white',bev=.005);B((bx[0],ry0,0),(bx[1],ry0+.014,.08),'white',bev=.005)
# ---- pohyblivé diely (počiatok v pánte)
G2=lambda g:(lambda a,b,m,**k:box(a,b,m,g,**k))
b_=G2('leaf');b_((0,-.02,0),(.78,.02,2.0),'white',bev=.004)
for z0,z1 in((.18,.85),(1.0,1.85)):b_((.12,-.028,z0),(.66,.028,z1),'white',bev=.008)
for sg in(1,-1):cyl((.70,0,1.0),(.70,sg*.07,1.0),.011,'metal','leaf');cyl((.705,sg*.065,1.0),(.59,sg*.065,1.0),.009,'metal','leaf');b_((.675,min(sg*.018,sg*.026),.90),(.725,max(sg*.018,sg*.026),1.08),'metal',bev=.003)
b_=G2('wleaf');b_((0,-.020,.075),(.598,0,2.125),'walnut',bev=.004);cyl((.555,-.045,1.0),(.555,-.045,1.22),.006,'metal','wleaf');cyl((.555,-.045,1.02),(.555,-.015,1.02),.005,'metal','wleaf');cyl((.555,-.045,1.20),(.555,-.015,1.20),.005,'metal','wleaf')
b_=G2('drawer');b_((-.20,0,.335),(.20,.018,.492),'walnut',bev=.004);cyl((-.05,.034,.415),(.05,.034,.415),.006,'metal','drawer');cyl((-.045,.034,.415),(-.045,.012,.415),.004,'metal','drawer');cyl((.045,.034,.415),(.045,.012,.415),.004,'metal','drawer')
b_((-.19,-.34,.34),(.19,0,.350),'birch',bev=0);b_((-.195,-.34,.34),(-.183,0,.455),'birch',bev=.001);b_((.183,-.34,.34),(.195,0,.455),'birch',bev=.001);b_((-.19,-.345,.34),(.19,-.333,.455),'birch',bev=.001)
b_=G2('brush');cyl((0,0,0),(0,0,.15),.0042,'red','brush',n=10);b_((-.005,-.004,.145),(.005,.004,.185),'red',bev=.002);b_((-.0045,-.016,.150),(.0045,-.003,.182),'white',bev=.001)
b_=G2('comb');b_((-.085,-.003,.014),(.085,.003,.032),'dark',bev=.002)
for i in range(26):b_((-.082+i*.0064,-.0012,-.012),(-.079+i*.0064,.0012,.016),'dark',bev=0)
exec(open('/home/claude/g/home2.py').read())
GR={}
for o in OB:GR.setdefault(o['g'],[]).append(o)
for g,os_ in GR.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0];bpy.ops.object.join();bpy.context.object.name={'H':'house','U':'up2','D':'down','E':'gard','S':'strt','L':'lab','K':'shed'}.get(g,g)
k=src.index("def lm(n,ang,mar):");exec(src[k:src.index("lm('shell'",k)])
for _g in GR:
    for _o in list(bpy.data.objects):
        if _o.name.split('.')[0]==_g and _o.get('g')==_g and _o.name!=_g:
            if _g in bpy.data.objects:bpy.data.objects[_g].name='zz'
            _o.name=_g
print('OBJ',[o.name for o in bpy.data.objects])
for _n in('house','up2','down','gard','strt','lab','shed'):lm(_n,1.15,.0010)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/home.blend')
