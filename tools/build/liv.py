# nová obývačka: objekt 'liv' (vlastná svetelná mapa) – modely Poly Haven CC0 + vlastné
import sys
src=open('/home/claude/g/room.py').read();exec(src.split("# --- shell")[0]);a=src.index("def soft(a,b");exec(src[a:src.index("box((bx0+.03,by0+.005,.17)",a)]);OB.clear()
h=open('/home/claude/g/home.py').read();a=h.index("GG='H';ZO=0.");exec(h[h.index("mt('tile'"):h.index("GG='H'")]);exec(h[a:h.index("hx0,hx1,hy1")])
h=open('/home/claude/g/home2.py').read();exec(h[h.index('R=random.Random(12)'):h.index('# ---------------- PRACOVŇA')])
X='lv_'
for n,t,nr,rt,sc,r in(('floor',1,1,1,(2.6,2.6),.5),('wal',1,1,1,(1.1,1.1),.5),('plas',1,1,0,(2.3,2.3),.93),('ceil',1,'plas',0,(2.6,2.6),.95),('wpp',1,1,1,(.54,.54),.7),('curt',1,'lin',0,(.5,.5),.95),('plaid',1,1,0,(.42,.42),.97),('news',1,0,0,1,.85),('rug',1,1,0,1,1.)):
    mt(X+n,tex=f'lv_{n}.jpg',nrm=f'lv_{n if nr==1 else nr}_n.jpg' if nr else None,rt=f'lv_{n}_r.jpg' if rt else None,r=r,scale=sc,dbl=n in('curt','plaid'),ns=.6 if n in('plas','ceil') else 1)
mt('lv_trim',s('d9d2c0'),.42);mt('lv_brs',s('8a6a34'),.34,metal=1);mt('lv_blk',s('17181a'),.5);mt('lv_wht',s('dcd8cc'),.4);mt('lv_btl',s('3a2410'),.08);mt('lv_lbl',s('b9a26a'),.8);mt('lv_twig',s('4a3626'),.85);mt('lv_grey',s('6e6a62'),.6)
GG='L';ZO=-2.52;H2=2.45;yn,ys=-11.12,-17.0;LX=(-4.6,2.05);AR=(-12.85,-11.95);KD=(-15.2,-14.42);LWN=(-3.7,-.5,.35,2.12);BS=(-1.44,-.66)
EXT=[]
def imp(n,loc,yaw=0,sc=(1,1,1),dec=1.,ren=None,drop=(),keep=None): # model z balíka
    old=set(bpy.data.objects);om=set(bpy.data.materials);bpy.ops.import_scene.gltf(filepath=f'/tmp/npx/gd/{n}.glb');nw=[o for o in bpy.data.objects if o not in old]
    M=Matrix.Translation(zz(loc))@Matrix.Rotation(yaw,4,'Z')@Matrix.Diagonal((*sc,1))
    for o in nw:
        if o.type!='MESH':continue
        if keep and not keep(o):bpy.data.objects.remove(o);continue
        me=o.data.copy();w=o.matrix_world.copy();o.data=me;o.parent=None;o.matrix_world=Matrix();me.transform(M@w)
        mm=[m.name.split('.0')[0] if m else '' for m in me.materials]
        if any(any(k in q for k in drop) for q in mm):bpy.data.objects.remove(o);continue
        if dec<1:
            bpy.context.view_layer.objects.active=o;d=o.modifiers.new('d','DECIMATE');d.ratio=dec;d.use_collapse_triangulate=True;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.modifier_apply(modifier='d');bpy.ops.mesh.customdata_custom_splitnormals_clear();bpy.ops.object.shade_auto_smooth(angle=.7) if 0 else bpy.ops.object.shade_smooth_by_angle(angle=.75);me=o.data
        while len(me.uv_layers)>1:me.uv_layers.remove(me.uv_layers[-1])
        me.uv_layers[0].name='UVMap'
        for i,q in enumerate(mm):
            k=q if q.startswith('q_') else 'q_'+re.sub('[^a-z0-9]','',(ren or {}).get(q,q).lower())
            if (ren or {}).get(q,'').startswith('='):me.materials[i]=MAT[ren[q][1:]][0];continue
            if k not in bpy.data.materials:
                m=me.materials[i];m.name=k;m.name=k
            me.materials[i]=bpy.data.materials[k]
        o['g']=GG;OB.append(o);EXT.append(o)
    for o in list(bpy.data.objects):
        if o not in old and o.type!='MESH':bpy.data.objects.remove(o)
import re
def quadu(p,m,uv):return quad([zz(q) for q in p],m,GG,uv=uv)
# ---- obal
hq(*LX,ys,yn,0,'lv_floor');hq(*LX,ys,yn,H2,'lv_ceil',False)
wxo(yn,*LX,0,H2,'lv_plas',-1,[(.75,2.05,0,2.07),(*BS,0,2.0)]);wyo(LX[1],ys,yn,0,H2,'lv_plas',-1,[(*AR,0,2.07),(*KD,0,2.0)]);wxo(ys,*LX,0,H2,'lv_plas',1,[LWN]);winy(ys,-1,*LWN,mull=(.333,.667))
wy(LX[0],ys,yn,0,H2,'lv_wpp',1)
hq(.75,2.05,yn,-11.0,2.07,'lv_trim',False);wy(.75,yn,-11.0,0,2.07,'lv_plas',1);wy(2.05,yn,-11.0,0,2.07,'lv_plas',-1);hq(.75,2.05,yn,-10.97,.001,'lv_floor')
hq(2.05,2.17,*AR,2.07,'lv_trim',False);wx(AR[0],2.05,2.17,0,2.07,'lv_plas',1);wx(AR[1],2.05,2.17,0,2.07,'lv_plas',-1);hq(2.05,2.17,*AR,.002,'lv_wal')
wx(KD[0],2.05,2.17,0,2.0,'lv_trim',1);wx(KD[1],2.05,2.17,0,2.0,'lv_trim',-1);hq(2.05,2.17,*KD,2.0,'lv_trim',False);hq(2.05,2.17,*KD,.002,'lv_wal');frame_yy=None
def cas(ax,p,d,h,sg,m='lv_wal',w=.095): # profilovaná zárubňa
    a,b=d
    for t0,t1,o0,o1 in((0,w,0,.018),(w*.72,w,.018,.030),(0,.014,.018,.024)):
        for lo,hi in(((a-t1,0),(a-t0,h+t0)),((b+t0,0),(b+t1,h+t0)),((a-t1,h+t0),(b+t1,h+t1))):
            q=sorted((p+sg*o0,p+sg*o1));B(*(((lo[0],q[0],lo[1]),(hi[0],q[1],hi[1])) if ax=='x' else((q[0],lo[0],lo[1]),(q[1],hi[0],hi[1]))),m,bev=.004)
cas('y',2.05,KD,2.0,-1);cas('y',2.05,AR,2.07,-1);cas('x',yn,BS,2.0,-1);cas('x',yn,(.75,2.05-.0),2.07,-1) if 0 else [B((.66,yn-.018-o,0),(.75,yn-o,2.16),'lv_wal',bev=.004) for o in(0,)]+[B((.66,yn-.018,2.07),(2.05,yn,2.16),'lv_wal',bev=.004)]
def runx(y,sg,x0,x1,prof,m): # lišta pozdĺž x; prof [(od steny, z)]
    for (a,z0),(b,z1) in zip(prof,prof[1:]):
        p=[(x0,y+sg*a,z0),(x1,y+sg*a,z0),(x1,y+sg*b,z1),(x0,y+sg*b,z1)];P(p if sg<0 else p[::-1],m)
def runy(x,sg,y0,y1,prof,m):
    for (a,z0),(b,z1) in zip(prof,prof[1:]):
        p=[(x+sg*a,y0,z0),(x+sg*a,y1,z0),(x+sg*b,y1,z1),(x+sg*b,y0,z1)];P(p if sg>0 else p[::-1],m)
SK=[(.018,0),(.018,.105),(.013,.118),(.013,.126),(.006,.14),(0,.142)];Q=lambda n:n
QR=[(.034,0),(.032,.010),(.026,.016),(.018,.018)]
CR=[(0,H2-.105),(.008,H2-.105),(.010,H2-.092),(.022,H2-.078),(.040,H2-.052),(.066,H2-.030),(.074,H2-.024),(.074,H2-.012),(.088,H2-.010),(.090,H2)]
for pr,m in((SK,'lv_wal'),(QR,'lv_wal')):
    runy(-4.6,1,ys,yn,pr,m);runx(ys,1,-4.6,2.05,pr,m);runx(yn,-1,-4.6,BS[0]-.095,pr,m);runx(yn,-1,BS[1]+.095,.66,pr,m);runy(2.05,-1,ys,KD[0]-.095,pr,m);runy(2.05,-1,KD[1]+.095,AR[0]-.095,pr,m);runy(2.05,-1,AR[1]+.095,yn,pr,m)
runy(-4.6,1,ys,yn,CR,'lv_trim');runx(ys,1,-4.6,2.05,CR,'lv_trim');runx(yn,-1,-4.6,2.05,CR,'lv_trim');runy(2.05,-1,ys,yn,CR,'lv_trim')
for x in(-3.45,-1.0,1.35):B((x-.075,ys,H2-.115),(x+.075,yn,H2+.01),'lv_wal',bev=.010,seg=2)
# okno: rámik na stene, parapet
for a,b in(((LWN[0]-.08,ys,LWN[2]-.09),(LWN[1]+.08,ys+.02,LWN[2]-.03)),((LWN[0]-.08,ys,LWN[3]),(LWN[1]+.08,ys+.022,LWN[3]+.08)),((LWN[0]-.08,ys,LWN[2]),(LWN[0],ys+.022,LWN[3])),((LWN[1],ys,LWN[2]),(LWN[1]+.08,ys+.022,LWN[3]))):B(a,b,'lv_trim',bev=.005)
for i in range(3): # kľučky okna
    x=-3.66+1.066*i+.98;B((x-.012,ys-.055,1.14),(x+.012,ys-.045,1.22),'lv_brs',bev=.003);B((x-.007,ys-.045,1.17),(x+.007,ys-.03,1.28),'lv_brs',bev=.003)
# závesy
def curtain(a,b,sd,y=ys+.115,z1=2.30,L=2.27):
    bm=bmesh.new();nu,nv=150,34;g=[];rr=random.Random(sd);ph0=rr.random()*6;cx=(a+b)/2
    for j in range(nv+1):
        t=j/nv;row=[];gat=1-.10*math.sin(min(1,t*1.15)*math.pi)
        for i in range(nu+1):
            u=i/nu;ph=u*2*math.pi*8.5+ph0;am=.030*(.45+.75*t)*(1+.35*math.sin(u*9+sd))
            row.append(bm.verts.new((cx+(a+(b-a)*u-cx)*gat+.014*math.sin(ph*2+t)*t,y+am*math.sin(ph+.55*math.sin(t*3+u*5))+.006*math.sin(ph*3+t*7),ZO+z1-t*L+.006*math.sin(ph)*t)))
        g.append(row)
    for j in range(nv):
        for i in range(nu):bm.faces.new((g[j+1][i],g[j+1][i+1],g[j][i+1],g[j][i]))
    o=new('lv_curt',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));me=o.data;l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            vi=me.loops[li].vertex_index;l.data[li].uv=((vi%(nu+1))/nu*2.0+sd*.37,-(vi//(nu+1))/nv*4.5)
    fin(o,'lv_curt',GG,None)
    for i in range(9):x=a+(b-a)*(i+.5)/9;lathe([(.017,-.003),(.022,-.003),(.022,.003),(.017,.003),(.017,-.003)],'lv_blk',GG,zz((x,y,z1+.018)),14,Matrix.Rotation(1.5708,3,'Y'))
curtain(-4.10,-3.58,1);curtain(-.62,-.10,2)
CY((-4.22,ys+.115,2.318),(.02,ys+.115,2.318),.013,'lv_blk',n=14)
for x in(-4.24,.04):SP_((x,ys+.115,2.318),.028,'lv_blk')
for x in(-4.15,-2.1,-.05):CY((x,ys,2.318),(x,ys+.115,2.318),.008,'lv_blk',n=8);LA([(0,0),(.022,0),(.022,.006),(0,.008)],'lv_blk',c=(x,ys,2.318),n=14,M=Matrix.Rotation(-1.5708,3,'X'))
# ---- TV stena
imp('cabinet.wood-modern',(-4.355,-14.0,0),math.pi/2,(1.08,.88,.86))
B((-4.592,-14.76,.80),(-4.545,-13.24,1.67),'lv_blk',bev=.008);B((-4.547,-14.745,.815),(-4.5445,-13.255,1.655),'screen',bev=0);CY((-4.585,-14.0,.80),(-4.585,-14.02,.58),.006,'lv_blk',n=8);CY((-4.585,-13.94,.80),(-4.585,-13.90,.58),.005,'lv_blk',n=8)
zc=.585;B((-4.46,-14.42,zc),(-4.35,-13.58,zc+.062),'lv_blk',bev=.014,seg=3);B((-4.50,-15.12,zc),(-4.20,-14.72,zc+.055),'lv_blk',bev=.005);[CY((-4.198,-15.05+i*.05,zc+.027),(-4.190,-15.05+i*.05,zc+.027),.008,'lv_grey',n=12) for i in range(3)]
imp('plant.table',(-4.36,-12.95,zc),.6,(1.35,1.35,1.35));imp('decor.vase-brass',(-4.40,-15.19 if 0 else -13.18,zc),0,(.55,.55,.55))
# ---- pohovka + deka
SX=(-1.76,-.80);SY=(-15.15,-12.75)
imp('sofa.three-seat',(-1.285,-13.95,0),math.pi/2,(.875,1.0,.90))
# ---- koberec
rz=.014;y0,y1,x0,x1=-15.42,-12.48,-3.62,-1.48
bm=bmesh.new();nu,nv=26,36;g=[[bm.verts.new((x0+(x1-x0)*i/nu,y0+(y1-y0)*j/nv,ZO+rz+(.0035*math.sin(i*.9+j*.33)*math.sin(j*.7) if 0<i<nu and 0<j<nv else 0))) for i in range(nu+1)] for j in range(nv+1)]
for j in range(nv):
    for i in range(nu):bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
o=new('lv_rug',bm);me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));l=me.uv_layers.new(name='UVMap')
for p in me.polygons:
    for li in p.loop_indices:vi=me.loops[li].vertex_index;l.data[li].uv=((vi%(nu+1))/nu,(vi//(nu+1))/nv)
fin(o,'lv_rug',GG,None)
for a,b in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):quadu(((a[0],a[1],0),(b[0],b[1],0),(b[0],b[1],rz),(a[0],a[1],rz)),'lv_rug',((0,.004),(1,.004),(1,.009),(0,.009)))
for ye,sg in((y0,-1),(y1,1)): # strapce
    bm=bmesh.new();n=150
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n;d=R.uniform(-.012,.012);L=R.uniform(.045,.065);v=[bm.verts.new((x-.0045,ye,ZO+rz*.8)),bm.verts.new((x+.0045,ye,ZO+rz*.8)),bm.verts.new((x+d+.006,ye+sg*L,ZO+.003)),bm.verts.new((x+d-.006,ye+sg*L,ZO+.003))];bm.faces.new(v if sg<0 else v[::-1])
    o=new('lv_curt',bm)
    if o.data.polygons[0].normal.z<0:o.data.flip_normals()
    fin(o,'lv_curt',GG)
# ---- stolík + veci
imp('table.coffee-rect',(-2.65,-13.95,rz),0,(1,1,1));tz=.39+rz
def sheet(cx,cy,z,w,h,yaw,m,uv=((0,0),(1,0),(1,1),(0,1)),cu=.004):
    c,s_=math.cos(yaw),math.sin(yaw);bm=bmesh.new();n=8;g=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n-.5,j/n-.5;g.append(bm.verts.new((cx+c*u*w-s_*v*h,cy+s_*u*w+c*v*h,ZO+z+.002+cu*(math.sin(u*7+v*3)+1)*abs(u)*2)))
    for j in range(n):
        for i in range(n):bm.faces.new((g[j*(n+1)+i],g[j*(n+1)+i+1],g[(j+1)*(n+1)+i+1],g[(j+1)*(n+1)+i]))
    o=new(m,bm);me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:
            vi=me.loops[li].vertex_index;a,b=(vi%(n+1))/n,(vi//(n+1))/n;l.data[li].uv=(uv[0][0]+(uv[2][0]-uv[0][0])*a,uv[0][1]+(uv[2][1]-uv[0][1])*b)
    return fin(o,m,GG,None)
sheet(-2.66,-14.30,tz,.29,.39,-1.35,'lv_news');sheet(-2.64,-14.31,tz+.003,.29,.20,-1.28,'lv_news',((0,.5),(1,.5),(1,1),(0,1)))
def mug(c,m):
    LA([(0,0),(.036,0),(.040,.006),(.041,.088),(.039,.092),(.036,.088),(.034,.012),(0,.010)],m,c=c,n=36);x,y,z=c;lathe([(.0045*math.cos(q)+.024,.0065*math.sin(q)) for q in[k*.7854 for k in range(9)]],m,GG,zz((x+.045,y,z+.048)),20,Matrix.Rotation(1.5708,3,'X'));LA([(0,.074),(.0355,.074)],'lv_btl',c=c,n=24)
mug((-2.52,-13.62,tz),'red')
def bottle(c,lay=None):
    pr=[(0,0),(.029,0),(.031,.005),(.031,.125),(.027,.150),(.0145,.178),(.0125,.222),(.0145,.224),(.0145,.232),(.010,.232),(0,.20)];M=lay;LA(pr,'lv_btl',c=c,n=28,M=M);LA([(.0315,.045),(.0315,.110)],'lv_lbl',c=c,n=28,M=M)
bottle((-2.80,-13.52,tz));bottle((-2.88,-13.60,tz))
LA([(0,0),(.055,0),(.060,.006),(.062,.030),(.058,.032),(.052,.012),(0,.010)],'lv_grey',c=(-2.80,-13.85,tz),n=30)
imp('decor.books',(-2.50,-14.02,tz),.35,(1,1,1),.12,keep=lambda o:False) if 0 else None
# ---- kreslo, stolček, lampa
imp('chair.arm-classic',(-3.12,-16.10,0),.42,(.92,.92,.92));imp('table.side-low',(-2.28,-16.52,0),0,(.80,.80,.90))
bottle((-2.36,-16.48,.497));bottle((-2.20,-16.60,.497));LA([(0,0),(.030,0),(.034,.004),(.036,.085),(.034,.085),(.031,.008),(0,.006)],'lv_wht',c=(-2.20,-16.44,.497),n=28)
lx,ly=-1.15,-15.62
LA([(0,0),(.150,0),(.152,.012),(.140,.022),(.060,.032),(.022,.050),(.014,.075),(.012,.30),(.020,.32),(.022,.335),(.012,.35),(.011,1.30),(.018,1.31),(.018,1.33),(0,1.34)],'lv_brs',c=(lx,ly,0),n=32)
LA([(.205,1.30),(.202,1.31),(.128,1.585),(.125,1.592)],'lampshade',c=(lx,ly,0),n=48);LA([(.123,1.590),(.200,1.302)],'lampshade',c=(lx,ly,0),n=48)
for z,r_ in((1.302,.206),(1.590,.127)):lathe([(r_-.004,-.004),(r_+.003,-.004),(r_+.003,.004),(r_-.004,.004),(r_-.004,-.004)],'lv_brs',GG,zz((lx,ly,z)),48)
CY((lx+.05,ly,1.30),(lx+.05,ly,1.16),.0016,'lv_brs',n=5);SP_((lx+.05,ly,1.155),.008,'lv_brs')
for i in range(14): # kábel lampy
    f=lambda t:(lx+.10+.30*math.sin(t*2.2)*t,ly-.12-1.22*t,.006);CY(f(i/14),f((i+1)/14),.0035,'lv_blk',n=6)
# ---- knižnica
bx0,bx1,by0,by1,bh=-3.9,-1.7,yn-.30,yn-.004,2.02
for x in(bx0,(bx0+bx1)/2-.012,bx1-.026):B((x,by0,0),(x+.026,by1,bh),'lv_wal',bev=.003)
quadu(((bx0,by1-.004,0),(bx1,by1-.004,0),(bx1,by1-.004,bh),(bx0,by1-.004,bh)),'lv_wal',((0,0),(2,0),(2,1.8),(0,1.8)))
SZ=[.10+i*.375 for i in range(6)]
for z in SZ:B((bx0,by0+.004,z-.024),(bx1,by1,z),'lv_wal',bev=.002)
B((bx0-.02,by0-.022,bh-.045),(bx1+.02,by1,bh),'lv_wal',bev=.008,seg=3);B((bx0-.012,by0-.012,0),(bx1+.012,by1,.085),'lv_wal',bev=.006)
MC=['q_bk1','q_bk2','q_bk3','q_bk4','q_bk5','q_bk6']
for n,c in zip(MC,('4a1f1c','25364a','3d4a34','8a6a38','2a2624','b9a988')):mt(n,s(c),.62)
def book(x,y0,z,t,h,d,m,lean=0): # chrbát so zaoblením + papier
    M=Matrix.Rotation(lean,3,'Y');pv=zz((x if lean<=0 else x+t,y0,z));kw=dict(rot=M,piv=pv) if lean else {}
    box(zz((x,y0+.004,z)),zz((x+.0025,y0+d,z+h)),m,GG,bev=.0008,seg=1,**kw);box(zz((x+t-.0025,y0+.004,z)),zz((x+t,y0+d,z+h)),m,GG,bev=.0008,seg=1,**kw);box(zz((x,y0,z)),zz((x+t,y0+.012,z+h)),m,GG,bev=min(.005,t*.3),seg=2,**kw);box(zz((x+.002,y0+.008,z+.003)),zz((x+t-.002,y0+d-.004,z+h-.004)),'paper',GG,bev=0,**kw)
    if t>.024 and R.random()<.7:
        for q in(.18,.80):box(zz((x+.001,y0-.0006,z+h*q)),zz((x+t-.001,y0+.002,z+h*q+.004)),'lv_brs',GG,bev=0,**kw)
def row(x0,x1,z,hm=.30,fill=1.):
    c=x0
    while c<x1-.05:
        if R.random()<.05 or c>x0+(x1-x0)*fill:
            if R.random()<.5:t=R.uniform(.02,.035);book(c+.045,by0+.03,z,t,R.uniform(.2,.25),.17,R.choice(MC),-.18) if c+.14<x1 else 0
            c+=.16
            if c>x0+(x1-x0)*fill:break
            continue
        k=R.randint(1,4);m=R.choice(MC);h=R.uniform(.66,.98)*hm;t=R.uniform(.018,.044);d=R.uniform(.15,.21)
        for _ in range(k):
            if c+t>x1-.004:break
            book(c,by0+R.uniform(.018,.034),z,t,h*(1 if k>1 else R.uniform(.96,1.02)),d,m);c+=t+.0012
m_=(bx0+bx1)/2
def enc(x,z,sx=1.0,dec=.16):imp('decor.books',(x,by0+.115,z),math.pi,(sx,1.05,1.12),dec)
row(bx0+.03,m_-.02,SZ[0],.31);enc(m_+.33,SZ[0]);row(m_+.66,bx1-.03,SZ[0],.31)
enc(bx0+.33,SZ[1]);row(bx0+.66,m_-.02,SZ[1],.30);row(m_+.02,bx1-.03,SZ[1],.31,.72)
row(bx0+.03,m_-.42,SZ[2],.30);imp('decor.vase-tall',(m_-.20,by0+.15,SZ[2]),.3,(.72,.72,.72),.5);enc(m_+.33,SZ[2]);row(m_+.66,bx1-.03,SZ[2],.29)
row(bx0+.03,bx0+.55,SZ[3],.31);B((bx0+.62,by0+.05,SZ[3]),(bx0+.95,by1-.03,SZ[3]+.17),'card',bev=.004);B((bx0+.61,by0+.045,SZ[3]+.15),(bx0+.96,by1-.025,SZ[3]+.185),'card',bev=.003);row(m_+.02,bx1-.03,SZ[3],.30)
row(bx0+.03,m_-.3,SZ[4],.29,.9);imp('decor.vase-ceramic',(m_+.18,by0+.15,SZ[4]),0,(.72,.72,.72),.5);row(m_+.42,bx1-.03,SZ[4],.28,.8)
for i in range(4):B((bx0+.10+.01*i,by0+.03,bh+i*.034),(bx0+.38-.012*i,by0+.24,bh+.031+i*.034),MC[(i*2+1)%6],bev=.004)
B((bx1-.60,by0+.02,bh),(bx1-.15,by1-.02,bh+.24),'card',bev=.004)
# ---- jedálenský stôl
tx0,tx1,ty0,ty1=-.35,1.25,-16.62,-15.72
B((tx0,ty0,.715),(tx1,ty1,.752),'lv_wal',bev=.010,seg=3)
for a,b in(((tx0+.07,ty0+.07,.63),(tx1-.07,ty0+.092,.716)),((tx0+.07,ty1-.092,.63),(tx1-.07,ty1-.07,.716)),((tx0+.07,ty0+.07,.63),(tx0+.092,ty1-.07,.716)),((tx1-.092,ty0+.07,.63),(tx1-.07,ty1-.07,.716))):B(a,b,'lv_wal',bev=.003)
for x in(tx0+.085,tx1-.085):
    for y in(ty0+.085,ty1-.085):LA([(0,0),(.015,0),(.017,.03),(.022,.10),(.032,.46),(.036,.52),(.028,.545),(.036,.56),(.036,.60),(.030,.61),(.034,.715)],'lv_wal',c=(x,y,0),n=20)
# behúň
bm=bmesh.new();nu,nv=8,44;W_=.17;g=[]
for j in range(nv+1):
    t=j/nv*(ty1-ty0+.44)-.22;row_=[]
    for i in range(nu+1):
        x=.45+(i/nu-.5)*2*W_
        if t<0:y,z=ty0-.004-.012*math.sin(i*1.1)*min(1,-t*6),.752+t
        elif t>ty1-ty0:y,z=ty1+.004+.012*math.sin(i*1.3+1)*min(1,(t-ty1+ty0)*6),.752-(t-ty1+ty0)
        else:y,z=ty0+t,.7545
        row_.append(bm.verts.new((x,y,ZO+z)))
    g.append(row_)
for j in range(nv):
    for i in range(nu):bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
o=new('lv_plaid',bm);me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));l=me.uv_layers.new(name='UVMap')
for p in me.polygons:
    for li in p.loop_indices:vi=me.loops[li].vertex_index;l.data[li].uv=((vi%(nu+1))/nu*.8,(vi//(nu+1))/nv*3.2)
fin(o,'lv_plaid',GG,None)
imp('decor.vase-ceramic',(.45,-16.17,.755),0,(.66,.66,.66),.6)
def twig(p,d,L,r,dep):
    q=p
    for i in range(4):
        d=(d+Vector((R.uniform(-.22,.22),R.uniform(-.22,.22),R.uniform(-.05,.12)))).normalized();e=q+d*L/4;cyl(q,e,r*(1-i*.15),'lv_twig',GG,n=6)
        if dep and i>0:twig(e,(d+Vector((R.uniform(-.9,.9),R.uniform(-.9,.9),.1))).normalized(),L*.45,r*.6,dep-1)
        q=e
    lathe([(0,-.004),(.006,.004),(.0045,.012),(0,.017)],'lv_curt',GG,q,6,Vector((0,0,1)).rotation_difference(d).to_matrix())
for i in range(6):a=i*1.05;twig(Vector(zz((.45,-16.17,1.01))),Vector((.34*math.cos(a),.34*math.sin(a),1)).normalized(),R.uniform(.34,.50),.0032,1)
LA([(0,0),(.055,0),(.065,.008),(.12,.045),(.135,.062),(.131,.064),(.115,.050),(.055,.016),(0,.014)],'lv_wal',c=(.95,-16.12,.752),n=40)
for i,(a,b,m) in enumerate(((0,0,'red'),(.055,.02,'yellow'),(-.05,.03,'red'),(.0,-.055,'leaf'),(.01,.05,'red'))):x,y=.95+a,-16.12+b;LA([(0,.006),(.012,.002),(.028,.012),(.036,.034),(.033,.052),(.018,.064),(.004,.060),(0,.056)],m,c=(x,y,.768+(.028 if i==4 else 0)),n=22);CY((x,y,.826+(.028 if i==4 else 0)),(x+.004,y,.844+(.028 if i==4 else 0)),.0016,'lv_twig',n=5)
imp('chair.dining',(.06,-15.56,0),math.pi+.12,(.98,.90,.98),.42);imp('chair.dining',(.88,-15.44,0),math.pi-.20,(.98,.90,.98),.42);imp('chair.dining',(.05,-16.70,0),.04,(.98,.90,.98),.42);imp('chair.dining',(.86,-16.70,0),-.05,(.98,.90,.98),.42)
# ---- rastliny
imp('plant.floor-tall',(-4.16,-16.52,0),.8,(1.02,1.02,1.12));imp('plant.floor-02',(1.62,-16.55,0),2.2,(.95,.95,1.0))
# ---- obrazy, vypínače, zásuvky
def pframe(ax,p,c,z,w,h,sg,uv,m='pict',fm='lv_wal',t=.034):
    if ax=='x':q=[(c+w/2*sg,p+.010*sg,z-h/2),(c-w/2*sg,p+.010*sg,z-h/2),(c-w/2*sg,p+.010*sg,z+h/2),(c+w/2*sg,p+.010*sg,z+h/2)]
    else:q=[(p+.010*sg,c-w/2*sg,z-h/2),(p+.010*sg,c+w/2*sg,z-h/2),(p+.010*sg,c+w/2*sg,z+h/2),(p+.010*sg,c-w/2*sg,z+h/2)]
    quadu(q,m,((uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])))
    for o0,o1,d in((0,t,.022),(t*.55,t,.032)):
        for a,b in(((c-w/2-o1,z-h/2-o1),(c-w/2-o0,z+h/2+o1)),((c+w/2+o0,z-h/2-o1),(c+w/2+o1,z+h/2+o1)),((c-w/2,z-h/2-o1),(c+w/2,z-h/2-o0)),((c-w/2,z+h/2+o0),(c+w/2,z+h/2+o1))):
            y=sorted((p,p+d*sg));B(*(((a[0],y[0],a[1]),(b[0],y[1],b[1])) if ax=='x' else((y[0],a[0],a[1]),(y[1],b[0],b[1]))),fm,bev=.003)
mt('pict',tex='out.jpg',r=.4)
imp('art.frame-landscape',(2.036,-13.65,1.22),math.pi/2,(1.25,1,1.25),drop=('glass',))
pframe('x',yn,-.25,1.45,.5,.66,-1,(.55,.05,.8,.62),fm='lv_brs');imp('art.frame-small',(2.036,-15.98,1.28),math.pi/2,(.95,1,.95),drop=('glass',))
def sw(ax,p,c,z,sg,k=1):
    q=lambda a,b,d0,d1,m,bv:B(*(((c+a[0],min(p+sg*d0,p+sg*d1),z+a[1]),(c+b[0],max(p+sg*d0,p+sg*d1),z+b[1])) if ax=='x' else((min(p+sg*d0,p+sg*d1),c+a[0],z+a[1]),(max(p+sg*d0,p+sg*d1),c+b[0],z+b[1]))),m,bev=bv)
    q((-.036,-.058),(.036,.058),0,.006,'lv_wht',.002)
    if k:q((-.006,-.012),(.006,.012),.006,.016,'lv_wht',.002)
    else:[q((-.014,y-.013),(.014,y+.013),.006,.0072,'lv_grey',.0) for y in(-.021,.021)]
sw('y',2.05,-13.0+.0,1.15,-1);sw('y',2.05,-14.18,1.15,-1);sw('y',2.05,-16.0,.32,-1,0);sw('x',yn,-.5+.02,1.15,-1);sw('x',ys,.75,.32,1,0);sw('x',ys,-.28 if 0 else .3,.32,1,0);sw('x',yn,.2,.32,-1,0);sw('y',-4.6,-12.3,.32,1,0)
# ---- svietidlá
imp('light.pendant-modern',(-2.3,-14.0,2.45-.62),0,(1,1,.655),ren={'modern_ceiling_lamp_01_glass':'=lampshade'});imp('light.pendant-modern',(.45,-16.17,2.45-.62),0,(1,1,.655),ren={'modern_ceiling_lamp_01_glass':'=lampshade'})
LA([(0,0),(.15,0),(.157,-.012),(.158,-.028),(.150,-.048),(.132,-.066),(.10,-.080),(.055,-.088),(0,-.090)],'lampshade',c=(.45,-13.2,H2),n=64);LA([(.15,0),(.172,0),(.172,-.018),(.156,-.022)],'lv_brs',c=(.45,-13.2,H2),n=40)
# spojenie
bpy.ops.object.select_all(action='DESELECT')
for o in OB:o.select_set(True)
bpy.context.view_layer.objects.active=OB[0];bpy.ops.object.join();o=bpy.context.object;o.name='liv';o.data.name='liv'
for x in list(bpy.data.objects):
    if x!=o:bpy.data.objects.remove(x)
def lm(n,mar):
    me=o.data;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=mar,area_weight=0,scale_to_bounds=False);bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
    K=dict(lv_curt=.75,lv_twig=.3,lv_brs=.45,lv_blk=.4,paper=.35,lv_wal=1.15,lv_rug=1.25,lv_plas=1.0,lv_ceil=.8,lv_floor=1.3,q_sofa03=1.7,q_armchair01=1.4,q_bookencyclopediaset01paper=.4,lampshade=.25,q_pottedplant01leaves=.5,q_modernceilingglobe=.3,lv_btl=.5,white=.7);sc=np.array([K.get(m.name,.3 if 'bk' in m.name[:4] else .8 if m.name.startswith('q_') else .8) for m in me.materials],np.float32)
    mi=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mi);lt=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',lt);l=me.uv_layers['LM'];uv=np.zeros(len(me.loops)*2,np.float32);l.data.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(sc[mi],lt)[:,None];l.data.foreach_set('uv',uv.ravel())
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=mar,shape_method='AABB')
    bpy.ops.object.mode_set(mode='OBJECT')
if 'nolm' not in sys.argv:lm('liv',.0003)
o.data.calc_loop_triangles();print('TRI',len(o.data.loop_triangles),len(o.data.polygons));import collections;ct=collections.Counter()
for p in o.data.polygons:ct[o.data.materials[p.material_index].name]+=len(p.vertices)-2
print(ct)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/liv.blend');print('OK')
