# kapitola 2: c2K jedáleň, c2B suterén (x -210), c2L šatňa (x -240) + dynamické kusy
_s=open('/home/claude/g/c1.py').read();exec(_s[:_s.index("# ================================================================ kumbál")])
exec(open('/home/claude/g/sch9.py').read().split("def poster(")[0].split("LT=[]\n")[1]) if 0 else None
_q=open('/home/claude/g/sch9.py').read()
for n in('band','wall','jamb','wind','bin_','light'):_grab(_q,n)
A2=json.load(open('c2sg.json'));AT.update(A2);LT=[]
for n in('terr','wtl','lam','grim','rust','brst'):pass
mt('terr',tex='terr.jpg',r=.26,scale=(2.,2.));mt('wtl',tex='wtl.jpg',nrm='wtl_n.jpg',r=.20,scale=(1.2,1.2));mt('lam',tex='lam.jpg',r=.32,scale=(1.6,1.6));mt('grim',tex='grim.jpg',nrm='grim_n.jpg',r=.9,scale=(3.,3.));mt('rust',tex='rust.jpg',r=.55,scale=(.8,.8));mt('brst',tex='brst.jpg',r=.30,metal=0,scale=(1.,1.));mt('c2sg',tex='c2sg.jpg',r=.55)
mt('c2me',tex='c2sg.jpg',r=.5,emit=None);mt('acou',s('e2dfd4'),.95);mt('orgp',s('d9702c'),.45);mt('navy',s('22344c'),.5);mt('mstd',s('d8a437'),.5);mt('milk',s('f2f0ea'),.4);mt('jell',s('c22c3a'),.12);mt('patt',s('4a2c1a'),.8);mt('lett',s('6fa03c'),.7);mt('ches',s('f0b03a'),.5);mt('bunb',s('d9984e'),.7)
S2=lambda n,p,g=None:sg1(n,p,g,'c2sg')
wall2=lambda ax,p,a,b,h,sg,ops=(),lo='wtl',up='cream',z1=1.55:( [band(wxo if ax=='x' else wyo,p,a,b,0,z1,lo,sg,ops),band(wxo if ax=='x' else wyo,p,a,b,z1,z1+.05,'teal',sg,ops),band(wxo if ax=='x' else wyo,p,a,b,z1+.05,h,up,sg,ops)])
if 'wyo' not in globals():
    def wyo(x,a,b,z0,z1,m,sg,ops):
        c=a
        for o in sorted(ops):
            if o[0]>c:wy(x,c,o[0],z0,z1,m,sg)
            if o[2]>z0:wy(x,o[0],o[1],z0,o[2],m,sg)
            if o[3]<z1:wy(x,o[0],o[1],o[3],z1,m,sg)
            c=o[1]
        if c<b:wy(x,c,b,z0,z1,m,sg)
_wy0=wy
def wy(x,y0,y1,z0,z1,m,sg):
    sc={'wtl':1.2,'grim':3.}.get(m)
    if not sc:return _wy0(x,y0,y1,z0,z1,m,sg)
    p=[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)] if sg>0 else [(x,y1,z0),(x,y0,z0),(x,y0,z1),(x,y1,z1)];a,b=(y0/sc,y1/sc) if sg>0 else (-y1/sc,-y0/sc);quad([zz(q) for q in p],m,GG,uv=((a,z0/sc),(b,z0/sc),(b,z1/sc),(a,z1/sc)))
globals()['wy']=wy
SPh=lambda x,y,z,r,m,sz=1.:LA([(r*math.sin(t),-r*math.cos(t)*sz) for t in [k*math.pi/8 for k in range(9)]],m,c=(x,y,z),n=16)
def topd(n,x,y,z,r,k=20,rz=0.): # kruh s textúrou jedla
    u=AT[n];cx,cy=(u[0]+u[2])/2,(u[1]+u[3])/2;ru=(u[2]-u[0])*.47;p=[(x+r*math.cos(i/k*6.2832),y+r*math.sin(i/k*6.2832)) for i in range(k)]
    for i in range(k):
        a,b=i/k*6.2832,(i+1)/k*6.2832;q=lambda t:(cx+ru*math.cos(t),cy+ru*math.sin(t));m_=(a+b)/2
        quad([zz((x,y,z+rz)),zz((x+r*math.cos(a),y+r*math.sin(a),z)),zz((x+r*math.cos(m_),y+r*math.sin(m_),z)),zz((x+r*math.cos(b),y+r*math.sin(b),z))],'c2sg',GG,uv=((cx,cy),q(a),q(m_),q(b)))
def topq(n,x0,y0,x1,y1,z):S2(n,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)])
def plate(x,y,z,r=.105):LA([(0,0),(r*.6,0),(r,.018),(r*.98,.022),(r*.62,.006),(0,.006)],'milk',c=(x,y,z),n=26)
def bowl(x,y,z,r=.08):LA([(0,0),(r*.5,0),(r*.9,.03),(r,.058),(r*.95,.058),(r*.8,.03),(0,.012)],'milk',c=(x,y,z),n=24)
def tray(x,y,z,c='orgp',w=.21,h=.15):
    B((x-w,y-h,z),(x+w,y+h,z+.008),c,bev=.004)
    for a in((x-w,y-h,x+w,y-h+.012),(x-w,y+h-.012,x+w,y+h),(x-w,y-h,x-w+.012,y+h),(x+w-.012,y-h,x+w,y+h)):B((a[0],a[1],z),(a[2],a[3],z+.020),c,bev=.004)
def carton(x,y,z):B((x-.03,y-.03,z),(x+.03,y+.03,z+.075),'milk',bev=.002);P([(x-.03,y-.03,z+.075),(x+.03,y-.03,z+.075),(x+.03,y,z+.10),(x-.03,y,z+.10)],'navy');P([(x-.03,y+.03,z+.075),(x+.03,y+.03,z+.075),(x+.03,y,z+.10),(x-.03,y,z+.10)][::-1],'navy');B((x-.0305,y-.0305,z+.02),(x+.0305,y+.0305,z+.05),'navy',bev=0)
def burger(x,y,z):
    LA([(0,0),(.048,0),(.054,.010),(.050,.020),(0,.020)],'bunb',c=(x,y,z),n=22);LA([(0,0),(.056,0),(.060,.004),(.055,.008),(0,.008)],'lett',c=(x,y,z+.020),n=11);LA([(0,0),(.054,0),(.056,.009),(.052,.018),(0,.018)],'patt',c=(x,y,z+.027),n=22);B((x-.050,y-.050,z+.045),(x+.050,y+.050,z+.049),'ches',bev=.001)
    LA([(.055,0),(.058,.012),(.053,.026)],'bunb',c=(x,y,z+.049),n=22);topd('bun',x,y,z+.075,.0535,22,.014)
def fries(x,y,z):B((x-.04,y-.03,z),(x+.04,y+.03,z+.035),'red',bev=.004);[B((x-.034+i*.0085,y-.020+(j*.016),z+.02),(x-.027+i*.0085,y-.013+(j*.016),z+.055+.022*R.random()),'ches',bev=0) for i in range(8) for j in range(3)]
def meal(k,x,y,z,c=None):
    tray(x,y,z,c or R.choice(['orgp','teal','navy']));z+=.008
    if k==1:plate(x-.06,y+.01,z);burger(x-.07,y+.02,z+.006);fries(x-.03,y-.07,z+.004);carton(x+.15,y+.08,z);cup_(x+.12,y-.04,z,'jell')
    elif k==2:plate(x-.05,y,z,.12);topd('spag',x-.05,y,z+.014,.092,22,.030);carton(x+.15,y+.07,z);SPh(x+.13,y-.06,z+.03,.032,'red')
    elif k==3:bowl(x-.06,y+.01,z,.10);topd('stew',x-.06,y+.01,z+.046,.090,22,.004);B((x+.06,y-.10,z),(x+.17,y-.04,z+.035),'bunb',bev=.014);carton(x+.15,y+.07,z)
    if k:B((x-.19,y-.13,z),(x-.03,y-.120,z+.002),'metal',bev=0)
def cup_(x,y,z,m):LA([(0,0),(.026,0),(.034,.05),(.031,.05),(.024,.006),(0,.006)],'glass',c=(x,y,z),n=16);LA([(0,.006),(.025,.006),(.031,.040),(0,.044)],m,c=(x,y,z),n=16)
# ================================================================ jedáleň (rovnaký pôdorys)
GG='c2K';ZO=0.;kx0,kx1,ky0,ky1,kh=30.2,50.,-10.,9.,4.2
hq(kx0,kx1,ky0,ky1,0,'terr');SW=[(32.+i*3.6,34.8+i*3.6,.8,3.3) for i in range(5)];EW=[(-8.6+i*3.6,-5.8+i*3.6,.8,3.3) for i in range(3)]
wall2('y',kx0,ky0,ky1,kh,1,[(-1.,1.,0,2.3)]);wall2('y',kx1,ky0,ky1,kh,-1,EW);wall2('x',ky0,kx0,kx1,kh,1,SW);wall2('x',ky1,kx0,kx1,kh,-1,())
for a,b,c,d in SW:wind('x',ky0,-1,a,b,c,d,.3)
for a,b,c,d in EW:wind('y',kx1,1,a,b,c,d,.3)
B((kx0,ky0,0),(kx1,ky0+.02,.12),'dark',bev=0);B((kx1-.02,ky0,0),(kx1,ky1,.12),'dark',bev=0);B((kx0,ky0,0),(kx0+.02,-1.,.12),'dark',bev=0);B((kx0,1.,0),(kx0+.02,ky1,.12),'dark',bev=0)
# kazetový strop, svetlá, potrubie vzduchotechniky
hq(kx0,kx1,ky0,ky1,kh,'acou',False)
for i in range(1,17):B((kx0+i*1.2-.012,ky0,kh-.02),(kx0+i*1.2+.012,ky1,kh),'white',bev=0)
for i in range(1,16):B((kx0,ky0+i*1.2-.012,kh-.02),(kx1,ky0+i*1.2+.012,kh),'white',bev=0)
for x in(34.1,38.4,42.7,47.0):
    for y in(-7.6,-4.,-.4):
        for sg in(-1,1):CY((x+sg*.7,y,kh),(x+sg*.7,y,3.02),.006,'dark',n=5)
        B((x-.95,y-.11,2.96),(x+.95,y+.11,3.02),'navy',bev=.01);B((x-.90,y-.085,2.945),(x+.90,y+.085,2.962),'glow',bev=0);LTS.append(('c2K',x,y,2.90,1))
CY((kx0+.3,3.3,3.72),(kx1-.2,3.3,3.72),.24,'brst',n=28);[CY((x,3.3,3.72),(x+.05,3.3,3.72),.255,'steel',n=28) for x in(33.,36.5,40.,43.5,47.)]
for x in(34.8,38.3,41.8,45.3):B((x-.35,3.02,3.44),(x+.35,3.58,3.52),'steel',bev=.01);[B((x-.32,3.06+i*.1,3.425),(x+.32,3.09+i*.1,3.45),'dark',bev=0) for i in range(5)]
# stoly
RR=random.Random(5);TB=[]
for i in range(4):
    for j in range(3):
        x=32.6+i*4.3;y=-7.6+j*3.6;TB.append((x,y));B((x,y-.45,.712),(x+3.0,y+.45,.745),'lam',bev=.006);B((x-.008,y-.458,.716),(x+3.008,y+.458,.741),'dark',bev=.004)
        for a in(.45,2.45):B((x+a,y-.04,0),(x+a+.08,y+.04,.71),'navy',bev=.006);B((x+a-.02,y-.42,0),(x+a+.10,y+.42,.05),'navy',bev=.01);B((x+a,y-.75,.30),(x+a+.07,y+.75,.36),'navy',bev=.008);[CY((x+a+.035,y+sg*.78,.33),(x+a+.035,y+sg*.78,.40),.035,'navy',n=10) for sg in(-1,1)]
        for sg in(1,-1):B((x+.02,y+sg*.80-.15,.40),(x+2.98,y+sg*.80+.15,.44),'orgp' if (i+j)%2 else 'teal',bev=.018)
        for q in range(3):
            for sg in(-1,1):
                if (i,j)==(3,2) and q>0:continue
                k=RR.choice([1,1,2,2,3,3,0]);meal(k,x+.6+q*.95+RR.uniform(-.05,.05),y+sg*.22,.746)
        if RR.random()<.7:cup_(x+1.1+RR.random(),y+RR.uniform(-.03,.03),.746,'jell')
        B((x+.05,y-.05,.746),(x+.12,y+.05,.86),'brst',bev=.004)
        if RR.random()<.6:SPh(x+1.5+RR.random(),y+.02,.775,.03,'red')
# výdaj: pult, vitrína, jedlá, digestor, menu
B((34.,5.95,0),(46.,6.8,.88),'brst',bev=.01);B((33.95,5.90,.10),(46.05,5.955,.80),'wtl',bev=0);B((33.9,5.70,.88),(46.1,6.9,.92),'brst',bev=.008);[CY((33.95,y,.80),(46.05,y,.80),.014,'steel',n=8) for y in(5.52,5.62)];[B((x,5.50,.78),(x+.03,5.95,.80),'steel',bev=0) for x in(34.2,37.,40.,43.,45.8)]
WL=['bun','frie','spag','stew','mash','sala','stew','spag']
for i,n in enumerate(WL):
    x=34.45+i*1.45;B((x-.06,6.0,.905),(x+1.22,6.74,.930),'steel',bev=.006);B((x,6.05,.931),(x+1.16,6.69,.932),'dark',bev=0)
    if n=='bun':[burger(x+.12+a*.155,6.15+b*.17,.932) for a in range(7) for b in range(3)]
    elif n=='frie':
        topq('frie',x+.01,6.06,x+1.15,6.68,.955);[B((x+.05+RR.random()*1.0,6.1+RR.random()*.5,.955),(x+.06+RR.random()*1.05,6.11+RR.random()*.52,.965),'ches',bev=0) if 0 else None for _ in range(1)]
        for _ in range(90):a,b,t=x+.08+RR.random()*1.,6.12+RR.random()*.5,RR.random()*3.1;CY((a-.03*math.cos(t),b-.03*math.sin(t),.957+RR.random()*.03),(a+.03*math.cos(t),b+.03*math.sin(t),.960+RR.random()*.03),.005,'ches',n=4)
    else:
        for h in(0,1):
            u=AT[n];n0=6;x_=x+.02+h*.57;hh=.03+.02*(n in('mash','sala','spag'))
            for a in range(n0):
                for b in range(n0):
                    f=lambda p,q:(x_+.55*p/n0,6.07+.60*q/n0,.945+hh*math.sin(math.pi*p/n0)*math.sin(math.pi*q/n0)*(1+.35*math.sin(p*2.1+q*1.7)));g=lambda p,q:(u[0]+(u[2]-u[0])*p/n0,u[1]+(u[3]-u[1])*q/n0);quad([zz(f(a,b)),zz(f(a+1,b)),zz(f(a+1,b+1)),zz(f(a,b+1))],'c2sg',GG,uv=(g(a,b),g(a+1,b),g(a+1,b+1),g(a,b+1)))
        CY((x+.9,6.3,.97),(x+1.05,6.9,1.12),.007,'steel',n=6)
for x in[34.1+i*1.7 for i in range(8)]:tube([(x,6.86,.92),(x,6.86,1.42),(x,6.72,1.55),(x,6.0,1.52)],[.012]*4,'steel',8)
P([(34.,5.98,1.525),(46.1,5.98,1.525),(46.1,6.84,1.555),(34.,6.84,1.555)],'glass');P([(34.,5.76,1.18),(46.1,5.76,1.18),(46.1,5.98,1.52),(34.,5.98,1.52)],'glass');CY((33.95,5.98,1.525),(46.1,5.98,1.525),.010,'steel',n=8)
for i in range(6):x=35.2+i*2.0;CY((x,6.35,2.6),(x,6.35,2.02),.006,'dark',n=5);LA([(.02,.12),(.05,.10),(.12,.0),(.115,.0),(.045,.09),(.02,.11)],'red',c=(x,6.35,1.92),n=22);LA([(0,-.03),(.03,-.02),(.035,.01),(0,.05)],'glow',c=(x,6.35,1.95),n=10);LTS.append(('c2K',x,6.35,1.86,2))
B((33.9,6.0,2.6),(46.1,6.10,3.35),'navy',bev=.02)
for i,n in enumerate(('mn1','mn2','mn3')):x=34.9+i*3.5;S2(n,[(x,5.992,2.64),(x+3.0,5.992,2.64),(x+3.0,5.992,3.31),(x,5.992,3.31)]);[CY((x+q,5.7,3.55),(x+q,5.86,3.42),.03,'dark',n=10) for q in(.6,2.4)];LTS.append(('c2K',x+1.5,5.55,3.3,3))
# kuchyňa za pultom
B((34.,8.3,0),(46.,8.95,.90),'brst',bev=.008);B((34.,8.25,.90),(46.,8.97,.93),'brst',bev=.006)
for i in range(8):B((34.2+i*1.48,8.292,.12),(35.5+i*1.48,8.302,.80),'steel',bev=.004);CY((34.4+i*1.48,8.27,.70),(35.3+i*1.48,8.27,.70),.010,'metal',n=6)
for i in range(3):LA([(0,0),(.19,0),(.20,.26),(.215,.27),(.18,.28),(.175,.03),(0,.02)],'steel',c=(35.+i*.62,8.62,.93),n=26);topd(('stew','stew','mash')[i],35.+i*.62,8.62,1.14,.17)
B((37.,8.35,.93),(38.6,8.92,.96),'dark',bev=.004);[LA([(0,0),(.13,0),(.14,.12),(.13,.12),(0,.01)],'dark',c=(37.4+i*.7,8.62,.965),n=22) for i in range(2)]
B((34.6,8.0,2.35),(39.,8.98,2.5),'brst',bev=.02);P([(34.6,8.0,2.5),(39.,8.0,2.5),(38.4,8.4,3.1),(35.2,8.4,3.1)],'brst');P([(39.,8.0,2.5),(39.,8.98,2.5),(38.4,8.98,3.1),(38.4,8.4,3.1)],'brst');P([(34.6,8.98,2.5),(34.6,8.0,2.5),(35.2,8.4,3.1),(35.2,8.98,3.1)],'brst');B((36.3,8.5,3.1),(37.3,8.98,4.2),'brst',bev=.02)
B((40.4,8.2,0),(42.0,8.98,2.05),'brst',bev=.02);[B((40.45+i*.78,8.18,.1),(41.18+i*.78,8.21,1.98),'steel',bev=.006) for i in(0,1)];[CY((41.08+i*.2,8.15,.9),(41.08+i*.2,8.15,1.3),.012,'dark',n=8) for i in(0,1)]
for z in(1.55,1.95):
    B((42.6,8.6,z),(45.8,8.96,z+.03),'steel',bev=.004)
    for i in range(9):x=42.8+i*.34;LA([(0,0),(.10,0),(.11,.02+.02*(i%4)*2),(0,.02+.04*(i%4))],('milk','steel','orgp')[i%3],c=(x,8.78,z+.03),n=18)
for i in range(14):B((33.0,6.95+0*i,.92+i*.022),(33.42,7.25,.936+i*.022),'orgp' if i%3 else 'teal',bev=.004)
B((32.9,6.9,0),(33.55,7.35,.915),'brst',bev=.01);B((33.0,6.0,0),(33.9,6.1,1.0),'wtl',bev=0);B((46.1,5.95,0),(50,6.05,1.0),'wtl',bev=0);B((46.1,5.90,1.0),(50,6.10,1.04),'lam',bev=.004);B((33.0,5.95,1.0),(33.9,6.15,1.04),'lam',bev=.004)
# nástenná maľba, plagáty, hodiny, automaty, koše
S2('mural',[(30.215,-9.4,1.75),(30.215,-1.6,1.75),(30.215,-1.6,3.7),(30.215,-9.4,3.7)][::-1] if 0 else [(30.215,-1.6,1.75),(30.215,-9.4,1.75),(30.215,-9.4,3.7),(30.215,-1.6,3.7)])
for i,n in enumerate(('ps1','ps2','ps3')):y=5.6-i*1.35;S2(n,[(30.215,y,1.75),(30.215,y-.95,1.75),(30.215,y-.95,3.02),(30.215,y,3.02)])
S2('clk2',[(30.215,.35,2.75),(30.215,-.35,2.75),(30.215,-.35,3.45),(30.215,.35,3.45)])
for y in(2.6,):
    B((49.15,y,0),(49.98,y+1.1,1.95),'red',bev=.02);S2('vend',[(49.142,y+1.07,.25),(49.142,y+.03,.25),(49.142,y+.03,1.88),(49.142,y+1.07,1.88)]);LTS.append(('c2K',48.9,y+.55,1.2,4));sol(49.1,y,50,y+1.1,2)
    B((49.2,y+1.25,0),(49.98,y+2.2,1.90),'navy',bev=.02);B((49.19,y+1.33,.9),(49.2,y+2.1,1.75),'glow',bev=0);sol(49.1,y+1.2,50,y+2.2,2)
for x,y in((31.,-9.4),(31.,4.9),(49.4,4.9)):LA([(0,0),(.21,0),(.24,.74),(.25,.74),(.25,.78),(.20,.80),(.14,.80),(.14,.74),(0,.74)],'brst',c=(x,y,0),n=26)
# vlajočky na lankách
for y in(-9.,1.6):
    n=34
    for i in range(n):
        a=30.6+i*.565;z=3.75-.22*math.sin(math.pi*((i%11.33)/11.33));P([(a,y,z),(a+.40,y,z),(a+.2,y+.01,z-.36),(a+.2,y+.01,z-.36)],('orgp','teal','mstd','navy')[i%4]);P([(a+.40,y-.001,z),(a,y-.001,z),(a+.2,y+.009,z-.36),(a+.2,y+.009,z-.36)],('orgp','teal','mstd','navy')[i%4])
# ================================================================ suterén: kotolňa + Frankov kút
GG='c2B';bx=-210.;X0,X1,Y0,Y1,H_=bx-4.,bx+4.,-3.,3.,2.7
hq(X0,X1,Y0,Y1,0,'concr');hq(X0,X1,Y0,Y1,H_,'concr',False);wx(Y0,X0,X1,0,H_,'grim',1);wxo(Y1,X0,X1,0,H_,'grim',-1,[(bx-1.6,bx-.5,1.95,2.5)]);wy(X0,Y0,Y1,0,H_,'brick',1);wyo(X1,Y0,Y1,0,H_,'grim',-1,[(.9,2.3,0,2.25)])
hq(bx-1.6,bx-.5,Y1,Y1+.35,1.95,'concr');hq(bx-1.6,bx-.5,Y1,Y1+.35,2.5,'concr',False);wy(bx-1.6,Y1,Y1+.35,1.95,2.5,'concr',1);wy(bx-.5,Y1,Y1+.35,1.95,2.5,'concr',-1);P([(bx-1.6,Y1+.35,1.95),(bx-.5,Y1+.35,1.95),(bx-.5,Y1+.35,2.5),(bx-1.6,Y1+.35,2.5)][::-1] if 0 else [(bx-.5,Y1+.34,1.95),(bx-1.6,Y1+.34,1.95),(bx-1.6,Y1+.34,2.5),(bx-.5,Y1+.34,2.5)],'outq' if 'outq' in MAT else 'glow');P([(bx-1.6,Y1+.34,1.95),(bx-.5,Y1+.34,1.95),(bx-.5,Y1+.34,2.5),(bx-1.6,Y1+.34,2.5)],'outq' if 'outq' in MAT else 'glow')
for i in range(5):CY((bx-1.45+i*.2,Y1+.05,1.95),(bx-1.45+i*.2,Y1+.05,2.5),.012,'rust',n=6)
# schodisko hore za otvorom
for i in range(12):B((X1+i*.27,.9,i*.2),(X1+(i+1)*.27+.02,2.3,(i+1)*.2),'concr',bev=.01)
wx(.9,X1,X1+3.4,0,4.6,'grim',1);wx(2.3,X1,X1+3.4,0,4.6,'grim',-1);wy(X1+3.3,.9,2.3,2.4,4.6,'pgrn',-1);tube([(X1+.05,2.22,.95),(X1+3.2,2.22,3.3)],[.022,.022],'rust',8);LTS.append(('c2B',X1+1.7,1.6,4.2,3))
for y in(.82,2.3):B((X1-.03,y,0),(X1+.06,y+.08,2.33),'rust',bev=.006)
B((X1-.03,.82,2.25),(X1+.06,2.38,2.33),'rust',bev=.006)
# kotol
LA([(0,0),(.72,0),(.74,.06),(.74,1.75),(.62,1.98),(.3,2.08),(0,2.1)],'rust',c=(bx-2.7,1.75,.12),n=36);B((bx-3.4,1.05,0),(bx-2.0,2.45,.12),'concr',bev=.02);[LA([(.742,0),(.765,.01),(.765,.05),(.742,.06)],'dark',c=(bx-2.7,1.75,z),n=36) for z in(.45,1.05,1.6)]
B((bx-3.0,.94,.45),(bx-2.4,1.10,.95),'dark',bev=.02);B((bx-2.93,.925,.54),(bx-2.47,.945,.84),'glow',bev=.01);[B((bx-2.92+i*.095,.91,.53),(bx-2.89+i*.095,.93,.85),'dark',bev=0) for i in range(5)];LTS.append(('c2B',bx-2.7,.75,.7,1))
CY((bx-2.5,1.02,1.35),(bx-2.5,.97,1.35),.085,'steel',n=22);CY((bx-2.5,.972,1.35),(bx-2.5,.966,1.35),.072,'milk',n=22);CY((bx-2.9,1.02,1.35),(bx-2.9,.97,1.35),.06,'steel',n=18);S2('boil',[(bx-1.75,2.985,1.15),(bx-.55,2.985,1.15),(bx-.55,2.985,1.75),(bx-1.75,2.985,1.75)]);sol(bx-3.5,.95,bx-1.95,Y1,2.2)
# potrubie
for pts,r,m in(([(bx-2.7,1.75,2.1),(bx-2.7,1.75,2.45),(bx-2.7,-1.,2.45),(bx+3.9,-1.,2.45)],.13,'brst'),([(bx-2.2,1.6,2.0),(bx-2.2,1.6,2.35),(bx+3.9,1.6-1.9,2.35)],.06,'rust'),([(X0+.12,-2.7,0),(X0+.12,-2.7,2.5),(X0+.12,2.8,2.5)],.07,'rust'),([(bx+1.2,Y0+.1,2.3),(bx+3.9,Y0+.1,2.3)],.05,'rust'),([(bx-3.9,Y0+.1,2.3),(bx+1.2,Y0+.1,2.3),(bx+1.2,Y0+.1,0)],.05,'rust')):tube(pts,[r]*len(pts),m,16)
for x in(bx-1.,bx+.8,bx+2.6):CY((x,-1.,2.45),(x+.05,-1.,2.45),.15,'steel',n=20)
CY((bx+1.2,Y0+.24,1.2),(bx+1.2,Y0+.20,1.2),.10,'red',n=20)
# staré skrinky pri stene, kde sedí
for i in range(4):x=bx-1.2+i*.42;B((x,Y0+.01,0),(x+.40,Y0+.42,1.8),('lkr','lkr2')[i%2],bev=.008);[B((x+.1,Y0+.42,1.5+j*.05),(x+.3,Y0+.428,1.515+j*.05),'dark',bev=0) for j in range(4)];B((x+.33,Y0+.42,.9),(x+.36,Y0+.44,1.0),'metal',bev=0)
sol(bx-1.22,Y0,bx+.50,Y0+.44,2);[B((x,y,z),(x+w,y+d_,z+h),'card',bev=.006) for x,y,z,w,d_,h in((bx+2.6,Y0+.1,0,.7,.6,.5),(bx+2.7,Y0+.15,.5,.5,.5,.4),(bx+3.35,Y0+.1,0,.55,.5,.4))];sol(bx+2.5,Y0,X1,Y0+.75,.9)
# Frankov kút: stolík, lampa, termoska, rádio, fotka, vedrá, mopy
B((bx+2.3,-.9,.70),(X1-.02,-.1,.74),'plank',bev=.006);[B((x,y,0),(x+.05,y+.05,.70),'wd2',bev=0) for x in(bx+2.36,X1-.12) for y in(-.86,-.19)];sol(bx+2.25,-.95,X1,-.05,.75)
LA([(0,0),(.045,0),(.048,.02),(.048,.20),(.03,.23),(.036,.24),(.036,.29),(0,.30)],'lkr2',c=(bx+2.75,-.55,.74),n=20);LA([(0,0),(.035,0),(.04,.07),(.036,.07),(.03,.006),(0,.006)],'milk',c=(bx+2.95,-.38,.74),n=18);B((bx+3.2,-.8,.74),(bx+3.6,-.62,.98),'walnut',bev=.02);CY((bx+3.32,-.615,.86),(bx+3.32,-.605,.86),.07,'cush' if 'cush' in MAT else 'grey',n=18);CY((bx+3.55,-.7,.98),(bx+3.72,-.7,1.35),.004,'steel',n=5)
LA([(0,0),(.07,0),(.07,.015),(.01,.02),(.01,.34),(0,.34)],'gold',c=(bx+3.75,-.3,.74),n=16);LA([(.10,.28),(.05,.42),(.047,.42),(.097,.28)],'lampshade',c=(bx+3.75,-.3,.74),n=22);LTS.append(('c2B',bx+3.62,-.3,1.02,2))
S2('phot',[(X1-.012,-.35,1.3),(X1-.012,-.75,1.3),(X1-.012,-.75,1.7),(X1-.012,-.35,1.7)])
for x,y,m in((bx+3.6,.45,'lblu'),(bx+3.2,.55,'grey')):LA([(0,0),(.12,0),(.15,.28),(.145,.28),(.115,.01),(0,.01)],m,c=(x,y,0),n=22)
CY((bx+3.55,.5,.1),(bx+3.9,.62,1.6),.013,'wd2',n=8);LA([(0,.0),(.13,.02),(.11,.12),(0,.14)],'linen',c=(bx+3.55,.5,.1),n=12)
CY((bx+.3,-.2,H_),(bx+.3,-.2,2.12),.005,'dark',n=5);LA([(.0,.12),(.03,.10),(.16,0),(.155,0),(.03,.09),(0,.11)],'pgrn',c=(bx+.3,-.2,2.0),n=24);LA([(0,-.05),(.028,-.03),(.03,0),(0,.04)],'glow',c=(bx+.3,-.2,2.03),n=12);LTS.append(('c2B',bx+.3,-.2,1.92,0))
for x,y,r in((bx-.6,-.9,.5),(bx+1.7,1.4,.35)):P([(x+r*(1+.25*math.sin(3*t))*math.cos(t),y+r*.7*(1+.2*math.cos(2*t))*math.sin(t),.003) for t in[k*math.pi/2 for k in range(4)]],'winx') if 0 else None
# ================================================================ šatňa
GG='c2L';lx=-240.;X0,X1,Y0,Y1,H_=lx-3.6,lx+3.6,-2.6,2.6,2.8
hq(X0,X1,Y0,Y1,0,'terr');hq(X0,X1,Y0,Y1,H_,'ceil',False);wall2('x',Y0,X0,X1,H_,1,(),z1=2.0);wall2('x',Y1,X0,X1,H_,-1,[(lx-.5,lx+.5,0,2.1)],z1=2.0);wall2('y',X0,Y0,Y1,H_,1,[(-.8,.8,0,2.2)],z1=2.0);wall2('y',X1,Y0,Y1,H_,-1,(),z1=2.0)
wy(X0-1.6,-1.6,1.6,0,H_,'wtl',1);wx(-1.6,X0-1.6,X0,0,H_,'wtl',1);wx(1.6,X0-1.6,X0,0,H_,'wtl',-1);hq(X0-1.6,X0,-1.6,1.6,0,'wtl');hq(X0-1.6,X0,-1.6,1.6,H_,'ceil',False);[ (tube([(X0-1.55,y,1.0),(X0-1.55,y,2.1),(X0-1.35,y,2.18)],[.014]*3,'steel',8),LA([(0,0),(.07,0),(.02,.05),(0,.05)],'steel',c=(X0-1.33,y,2.12),n=16),CY((X0-1.58,y,1.1),(X0-1.50,y,1.1),.03,'steel',n=12)) for y in(-1.,0.,1.)];sol(X0-.2,Y0,X0+.02,-.8,3);sol(X0-.2,.8,X0+.02,Y1,3);LTS.append(('c2L',X0-.8,0,2.6,1))
wx(Y1,lx-.5,lx+.5,0,2.1,'pad',-1);B((lx-.58,Y1-.03,0),(lx-.5,Y1+.02,2.18),'dark',bev=0);B((lx+.5,Y1-.03,0),(lx+.58,Y1+.02,2.18),'dark',bev=0);B((lx-.5,Y1-.03,2.1),(lx+.5,Y1+.02,2.18),'dark',bev=0);B((lx+.3,Y1-.06,1.0),(lx+.42,Y1-.02,1.03),'steel',bev=.004)
def lkr_(x,y,sg,m):
    B((x,min(y,y+sg*.45),0),(x+.40,max(y,y+sg*.45),1.9),m,bev=.008);f=y+sg*.452;[B((x+.1,min(f,f+sg*.008),1.55+j*.05),(x+.3,max(f,f+sg*.008),1.565+j*.05),'dark',bev=0) for j in range(4)];B((x+.32,min(f,f+sg*.025),.95),(x+.35,max(f,f+sg*.025),1.06),'steel',bev=0)
for i in range(16):lkr_(X0+.5+i*.40,Y0,1,'pad' if i%5 else 'mstd')
sol(X0+.5,Y0,X0+6.9,Y0+.46,2)
for i in range(6):lkr_(lx+.9+i*.40,Y1,-1,'pad' if i%4 else 'mstd')
sol(lx+.88,Y1-.46,lx+3.32,Y1,2)
for y,a,b in((-1.25,-2.6,2.6),(1.0,-3.0,-.9)):
    [B((lx+a,y-.17+j*.12,.42),(lx+b,y-.07+j*.12,.45),'lam',bev=.006) for j in range(3)];[B((x,y-.15,0),(x+.05,y+.15,.42),'navy',bev=.006) for x in(lx+a+.2,lx+b-.25)];sol(lx+a,y-.18,lx+b,y+.18,.45)
B((lx-3.0,Y1-.04,1.62),(lx-.8,Y1-.01,1.72),'lam',bev=.004)
for i in range(6):x=lx-2.85+i*.38;tube([(x,Y1-.04,1.66),(x,Y1-.12,1.64),(x,Y1-.13,1.70)],[.008]*3,'steel',6)
for x,m in((lx-2.47,'red'),(lx-1.71,'teal'),(lx-1.33,'mstd')):box(zz((x-.17,Y1-.22,.95)),zz((x+.17,Y1-.08,1.60)),m,GG,bev=.06,seg=3)
for x,y,m in((lx-1.6,-1.25,'navy'),(lx+1.4,-1.25,'red')):box(zz((x-.26,y-.13,.455)),zz((x+.26,y+.13,.70)),m,GG,bev=.08,seg=4);tube([(x-.14,y,.68),(x-.08,y,.82),(x+.08,y,.82),(x+.14,y,.68)],[.012]*4,'dark',8)
for x,y in((lx-.6,-.8),(lx-.35,-.72),(lx+2.1,-.7)):box(zz((x,y,0)),zz((x+.09,y+.25,.07)),'milk',GG,bev=.02);box(zz((x+.12,y+.03,0)),zz((x+.21,y+.28,.07)),'milk',GG,bev=.02)
S2('ps4',[(X1-.012,.6,1.1),(X1-.012,-.3,1.1),(X1-.012,-.3,2.3),(X1-.012,.6,2.3)])
for x in(lx-1.8,lx+1.8):B((x-.75,-.08,H_-.08),(x+.75,.08,H_),'white',bev=.01);B((x-.70,-.05,H_-.10),(x+.70,.05,H_-.08),'glow',bev=0);LTS.append(('c2L',x,0,H_-.14,0))
P([(X1-.012,2.0,1.15),(X1-.012,1.1,1.15),(X1-.012,1.1,2.0),(X1-.012,2.0,2.0)],'winx');SOL[0]+=[]
# ================================================================ dynamické kusy
def G(n):
    global GG;GG=n
G('c2wc') # vozík, vpredu -y
for sg in(-1,1):
    x=sg*.275;tube([(x,.02+.30*math.cos(k/24*6.2832),.31+.30*math.sin(k/24*6.2832)) for k in range(25)],[.018]*25,'rubb',10);tube([(x+sg*.035,.02+.265*math.cos(k/24*6.2832),.31+.265*math.sin(k/24*6.2832)) for k in range(25)],[.008]*25,'steel',8);CY((x-sg*.03,.02,.31),(x+sg*.03,.02,.31),.03,'steel',n=14)
    for k in range(10):a=k/10*6.2832;CY((x,.02,.31),(x,.02+.285*math.cos(a),.31+.285*math.sin(a)),.0025,'steel',n=4)
    tube([(sg*.215,.22,.92),(sg*.215,.20,.42),(sg*.215,-.20,.42),(sg*.19,-.30,.36),(sg*.16,-.40,.13)],[.013]*5,'lred',10);tube([(sg*.215,.18,.66),(sg*.215,-.12,.66),(sg*.215,-.16,.42)],[.012]*3,'lred',10);B((min(sg*.20,sg*.24),-.12,.66),(max(sg*.20,sg*.24),.12,.69),'rubb',bev=.01);CY((sg*.17,-.26,.075),(sg*.20,-.26,.075),.075,'rubb',n=18);CY((sg*.185,-.26,.09),(sg*.20,-.24,.38),.012,'lred',n=8);tube([(sg*.215,.22,.90),(sg*.215,.32,.91)],[.016,.016],'rubb',8);B((min(sg*.03,sg*.16),-.47,.115),(max(sg*.03,sg*.16),-.33,.13),'dark',bev=.004)
box((-.21,-.20,.42),(.21,.20,.475),'navy',GG,bev=.02,seg=3);box((-.21,.17,.50),(.21,.215,.90),'navy',GG,bev=.015,seg=3)
for k in range(4):G('c2t%d'%k);ZO=0.;meal(k,0,0,0,'orgp')
G('c2cp');LA([(.114,0),(.124,.012),(.122,.05),(.105,.088),(.05,.108),(0,.112)],'lred',n=30);box((-.08,-.215,.004),(.08,-.09,.016),'lred',GG,bev=.012);SPh(0,0,.113,.010,'lred') # šiltovka
G('c2bg');box((-.14,-.10,0),(.14,.10,.03),'navy',GG,bev=.01)
# ================================================================ spojenie
GR={}
for o in OB:GR.setdefault(o['g'],[]).append(o)
for g,os_ in GR.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
    if len(os_)>1:bpy.ops.object.join()
    bpy.context.object.name='zz_'+g
for g in GR:bpy.data.objects['zz_'+g].name=g
for g in GR:o=bpy.data.objects[g];o.data.calc_loop_triangles();print('TRI',g,len(o.data.loop_triangles),sorted(m.name for m in o.data.materials))
k=src.index("def lm(n,ang,mar):");exec(src[k:src.index("lm('shell'",k)])
for n,m in(('c2K',.0006),('c2B',.0010),('c2L',.0010)):lm(n,1.15,m);print('LM',n,flush=True)
json.dump(dict(sol=[q for q in SOL[0]],lt=LTS),open('/home/claude/g/c2.json','w'));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/c2.blend');print('OK')
