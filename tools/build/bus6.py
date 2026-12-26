# školský autobus: vnútro (busi), sklá (busg), vonkajšok (busx), dvere (busd), koleso (busw), krajina pri jazde (ride, ridf)
_h=open('/home/claude/g/home.py').read();exec(_h[:_h.index("hx0,hx1,hy1,hy0,HH=")])
_g=open('/home/claude/g/home2.py').read();exec(_g[:_g.index("def books_") if 'def books_' in _g else 0].split('# ---')[0])
def _grab(src,name):
    i=src.index('def '+name+'(');j=i+4
    L=src[i:].split('\n');o=[L[0]]
    for l in L[1:]:
        if l and not l[0].isspace():break
        o.append(l)
    exec('\n'.join(o),globals())
for n in('wxo','tube','blob_','cards','alpham'):_grab(_g,n)
alpham('foliage','leafc.png') if 'foliage' not in MAT else None;alpham('tuft','tuft.png') if 'tuft' not in MAT else None
S5=open('/home/claude/g/home5.py').read()
for l in S5.split('\n')[1:4]:
    if l.startswith('mt('):exec(l)
mt('seat',tex='seat.jpg',r=.95,scale=(.5,.5));mt('busfl',tex='busfl.jpg',r=.8,scale=(.8,.8));mt('buslab',tex='buslab.jpg',r=.4);mt('busdst',tex='busdst.jpg',r=.4);mt('cream',s('ece8dc'),.35);mt('orng',s('c43a22'),.35);mt('grey',s('9aa0a3'),.6);mt('ylw',s('e0a92c'),.4)
R=random.Random(9);G2=lambda g:(lambda a,b,m,**k:box(a,b,m,g,**k))
# ---------------------------------------------------------------- vnútro, smer jazdy -y
GG='busi';ZO=0.;WD=1.12;Y0b,Y1b=-3.45,3.45;H=2.12
hq(-WD,WD,Y0b,Y1b,0,'busfl')
WN=[(-2.20+i*1.10,-1.18+i*1.10) for i in range(5)]
for sg in(1,-1):
    x=sg*WD;y0=Y0b if sg>0 else -2.38
    wy(x,y0,Y1b,0,.78,'grey',-sg);wy(x,y0,Y1b,1.66,H,'cream',-sg);ed=[Y0b if sg>0 else -2.38]
    L=([(-3.28,-2.34)] if sg>0 else [])+WN;c=y0
    for a,b in L:wy(x,c,a,.78,1.66,'cream',-sg);c=b;B((min(x-sg*.045,x),a-.03,.755),(max(x-sg*.045,x),b+.03,.785),'dark',bev=.004)
    wy(x,c,Y1b,.78,1.66,'cream',-sg)
    for a,b in L:
        wx(a,min(x,x+sg*.07),max(x,x+sg*.07),.78,1.66,'cream',1);wx(b,min(x,x+sg*.07),max(x,x+sg*.07),.78,1.66,'cream',-1);hq(min(x,x+sg*.07),max(x,x+sg*.07),a,b,1.66,'cream',False);hq(min(x,x+sg*.07),max(x,x+sg*.07),a,b,.78,'cream')
        B((min(x-sg*.012,x),a,1.36),(max(x-sg*.012,x),b,1.375),'dark',bev=0)
    CY((x-sg*.17,-2.2,1.83),(x-sg*.17,3.2,1.83),.016,'metal')
    for i in range(6):CY((x-sg*.17,-2.1+i*1.02,1.83),(x-sg*.02,-2.1+i*1.02,1.95),.008,'metal')
hq(-WD,WD,Y0b,Y1b,H,'cream',False)
for sg in(1,-1):
    wx_=sg*WD;q=[(wx_,Y0b,H-.22),(wx_,Y1b,H-.22),(wx_-sg*.22,Y1b,H-.004),(wx_-sg*.22,Y0b,H-.004)];P(q if sg<0 else q[::-1],'cream')
B((-.09,-2.2,H-.05),(.09,3.1,H-.02),'white',bev=.004)
for i in range(4):B((-.07,-2.1+i*1.34,H-.058),(.07,-1.0+i*1.34,H-.050),'glow',bev=0)
# zadná stena s oknom, predok s čelným sklom
wxo(Y1b,-WD,WD,0,H,'cream',-1,[(-.86,.86,1.0,1.70)]);wxo(Y0b,-WD,WD,0,H,'cream',1,[(-1.02,1.02,.86,1.86)])
# dvere: rám na pravej strane y -3.35..-2.42
B((-WD-.02,-3.45,0),(-WD+.05,-3.36,H),'grey',bev=.004);B((-WD-.02,-2.43,0),(-WD+.05,-2.36,H),'grey',bev=.004);wy(-WD,-3.36,-2.43,1.98,H,'cream',1);hq(-WD-.32,-WD,-3.36,-2.43,-.24,'busfl');wy(-WD,-3.36,-2.43,-.24,0,'ylw',-1);wx(-3.36,-WD-.32,-WD,-.24,1.98,'grey',1);wx(-2.43,-WD-.32,-WD,-.24,1.98,'grey',-1)
B((-WD-.01,-3.36,-.012),(-WD+.05,-2.43,.004),'ylw',bev=0)
# palubná doska, volant, sedadlo šoféra
B((-.40,Y0b,.0),(WD,-3.02,.72),'dark',bev=.03);B((-.44,Y0b-.0,.70),(WD,-2.98,.80),'dark',bev=.035,seg=3);B((.30,-3.10,.78),(.92,-3.0,.94),'dark',bev=.02);q=[(.36,-2.992,.80),(.86,-2.992,.80),(.86,-2.992,.92),(.36,-2.992,.92)];quad([zz(p) for p in q][::-1],'screen','busi')
for i in range(5):CY((-.28+i*.11,-2.985,.62),(-.28+i*.11,-2.97,.62),.014,R.choice(['red','yellow','white','teal']))
B((.36,-2.52,0),(.86,-2.02,.30),'dark',bev=.02);B((.34,-2.56,.30),(.88,-2.04,.44),'seat',bev=.05,seg=4);B((.36,-2.10,.40),(.86,-1.97,1.16),'seat',bev=.05,seg=4)
B((.20,-1.90,0),(WD,-1.86,1.18),'grey',bev=.01);B((.20,-1.892,1.18),(WD,-1.868,1.75),'glass',bev=0) if 0 else None
CY((.21,-1.88,0),(.21,-1.88,H),.017,'ylw');CY((-.55,-2.25,0),(-.55,-2.25,H),.017,'ylw');CY((-WD,-2.25,1.0),(-.55,-2.25,1.0),.015,'ylw');B((-WD,-2.27,.05),(-.58,-2.23,.95),'grey',bev=.004)
# sklopné sedadlo vedľa šoféra (sem si chlapec sadne, keď ho nikto nepustí)
B((-WD+.02,-2.18,.36),(-.66,-1.78,.43),'seat',bev=.03,seg=3);B((-WD+.0,-2.18,.40),(-WD+.07,-1.78,.92),'seat',bev=.03,seg=3)
# rady sedadiel
for r in range(6):
    y=-1.30+r*.74
    if r==0:y=-1.30
    for sg in(1,-1):
        a,b=sorted((sg*.27,sg*1.10))
        B((a,y-.22,.33),(b,y+.22,.45),'seat',bev=.045,seg=4);B((a,y+.17,.42),(b,y+.27,1.00),'seat',bev=.045,seg=4);B((a+.02,y+.262,.44),(b-.02,y+.280,.96),'grey',bev=.004)
        CY((sg*.31,y-.12,0),(sg*.31,y-.12,.34),.016,'metal');CY((sg*.31,y+.16,0),(sg*.31,y+.16,.34),.016,'metal')
        CY((sg*.29,y+.225,.98),(sg*.29,y+.225,1.10),.013,'ylw');CY((sg*.29,y+.225,1.10),(sg*.62,y+.225,1.10),.013,'ylw');CY((sg*.62,y+.225,1.10),(sg*.62,y+.225,.98),.013,'ylw')
    if r in(1,3,5):CY((.26,y+.225,1.0),(.26,y+.225,H),.014,'ylw') if r%4==1 else CY((-.26,y+.225,1.0),(-.26,y+.225,H),.014,'ylw')
for x,y in((-.7,-1.86),(.75,3.38)):B((x-.10,y-.01,1.30) if y>0 else (x-.10,y-.01,1.30),(x+.10,y+.01,1.50),'paper',bev=0)
B((-.28,Y0b+.01,1.90),(.28,Y0b+.04,2.03),'dark',bev=.008);B((.62,-3.40,1.62),(.98,-3.36,1.80),'steel',bev=.02)
B((-.95,3.36,.55),(-.72,3.44,.90),'red',bev=.02)
GG='busg'
for sg in(1,-1):
    for a,b in(([(-3.28,-2.34)] if sg>0 else [])+WN):wy(sg*(WD+.05),a,b,.78,1.66,'glass',-sg)
wx(Y0b-.02,-1.02,1.02,.86,1.86,'glass',1);wx(Y1b+.02,-.86,.86,1.0,1.70,'glass',-1)
# volant zvlášť
from mathutils import Matrix as Mx
def tor(c,Ra,ra,m,g,rot,n=40,k=10):
    bm=bmesh.new();ro=[[bm.verts.new((math.cos(i*2*math.pi/n)*(Ra+ra*math.cos(j*2*math.pi/k)),math.sin(i*2*math.pi/n)*(Ra+ra*math.cos(j*2*math.pi/k)),ra*math.sin(j*2*math.pi/k))) for j in range(k)] for i in range(n)]
    for i in range(n):
        for j in range(k):bm.faces.new((ro[i][j],ro[(i+1)%n][j],ro[(i+1)%n][(j+1)%k],ro[i][(j+1)%k]))
    bmesh.ops.transform(bm,matrix=Mx.Translation(Vector(c))@rot.to_4x4(),verts=bm.verts[:]);o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return fin(o,m,g)
tor((0,0,0),.21,.016,'dark','busw2',Mx.Identity(3));cyl((0,0,-.03),(0,0,.012),.05,'dark','busw2')
for a in(0,2.1,4.2):cyl((0,0,0),(.205*math.cos(a),.205*math.sin(a),0),.012,'dark','busw2')
# ---------------------------------------------------------------- vonkajšok
GG='busx';Lh=4.35;hw=1.22;gz=.34;top=2.92;WH=[-2.55,2.45];wr=.50
def side_pts():
    p=[(-Lh+.05,gz),(-Lh,1.05),(-Lh+.10,2.45),(-Lh+.35,top-.05),(-Lh+.7,top),(Lh-.3,top),(Lh-.06,top-.12),(Lh,1.6),(Lh-.02,gz)]
    q=[]
    for w in WH[::-1]:
        q.append((w+wr+.06,gz));q+=[(w+(wr+.06)*math.cos(a),.42+(wr+.06)*math.sin(a)) for a in[math.pi*k/12 for k in range(13)]];q.append((w-wr-.06,gz))
    return p+q
pts=side_pts();bm=bmesh.new()
ks=[(-1,.955),(-1,1.),(1,1.),(1,.955)];ro=[]
for sg,k in((-1,.94),(-1,1),(1,1),(1,.94)):
    c=(0,1.6);ro.append([bm.verts.new((sg*(hw if k==1 else hw-.0),(y*(1 if k==1 else .985)),z if k==1 else (z-c[1])*.985+c[1])) for y,z in pts])
# jednoduché vytiahnutie: bočnice a plášť
for r in ro[1:3]:pass
bm.free();bm=bmesh.new();A_=[bm.verts.new((-hw,y,z)) for y,z in pts];B__=[bm.verts.new((hw,y,z)) for y,z in pts];n=len(pts)
fl=bm.faces.new(A_[::-1]);fr=bm.faces.new(B__)
for i in range(n):bm.faces.new((A_[i],A_[(i+1)%n],B__[(i+1)%n],B__[i]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
eds=[e for e in bm.edges if any(abs(abs(v.co.x)-hw)<1e-6 for v in e.verts) and abs(e.verts[0].co.x-e.verts[1].co.x)<1e-6 and max(v.co.z for v in e.verts)>1.0]
bmesh.ops.bevel(bm,geom=eds,offset=.11,segments=5,affect='EDGES',profile=.6)
# vyrež okná: rozdelenie bočníc rovinami a zmazanie plôch
def cut(co,no):
    g=bm.verts[:]+bm.edges[:]+bm.faces[:];bmesh.ops.bisect_plane(bm,geom=g,plane_co=co,plane_no=no,dist=1e-5)
WX=[(-1.90+i*1.13,-.86+i*1.13) for i in range(5)]
for y in sorted({v for w in WX for v in w}|{-3.72,-2.70,-3.80,-2.10,-3.05}):cut((0,y,0),(0,1,0))
for z in(1.42,2.32,.62,2.50,1.30,1.02,1.12):cut((0,0,z),(0,0,1))
for x in(-1.0,1.0):cut((x,0,0),(1,0,0))
kill=[];OUT=[]
for f in bm.faces:
    c=f.calc_center_median();nn=f.normal
    if abs(nn.x)>.95 and abs(abs(c.x)-hw)<.02:
        if any(a<c.y<b for a,b in WX) and 1.42<c.z<2.32:kill.append(f)
        elif c.x<0 and -3.72<c.y<-2.70 and .40<c.z<2.50:kill.append(f)
        elif c.x>0 and -3.80<c.y<-2.10 and 1.30<c.z<2.32:kill.append(f)
    elif abs(nn.y)>.7 and abs(c.x)<1.0 and c.y<0 and 1.30<c.z<2.50:kill.append(f)
    elif abs(nn.y)>.7 and abs(c.x)<1.0 and c.y>0 and 1.42<c.z<2.32:kill.append(f)
bmesh.ops.delete(bm,geom=kill,context='FACES');stripe=[f for f in bm.faces if 1.02<f.calc_center_median().z<1.12 and abs(f.normal.z)<.6];st2=[f for f in bm.faces if f.calc_center_median().z<.62 and abs(f.normal.z)<.9]
for f in bm.faces:f.material_index=0
for f in stripe:f.material_index=1
for f in st2:f.material_index=1
o=new('cream',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));mi=[p.material_index for p in o.data.polygons];smooth(o,.5);fin(o,'cream',GG);o.data.materials.append(MAT['orng'][0]);[setattr(p,'material_index',i) for p,i in zip(o.data.polygons,mi)]
# rámy okien, podlaha, podbehy, kolesá, svetlá
for sg in(1,-1):
    x=sg*hw
    for a,b in WX+([(-3.80,-2.10)] if sg>0 else []):
        zb=1.30 if b<-2 else 1.42
        for q in((a-.02,a+.02,zb,2.32),(b-.02,b+.02,zb,2.32),(a,b,zb-.02,zb+.02),(a,b,2.30,2.34)):B((min(x-sg*.05,x+sg*.008),q[0],q[2]),(max(x-sg*.05,x+sg*.008),q[1],q[3]),'dark',bev=.004)
for y_ in(-Lh,Lh):
    s_=-1 if y_<0 else 1;zb=1.30 if s_<0 else 1.42;zt=2.50 if s_<0 else 2.32;yf=(lambda z:-Lh+.10*max(0,(z-1.05))/1.4) if s_<0 else (lambda z:Lh-.06*max(0,z-1.6)/1.2)
    for x in(-1.0,1.0,*([0] if s_<0 else [])):CY((x,yf(zb)-s_*-.0,zb),(x,yf(zt),zt),.022,'dark')
    for z in(zb,zt):CY((-1.0,yf(z),z),(1.0,yf(z),z),.022,'dark')
hq(-hw+.03,hw-.03,-Lh+.1,Lh-.1,.40,'dark',False);hq(-hw+.03,hw-.03,-Lh+.1,Lh-.1,.80,'busfl')
for w in WH:
    for sg in(1,-1):
        q=[(sg*(hw-.02),w+.56*math.cos(a),.42+.56*math.sin(a)) for a in[math.pi*k/10 for k in range(11)]]
        for a,b in zip(q,q[1:]):P([(a[0]-sg*.35,a[1],a[2]),(b[0]-sg*.35,b[1],b[2]),b,a] if sg>0 else [a,b,(b[0]-sg*.35,b[1],b[2]),(a[0]-sg*.35,a[1],a[2])],'dark')
        B((min(sg*(hw-.36),sg*(hw-.40)),w-.55,.35),(max(sg*(hw-.36),sg*(hw-.40)),w+.55,1.0),'dark',bev=0)
for sg in(1,-1):
    B((sg*.86-.17,-Lh-.02,.72),(sg*.86+.17,-Lh+.04,.90),'paper',bev=.03,seg=3);B((sg*.86-.09,-Lh-.02,.56),(sg*.86+.09,-Lh+.04,.64),'yellow',bev=.015)
    B((sg*.98-.07,Lh-.04,.80),(sg*.98+.07,Lh+.015,1.20),'red',bev=.02);B((sg*.98-.07,Lh-.04,1.21),(sg*.98+.07,Lh+.015,1.32),'yellow',bev=.015)
    CY((sg*(hw-.05),-Lh+.10,2.55),(sg*(hw+.17),-Lh-.18,2.45),.016,'dark');B((sg*(hw+.17)-.09,-Lh-.24,2.02),(sg*(hw+.17)+.09,-Lh-.14,2.42),'dark',bev=.03,seg=3)
B((-1.1,-Lh-.04,.36),(1.1,-Lh+.10,.54),'dark',bev=.03);B((-1.1,Lh-.10,.36),(1.1,Lh+.04,.54),'dark',bev=.03);B((-.26,-Lh-.055,.42),(.26,-Lh-.035,.52),'paper',bev=0);B((-.26,Lh+.035,.62),(.26,Lh+.05,.72),'paper',bev=0)
q=[(-.72,-Lh+.085,2.56),(.72,-Lh+.085,2.56),(.72,-Lh+.19,2.79),(-.72,-Lh+.19,2.79)];quad([zz(p) for p in q],'busdst',GG,uv=((0,0),(1,0),(1,1),(0,1)))
for sg in(1,-1):
    a,b=(-1.9,1.9);x=sg*(hw+.006);q=[(x,a if sg>0 else b,2.42),(x,b if sg>0 else a,2.42),(x,b if sg>0 else a,2.70),(x,a if sg>0 else b,2.70)];quad([zz(p) for p in q],'buslab',GG)
B((-.5,1.2,top-.02),(.5,2.6,top+.16),'cream',bev=.05,seg=3)
GG='busxg'
for sg in(1,-1):
    for a,b in WX+([(-3.80,-2.10)] if sg>0 else []):wy(sg*(hw-.02),a,b,1.30 if b<-2 else 1.42,2.32,'glass',sg)
P([(1.0,-Lh+.02,1.30),(-1.0,-Lh+.02,1.30),(-1.0,-Lh+.115,2.50),(1.0,-Lh+.115,2.50)],'glass');P([(-1.0,Lh-.02,1.42),(1.0,Lh-.02,1.42),(1.0,Lh-.05,2.32),(-1.0,Lh-.05,2.32)],'glass')
# krídlo dverí (pánt v 0, smer +y), koleso (os x)
b_=G2('busd')
for q in((0,.05,.46,2.48),(.46,.51,.46,2.48),(.05,.46,.46,.62),(.05,.46,2.40,2.48),(.05,.46,1.22,1.28)):b_((-.02,q[0],q[2]),(.02,q[1],q[3]),'dark',bev=.004)
b_((-.006,.05,.62),(.006,.46,1.22),'glass',bev=0);b_((-.006,.05,1.28),(.006,.46,2.40),'glass',bev=0);cyl((.05,.40,1.0),(.05,.40,1.6),.013,'ylw','busd')
lathe([(0,-.13),(.30,-.13),(.32,-.10),(.47,-.13),(.50,-.10),(.50,.10),(.47,.13),(.32,.10),(.30,.06),(.10,.05),(.09,.09),(0,.09)],'dark','busw',(0,0,0),36,Mx.Rotation(math.pi/2,3,'Y'));lathe([(.10,.052),(.30,.066),(.315,.105)],'steel','busw',(0,0,0),36,Mx.Rotation(math.pi/2,3,'Y'))
for k in range(8):a=k*math.pi/4;cyl((.05,.20*math.cos(a),.20*math.sin(a)),(.085,.20*math.cos(a),.20*math.sin(a)),.018,'steel','busw',n=8)
# ---------------------------------------------------------------- krajina pri jazde: dlaždica 72 m, cesta má stred x=+1.85
GG='ride';ZO=-.85;T_=36.
for j in range(12):
    y=-T_+j*6
    for a,b in((-1.6,1.85),(1.85,4.8)):hq(a,b,y,y+6,0,'asph')
    for a,b in((-5.0,-1.6),(-10,-5),(-18,-10),(-30,-18),(-48,-30),(4.8,8.2),(8.2,14),(14,24),(24,40),(40,58)):hq(a,b,y,y+6,-.02,'grass')
for j in range(18):B((1.80,-T_+j*4+.6,.0),(1.90,-T_+j*4+2.6,.004),'paper',bev=0)
for x in(-1.5,4.7):B((x-.05,-T_,.0),(x+.05,T_,.004),'paper',bev=0)
_h5=open('/home/claude/g/home5.py').read();i=_h5.index("def hs(");exec(_h5[i:_h5.index("hs(20.2,-30",i)])
hs(-7.5,-33,-25.5,3.0,'facg','roof',1,1);hs(-8.2,-22,-14,5.6,'facb','roof',1,1);hs(-7.4,4,11,3.1,'facr','roof',1,2);hs(11.4,-20,-12.5,3.1,'facade','roof',-1,1);hs(12.0,-8,-.5,5.6,'facr','roof',-1,1);hs(11.2,18,26,3.0,'facb','roof',-1,1)
def fnc(x,y0,y1):
    n=int((y1-y0)/.22)
    for i in range(n):B((x-.012,y0+i*.22,.05),(x+.012,y0+i*.22+.13,.95),'white',bev=0)
    for z in(.25,.72):B((x-.03,y0,z),(x-.0,y1,z+.06),'white',bev=0)
fnc(-4.2,-34,-24.5);fnc(-4.3,3,12);fnc(7.6,-21,-11.5);fnc(7.6,17,27)
LR=[]
for x,y,r in((-5.2,-12,1.3),(-6.0,-3,1.6),(-5.4,1.2,1.2),(-7.5,16,1.8),(-6.2,22,1.4),(-9,28,1.9),(-6.0,33,1.3),(7.9,-29,1.5),(9.5,-24,1.7),(8.2,2,1.5),(9.8,7,1.8),(8.0,12.5,1.4),(9.0,30,1.6),(8.2,34.5,1.3),(-14,-6,2.2),(-17,20,2.4),(18,12,2.3),(20,-26,2.4),(-20,30,2.5),(17,33,2.2)):
    tube([(x,y,-.1),(x,y,.8),(x+.06,y,1.7),(x,y+.05,2.7)],[.19,.13,.10,.05],'bark',9);LR+=blob_((x,y,3.2),(r,r,r*.95),int(95*r))
for a,b,x in((-33,-25,-4.6),(4,11,-4.7),(-20,-12,7.95),(-8,0,8.0)):
    for i in range(int((b-a)/.95)):LR+=blob_((x,a+i*.95,.45),(.42,.62,.5),22)
cards(LR,'foliage',.27,'ridf')
for y in(-30,-6,18):
    CY((6.1,y,0),(6.1,y,5.6),.07,'walnut');B((5.4,y-.04,5.2),(6.8,y+.04,5.3),'walnut',bev=0)
for x in(5.5,6.7):
    for a in range(3):tube([(x,-30+a*24+k*4,5.25-.55*math.sin(math.pi*k/6)) for k in range(7)],[.012]*7,'dark',5)
for i in range(26):
    y=-36+i*2.8;x=-26 if i%2 else 30;CY((x+R.uniform(-4,4),y,0),(x,y,.01),.01,'dark')
GR={}
for o in OB:GR.setdefault(o['g'],[]).append(o)
for g,os_ in GR.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
    if len(os_)>1:bpy.ops.object.join()
    bpy.context.object.name='zz_'+g
for g in GR:bpy.data.objects['zz_'+g].name=g
k=src.index("def lm(n,ang,mar):");exec(src[k:src.index("lm('shell'",k)])
lm('busi',1.15,.0010);lm('ride',1.15,.0008)
print('OBJ',[o.name for o in bpy.data.objects]);bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/bus.blend')
