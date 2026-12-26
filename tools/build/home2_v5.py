# ============ pracovňa + práčovňa (U), prízemie (D), záhrada (E)
R=random.Random(12)
mt('green',s('74887c'),.92,nrm='plaster_n.jpg',ns=.5,scale=(1.3,1.3));mt('sofa',s('4f6b73'),.96,nrm='linen_n.jpg',scale=(.7,.7));mt('cush',s('c98f4a'),.95,nrm='linen_n.jpg',scale=(.6,.6));mt('steel',s('c3c6c8'),.32,metal=.0);mt('counter',s('4a4b4c'),.22);mt('front',s('3f5a5a'),.5);mt('screen',s('07090c'),.12)
mt('grass',tex='grass.jpg',nrm='grass_n.jpg',r=1.,scale=(2.4,2.4));mt('bark',tex='bark.jpg',nrm='bark_n.jpg',r=1.,scale=(1.,1.));mt('plank',tex='plank.jpg',nrm='plank_n.jpg',r=.85,scale=(1.12,1.12));mt('roof',tex='roof.jpg',nrm='roof_n.jpg',r=.85,scale=(2.,2.));mt('slab',tex='slab.jpg',nrm='slab_n.jpg',r=.9,scale=(2.,2.));mt('facade',s('e6dcc6'),.95,nrm='plaster_n.jpg',scale=(1.3,1.3));mt('leaf',s('4f7a45'),.6,dbl=True);mt('mow',s('b8321f'),.35)
def alpham(n,t):
    mt(n,tex=t,r=.9,dbl=True);m=MAT[n][0].node_tree;b=m.nodes['Principled BSDF'];x=[q for q in m.nodes if q.type=='TEX_IMAGE'][0];m.links.new(x.outputs[1],b.inputs['Alpha'])
alpham('foliage','leafc.png');alpham('tuft','tuft.png')
SF=lambda a,b,m,seg=14,puff=3.2,noise=.006:soft(zz(a),zz(b),m,seg,puff,0,noise,g=GG)
SP_=lambda c,r,m:lathe([(r*math.sin(math.pi*k/(7 if r<.06 else 14)),-r*math.cos(math.pi*k/(7 if r<.06 else 14))) for k in range(8 if r<.06 else 15)],m,GG,zz(c),10 if r<.03 else 14 if r<.06 else 24)
def wxo(y,x0,x1,z0,z1,m,sg,ops):
    c=x0
    for a,b,za,zb in sorted(ops):
        if a>c:wx(y,c,a,z0,z1,m,sg)
        if za>z0:wx(y,a,b,z0,za,m,sg)
        if zb<z1:wx(y,a,b,zb,z1,m,sg)
        c=b
    if c<x1:wx(y,c,x1,z0,z1,m,sg)
def frame_x(y,d,sg,h=2.0):
    a,b=d;y0,y1=(y,y+.03) if sg>0 else(y-.03,y)
    B((a-.07,y0,0),(a,y1,h+.07),'white',bev=.005);B((b,y0,0),(b+.07,y1,h+.07),'white',bev=.005);B((a,y0,h),(b,y1,h+.07),'white',bev=.005)
def books_(x0,x1,y0,y1,z,ax='x',hmax=.27):
    c=x0 if ax=='x' else y0;e=x1 if ax=='x' else y1
    while c<e-.05:
        t=R.uniform(.018,.045);h=R.uniform(.62,1)*hmax;m=R.choice(['red','teal','denim','yellow','paper','walnut','dark','front','rose','suit']);d=R.uniform(0,.03)
        if R.random()<.08:c+=R.uniform(.05,.12);continue
        B((c,y0+.01,z),(c+t,y1-d,z+h),m,bev=.002,seg=1) if ax=='x' else B((x0+d,c,z),(x1-.01,c+t,z+h),m,bev=.002,seg=1);c+=t+.0015
def shelfx(x0,x1,y0,y1,h,n,m='walnut',sg=1): # knižnica pri stene kolmej na y
    for x in(x0,x1-.022):B((x,y0,0),(x+.022,y1,h),m,bev=.003)
    B((x0,y0 if sg>0 else y1-.012,0),(x1,y0+.012 if sg>0 else y1,h),m,bev=0)
    for i in range(n+1):B((x0,y0,.05+i*(h-.07)/n),(x1,y1,.07+i*(h-.07)/n),m,bev=.002)
def plant(c,rp,hp,k,L,m='porc'):
    x,y,z=c;LA([(0,0),(rp*.75,0),(rp,hp),(rp*.93,hp),(rp*.88,hp-.03),(0,hp-.03)],m,c=c,n=32)
    bm=bmesh.new()
    for i in range(k):
        a=i*2.4+R.uniform(-.3,.3);l=L*R.uniform(.6,1.1);el=R.uniform(.5,1.35);w=l*R.uniform(.10,.16);v=[]
        for j in range(8):
            u=j/7;r=l*(math.sin(el*0+u*1.5)*math.cos(el)+.0)*1.0;h=l*(u*math.sin(el)-.42*u*u*math.cos(el));ww=w*math.sin(math.pi*min(1,u*.93+.07))**.8
            px,py=x+r*math.cos(a),y+r*math.sin(a);t=(-math.sin(a)*ww,math.cos(a)*ww);v.append([bm.verts.new((px-t[0],py-t[1],z+ZO+hp-.02+h+ww*.25)),bm.verts.new((px,py,z+ZO+hp-.02+h)),bm.verts.new((px+t[0],py+t[1],z+ZO+hp-.02+h+ww*.25))])
        for p,q in zip(v,v[1:]):
            for j in(0,1):bm.faces.new((p[j],p[j+1],q[j+1],q[j]))
    o=new('leaf',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'leaf',GG)
def lampc(x,y,z,r=.17):LA([(0,0),(r,0),(r*1.05,-.05),(r*.78,-.10),(0,-.115)],'lampshade',c=(x,y,z),n=40)
def tablelamp(c,h=.36,m='teal'):LA([(0,0),(.05,0),(.055,.02),(.03,.09),(.05,.15),(.012,.20),(0,.20)],m,c=c);LA([(.10,h*.5),(.065,h),(.063,h),(.098,h*.5)],'lampshade',c=c,n=40)
def winx(x,sg,y0,y1,z0,z1,d=.10,mull=(.5,)): # okno v stene x, ostenie smerom von (sg = smer von)
    X=x+sg*d;wx(y0,min(x,X),max(x,X),z0,z1,'white',1);wx(y1,min(x,X),max(x,X),z0,z1,'white',-1);hq(min(x,X),max(x,X),y0,y1,z0,'white');hq(min(x,X),max(x,X),y0,y1,z1,'white',False)
    a,b=sorted((X-sg*.05,X))
    for q in((y0,y0+.05,z0,z1),(y1-.05,y1,z0,z1),(y0,y1,z0,z0+.05),(y0,y1,z1-.05,z1),*[(y0+(y1-y0)*m-.025,y0+(y1-y0)*m+.025,z0,z1) for m in mull]):B((a,q[0],q[2]),(b,q[1],q[3]),'white',bev=.004)
    B((min(x-sg*.06,x+sg*.02),y0-.05,z0-.03),(max(x-sg*.06,x+sg*.02),y1+.05,z0),'white',bev=.005)
def winy(y,sg,x0,x1,z0,z1,d=.12,mull=(.5,),sill=True):
    Y=y+sg*d;lo,hi=min(y,Y),max(y,Y);wy(x0,lo,hi,z0,z1,'white',1);wy(x1,lo,hi,z0,z1,'white',-1);hq(x0,x1,lo,hi,z0,'white');hq(x0,x1,lo,hi,z1,'white',False);a,b=sorted((Y-sg*.07,Y-sg*.02))
    for q in((x0,x0+.05,z0,z1),(x1-.05,x1,z0,z1),(x0,x1,z0,z0+.05),(x0,x1,z1-.05,z1),*[(x0+(x1-x0)*m-.025,x0+(x1-x0)*m+.025,z0,z1) for m in mull]):B((q[0],a,q[2]),(q[1],b,q[3]),'white',bev=.004)
    if sill:B((x0-.05,min(y-sg*.06,y+sg*.02),z0-.03),(x1+.05,max(y-sg*.06,y+sg*.02),z0),'white',bev=.005)
def curtx(y,a,b,z1,H_,sd): # záves pozdĺž x
    bm=bmesh.new();nu,nv=56,22;g=[]
    for j in range(nv+1):
        t=j/nv;row=[]
        for i in range(nu+1):
            u=i/nu;ph=u*2*math.pi*7+sd;row.append(bm.verts.new((a+(b-a)*u+.012*math.sin(ph*2)*t,y+(.026*(.6+.4*t))*math.sin(ph+.5*math.sin(t*3+u*5)),ZO+z1-t*H_)))
        g.append(row)
    for j in range(nv):
        for i in range(nu):bm.faces.new((g[j+1][i],g[j+1][i+1],g[j][i+1],g[j][i]))
    o=new('curtain',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'curtain',GG)
def picy(x,y,z,w,h,sg,uv,m='pict'): # obraz na stene y
    q=[(x+w/2*sg,y+.004*sg,z-h/2),(x-w/2*sg,y+.004*sg,z-h/2),(x-w/2*sg,y+.004*sg,z+h/2),(x+w/2*sg,y+.004*sg,z+h/2)];quad([zz(p) for p in q],m,GG,uv=((uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])))
    for a,b in(((x-w/2-.02,z-h/2-.02),(x-w/2,z+h/2+.02)),((x+w/2,z-h/2-.02),(x+w/2+.02,z+h/2+.02)),((x-w/2,z-h/2-.02),(x+w/2,z-h/2)),((x-w/2,z+h/2),(x+w/2,z+h/2+.02))):B((a[0],min(y,y+.02*sg),a[1]),(b[0],max(y,y+.02*sg),b[1]),'walnut',bev=.002)
def picx(x,y,z,w,h,sg,uv):
    global GG
    q=[(x+.004*sg,y-w/2*sg,z-h/2),(x+.004*sg,y+w/2*sg,z-h/2),(x+.004*sg,y+w/2*sg,z+h/2),(x+.004*sg,y-w/2*sg,z+h/2)];quad([zz(p) for p in q],'pict',GG,uv=((uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])))
    for a,b in(((y-w/2-.02,z-h/2-.02),(y-w/2,z+h/2+.02)),((y+w/2,z-h/2-.02),(y+w/2+.02,z+h/2+.02)),((y-w/2,z-h/2-.02),(y+w/2,z-h/2)),((y-w/2,z+h/2),(y+w/2,z+h/2+.02))):B((min(x,x+.02*sg),a[0],a[1]),(max(x,x+.02*sg),b[0],b[1]),'walnut',bev=.002)
# ---------------- PRACOVŇA
GG='U';ZO=0.
sx,sy=(2.17,5.2),(-4.33,-1.30)
hq(*sx,*sy,0,'floor');hq(*sx,*sy,HH,'ceil',False);wx(sy[0],*sx,0,HH,'warm',1);wx(sy[1],*sx,0,HH,'green',-1);wyo(sx[0],*sy,0,HH,'warm',1,[(*D1,0,2.0)]);ow=(-3.55,-2.25,.95,2.05);wyo(sx[1],*sy,0,HH,'warm',-1,[ow]);winx(sx[1],1,*ow)
quad([(6.4,-1.0,0),(6.4,-4.9,0),(6.4,-4.9,2.9),(6.4,-1.0,2.9)],'outq','U',uv=((.05,0),(.85,0),(.85,1),(.05,1)))
B((3.0,-1.985,.562),(4.66,-1.303,.60),'walnut',bev=.005);B((3.0,-1.93,0),(3.03,-1.33,.562),'dark',bev=.003);B((4.24,-1.93,.04),(4.64,-1.32,.562),'walnut',bev=.004)
for i in range(3):B((4.255,-1.945,.06+i*.166),(4.625,-1.928,.215+i*.166),'white',bev=.004);CY((4.38,-1.962,.14+i*.166),(4.50,-1.962,.14+i*.166),.005,'metal')
B((3.62,-1.60,.60),(3.88,-1.42,.612),'dark',bev=.005);B((3.725,-1.475,.61),(3.775,-1.455,.80),'dark',bev=.004);B((3.40,-1.500,.715),(4.10,-1.468,1.125),'dark',bev=.007);B((3.42,-1.5035,.735),(4.08,-1.4995,1.108),'screen',bev=0)
B((3.52,-1.86,.601),(3.92,-1.725,.613),'dark',bev=.004)
for j in range(4):
    for i in range(13):B((3.532+i*.0292,-1.850+j*.031,.613),(3.557+i*.0292,-1.825+j*.031,.619),'suit',bev=.002,seg=1)
B((4.0,-1.90,.601),(4.20,-1.72,.603),'teal',bev=0)
SF((4.055,-1.855,.600),(4.115,-1.755,.632),'dark',6,3.2,0)
for x in(3.22,4.30):B((x,-1.50,.60),(x+.09,-1.41,.80),'dark',bev=.008);CY((x+.045,-1.502,.73),(x+.045,-1.499,.73),.030,'suit')
B((3.06,-1.75,.0),(3.24,-1.34,.44),'dark',bev=.008);tablelamp((4.52,-1.45,.60),.38,'red');LA([(0,0),(.035,0),(.037,.09),(.034,.09),(.031,.008),(0,.008)],'cush',c=(3.12,-1.72,.60));B((3.10,-1.62,.60),(3.31,-1.52,.625),'paper',bev=.002);B((4.30,-1.88,.60),(4.50,-1.62,.612),'paper',bev=.001)
shelfx(2.62,4.46,-4.325,-4.05,2.05,5)
for i in range(5):
    z=.072+i*.396
    if i==2:books_(2.66,3.30,-4.31,-4.07,z);SP_((3.55,-4.18,z+.17),.11,'teal');CY((3.55,-4.18,z),(3.55,-4.18,z+.05),.05,'dark');CY((3.55,-4.18,z+.04),(3.55,-4.18,z+.29),.006,'metal');books_(3.75,4.42,-4.31,-4.07,z)
    else:books_(2.66,4.42,-4.31,-4.07,z)
o=B((3.05,-3.35,0),(4.60,-2.40,.012),'carpet',bev=.005)
B((4.70,-4.28,0),(5.16,-3.85,1.02),'suit',bev=.008)
for i in range(3):B((4.72,-3.852,.04+i*.325),(5.14,-3.838,.34+i*.325),'suit',bev=.005);B((4.87,-3.836,.24+i*.325),(4.99,-3.826,.26+i*.325),'metal',bev=.003)
plant((4.93,-4.07,1.02),.10,.17,16,.42);picy(4.0,-1.30,1.72,1.1,.62,-1,(.1,.1,.6,.62));picx(2.17,-1.98,1.5,.5,.7,1,(.55,.05,.8,.6));lampc(3.7,-2.9,HH,.2)
for a,b in((sy[0],D1[0]-.07),(D1[1]+.07,sy[1])):B((sx[0],a,0),(sx[0]+.014,b,.08),'white',bev=.005)
B((sx[1]-.014,sy[0],0),(sx[1],sy[1],.08),'white',bev=.005);B((sx[0],sy[1]-.014,0),(sx[1],sy[1],.08),'white',bev=.005)
# ---------------- PRÁČOVŇA
lx,ly=(2.17,4.55),(-7.0,-4.45)
hq(*lx,*ly,0,'tilef');hq(*lx,*ly,HH,'ceil',False);wy(lx[1],*ly,0,HH,'hallw',-1);wx(ly[1],*lx,0,HH,'hallw',-1);wyo(lx[0],*ly,0,HH,'hallw',1,[(*D2,0,2.0)]);lw=(2.9,3.8,1.15,1.95);wxo(ly[0],*lx,0,HH,'hallw',1,[lw]);winy(ly[0],-1,*lw)
wx(ly[0]-.11,lw[0],lw[1],lw[2],lw[3],'frost',1)
wy(lx[1]-.010,*ly,0,1.32,'tile',-1);wx(ly[1]-.010,*lx,0,1.32,'tile',-1);B((lx[1]-.014,ly[0],1.32),(lx[1],ly[1],1.34),'white',bev=.003);B((lx[0],ly[1]-.014,1.32),(lx[1],ly[1],1.34),'white',bev=.003)
def tor(c,r,t,m,ax='x'):
    o=lathe([(r-t,-.006),(r+t,-.006),(r+t*.9,.012),(r+t*.3,.022),(r-t*.3,.022),(r-t*.9,.010),(r-t,-.006)],m,GG,zz(c),48,Matrix.Rotation(math.radians(-90),3,'Y'));return o
for k,yc in enumerate((-6.40,-5.72)):
    y0,y1=yc-.30,yc+.30;B((3.95,y0,.015),(4.53,y1,.86),'steel',bev=.012,seg=3);B((3.946,y0+.012,.735),(3.951,y1-.012,.845),'white',bev=0);B((3.943,yc-.08,.76),(3.949,yc+.10,.825),'screen',bev=0);CY((3.952,yc+.20,.79),(3.925,yc+.20,.79),.030,'metal');B((3.944,y0+.02,.75),(3.948,y0+.16,.83),'steel',bev=.002);tor((3.952,yc,.40),.205,.032,'metal' if k==0 else 'white');B((3.925,yc+.215,.36),(3.95,yc+.245,.44),'steel',bev=.006)
    CY((3.951,yc,.40),(3.949,yc,.40),.18,'dark',n=48)
    for q in(-.22,.22):CY((4.1,yc+q,0),(4.1,yc+q,.02),.025,'dark')
B((4.26,-6.98,1.50),(4.54,-5.35,1.53),'birch',bev=.004)
for y in(-6.8,-5.5):B((4.30,y,1.36),(4.54,y+.02,1.50),'metal',bev=.002)
for y,m,h,r in((-6.75,'teal',.24,.055),(-6.58,'yellow',.20,.05),(-6.40,'white',.27,.06),(-6.22,'red',.18,.045)):LA([(0,0),(r,0),(r*1.03,.02),(r,h*.7),(r*.4,h*.85),(r*.4,h),(0,h)],m,c=(4.40,y,1.53))
B((4.30,-6.05,1.53),(4.50,-5.78,1.76),'card',bev=.004)
for k in range(3):SF((4.29,-5.72,1.53+k*.055),(4.52,-5.42,1.585+k*.055),('towel','linen','rose')[k],8,4,.002)
LA([(0,0),(.17,0),(.22,.34),(.225,.35),(.21,.35),(.165,.02),(0,.02)],'balsa',c=(3.55,-6.65,0),n=36)
for a in range(6):SF((3.42+.05*(a%3)-.02,-6.80+.06*(a%2),.24+a*.022),(3.64+.05*(a%3),-6.52+.06*(a%2),.34+a*.022),('denim','paper','red','bluesh','rose','teal')[a],8,3,.02)
B((3.85,-4.98,0),(4.53,-4.47,.60),'white',bev=.006);tub((3.83,-5.0,.58),(4.54,-4.465,.86),'porc');OB[-1]['g']='U';CY((4.18,-4.49,.86),(4.18,-4.49,1.06),.013,'metal');CY((4.18,-4.49,1.05),(4.18,-4.66,1.03),.010,'metal')
# sušiak
for x in(2.55,3.45):CY((x,-6.90,0),(x,-6.55,.95),.008,'metal');CY((x,-6.55,0),(x,-6.90,.95),.008,'metal')
for q in(-6.90,-6.81,-6.72,-6.64,-6.55):CY((2.45,q,.95),(3.55,q,.95),.005,'metal')
for x0,x1,q,m,L in((2.52,2.92,-6.90,'bluesh',.48),(3.0,3.45,-6.90,'rose',.42),(2.60,2.85,-6.72,'paper',.36),(2.95,3.40,-6.72,'towel',.55),(2.55,2.95,-6.55,'denim',.60)):B((x0,q-.010,.955-L),(x1,q+.010,.962),m,bev=.006,seg=2)
lampc(3.3,-5.6,HH)
# ---------------- PRÍZEMIE
GG='D';ZO=-2.52;H2=2.45;yn,ys=-11.12,-17.0;LX=(-4.6,2.05);KX=(2.17,5.4);VY=(-13.6,-11.12);KY=(-17.0,-13.72);AR=(-12.85,-11.95);KD=(-15.2,-14.42);BD=(2.45,3.23);LWN=(-3.7,-.5,.35,2.12);KW=(3.75,4.95,1.02,2.02);FD=(-12.82,-11.94)
hq(*LX,ys,yn,0,'floor');hq(*LX,ys,yn,H2,'ceil',False);wxo(yn,*LX,0,H2,'warm',-1,[(.75,2.05,0,2.07)]);wy(LX[0],ys,yn,0,H2,'green',1);wyo(LX[1],ys,yn,0,H2,'warm',-1,[(*AR,0,2.07),(*KD,0,2.0)]);wxo(ys,*LX,0,H2,'warm',1,[LWN]);winy(ys,-1,*LWN,mull=(.333,.667))
hq(.75,2.05,yn,-11.0,2.07,'white',False);wy(.75,yn,-11.0,0,2.07,'warm',1);wy(2.05,yn,-11.0,0,2.07,'warm',-1);hq(.75,2.05,yn,-10.97,.001,'floor')
for a in(.72,2.05-.03):B((a,yn-.012,0),(a+.03,yn,2.10),'white',bev=.004) if a<1 else None
hq(2.05,2.17,*AR,2.07,'white',False);wx(AR[0],2.05,2.17,0,2.07,'warm',1);wx(AR[1],2.05,2.17,0,2.07,'warm',-1);hq(2.05,2.17,*AR,.002,'walnut')
frame_y(2.05,KD,-1);frame_y(2.17,KD,1);wx(KD[0],2.05,2.17,0,2.0,'white',1);wx(KD[1],2.05,2.17,0,2.0,'white',-1);hq(2.05,2.17,*KD,2.0,'white',False);hq(2.05,2.17,*KD,.002,'walnut')
def skirt(p):
    for a,b in p:B((a[0],a[1],0),(b[0],b[1],.08),'white',bev=.005)
skirt([((-4.6,ys),(-4.586,yn)),((-4.6,ys),(2.05,ys+.014)),((-4.6,yn-.014),(.72,yn)),((2.036,ys),(2.05,KD[0]-.07)),((2.036,KD[1]+.07),(2.05,AR[0]))])
# televízna stena
B((-4.585,-15.35,.10),(-4.14,-12.65,.46),'walnut',bev=.006);B((-4.56,-15.30,0),(-4.20,-12.70,.10),'dark',bev=.003)
for i in range(4):B((-4.143,-15.32+i*.668,.13),(-4.128,-14.672+i*.668,.43),'white' if i%3 else 'walnut',bev=.004)
B((-4.592,-14.76,.80),(-4.545,-13.24,1.67),'dark',bev=.008);B((-4.547,-14.745,.815),(-4.5445,-13.255,1.655),'screen',bev=0);B((-4.45,-14.45,.46),(-4.34,-13.55,.53),'dark',bev=.012)
plant((-4.36,-12.95,.46),.09,.15,14,.34,'teal');B((-4.5,-15.2,.46),(-4.25,-14.9,.50),'dark',bev=.004);books_(-4.5,-4.30,-15.28,-15.1,.52,'y',.2) if 0 else None
# pohovka (otočená k -x)
SX0,SX1=-1.72,-.80;SY0,SY1=-15.15,-12.75
B((SX0+.06,SY0+.04,.05),(SX1-.02,SY1-.04,.27),'sofa',bev=.03,seg=4)
for y in(SY0+.1,SY1-.16):
    for x in(SX0+.12,SX1-.16):B((x,y,0),(x+.05,y+.05,.06),'walnut',bev=.004)
for a,b in((SY0,SY0+.20),(SY1-.20,SY1)):o=box(zz((SX0,a,.05)),zz((SX1,b,.60)),'sofa',GG,bev=.075,seg=6)
box(zz((SX1-.24,SY0+.05,.05)),zz((SX1,SY1-.05,.84)),'sofa',GG,bev=.085,seg=6)
w3=(SY1-SY0-.40)/3
for i in range(3):
    a=SY0+.20+i*w3;box(zz((SX0-.01,a+.004,.25)),zz((SX1-.22,a+w3-.004,.43)),'sofa',GG,bev=.055,seg=5);box(zz((SX1-.40,a+.008,.42)),zz((SX1-.17,a+w3-.008,.86)),'sofa',GG,bev=.075,seg=5,rot=Matrix.Rotation(math.radians(9),3,'Y'))
for a,b,m in((-14.93,-14.55,'cush'),(-14.30,-13.94,'paper')):o=box(zz((SX1-.52,a,.44)),zz((SX1-.40,b,.80)),m,GG,bev=.055,seg=5,rot=Matrix.Rotation(math.radians(18),3,'Y'))
B((-3.45,-15.25,0),(-1.55,-12.65,.012),'carpet',bev=.005)
B((-2.95,-14.55,.36),(-2.35,-13.35,.40),'walnut',bev=.008);B((-2.90,-14.48,.14),(-2.40,-13.42,.155),'walnut',bev=.004)
for x in(-2.93,-2.41):
    for y in(-14.53,-13.41):B((x,y,.012),(x+.035,y+.035,.36),'dark',bev=.003)
LA([(0,0),(.035,0),(.037,.09),(.034,.09),(.031,.008),(0,.008)],'red',c=(-2.55,-13.62,.40));LA([(0,0),(.06,0),(.13,.06),(.125,.06),(.055,.008),(0,.008)],'teal',c=(-2.65,-14.05,.40));[SP_((-2.65+.04*math.cos(a*1.3),-14.05+.04*math.sin(a*1.3),.445+.008*(a%3)),.034,('red','yellow','leaf')[a%3]) for a in range(6)];B((-2.86,-14.42,.40),(-2.60,-14.22,.412),'poster2' if 0 else 'paper',bev=.002);B((-2.84,-14.40,.412),(-2.63,-14.21,.420),'rose',bev=.002)
# stojacia lampa, kreslo, knižnica, jedálenský stôl
CY((-1.15,-15.62,0),(-1.15,-15.62,.02),.14,'dark');CY((-1.15,-15.62,.02),(-1.15,-15.62,1.45),.011,'metal');LA([(.19,0),(.13,.26),(.128,.26),(.188,0)],'lampshade',c=(-1.15,-15.62,1.36),n=40)
shelfx(-3.9,-1.7,yn-.30,yn-.012,1.95,5,'walnut',-1)
for i in range(5):
    z=.072+i*.376
    if i in(1,3):books_(-3.86,-3.0,yn-.29,yn-.03,z);LA([(0,0),(.05,0),(.07,.08),(.03,.17),(.04,.21),(0,.21)],('cush','teal')[i//2],c=(-2.8,yn-.15,z));B((-2.6,yn-.25,z),(-2.35,yn-.05,z+.16),'card',bev=.004);books_(-2.25,-1.74,yn-.29,yn-.03,z)
    else:books_(-3.86,-1.74,yn-.29,yn-.03,z)
B((-.35,-16.62,.71),(1.25,-15.72,.75),'walnut',bev=.008)
for x in(-.28,1.12):
    for y in(-16.55,-15.85):B((x,y,0),(x+.06,y+.06,.71),'walnut',bev=.005)
def chair(x,y,yaw,m='cush'):
    M=Matrix.Rotation(yaw,3,'Z');pv=zz((x,y,0));bb=lambda a,b,mm,**k:box((x+a[0],y+a[1],ZO+a[2]),(x+b[0],y+b[1],ZO+b[2]),mm,GG,rot=M,piv=pv,**k)
    for u in(-.19,.155):
        for v in(-.19,.155):bb((u,v,0),(u+.035,v+.035,.44 if v<0 else .90),'walnut',bev=.004)
    bb((-.20,-.20,.41),(.20,.20,.455),m,bev=.018,seg=3);bb((-.17,.16,.62),(.17,.185,.88),'walnut',bev=.008)
for x in(.05,.85):chair(x,-15.52,0.12*(1 if x>.4 else -1));chair(x,-16.76+.0,math.pi+.1)
LA([(0,0),(.045,0),(.075,.08),(.03,.19),(.045,.23),(.04,.23),(.025,.19),(0,.02)],'porc',c=(.45,-16.17,.75))
for i in range(9):
    a=i*.7;p=(.45+.10*math.cos(a)*(1+.3*(i%3)),-16.17+.10*math.sin(a)*(1+.3*(i%2)),1.13+.05*(i%3));CY((.45,-16.17,.93),p,.0035,'leaf',n=6);SP_(p,.026,('red','yellow','rose')[i%3])
plant((-4.15,-16.55,0),.19,.36,26,.95,'cush');plant((1.72,-16.6,0),.14,.28,18,.6)
for a,b,sd in((LWN[0]-.32,LWN[0]+.10,1),(LWN[1]-.10,LWN[1]+.32,2)):curtx(ys+.09,a,b,2.30,2.24,sd)
CY((LWN[0]-.4,ys+.09,2.31),(LWN[1]+.4,ys+.09,2.31),.011,'dark')
picx(2.05,-13.65,1.45,.9,.6,-1,(.1,.1,.6,.65));picy(-.25,yn,1.45,.5,.66,-1,(.55,.05,.8,.62));picy(.35,yn,1.52,.36,.46,-1,(.2,.2,.38,.62));lampc(-2.3,-14,H2,.24);lampc(.4,-14.6,H2,.2)
# predsieň
hq(2.17,4.4,*VY,0,'tilef');hq(2.17,4.4,*VY,H2,'ceil',False);wyo(2.17,*VY,0,H2,'hallw',1,[(*AR,0,2.07)]);wx(VY[0],2.17,4.4,0,H2,'hallw',1);wx(VY[1],2.17,4.4,0,H2,'hallw',-1);wyo(4.4,*VY,0,H2,'hallw',-1,[(*FD,0,2.04)])
frame_y(4.4,FD,-1);B((4.40,FD[0],0),(4.45,FD[1],2.04),'front',bev=.004)
for z0,z1 in((.14,.62),(.74,1.0)):B((4.388,FD[0]+.12,z0),(4.402,FD[1]-.12,z1),'front',bev=.008)
wy(4.395,FD[0]+.20,FD[1]-.20,1.14,1.88,'frost',-1)
for q in((FD[0]+.17,FD[0]+.20,1.11,1.91),(FD[1]-.20,FD[1]-.17,1.11,1.91),(FD[0]+.17,FD[1]-.17,1.11,1.14),(FD[0]+.17,FD[1]-.17,1.88,1.91),(-12.395,-12.365,1.14,1.88)):B((4.385,q[0],q[2]),(4.405,q[1],q[3]),'front',bev=.004)
CY((4.40,FD[0]+.08,1.02),(4.34,FD[0]+.08,1.02),.012,'metal');CY((4.345,FD[0]+.075,1.02),(4.345,FD[0]+.20,1.02),.010,'metal');B((4.383,FD[0]+.05,.88),(4.392,FD[0]+.11,1.10),'metal',bev=.004)
B((3.55,FD[0]-.02,0),(4.22,FD[1]+.02,.014),'suit',bev=.005)
B((2.45,VY[1]-.022,1.50),(3.95,VY[1],1.62),'walnut',bev=.006)
for i in range(6):CY((2.58+i*.25,VY[1]-.02,1.56),(2.58+i*.25,VY[1]-.085,1.575),.008,'metal');SP_((2.58+i*.25,VY[1]-.088,1.577),.014,'metal')
def coat(x,m,L,w=.20):
    bm=bmesh.new();ro=[];y=VY[1]-.10
    for z,ww,d in((1.56,.03,.02),(1.52,.10,.045),(1.47,w*.95,.06),(1.30,w*1.02,.07),(1.0,w*.92,.075),(1.56-L,w*1.12,.085)):ro.append([bm.verts.new((x+ww*math.cos(a)*(1+.03*math.sin(a*5+z*9)),y+d*math.sin(a)+.008*math.sin(a*7+x*9),z+ZO)) for a in[k*2*math.pi/28 for k in range(28)]])
    for u,v in zip(ro,ro[1:]):
        for k in range(28):bm.faces.new((v[k],v[(k+1)%28],u[(k+1)%28],u[k]))
    bm.faces.new(ro[0]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,m,GG)
coat(2.60,'suit',.92);coat(3.10,'cush',.62,.15);coat(3.58,'rose',.85,.18)
B((2.50,VY[0],.05),(3.80,VY[0]+.32,.50),'white',bev=.006);B((2.48,VY[0],.50),(3.82,VY[0]+.34,.525),'walnut',bev=.004)
for x in(2.52,3.16):B((x,VY[0]+.318,.08),(x+.62,VY[0]+.335,.48),'white',bev=.006);CY((x+.25,VY[0]+.35,.42),(x+.37,VY[0]+.35,.42),.005,'metal')
for x,m in((2.62,'dark'),(2.78,'dark'),(3.42,'red'),(3.55,'red')):SF((x-.05,VY[0]+.40,.0),(x+.05,VY[0]+.68,.11),m,8,3,.0)
LA([(0,0),(.06,0),(.11,.05),(.105,.05),(.055,.01),(0,.01)],'teal',c=(3.55,VY[0]+.17,.525));LA([(0,0),(.10,0),(.115,.50),(.105,.50),(.09,.02),(0,.02)],'metal',c=(4.18,-11.35,0));CY((4.16,-11.35,.05),(4.22,-11.33,.78),.022,'red');lampc(3.3,-12.35,H2);picy(3.15,VY[0],1.42,.7,.5,1,(.15,.1,.5,.6))
skirt([((2.17,VY[0]),(4.4,VY[0]+.014)),((2.17,VY[1]-.014),(4.4,VY[1])),((2.17,VY[0]),(2.184,AR[0]))])
# kuchyňa
hq(*KX,*KY,0,'tilef');hq(*KX,*KY,H2,'ceil',False);wyo(KX[0],*KY,0,H2,'hallw',1,[(*KD,0,2.0)]);wy(KX[1],*KY,0,H2,'hallw',-1);wx(KY[1],*KX,0,H2,'hallw',-1);wxo(KY[0],*KX,0,H2,'hallw',1,[(*BD,0,2.04),KW]);winy(KY[0],-1,*KW)
wy(BD[0],-17.12,-17,0,2.04,'white',1);wy(BD[1],-17.12,-17,0,2.04,'white',-1);hq(*BD,-17.12,-17,2.04,'white',False);hq(*BD,-17.12,-17,.002,'metal');frame_x(KY[0],BD,1,2.04)
cz=.86
def front_x(x,y0,y1,z0,z1,m='front',h=1): # dvierka na linke otočenej k -x
    B((x-.018,y0+.003,z0),(x,y1-.003,z1),m,bev=.004);CY((x-.036,(y0+y1)/2-.07,z1-.05 if h>0 else z0+.05),(x-.036,(y0+y1)/2+.07,z1-.05 if h>0 else z0+.05),.0055,'metal')
def front_y(y,x0,x1,z0,z1,m='front'):B((x0+.003,y,z0),(x1-.003,y+.018,z1),m,bev=.004);CY(((x0+x1)/2-.07,y+.036,z1-.05),((x0+x1)/2+.07,y+.036,z1-.05),.0055,'metal')
B((3.48,-16.98,.09),(5.38,-16.42,.83),'white',bev=0);B((4.84,-16.42,.09),(5.38,-14.52,.83),'white',bev=0);B((3.52,-16.95,0),(5.36,-16.47,.09),'dark',bev=0);B((4.90,-16.47,0),(5.36,-14.55,.09),'dark',bev=0)
B((3.45,-16.99,.83),(5.39,-16.38,cz),'counter',bev=.004);B((4.80,-16.38,.83),(5.39,-14.49,cz),'counter',bev=.004)
for a,b in((3.49,3.92),(3.92,4.37),(4.37,4.82)):front_y(-16.42,a,b,.11,.82)
front_x(4.84,-16.38,-15.92,.11,.82);front_x(4.84,-15.28,-14.90,.11,.82);front_x(4.84,-14.90,-14.53,.11,.38);front_x(4.84,-14.90,-14.53,.39,.60);front_x(4.84,-14.90,-14.53,.61,.82)
B((4.815,-15.90,.11),(4.84,-15.30,.82),'dark',bev=.005);B((4.810,-15.84,.24),(4.817,-15.36,.60),'screen',bev=0);CY((4.785,-15.84,.66),(4.785,-15.36,.66),.010,'metal');[CY((4.815,-15.80+i*.13,.755),(4.79,-15.80+i*.13,.755),.018,'metal') for i in range(5)]
B((4.90,-15.88,cz),(5.33,-15.32,cz+.006),'screen',bev=0);[LA([(.07,0),(.075,0),(.075,.0015),(.07,.0015)],'metal',c=(x,y,cz+.006)) for x,y in((5.01,-15.74),(5.01,-15.46),(5.22,-15.74),(5.22,-15.46))]
LA([(0,0),(.105,0),(.11,.01),(.11,.14),(.113,.145),(.105,.145),(.10,.02),(0,.02)],'metal',c=(5.02,-15.46,cz+.008),n=36);LA([(.108,.145),(.10,.16),(.03,.175),(.025,.20),(0,.205)],'red',c=(5.02,-15.46,cz+.008),n=36);LA([(0,0),(.12,0),(.14,.035),(.135,.035),(.115,.006),(0,.006)],'dark',c=(5.21,-15.74,cz+.008));CY((5.10,-15.80,cz+.04),(4.92,-15.92,cz+.055),.010,'walnut')
# drez, okno, obklad
wxo(KY[0]+.010,3.45,5.4,cz,1.45,'tile',1,[(KW[0]-.02,KW[1]+.02,1.0,1.45)]);wy(KX[1]-.010,-16.98,-14.5,cz,1.45,'tile',-1)
tub((3.98,-16.88,.70),(4.50,-16.50,.868),'steel');OB[-1].data.transform(Matrix.Translation((0,0,ZO)));OB[-1]['g']='D';CY((4.24,-16.93,cz),(4.24,-16.93,cz+.26),.013,'metal');CY((4.24,-16.93,cz+.25),(4.24,-16.70,cz+.23),.010,'metal');CY((4.24,-16.705,cz+.235),(4.24,-16.705,cz+.19),.011,'metal')
for a,b in((-16.98,-16.45),(-16.45,-15.95),(-15.25,-14.88),(-14.88,-14.52)):B((5.06,a,1.45),(5.39,b,2.18),'white',bev=0);front_x(5.06,a,b,1.455,2.175,'front',-1)
B((4.95,-15.93,1.52),(5.39,-15.27,1.60),'steel',bev=.006);B((5.14,-15.74,1.60),(5.39,-15.46,H2),'steel',bev=.004)
B((3.55,-16.75,cz),(3.82,-16.48,cz+.02),'birch',bev=.005);[LA([(0,0),(.055,0),(.058,.11),(.052,.11),(.05,.008),(0,.008)],'porc',c=(5.24,-14.65-i*.14,cz)) for i in range(2)];CY((5.22,-14.72,cz),(5.22,-14.72,cz+.01),.01,'metal');B((4.98,-14.98,cz),(5.30,-14.88+.02,cz+.19),'steel',bev=.03,seg=4) if 0 else B((5.02,-15.18,cz),(5.30,-14.98,cz+.19),'red',bev=.035,seg=5)
for i in range(5):SP_((3.70+.05*math.cos(i*1.3),-16.62+.05*math.sin(i*1.3),cz+.055),.036,('red','yellow','leaf')[i%3])
# chladnička (telo, dvere sú zvlášť)
fx0,fx1,fy0,fy1=4.74,5.39,-14.42,-13.76
for a,b in(((fx0,fy0,.02),(fx1,fy0+.035,1.85)),((fx0,fy1-.035,.02),(fx1,fy1,1.85)),((fx1-.035,fy0,.02),(fx1,fy1,1.85)),((fx0,fy0,.02),(fx1,fy1,.06)),((fx0,fy0,1.81),(fx1,fy1,1.85)),((fx0,fy0,.60),(fx1,fy1,.64))):B(a,b,'steel',bev=.004)
B((fx0-.045,fy0+.004,.06),(fx0,fy1-.004,.615),'steel',bev=.012,seg=3);CY((fx0-.075,fy0+.12,.55),(fx0-.075,fy1-.12,.55),.009,'metal')
for z in(.92,1.20,1.48):B((fx0+.03,fy0+.035,z),(fx1-.035,fy1-.035,z+.010),'paper',bev=0)
for x,y,z,r,h,m in((5.0,-14.28,.64,.045,.22,'white'),(5.0,-14.16,.64,.045,.24,'yellow'),(5.05,-13.95,.64,.06,.12,'red'),(4.98,-14.25,.93,.05,.10,'teal'),(5.02,-14.02,.93,.075,.06,'leaf'),(5.0,-14.20,1.21,.04,.13,'red'),(5.0,-14.08,1.21,.04,.13,'cush'),(5.05,-13.95,1.21,.05,.09,'paper'),(5.0,-14.1,1.49,.10,.08,'yellow')):LA([(0,0),(r,0),(r*1.02,.01),(r,h*.75),(r*.55,h*.92),(r*.5,h),(0,h)],m,c=(x,y,z))
# stolík
B((2.85,-14.32,.70),(3.85,-13.75,.735),'birch',bev=.006)
for x in(2.89,3.77):B((x,-14.28,0),(x+.04,-14.24,.70),'white',bev=.004);B((x,-13.80,0),(x+.04,-13.76,.70),'white',bev=.004)
for x in(3.1,3.6):chair(x,-14.55,math.pi,'teal')
LA([(0,0),(.07,0),(.14,.07),(.135,.07),(.065,.01),(0,.01)],'porc',c=(3.35,-14.0,.735));[SP_((3.35+.055*math.cos(i*1.26),-14.0+.055*math.sin(i*1.26),.79),.037,('red','yellow')[i%2]) for i in range(5)];SP_((3.35,-14.0,.83),.037,'red')
lampc(3.7,-15.4,H2,.2);picy(3.35,KY[1],1.5,.6,.42,-1,(.1,.2,.5,.7));skirt([((2.17,KY[1]-.014),(4.72,KY[1])),((2.17,KY[0]),(2.184,KD[0]-.07)),((3.3,KY[0]),(3.45,KY[0]+.014))])
# ---------------- ZÁHRADA
GG='E';ZO=-2.67;yh=-17.12
for i in range(6):
    for j in range(5):hq(-9+i*3,-9+(i+1)*3,-29.12+j*2.4,-29.12+(j+1)*2.4,0,'grass')
for a in((-34,-9,-44,-14),(9,34,-44,-14),(-9,9,-44,-29.12)):hq(a[0],a[1],a[2],a[3],0,'grass')
B((2.15,-17.72,0),(3.53,yh,.145),'slab',bev=.01);B((1.6,-19.12,-.05),(4.9,yh,.022),'slab',bev=.006)
for i in range(11):
    x=3.0+.35*math.sin(i*.55)+i*.30;y=-19.55-i*.55;a=R.uniform(-.3,.3);box(zz((x-.24,y-.20,-.05)),zz((x+.24,y+.20,.018)),'slab',GG,bev=.015,rot=Matrix.Rotation(a,3,'Z'))
wxo(yh,-4.72,5.52,0,2.78,'facade',-1,[(LWN[0],LWN[1],LWN[2]+.15,LWN[3]+.15),(BD[0],BD[1],.15,2.19),(KW[0],KW[1],KW[2]+.15,KW[3]+.15)])
wy(-4.72,yh,-11.0,0,2.78,'facade',-1);wy(5.52,yh,-11.0,0,2.78,'facade',1);B((-4.92,-17.36,2.72),(5.72,-11.0,2.92),'white',bev=.01);B((-4.72,yh-.03,0),(5.52,yh+.01,.30),'slab',bev=0) if 0 else None
for a,b,za in((LWN[0],LWN[1],LWN[2]),(KW[0],KW[1],KW[2])):B((a-.08,yh-.09,za+.09),(b+.08,yh+.02,za+.15),'white',bev=.006)
wx(-11.10,-2.3,5.5,2.9,5.55,'facade',-1);wx(-11.13,1.0,1.8,2.82,4.42,'frost',-1);wx(-11.13,-1.4,-.4,3.6,4.7,'frost',-1);wx(-11.13,3.2,4.2,3.6,4.7,'frost',-1)
for a,b in((-1.4,-.4),(3.2,4.2)):
    for q in((a-.06,a,3.54,4.76),(b,b+.06,3.54,4.76),(a,b,3.54,3.6),(a,b,4.7,4.76),((a+b)/2-.02,(a+b)/2+.02,3.6,4.7)):B((q[0],-11.16,q[2]),(q[1],-11.10,q[3]),'white',bev=.004)
P([(-2.8,-11.6,5.35),(6.0,-11.6,5.35),(6.0,-4.6,8.6),(-2.8,-4.6,8.6)],'roof');P([(-2.8,-11.55,5.30),(-2.8,-4.6,8.55),(6.0,-4.6,8.55),(6.0,-11.55,5.30)],'white');B((-2.8,-11.68,5.24),(6.0,-11.56,5.36),'white',bev=.01);CY((-2.8,-11.72,5.30),(6.0,-11.72,5.30),.06,'metal')
# kríky a kvety pri dome
def cards(L,m,sz,g=None):
    bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');nl=[]
    for c,n,sc in L:
        e=Matrix.Rotation(R.uniform(0,6.28),3,'Z')@Matrix.Rotation(R.uniform(.3,1.6),3,'X')@Matrix.Rotation(R.uniform(0,6.28),3,'Z');q=[bm.verts.new(Vector(c)+e@Vector((a*sz*sc,b*sz*sc,0))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];f=bm.faces.new(q)
        for l,t in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=t
        nl+=[n]*4
    o=new(m,bm);o.data.materials.clear();o.data.materials.append(MAT[m][0]);o['g']=g;o['nl']=1;OB.append(o);o.data.normals_split_custom_set([Vector(n).normalized() for n in nl]);return o
def blob_(c,r,n):
    out=[]
    for _ in range(n):
        while 1:
            v=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.8,1)))
            if .55<v.length<1:break
        out.append(((c[0]+v.x*r[0],c[1]+v.y*r[1],c[2]+ZO+v.z*r[2]),(v.x,v.y,v.z+.55),R.uniform(.75,1.2)))
    return out
TC=(-4.6,-23.6)
def tube(pts,rs,m,n=14):
    bm=bmesh.new();ro=[]
    for i,(p,r) in enumerate(zip(pts,rs)):
        d=(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(0,i-1)])).normalized();a=d.cross(Vector((0,1,0.01))).normalized();b=d.cross(a);ro.append([bm.verts.new(Vector(zz(p))+(a*math.cos(k*2*math.pi/n)+b*math.sin(k*2*math.pi/n))*r*(1+.10*math.sin(k*2.1+i*.9)+.06*math.sin(k*5+i*2))) for k in range(n)])
    for u,v in zip(ro,ro[1:]):
        for k in range(n):bm.faces.new((u[k],u[(k+1)%n],v[(k+1)%n],v[k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);o=new(m,bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return fin(o,m,GG)
tx_,ty_=TC;tube([(tx_,ty_,-.1),(tx_,ty_,.15),(tx_+.02,ty_,.6),(tx_-.03,ty_+.03,1.4),(tx_+.05,ty_,2.3),(tx_+.02,ty_-.05,3.3),(tx_-.05,ty_,4.3)],[.62,.46,.36,.31,.28,.24,.16],'bark',20)
lob=[(tx_,ty_,5.3,1.5)]
for a,z0,L,zr in((.3,2.9,2.0,1.7),(1.7,3.2,1.8,1.6),(2.9,2.8,2.1,1.6),(4.1,3.1,1.8,1.8),(5.3,2.9,2.0,1.5),(.9,3.8,1.4,1.8),(3.6,3.9,1.3,1.9)):
    p=[(tx_+L*u*math.cos(a+.25*u),ty_+L*u*math.sin(a+.25*u),z0+zr*u**.8) for u in(0,.25,.5,.75,1)];tube(p,[.13,.11,.085,.06,.03],'bark',9);lob.append((*p[-1],R.uniform(.95,1.3)))
LF=[]
for c in lob:LF+=blob_(c[:3],(c[3],c[3],c[3]*.8),int(95*c[3]))
AP=(-7.0,-27.0);tube([(AP[0],AP[1],-.1),(AP[0],AP[1],.7),(AP[0]+.1,AP[1],1.5),(AP[0],AP[1],2.3)],[.2,.13,.11,.06],'bark');LF+=blob_((AP[0],AP[1],2.8),(1.25,1.25,1.05),150);AP2=(2.6,-27.2);tube([(AP2[0],AP2[1],-.1),(AP2[0],AP2[1],.7),(AP2[0]-.1,AP2[1],1.5),(AP2[0],AP2[1],2.2)],[.18,.12,.10,.06],'bark');LF+=blob_((AP2[0],AP2[1],2.6),(1.15,1.15,.95),140)
for i in range(16):
    a=i*2.4;h=.2+.8*((i*37)%10)/10;c=AP2 if i%2 else AP;SP_((c[0]+1.0*math.cos(a),c[1]+1.0*math.sin(a),2.2+h),.05,'red')
for x in(-4.2,-.1,.7):LF+=blob_((x,yh-.42,.38),(.42,.32,.42),60)
for i in range(9):LF+=blob_((-8.6+.25*(i%2),-18.2-i*1.2,.9),(.55,.75,.95),42);LF+=blob_((8.6-.25*(i%2),-18.2-i*1.2,.9),(.55,.75,.95),42)
cards(LF,'foliage',.27,'foliage')
TF=[]
bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');tn=[]
for _ in range(2300):
    k=R.random();x=R.uniform(-7.8,7.8);y=R.uniform(-27.9,-17.6)
    if k<.42:x=R.choice((-7.85,7.85))+R.uniform(-.25,.25)
    elif k<.6:y=-27.85+R.uniform(-.1,.35)
    elif k<.66:a=R.uniform(0,6.28);x=TC[0]+.55*math.cos(a);y=TC[1]+.55*math.sin(a)
    if 1.4<x<5.1 and y>-19.4 or 5.1<x and y<-24.7:continue
    a=R.uniform(0,3.14);w=R.uniform(.10,.20);h=w*R.uniform(.35,.75)*(1.7 if k<.6 else 1);dx,dy=math.cos(a)*w,math.sin(a)*w;f=bm.faces.new([bm.verts.new(zz(p)) for p in((x-dx,y-dy,-.005),(x+dx,y+dy,-.005),(x+dx,y+dy,h),(x-dx,y-dy,h))])
    for l,t in zip(f.loops,((0,0),(1,0),(1,1),(0,1))):l[uv].uv=t
    tn+=[(0,0,1)]*4
o=new('tuft',bm);o.data.materials.append(MAT['tuft'][0]);o['g']='tufts';o['nl']=1;OB.append(o);o.data.normals_split_custom_set(tn)
for i in range(46):
    x=R.uniform(-4.4,1.4);y=yh-R.uniform(.12,.55);h=R.uniform(.16,.34);CY((x,y,0),(x+R.uniform(-.03,.03),y,h),.004,'leaf',n=5);SP_((x,y,h),R.uniform(.022,.036),R.choice(['red','yellow','rose','paper']))
# plot
def fence(a,b):
    a,b=Vector(a),Vector(b);L=(b-a).length;n=int(L/.145);d=(b-a)/n;ax=0 if abs(d.x)>abs(d.y) else 1
    for i in range(n):
        p=a+d*(i+.5);h=1.45+R.uniform(-.02,.02);q=(.064,.011) if ax==0 else(.011,.064);B((p.x-q[0],p.y-q[1],.05),(p.x+q[0],p.y+q[1],h),'plank',bev=0)
    for z in(.35,1.15):
        o=.035;B((min(a.x,b.x)-(o if ax else 0),min(a.y,b.y)-(0 if ax else o),z),(max(a.x,b.x)+(o if ax else 0),max(a.y,b.y)+(0 if ax else o),z+.09),'plank',bev=0)
fence((-8.05,-28.1,0),(8.05,-28.1,0));fence((-8.05,-28.1,0),(-8.05,-17.1,0));fence((8.05,-28.1,0),(8.05,-17.1,0));B((-8.05,-17.14,0),(-4.72,-17.10,1.45),'plank',bev=0);B((5.52,-17.14,0),(8.05,-17.10,1.45),'plank',bev=0)
# záhradný domček
hx_0,hx_1,hy_0,hy_1=5.35,7.75,-27.6,-25.2
wxo(hy_1,hx_0,hx_1,0,1.95,'plank',1,[(6.0,6.85,0,1.80)]);wx(hy_0,hx_0,hx_1,0,1.95,'plank',-1);wyo(hx_0,hy_0,hy_1,0,1.95,'plank',-1,[(-26.8,-26.0,.95,1.6)]);wy(hx_1,hy_0,hy_1,0,1.95,'plank',1)
for x in(hx_0,hx_1):
    for y in(hy_0,hy_1):B((x-.05,y-.05,0),(x+.05,y+.05,1.97),'white',bev=.006)
B((6.0,hy_1-.03,.02),(6.85,hy_1+.01,1.80),'front',bev=.004);[B((6.06,hy_1+.005,z),(6.79,hy_1+.022,z+.10),'front',bev=.004) for z in(.2,.95,1.6)];CY((6.12,hy_1+.03,1.0),(6.12,hy_1+.03,1.14),.009,'metal')
B((hx_0-.035,-26.84,.91),(hx_0+.02,-25.96,.95),'white',bev=.004);B((hx_0-.035,-26.84,1.6),(hx_0+.02,-25.96,1.64),'white',bev=.004);B((hx_0-.035,-26.42,.95),(hx_0+.02,-26.38,1.6),'white',bev=.003);wy(hx_0+.02,-26.8,-26.0,.95,1.6,'screen',-1)
xm=(hx_0+hx_1)/2
for y in(hy_0,hy_1):
    q=[(hx_0,y,1.95),(hx_1,y,1.95),(xm,y,2.95)]
    if y==hy_1:q=q[::-1]
    me=bpy.data.meshes.new('t');me.from_pydata([zz(p) for p in q],[],[(0,1,2)]);oo=bpy.data.objects.new('t',me);S.collection.objects.link(oo);fin(oo,'plank',GG)
P([(hx_0-.25,hy_0-.25,1.74),(xm,hy_0-.25,3.02),(xm,hy_1+.25,3.02),(hx_0-.25,hy_1+.25,1.74)][::-1],'roof');P([(xm,hy_0-.25,3.02),(hx_1+.25,hy_0-.25,1.74),(hx_1+.25,hy_1+.25,1.74),(xm,hy_1+.25,3.02)][::-1],'roof');P([(hx_0-.25,hy_0-.25,1.70),(xm,hy_0-.25,2.98),(xm,hy_1+.25,2.98),(hx_0-.25,hy_1+.25,1.70)],'plank');P([(xm,hy_0-.25,2.98),(hx_1+.25,hy_0-.25,1.70),(hx_1+.25,hy_1+.25,1.70),(xm,hy_1+.25,2.98)],'plank')
CY((5.20,-24.9,0),(5.28,-25.15,1.25),.012,'walnut');B((5.12,-25.20,1.20),(5.44,-25.12,1.26),'metal',bev=.004);LA([(0,0),(.12,0),(.16,.24),(.15,.24),(.11,.02),(0,.02)],'steel',c=(7.4,-24.95,0))
# dom na strome
pz=1.95;px0,px1,py0,py1=tx_-1.15,tx_+1.25,ty_-1.05,ty_+1.15
for i in range(17):
    y=py0+i*.13;
    if abs(y+.06-ty_)<.36:B((px0,y,pz),(tx_-.36,y+.12,pz+.035),'plank',bev=0);B((tx_+.36,y,pz),(px1,y+.12,pz+.035),'plank',bev=0)
    else:B((px0,y,pz),(px1,y+.12,pz+.035),'plank',bev=0)
for y in(py0+.15,py1-.22):B((px0,y,pz-.12),(px1,y+.07,pz),'plank',bev=.004)
for x in(px0+.12,px1-.19):B((x,py0,pz-.22),(x+.07,py1,pz-.12),'plank',bev=.004);CY((x+.035,py0+.1,pz-.2),(tx_+(.2 if x>tx_ else -.2),ty_-.1,.95),.045,'bark');CY((x+.035,py1-.1,pz-.2),(tx_+(.2 if x>tx_ else -.2),ty_+.1,.95),.045,'bark')
# búdka vľavo na plošine
qx0,qx1,qy0,qy1=px0+.04,tx_+.30,py0+.04,py1-.04;qh=pz+1.25
wx(qy0,qx0,qx1,pz,qh,'plank',-1);wx(qy1,qx0,qx1,pz,qh,'plank',1);wy(qx0,qy0,qy1,pz,qh,'plank',-1);wyo(qx1,qy0,qy1,pz,qh+.25,'plank',1,[(ty_+.30,qy1-.12,pz,pz+1.12),(qy0+.18,ty_-.42,pz+.55,pz+.98)])
wx(qy0+.02,qx0,qx1,pz,qh,'plank',1);wx(qy1-.02,qx0,qx1,pz,qh,'plank',-1);wy(qx0+.02,qy0,qy1,pz,qh,'plank',1);wyo(qx1-.02,qy0,qy1,pz,qh+.25,'plank',-1,[(ty_+.30,qy1-.12,pz,pz+1.12),(qy0+.18,ty_-.42,pz+.55,pz+.98)])
P([(qx0-.2,qy0-.18,qh-.02),(qx0-.2,qy1+.18,qh-.02),(qx1+.22,qy1+.18,qh+.32),(qx1+.22,qy0-.18,qh+.32)][::-1],'roof');P([(qx0-.2,qy0-.18,qh-.05),(qx0-.2,qy1+.18,qh-.05),(qx1+.22,qy1+.18,qh+.29),(qx1+.22,qy0-.18,qh+.29)],'plank')
for a,b in(((px1-.05,py0),(px1,py0+.05)),((px1-.05,py1-.05),(px1,py1)),((qx1+.05,py0),(qx1+.10,py0+.05)),((px1-.05,ty_-.05),(px1,ty_))):B((a[0],a[1],pz),(b[0],b[1],pz+.72),'plank',bev=.004)
for z in(.35,.68):B((qx1+.05,py0+.005,pz+z),(px1,py0+.04,pz+z+.06),'plank',bev=.003);B((px1-.045,py0,pz+z),(px1-.01,ty_,pz+z+.06),'plank',bev=.003)
# rebrík
for x in(tx_+.62,tx_+1.02):CY((x,py1+.62,0),(x,py1+.02,pz+.55),.028,'plank',n=10)
for i in range(8):z=.22+i*.25;y=py1+.62-.60*z/(pz+.55);CY((tx_+.60,y,z),(tx_+1.04,y,z),.020,'plank',n=10)
B((tx_-.9,qy0+.05,pz+.45),(tx_-.5,qy1-.05,pz+.48),'plank',bev=0) if 0 else None
B((qx1+.02,ty_-.95,pz+1.02),(qx1+.03,ty_-.35,pz+1.24),'red',bev=.002)
# kosačka
mx,my=1.0,-21.9
box(zz((mx-.27,my-.36,.10)),zz((mx+.27,my+.36,.24)),'mow',GG,bev=.05,seg=5);LA([(0,0),(.15,0),(.16,.03),(.15,.12),(.11,.17),(0,.18)],'dark',c=(mx,my-.02,.24),n=36);CY((mx,my-.02,.42),(mx,my-.02,.445),.055,'mow');CY((mx+.15,my-.02,.30),(mx+.22,my-.02,.30),.035,'metal')
for x in(mx-.31,mx+.31):
    for y,r in((my-.30,.085),(my+.30,.10)):CY((x-.025,y,r),(x+.025,y,r),r,'dark',n=32);CY((x-.028,y,r),(x+.028,y,r),r*.5,'steel',n=24)
for x in(mx-.23,mx+.23):CY((x,my+.32,.20),(x,my+.98,.92),.014,'dark')
CY((mx-.23,my+.98,.92),(mx+.23,my+.98,.92),.016,'dark');CY((mx-.235,my+.68,.59),(mx+.235,my+.68,.59),.010,'dark');CY((mx+.14,my-.0,.38),(mx+.22,my+.70,.62),.004,'white');box(zz((mx-.22,my+.36,.10)),zz((mx+.22,my+.80,.40)),'suit',GG,bev=.06,seg=4)
# ---------------- pohyblivé: dvere chladničky, zadné dvere s oknom, bubon, sklá
ZO=0.
b_=G2('fdoor');b_((-.045,0,.625),(0,.652,1.85),'steel',bev=.012,seg=3);cyl((-.075,.56,.75),(-.075,.56,1.35),.009,'metal','fdoor');[cyl((-.075,.56,z),(-.04,.56,z),.006,'metal','fdoor') for z in(.78,1.32)]
for z in(.75,1.10,1.45):b_((0,.05,z),(.085,.60,z+.05),'paper',bev=.003)
for y,z,m in((.12,.80,'red'),(.22,.80,'yellow'),(.40,.80,'white'),(.15,1.15,'cush'),(.35,1.15,'teal')):cyl((.045,y,z),(.045,y,z+.16),.028,m,'fdoor')
b_=G2('gleaf')
for a,b in(((0,-.02,0),(.78,.02,.55)),((0,-.02,1.90),(.78,.02,2.03)),((0,-.02,.55),(.11,.02,1.90)),((.67,-.02,.55),(.78,.02,1.90)),((.11,-.015,1.20),(.67,.015,1.24)),((.37,-.015,.55),(.41,.015,1.90))):b_(a,b,'front',bev=.003)
for sg in(1,-1):cyl((.72,0,1.0),(.72,sg*.07,1.0),.011,'metal','gleaf');cyl((.725,sg*.065,1.0),(.61,sg*.065,1.0),.009,'metal','gleaf')
box((.11,-.004,.55),(.67,.004,1.90),'glass','gleaf',bev=0)
for a in range(9):
    c_=a*.7;box((-.05,.09*math.cos(c_)-.05,.09*math.sin(c_)-.045),(.05,.09*math.cos(c_)+.05,.09*math.sin(c_)+.045),('denim','paper','red','bluesh','teal')[a%5],'drum',bev=.03,seg=3,rot=Matrix.Rotation(c_,3,'X'))
box((LWN[0],-17.09,ZO-2.52+LWN[2]),(LWN[1],-17.085,-2.52+LWN[3]),'glass','panes',bev=0);box((KW[0],-17.09,-2.52+KW[2]),(KW[1],-17.085,-2.52+KW[3]),'glass','panes',bev=0)
GG='H'
