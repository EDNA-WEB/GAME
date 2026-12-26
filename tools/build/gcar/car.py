import sys
exec(open('lib.py').read());AT=json.load(open('gcsg.json'))
for n,c,r,m in(('pnt','5a1218',.34,.35),('chr','c9ccd0',.16,1),('blk','161617',.6,0),('rub','121213',.85,0),('hdl','b9a98a',.95,0),('dsh','2b2019',.62,0),('dsl','5c4230',.7,0),('vin','6a4c36',.55,0),('vnd','35251c',.6,0),('car','3a2c24',.98,0),('wod','7a4a26',.3,0),('irn','8a8e92',.4,.9),('ird','4a4d50',.6,.7),('tre','18181a',.9,0),('red','a81c1c',.4,0),('amb','d8791c',.3,0),('whl','e8e6df',.3,0),('gun','2a2c30',.3,.9),('grp','5a3018',.45,0),('brs','b98d3a',.3,.9),('blu','2a5c9a',.5,0),('pbl','8cb8d8',.3,0),('wht','ece8de',.8,0),('rst','6e3a20',.9,.2),('msh','b0aea6',.4,.7),('plr','c02a22',.45,0),('lth','241a16',.5,0),('mnt','3e8a62',.4,0),('dkg','2c2e30',.7,.3),('bulb','ffe2b0',.4,0)):mt(n,c,r,m)
def imgm(n,f,r):
    M=mt(n,'ffffff',r);t=M.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/home/claude/gc/'+f);M.node_tree.links.new(t.outputs[0],M.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
imgm('atl','gcsg.jpg',.45);imgm('vel','velr.jpg',.97);imgm('cro','croc.jpg',.97);mt('gls','dfe8ea',.03,0,1)
# ---------- karoséria
TOP=[(-2.25,.80),(-2.20,.90),(-2.05,.945),(-1.4,.965),(-.9,.955),(.7,.935),(.95,.925),(1.7,.865),(2.10,.815),(2.22,.76),(2.25,.70)]
BOT=[(-2.25,.42),(-2.1,.36),(-1.8,.27),(1.85,.24),(2.1,.32),(2.25,.40)]
HW=[(-2.25,.70),(-2.20,.765),(-2.0,.805),(-1.2,.838),(.6,.84),(1.6,.812),(2.05,.775),(2.20,.735),(2.25,.66)]
def sec(x,ins=0):
    t,b,w=li(TOP,x)-ins,li(BOT,x)+ins,li(HW,x)-ins;P=[]
    hh=t-b;side=[(0,.80,1),(.05,.93,1),(.16,.975,0),(.45,1.0,0),(.62,.998,0),(.80,.975,0),(.90,.952,0),(.955,.930,0),(.985,.900,0),(1,.86,0),(1.010,.60,0),(1.018,.3,0)]
    H=[(w*k,b+hh*q) for q,k,_ in side]
    return [(x,y,z) for y,z in H]+[(x,0,b+hh*1.02)]+[(x,-y,z) for y,z in H[::-1]]+[(x,0,b)]
xs=sorted(set([-2.25,-2.235,-2.21,-2.17,-2.1,2.25,2.235,2.21,2.17,2.1]+[round(-2.05+i*.1,3) for i in range(42)]))
S=[sec(x) for x in xs];body=loft(S,'pnt')
def gh(ins,m,z0=.86,zt=1.415):
    Q=[]
    for i in range(15):
        z=z0+(zt-ins-z0)*(1-(1-i/14)**1.35 if 0 else i/14);u=max(0,(z-.93)/.485);k=max(0,(z-(1.33-ins))/(zt-1.33));rd=.0 if k<=0 else .085*(1-math.sqrt(max(0,1-min(1,k)**2)))
        xf=.86-.58*u**.94-ins*1.05-rd*2.2;xr=-1.46+.46*u**1.05+ins*1.05+rd*2.2;w=.775-.150*u**1.15-ins-rd;P=[]
        rc=.10
        for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1)):
            for j in range(6):
                a=j/5*math.pi/2;a=a if sx*sy>0 else math.pi/2-a;cx=(xf-rc) if sx>0 else (xr+rc);P.append((cx+sx*rc*math.cos(a),sy*(w-rc*.62+rc*.62*math.sin(a)),z))
        Q.append(P)
    return loft(Q,m)
boo(body,gh(0,'pnt'),'UNION')
ROOF=lambda x:1.415
# vnútro kabíny a kufra
cab=loft([[(x,s*(li(HW,x)-.115)*k,z) for s,k,z in((1,1,.30),(1,1,.90),(1,.96,.955),(-1,.96,.955),(-1,1,.90),(-1,1,.30))] for x in(-1.33,-1.1,-.5,.1,.5,.66)],'vnd');boo(cab,gh(.042,'hdl',.90),'UNION')
boo(body,cab);tr=prism([(-2.13,.40),(-1.40,.40),(-1.40,.925),(-2.0,.905),(-2.13,.86)],'y',-.64,.64,'car');boo(body,tr)
en=bx((.80,-.60,.42),(2.02,.60,.80),'blk',0,None);boo(body,en)
fl=bx((-2.0,-.60,.05),(1.98,.60,.275),'dkg',0,None);boo(body,fl) # spodok
for x in(1.32,-1.28):
    for s in(1,-1):boo(body,cy((x,s*.46,.335),(x,s*1.0,.335),.375,'blk',None,40))
# okná
def side_y(z):return .775-.150*max(0,(z-.93)/.485)**1.15
W1=[(.60,.975),(.245,1.305),(.19,1.335),(-.155,1.342),(-.170,.975)];W2=[(-.265,.975),(-.255,1.342),(-.80,1.335),(-.90,1.295),(-1.055,.985)]
for P in(W1,W2):boo(body,prism(P,'y',-1.2,1.2,'blk'))
def slab(a,b,wa,wb,m='blk',t=.16):
    a,b=Vector((a[0],0,a[1])),Vector((b[0],0,b[1]));n=Vector((-(b-a).z,0,(b-a).x)).normalized()*t;V=[]
    for q,w in((a,wa),(b,wb)):
        for s in(1,-1):
            for k in(1,-1):V.append(q+n*k+Vector((0,s*w,0)))
    o=norms(ob('sl',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m));mod(o,'BEVEL',width=.03,segments=3,limit_method='ANGLE');return o
WSH=((.775,.985),(.325,1.355));RWN=((-1.385,.995),(-1.045,1.352))
boo(body,slab(*WSH,.665,.545));boo(body,slab(*RWN,.63,.53))
# skla
def pane(P,s,g='gxG',ins=-.012):
    c=Vector((sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P)));Q=[]
    for p in P:q=Vector(p);q=q+(q-c).normalized()*.012;Q.append((q[0],s*(side_y(q[1])-.022),q[1]))
    ob('gl',Q,[tuple(range(len(Q)))],'gls',g,sm=0)
def pan2(a,b,wa,wb,g='gxG'):
    d=.012;ob('gl',[(a[0]-.012,-wa-d,a[1]-.004),(a[0]-.012,wa+d,a[1]-.004),(b[0]-.012,wb+d,b[1]-.004),(b[0]-.012,-wb-d,b[1]-.004)],[(0,1,2,3)],'gls',g,sm=0)
pane(W1,-1);pane(W2,1);pane(W2,-1);pane(W1,1,'gxE')
pan2(WSH[0],WSH[1],.665,.545)
d_=.012;ob('gl',[(RWN[0][0]+.012,-.64,RWN[0][1]-.004),(RWN[0][0]+.012,.64,RWN[0][1]-.004),(RWN[1][0]+.012,.54,RWN[1][1]-.004),(RWN[1][0]+.012,-.54,RWN[1][1]-.004)],[(0,1,2,3)],'gls','gxG',sm=0)
# škáry a oddelené diely
def inset(P,d):
    n=len(P);A=[Vector(p) for p in P];ar=sum(A[i].x*A[(i+1)%n].y-A[(i+1)%n].x*A[i].y for i in range(n));sg=1 if ar>0 else -1;O=[]
    for i in range(n):
        a,b,c=A[i-1],A[i],A[(i+1)%n];u=(b-a).normalized();v=(c-b).normalized();n1=Vector((-u.y,u.x))*sg;n2=Vector((-v.y,v.x))*sg;m=(n1+n2);m=m/max(.3,m.dot(n1)) if m.length>1e-6 else n1;O.append(b+m*d)
    return O
D1=[(.70,.335),(.70,.93),(.262,1.352),(-.212,1.36),(-.215,.335)];D2=[(-.215,.335),(-.212,1.36),(-.82,1.352),(-.95,1.30),(-1.10,.95),(-.93,.70),(-.86,.55),(-.84,.335)]
def ring(P,ax,a,b,w=.006,m='blk'):o=prism(P,ax,a,b,m);boo(o,prism(inset(P,w),ax,a-.01 if a<b else a+.01,b+.01 if b>a else b-.01,m));return o
def groove(P,ys,dpt):# škára v boku: plochu vezmi z odsadeného tela
    boo(body,ring(P,'y',ys*.35,ys*1.2) if dpt else None)
skin=dup(body);skin.data.transform(Matrix.Diagonal((1,.972,1,1)))
for P,s in((D1,-1),(D2,1),(D2,-1)):
    c=ring(P,'y',s*.40,s*1.2);boo(c,skin,'DIFFERENCE',1);boo(body,c)
skz=dup(body);skz.data.transform(Matrix.Translation((0,0,-.022)))
HO=[(.90,-.70),(1.98,-.665),(2.13,-.55),(2.13,.55),(1.98,.665),(.90,.70)]
c=ring(HO,'z',.70,1.1);boo(c,skz,'DIFFERENCE',1);boo(body,c)
# dvere vodiča: skutočný diel
dp=prism(inset(D1,.004),'y',.44,1.3,'pnt');door=dup(body);boo(door,dp,'INTERSECT',1);boo(body,prism(D1,'y',.44,1.3,'blk'));bpy.data.objects.remove(dp)
TL=[(-1.47,.62),(-2.215,.62),(-2.215,-.62),(-1.47,-.62)]
tp=prism(inset(TL,.004),'z',.66,1.2,'pnt');lid=dup(body);boo(lid,tp,'INTERSECT',1);boo(body,prism(TL,'z',.66,1.2,'blk'));bpy.data.objects.remove(tp)
for o in(skin,skz):bpy.data.objects.remove(o)
def fin(o,g,m=.5):
    act(o);bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28));GR.setdefault(g,[]).append(o)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-5);bm.to_mesh(o.data);bm.free()
fin(body,'gxB');fin(door,'gxD');fin(lid,'gxT')
G='gxB'
bx((-1.33,-.62,.945),(-1.40,.62,.955),'blk',0,None)
# lišty, nárazníky, svetlá
for s in(1,-1):
    f=lambda x,z=.0:(x,s*(li(HW,x)*1.0+.004),.585+z)
    for a,b,g in((-2.10,-1.70,G),(-.80,-.235,G),(-.195,.68,G if s<0 else 'gxD'),(.72,.90,G)):
        n=max(2,int(abs(b-a)/.1));P=[f(a+(b-a)*i/n) for i in range(n+1)];loft([[(p[0],p[1]+s*u,p[2]+v) for u,v in((-.012,-.022),(.008,-.022),(.013,0),(.008,.022),(-.012,.022))] for p in P],'chr',g)
    for P,g in((W1,G if s<0 else 'gxD'),(W2,G)):
        Q=[(p[0],s*(side_y(p[1])+.001),p[1]) for p in inset(P,-.004)];tb(Q,.0065,'chr',g,6,cl=1)
    for x,g in((-.02,G if s<0 else 'gxD'),(-.74,G)):
        bx((x-.075,s*.842,.775),(x+.075,s*.858,.80),'chr',.006,g);bx((x-.065,s*.80,.755),(x+.065,s*.842,.815),'blk',.004,g) if 0 else None
        for q in(-.065,.065):bx((x+q-.012,s*.82,.772),(x+q+.012,s*.848,.803),'chr',.004,g)
    # zrkadlo
    g=G if s<0 else 'gxD';o=ob('m',[],[],'chr');bpy.data.objects.remove(o)
    with at((.60,s*.90,1.005)):
        la([(0,-.03),(.055,-.028),(.075,-.01),(.078,.012),(.07,.02),(.066,.012),(0,.012)],'chr',ax='x',g=g,n=24);cy((-.0,-s*.02,-.02),(.02,-s*.12,-.045),.012,'chr',g,10)
    # svetlá
    for k,r in((.565,.083),(.385,.075)):
        c=(2.243-.008*(k>.5),s*k,.615);la([(r+.012,-.05),(r+.014,.018),(r+.004,.028),(r-.004,.016)],'chr',c,'x',G,32);la([(r-.002,.012),(r*.7,.026),(r*.3,.034),(0,.036)],'whl',c,'x','gxH',28)
    bx((2.12,s*.70,.53),(2.205,s*.765,.70),'amb',.012,G)
    with at((-2.252,s*.555,.70)):bx((-.02,-.135,-.075),(.03,.135,.075),'chr',.012,G);bx((-.030,-.125,-.065),(0,.055,.065),'red',.008,'gxR') if s>0 else bx((-.030,-.055,-.065),(0,.125,.065),'red',.008,'gxR');bx((-.030,.062,-.065),(0,.125,.065),'amb',.008,G) if s>0 else bx((-.030,-.125,-.065),(0,-.062,.065),'amb',.008,G)
    bx((-2.262,s*.30-.05,.655),(-2.235,s*.30+.05,.70),'whl',.006,G)
bx((2.19,-.30,.545),(2.256,.30,.69),'blk',.01,G)
for i in range(13):bx((2.245,-.29+i*.0483-.004,.55),(2.268,-.29+i*.0483+.004,.685),'chr',.002,G,1)
bx((2.245,-.305,.682),(2.274,.305,.70),'chr',.005,G);bx((2.245,-.305,.54),(2.274,.305,.553),'chr',.005,G)
def bump(sx,z):
    P=[(1.80,.835),(2.0,.845),(2.16,.80),(2.27,.70),(2.315,.45),(2.325,0)];P=[(p[0],p[1]) for p in P];Q=P+[(a,-b) for a,b in P[-2::-1]];Q=[Vector((sx*a,b,z)) for a,b in smooth([(a,b,0) for a,b in Q],5) for _ in [0]] if 0 else [Vector((sx*p.x,p.y,z)) for p in smooth([(a,b,0) for a,b in Q],5)];C=[(-.035,-.055),(.0,-.062),(.018,-.045),(.024,0),(.018,.045),(0,.062),(-.035,.055)];S=[]
    for i,p in enumerate(Q):t=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized();n=Vector((t.y,-t.x,0));n=n if n.dot(Vector((p.x-0,p.y*1.5,0)))>0 else -n;S.append([p+n*u+Vector((0,0,v)) for u,v in C])
    loft(S,'chr',G);S=[[p+(Vector((p.x,p.y*1.4,0)).normalized())*.0+Vector((0,0,v))+((Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized().cross(Vector((0,0,1)))*(1 if ((Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).cross(Vector((0,0,1)))).dot(Vector((p.x,p.y*1.5,0)))>0 else -1))*u for u,v in((.015,-.018),(.031,-.013),(.031,.013),(.015,.018))] for i,p in enumerate(Q)];loft(S,'rub',G)
bump(1,.435);bump(-1,.455)
bx((2.335,-.235,.375),(2.366,.235,.495),'chr',.005,G);pl('plate',(2.3675,0,.435),(0,1,0),(0,0,1),.44,.095,g=G);bx((-2.262,-.24,.55),(-2.250,.24,.655),'blk',.004,G) if 0 else None
with at((-2.268,0,.60)):bx((0,-.235,-.06),(.02,.235,.06),'chr',.006,G);pl('plate',(-.002,0,0),(0,-1,0),(0,0,1),.44,.095,g=G)
# kľučka kufra, stierače, anténa, výfuk
bx((-2.258,-.05,.775),(-2.20,.05,.80),'chr',.008,'gxT');la([(0,-.012),(.012,-.01),(.012,0),(0,.002)],'chr',(-2.235,0,.735),'x','gxT',14) if 0 else None
for y in(.40,-.22):tb([(.86,y,.945),(.80,y-.02,.985),(.58,y-.30,1.165)],.006,'blk',G,6);tb([(.68,y-.42,1.09),(.505,y-.20,1.232)],.007,'rub',G,6)
tb([(1.0,-.70,.90),(1.0,-.705,.96),(.80,-.72,1.70)],lambda t:.005-.003*t,'chr',G,6)
tb([(-1.9,-.52,.25),(-2.33,-.52,.26)],.026,'irn',G,14);tb([(-2.329,-.52,.26),(-2.31,-.52,.26)],.021,'blk',G,14)
# koleso: stred v pôvode, os y von
la([(.20,-.09),(.255,-.095),(.295,-.085),(.310,-.055),(.312,0),(.310,.055),(.295,.085),(.255,.095),(.215,.085),(.205,.06),(.205,-.06),(.20,-.09)],'tre',ax='y',g='gxW',n=48)
la([(.205,-.07),(.203,.06),(.212,.075),(.218,.080),(.208,.086),(.196,.062),(.175,.040),(.12,.050),(.0,.052)],'irn',ax='y',g='gxW',n=48)
la([(.252,.0935),(.236,.0945)],'wht',ax='y',g='gxW',n=48)
la([(.178,.050),(.182,.066),(.170,.074),(.150,.070),(.140,.062),(.085,.070),(.060,.082),(.030,.092),(0,.094)],'chr',ax='y',g='gxW',n=48)
for k in range(12):
    with at(rot=(0,k*30,0)):bx((-.012,.058,.098),(.012,.074,.138),'blk',.005,'gxW',2)
exec(open('inn.py').read())
