# prerába home5_v6.py -> home5.py (krajšia ulica, bočná cesta, výjazd na juh, zastávka)
s=open('home5_v6.py').read()
def R_(a,b,n=1):
    global s
    assert a in s,a[:90];s=s.replace(a,b,n)
# východný chodník a cesta: medzera pre bočnú ulicu y -2.2..4.2
R_("hq(8.9,10.4,y,y+3,.02,'slab');hq(16.2,17.8,y,y+3,.02,'slab')","hq(8.9,10.4,y,y+3,.02,'slab')")
R_("for x in(10.4,16.05):B((x,yS,-.14),(x+.15,yN,.02),'concr',bev=.01)","""B((10.4,yS,-.14),(10.55,yN,.02),'concr',bev=.01)
for a,b in((yS,-2.35),(4.35,yN)):
    B((16.05,a,-.14),(16.2,b,.02),'concr',bev=.01);y=a
    while y<b-1e-3:hq(16.2,17.8,y,min(b,y+3),.02,'slab');y+=3
for y0,y1 in((-3.7,-2.35),(4.35,5.7)):
    for x in range(8):hq(17.8+x*3,17.8+(x+1)*3,y0,y1,.021,'slab')
B((16.05,-2.35,-.14),(41.8,-2.2,.02),'concr',bev=.01);B((16.05,4.2,-.14),(41.8,4.35,.02),'concr',bev=.01)
for x in range(9):
    for a in(0,1):hq(16.05+x*3,16.05+(x+1)*3,-2.2+a*3.2,1.0+a*3.2,-.10,'asph')
for i in range(8):B((17.6+i*3.2,.95,-.1005),(19.2+i*3.2,1.05,-.097),'paper',bev=0)
wx(yS-.01+36.,41.8,60,0,.01,'brick',1) if 0 else None""")
# dom, ktorý stál v bočnej ulici, sa posúva ďalej; nové domy pozdĺž nej
R_("hs(20.5,-3.4,4.0,5.6,'facb','roof',-1,1);hs(20.2,5.0,11,3.0,'facg','roof',-1,0)","hs(20.4,6.4,13,5.6,'facb','roof',-1,1);hs(43.5,-9,1.0,5.6,'facg','roof',-1,1);hs(43.5,2.0,10.5,3.1,'facr','roof',-1,1)")
R_("for y in(-22,-12.6,-4.0,4.5):","for y in(-22,-12.6,-4.0,6.0):")
R_("hq(17.8,20.7,yS,yN,.005,'grass')","hq(17.8,20.7,yS,-3.7,.005,'grass');hq(17.8,20.7,5.7,yN,.005,'grass');hq(20.7,43.5,-14,-3.7,.004,'grass');hq(20.7,43.5,5.7,16,.004,'grass');hq(41.8,43.5,-3.7,5.7,.004,'grass')")
# južný koniec: múr s otvorom pre cestu, za ním cesta ďalej
R_("wx(yS-.01,2,26,0,3.2,'brick',1);wx(yS-.02,2,26,0,.5,'concr',1)","""wx(yS-.01,2,8.9,0,2.2,'brick',1);wx(yS-.01,17.8,26,0,2.2,'brick',1);B((2,yS-.3,2.2),(8.95,yS+.03,2.3),'concr',bev=.01);B((17.75,yS-.3,2.2),(26,yS+.03,2.3),'concr',bev=.01);wy(8.9,yS-6,yS,0,2.2,'brick',1);wy(17.8,yS-6,yS,0,2.2,'brick',-1)
for j in range(10):
    y=yS-(j+1)*3;hq(8.9,10.4,y,y+3,.02,'slab');hq(16.2,17.8,y,y+3,.02,'slab')
    for i in range(2):hq(10.55+i*2.75,10.55+(i+1)*2.75,y,y+3,-.10,'asph')
B((10.4,yS-30,-.14),(10.55,yS,.02),'concr',bev=.01);B((16.05,yS-30,-.14),(16.2,yS,.02),'concr',bev=.01);hq(-4,8.9,yS-30,yS-.3,.0,'grass');hq(17.8,32,yS-30,yS-.3,.0,'grass')""")
R_("(17.5,1.))","(17.5,-4.4))")
R_("(9.6,-41,1.5),(12.6,-43.5,1.7),(15.8,-42.2,1.6),(18.4,-40,1.4)","(7.4,-42.5,1.4),(19.2,-42.5,1.5),(7.2,-52,1.6),(19.6,-53,1.7),(7.0,-62,1.5),(19.8,-64,1.6),(23.5,-5.3,1.3),(30,-5.6,1.4),(36.5,-5.4,1.2),(28.8,7.4,1.3),(33,7.6,1.4),(19.0,-31,1.2)")
R_("LF2+=blob_((x,y,3.1),(r,r,r*.95),int(105*r))","LF2+=blob_((x,y,3.15),(r*1.05,r*1.05,r*.95),int(150*r));LF2+=blob_((x+.25*r,y-.3*r,3.15+r*.75),(r*.6,r*.6,r*.5),int(40*r))\n    for k_ in range(4):\n        a_=k_*1.6+x;tube([(x,y,2.1+.12*k_),(x+.35*r*math.cos(a_),y+.35*r*math.sin(a_),2.6+.1*k_),(x+.7*r*math.cos(a_),y+.7*r*math.sin(a_),3.1+.12*k_)],[.045,.03,.015],'bark',7)")
R_("cards(LF2,'foliage',.27,'folis')","cards(LF2,'foliage',.235,'folis')")
# zastávka: prístrešok na druhú stranu, stĺpik pred dom
R_("B((16.9,-1.9,.02),(17.0,1.2 if 0 else -1.8,2.3),'steel',bev=.004);B((16.9,-.1,.02),(17.0,0,2.3),'steel',bev=.004);B((16.3,-2.0,2.3),(17.1,.1,2.38),'front',bev=.01);B((16.75,-1.6,.42),(17.0,-.3,.47),'birch',bev=.004)",
"""B((16.9,-7.9,.02),(17.0,-7.8,2.3),'steel',bev=.004);B((16.9,-6.1,.02),(17.0,-6.0,2.3),'steel',bev=.004);B((16.3,-8.0,2.3),(17.1,-5.9,2.38),'front',bev=.01);B((16.75,-7.6,.42),(17.0,-6.3,.47),'birch',bev=.004);B((16.93,-7.8,.35),(16.96,-6.1,2.1),'frost' if 0 else 'steel',bev=0)
CY((10.15,-13.9,.02),(10.15,-13.9,2.75),.032,'steel');B((9.86,-13.925,2.28),(10.44,-13.875,2.76),'yellow',bev=.01);q=[(9.90,-13.865,2.32),(10.40,-13.865,2.32),(10.40,-13.865,2.72),(9.90,-13.865,2.72)];quad([zz(p) for p in q][::-1],'bstop',GG,uv=((1,0),(0,0),(0,1),(1,1)));q=[(9.90,-13.935,2.32),(10.40,-13.935,2.32),(10.40,-13.935,2.72),(9.90,-13.935,2.72)];quad([zz(p) for p in q],'bstop',GG);B((9.98,-13.92,1.35),(10.32,-13.88,1.85),'white',bev=.004)""")
R_("car(11.45,-22.6,-math.pi/2,'porc');car(11.45,.6,-math.pi/2,'suit')","car(15.15,-26.5,math.pi/2,'porc');car(7.0,5.6,math.pi/2,'suit') if 0 else None;car(27,-1.25,math.pi,'suit')")
R_("mt('shop',tex='shop.jpg',r=.4)","mt('shop',tex='shop.jpg',r=.4);mt('bstop',tex='bstop.jpg',r=.4);mt('winx',s('1c2830'),.08);mt('curt2',s('e9e6dc'),.9,dbl=True)")
# okná: tmavé sklo, záclony, rámy; domy: sokel, odkvap, zvod, komín
R_("wy(x+sg*.012,c-.5,c+.5,z,z+1.15,'frost',sg)","""wy(x+sg*.012,c-.5,c+.5,z,z+1.15,'frost',sg)
            for a_,b_ in((c-.5,c-.5+R.uniform(.12,.26)),(c+.5-R.uniform(.12,.26),c+.5)):wy(x+sg*.016,a_,b_,z+.02,z+1.13,'curt2',sg)
            B((min(x,x+sg*.13),c-.62,z-.12),(max(x,x+sg*.13),c+.62,z-.075),'concr',bev=.004)""")
R_("    L=y1-y0;k=max(2,int(L/2.3))","""    B((min(x,x+sg*.035),y0-.02,0),(max(x,x+sg*.035),y1+.02,.42),'concr',bev=.006)
    CY((x+sg*.44,y0-.36,h-.17),(x+sg*.44,y1+.36,h-.17),.055,'steel');CY((x+sg*.06,y1-.12,.0),(x+sg*.06,y1-.12,h-.3),.036,'steel');CY((x+sg*.06,y1-.12,h-.3),(x+sg*.42,y1-.12,h-.17),.034,'steel')
    cy0=y0+(y1-y0)*.68;B((xm_-.32+sg*.9,cy0-.28,h+.9),(xm_+.32+sg*.9,cy0+.28,h+rh+.55),'brick',bev=.01);B((xm_-.38+sg*.9,cy0-.34,h+rh+.55),(xm_+.38+sg*.9,cy0+.34,h+rh+.64),'concr',bev=.01)
    L=y1-y0;k=max(2,int(L/2.3))""")
R_("wy(x+.012,y0,y1,z0,z1,m,1)\n","wy(x+.012,y0,y1,z0,z1,m,1);wy(x+.016,y0,y0+.24,z0+.02,z1-.02,'curt2',1);wy(x+.016,y1-.24,y1,z0+.02,z1-.02,'curt2',1)\n")
# autá: podbehy, prahy, zrkadlá, kľučky, značky, spáry
R_("    for sg in(1,-1):\n        w=.752*sg","""    def bx_(a,b,m,bev=.006):
        o=box(a,b,m,GG,bev=bev);o.data.transform(Matrix.Translation(Vector(zz((x,y,-.10))))@M.to_4x4());return o
    for sg in(1,-1):
        for a in(-1.28,1.30):cyl(tp((a,.70*sg,.33)),tp((a,.868*sg,.33)),.375,'dark',GG,n=30)
        bx_((-.92,min(.80*sg,.872*sg),.20),(.92,max(.80*sg,.872*sg),.31),'dark');bx_((.80,min(.86*sg,1.03*sg),.98),(.92,max(.86*sg,1.03*sg),1.10),m,.02)
        for a in(-.34,-1.16):bx_((a,min(.860*sg,.884*sg),.86),(a+.15,max(.860*sg,.884*sg),.885),'steel',.004)
        for a in(-.10,.98,-1.06):bx_((a-.004,min(.858*sg,.864*sg),.36),(a+.004,max(.858*sg,.8640*sg),1.0),'dark',0)
    bx_((2.06,-.26,.42),(2.095,.26,.52),'paper',.002);bx_((-2.11,-.26,.60),(-2.075,.26,.70),'paper',.002);bx_((2.04,-.74,.36),(2.09,.74,.40),'dark',.004);bx_((2.055,-.34,.60),(2.085,.34,.74),'dark',.004)
    for sg in(1,-1):
        w=.752*sg""")
s+="""
# trsy trávy a kvety popri ulici
GG='S';ZO=-2.67;bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');tn=[]
def tuf(x,y,w,h):
    for a in(R.uniform(0,1.5),R.uniform(1.6,3.1)):
        dx,dy=math.cos(a)*w,math.sin(a)*w;f=bm.faces.new([bm.verts.new(zz(p)) for p in((x-dx,y-dy,-.01),(x+dx,y+dy,-.01),(x+dx,y+dy,h),(x-dx,y-dy,h))])
        for l,t in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=t
        tn.extend([(0,0,1)]*4)
for _ in range(1500):
    k=R.random()
    if k<.34:x=8.78+R.uniform(-.09,.02);y=R.uniform(-17,0)
    elif k<.52:x=R.uniform(6.4,8.7);y=R.uniform(-17,-.1)
    elif k<.70:x=8.9-R.random()*.10;y=R.uniform(-44,-17.3)
    elif k<.90:x=17.84+abs(R.gauss(0,.25));y=R.uniform(-44,-4)
    else:x=R.uniform(8.1,8.8);y=R.uniform(-30,-17.4)
    if x<8.75 and -13.1<y<-11.6:continue
    tuf(x,y,R.uniform(.09,.17),R.uniform(.09,.22))
o=new('tuft',bm);o.data.materials.append(MAT['tuft'][0]);o['g']='tufs';o['nl']=1;OB.append(o);o.data.normals_split_custom_set(tn)
for i in range(70):
    x=6.45+R.uniform(0,.35);y=-10.6+R.random()*9.6;h=R.uniform(.12,.26);CY((x,y,0),(x+R.uniform(-.02,.02),y,h),.004,'leaf',n=5);SP_((x,y,h),R.uniform(.018,.032),R.choice(['red','yellow','rose','paper','cush']))
for y in(-20.,-31.,-8.):CY((13.0,y,-.104),(13.0,y,-.096),.33,'dark',n=32)
GG='E'
"""
open('home5.py','w').write(s)
