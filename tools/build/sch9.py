# škola Blackwood: scA (prízemie), scB (poschodie), scC (trieda), scG (telocvičňa), scK (jedáleň), scX (vonkajšok), + dynamické kusy
_h=open('/home/claude/g/home.py').read();exec(_h[:_h.index("hx0,hx1,hy1,hy0,HH=")])
_g=open('/home/claude/g/home2.py').read();exec(_g[:_g.index("def books_") if 'def books_' in _g else 0].split('# ---')[0])
def _grab(src,name):
    i=src.index('def '+name+'(');j=i+4;L=src[i:].split('\n');o=[L[0]]
    for l in L[1:]:
        if l and not l[0].isspace():break
        o.append(l)
    exec('\n'.join(o),globals())
for n in('wxo','tube','blob_','cards','alpham','books_','winy','winx','plant'):_grab(_g,n)
if 'foliage' not in MAT:alpham('foliage','leafc.png')
S5=open('/home/claude/g/home5.py').read()
for l in S5.split('\n')[1:4]:
    if l.startswith('mt('):exec(l)
def books_(x0,x1,y0,y1,z,ax='x',hmax=.27):
    c=x0 if ax=='x' else y0;e=x1 if ax=='x' else y1
    while c<e-.05:
        t=R.choice((.05,.07,.10,.13));h=R.uniform(.66,1)*hmax;m=R.choice(['red','teal','denim','yellow','paper','walnut','dark','front','suit'])
        if c+t>e:break
        if R.random()<.10:c+=R.uniform(.05,.12);continue
        P0=((c,y0+.01,z),(c+t,y1,z+h)) if ax=='x' else((x0,c,z),(x1-.01,c+t,z+h));a,b=P0
        if ax=='x':wx(a[1],a[0],b[0],a[2],b[2],m,-1) if 0 else B(a,b,m,bev=0)
        else:
            xs=b[0] if ax=='y' else a[0];wy(b[0],a[1],b[1],a[2],b[2],m,1);wy(a[0],a[1],b[1],a[2],b[2],m,-1);hq(a[0],b[0],a[1],b[1],b[2],m)
        c+=t+.002
import json;AT=json.load(open('/home/claude/g/sgn.json'))
import shutil;[shutil.copy('/home/claude/g/web/a/'+f,'/home/claude/g/rt/'+f) for f in('lino.jpg','gymf.jpg','sgn.jpg')]
mt('lino',tex='lino.jpg',r=.34,scale=(2.4,2.4));mt('gymf',tex='gymf.jpg',r=.28,scale=(2.6,2.6));mt('sgn',tex='sgn.jpg',r=.45)
mt('cream',s('e4dfd0'),.55);mt('grey',s('9aa0a3'),.6);mt('ylw',s('e0a92c'),.4);mt('lkr',s('3d6a74'),.38);mt('lkr2',s('8a3a32'),.38);mt('dado',s('49696c'),.5);mt('pad',s('2f5aa0'),.6)
for n_,c_,r_ in(('suit','2c333d',.9),('denim','3f5a86',.95),('rose','c78f97',.95),('winx','1c2830',.08),('card','b5895a',.9),('dark','1c1e22',.6),('metal','b9bcc0',.35),('red','b8322a',.45),('teal','2f7d86',.5),('yellow','e0b040',.5),('birch','d9bd92',.5),('walnut','6d4a30',.45),('paper','ece6d6',.9)):
    if n_ not in MAT:print('ADD',n_);mt(n_,s(c_),r_)
if 'glass' not in MAT:mt('glass',s('cfe0e6'),.04,alpha=.15)
R=random.Random(21);G2=lambda g:(lambda a,b,m,**k:box(a,b,m,g,**k))
SOL={0:[],1:[]};DO=[];SEAT=[];FL=0;H1=3.5
def sol(x0,y0,x1,y1,h=2.,f=None):SOL[FL if f is None else f].append([round(v,2) for v in(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))]+[h])
def BS_(a,b,m,h=None,**k):B(a,b,m,**k);sol(a[0],a[1],b[0],b[1],b[2] if h is None else h)
def sg_(n,p0,p1,g=None):  # nápis: p0 ľavý dolný, p1 pravý dolný + výška (z0,z1)
    (x0,y0,z0),(x1,y1,z1)=p0,p1;u=AT[n];quad([zz((x0,y0,z0)),zz((x1,y1,z0)),zz((x1,y1,z1)),zz((x0,y0,z1))],'sgn',g or GG,uv=((u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])))
def band(fn,p,a,b,z0,z1,m,sg,ops):fn(p,a,b,z0,z1,m,sg,[(q[0],q[1],max(q[2],z0),min(q[3],z1)) for q in ops if q[2]<z1 and q[3]>z0])
def wall(ax,p,a,b,h,sg,ops=(),lo='dado',up='cream',z0=0,skirt=True,solid=True):
    fn=wxo if ax=='x' else wyo;ops=sorted(ops)
    if lo:band(fn,p,a,b,z0,1.22,lo,sg,ops);band(fn,p,a,b,1.22,1.27,'dark',sg,ops);band(fn,p,a,b,1.27,h,up,sg,ops)
    else:band(fn,p,a,b,z0,h,up,sg,ops)
    c=a
    for o in [*ops,(b,b,0,0)]:
        if o[2]>.05:continue
        if o[0]>c+.01:
            t=(p-.02,p+.10) if sg<0 else(p-.10,p+.02)
            if solid:sol(*( (c,t[0],o[0],t[1]) if ax=='x' else (t[0],c,t[1],o[0]) ),h=3)
            if skirt:B(*(((c,min(p,p+sg*.015),0),(o[0],max(p,p+sg*.015),.10)) if ax=='x' else((min(p,p+sg*.015),c,0),(max(p,p+sg*.015),o[0],.10))),'dark',bev=0)
        c=o[1]
def light(x,y,h,l=1.2,ax='x'):
    d=(l/2,.10) if ax=='x' else(.10,l/2);B((x-d[0]-.03,y-d[1]-.03,h-.07),(x+d[0]+.03,y+d[1]+.03,h),'white',bev=0);B((x-d[0],y-d[1],h-.085),(x+d[0],y+d[1],h-.070),'glow',bev=0);LT.append((FL,x,y,ZO+h-.12,ax,l))
LT=[]
def jamb(ax,p,q,a,b,h=2.15,m='walnut'):  # ostenie otvoru medzi rovinami p a q
    if ax=='x':wy(a,p,q,0,h,m,1);wy(b,p,q,0,h,m,-1);hq(a,b,p,q,h,m,False);hq(a,b,p,q,.003,'dark')
    else:wx(a,p,q,0,h,m,1);wx(b,p,q,0,h,m,-1);hq(p,q,a,b,h,m,False);hq(p,q,a,b,.003,'dark')
    for pp,s_ in((p,-1),(q,1)):
        t0,t1=sorted((pp,pp+s_*.025))
        for u in((a-.08,a,0,h+.08),(b,b+.08,0,h+.08),(a,b,h,h+.08)):B(*(((u[0],t0,u[2]),(u[1],t1,u[3])) if ax=='x' else((t0,u[0],u[2]),(t1,u[1],u[3]))),m,bev=0)
def door(i,ax,p,q,a,b,side=1,w='c',lock=0,n=''):jamb(ax,p,q,a,b);DO.append(dict(i=i,f=FL,ax=ax,p=(p+q)/2,a=a,b=b,w=w,s=side,l=lock,n=n))
def lockers(ax,p,a,b,sg,skip=None):  # skrinky pri stene p, čelom sg
    n=int((b-a)/.38);o=a+((b-a)-n*.38)/2;d=.42;h=1.86
    if n<1:return
    A=lambda u0,v0,z0,u1,v1,z1:(((u0,min(p+sg*v0,p+sg*v1),z0),(u1,max(p+sg*v0,p+sg*v1),z1)) if ax=='x' else((min(p+sg*v0,p+sg*v1),u0,z0),(max(p+sg*v0,p+sg*v1),u1,z1)))
    m='lkr' if R.random()<.99 else 'lkr2';B(*A(o,0,0,o+n*.38,d-.02,.10),'dark',bev=0);B(*A(o,0,.10,o+n*.38,d-.012,h),m,bev=0);B(*A(o-.01,0,h,o+n*.38+.01,d+.01,h+.03),'dark',bev=0);sol(*( (o,p,o+n*.38,p+sg*d) if ax=='x' else (p,o,p+sg*d,o+n*.38)),h=1.9)
    for i in range(n):
        u=o+i*.38
        if skip and abs(u+.19-skip)<.19:SK.append((u,p+sg*d,FL));continue
        mm='lkr2' if (i//6)%5==3 else 'lkr';B(*A(u+.012,d-.012,.13,u+.368,d,h-.02),mm,bev=.004,seg=1)
        for z in(1.58,1.63,1.68):B(*A(u+.10,d,z,u+.28,d+.002,z+.012),'dark',bev=0)
        B(*A(u+.31,d,.98,u+.335,d+.018,1.10),'metal',bev=0);B(*A(u+.13,d,1.42,u+.25,d+.003,1.48),'paper',bev=0)
SK=[]
def poster(n,ax,p,c,z,w,h,sg):
    a,b=c-w/2,c+w/2
    if ax=='x':(sg_(n,(b,p+sg*.008,z),(a,p+sg*.008,z+h)) if sg>0 else sg_(n,(a,p+sg*.008,z),(b,p+sg*.008,z+h)))
    else:(sg_(n,(p+sg*.008,a,z),(p+sg*.008,b,z+h)) if sg>0 else sg_(n,(p+sg*.008,b,z),(p+sg*.008,a,z+h)))
def chair_(x,y,yaw,m='teal',seat=True,h=.44):
    c,s_=math.cos(yaw),math.sin(yaw);M=Matrix.Translation(Vector((x,y,ZO)))@Matrix.Rotation(yaw,4,'Z')
    def bx(a,b,mm,bev=0):o=box(a,b,mm,GG,bev=bev,seg=1);o.data.transform(M)
    bx((-.19,-.19,h-.02),(.19,.19,h),m,.008);bx((-.19,.17,h+.12),(.19,.195,h+.38),m,.008)
    for a,b in((-.17,-.17),(.15,-.17),(-.17,.155),(.15,.155)):bx((a,b,0),(a+.022,b+.022,h-.02 if b<0 else h+.36),'metal')
def desk_(x,y,yaw,w=.68,d=.50,h=.72):
    M=Matrix.Translation(Vector((x,y,ZO)))@Matrix.Rotation(yaw,4,'Z')
    def bx(a,b,mm,bev=0):o=box(a,b,mm,GG,bev=bev,seg=1);o.data.transform(M)
    bx((-w/2,-d/2,h-.025),(w/2,d/2,h),'birch',.006);bx((-w/2+.04,-d/2+.03,h-.14),(w/2-.04,d/2-.03,h-.12),'grey')
    for a in(-w/2+.03,w/2-.055):
        for b in(-d/2+.03,d/2-.055):bx((a,b,0),(a+.025,b+.025,h-.025),'metal')
def bin_(x,y,m='dark',r=.24,h=.72):LA([(0,0),(r*.82,0),(r,h),(r*1.05,h),(r*1.05,h+.02),(r*.92,h+.02),(r*.88,h-.10),(0,h-.12)],m,c=(x,y,0),n=18);sol(x-r,y-r,x+r,y+r,.7)
def wind(ax,p,sg,a,b,z0,z1,d=.30):  # vnútorné ostenie okna + rám
    (winy if ax=='x' else winx)(p,sg,a,b,z0,z1,d=d,mull=(.33,.667))
# ================================================================ prízemie
GG='scA';ZO=0.;H=3.2;CY0,CY1=-2.2,2.2;Q=.2
CLS=[(-24.2,-15.2),(-15.,-6.),(6.,15.),(15.2,24.2)]
def corridor(f):
    global FL;FL=f;hq(-30,30,CY0,CY1,0,'lino');hq(-30,30,CY0,CY1,H,'ceil',False)
    for x in range(-27,28,6):light(x,0,H,1.5)
    for x in range(-30,30,3):B((x-.02,CY0,H-.012),(x+.02,CY1,H),'grey',bev=0)
corridor(0)
D=lambda c:(c[0]+.7,c[0]+1.65)   # dvere triedy pri tabuli
# južná stena chodby
wall('x',CY0,-30,-5.8,H,1,[(*D(c),0,2.15) for c in CLS[:2]]);wall('x',CY0,5.8,30,H,1,[(*D(c),0,2.15) for c in CLS[2:]])
for i,c in enumerate(CLS):door('c10%d'%(i+1),'x',CY0-Q,CY0,*D(c),side=-1,n='room 10%d'%(i+1));poster('r10%d'%(i+1),'x',CY0,D(c)[1]+.32,1.55,.34,.34,1)
def segs(a,b,ops,m=.18):
    c=a;o=[]
    for p,q in sorted(ops):
        if p-m>c:o.append((c,p-m))
        c=q+m
    if c<b:o.append((c,b))
    return o
for a,b in segs(-29.8,-5.9,[(D(c)[0],D(c)[1]+.45) for c in CLS[:2]]):lockers('x',CY0,a,b,1)
for a,b in segs(5.9,29.8,[(D(c)[0],D(c)[1]+.45) for c in CLS[2:]]):lockers('x',CY0,a,b,1,skip=10.0)
# severná strana: dvere
ND={'staff':(-22.4,-21.45,-29.,-20.2),'prin':(-13.6,-12.65,-20.,-12.4),'boys':(-6.2,-5.25,-12.2,-3.2),'jan':(4.4,5.35,3.2,7.5),'nurse':(9.0,9.95,7.7,15.5),'det':(17.2,18.15,15.7,24.7)}
no=[(v[0],v[1],0,2.15) for v in ND.values()]+[(25.6,27.0,0,2.3)]
wall('x',CY1,-30,-3.,H,-1,[o for o in no if o[0]<0]);wall('x',CY1,3.,30,H,-1,[o for o in no if o[0]>0])
for k,v in ND.items():door(k,'x',CY1,CY1+Q,v[0],v[1],side=1,lock=1 if k in('prin','jan','staff') else 0,n={'staff':'the staff room','prin':"the principal's office",'boys':'the boys toilet','jan':"the janitor's closet",'nurse':"the nurse's office",'det':'the detention room'}[k]);poster(k,'x',CY1,v[1]+.32,1.55,.34,.34,-1)
for a,b in segs(-29.8,-3.2,[(v[0],v[1]+.45) for v in ND.values() if v[0]<0],.2):lockers('x',CY1,a,b,-1) if b-a<7 or a<-22 else (lockers('x',CY1,a,a+(b-a)*.42,-1),lockers('x',CY1,b-(b-a)*.32,b,-1))
for a,b in segs(3.2,29.8,[(v[0],v[1]+.45) for v in ND.values() if v[0]>0]+[(25.4,27.2)],.2):lockers('x',CY1,a,b,-1) if b-a>1.6 else None
poster('p1','x',CY1,-17.,1.45,.62,.93,-1);poster('p4','x',CY1,-9.3,1.95,.5,.75,-1) if 0 else None
# konce chodby: telocvičňa a jedáleň
for x,sg,n in((-30,1,'gym'),(30,-1,'caf')):
    wall('y',x,CY0,CY1,H,sg,[(-1.,1.,0,2.3)]);jamb('y',x-(Q if sg>0 else 0),x+(0 if sg>0 else Q),-1.,1.,2.3);DO.append(dict(i=n,f=0,ax='y',p=x-sg*.1,a=-1.,b=1.,w='d',s=-sg,l=0,n='the gym' if n=='gym' else 'the cafeteria'))
    if sg>0:sg_(n,(x+.01,-.7,2.42),(x+.01,.7,3.05))
    else:sg_(n,(x-.01,.7,2.42),(x-.01,-.7,3.05))
# vstupná hala
hy=-11.4;hq(-5.8,5.8,hy,CY0,0,'lino');hq(-5.8,5.8,hy,CY0,H,'ceil',False)
wall('y',-5.8,hy,CY0,H,1);wall('y',5.8,hy,CY0,H,-1);wall('x',hy,-5.8,5.8,H,1,[(-5.0,-2.9,.9,2.7),(-2.1,-.05,0,2.55),(.05,2.1,0,2.55),(2.9,5.0,.9,2.7)])
for a,b in((-5.,-2.9),(2.9,5.)):wind('x',hy,-1,a,b,.9,2.7)
for i,(a,b) in enumerate(((-2.1,-.05),(.05,2.1))):jamb('x',hy-.3,hy,a,b,2.55,'dark');DO.append(dict(i='main%d'%i,f=0,ax='x',p=hy-.15,a=a,b=b,w='g',s=-1,l=0,n='the front door'))
for x in(-3.4,0,3.4):
    for y in(-9.4,-5.):light(x,y,H,1.5)
B((-1.6,-10.9,0),(1.6,-9.5,.012),'carpet',bev=0)
for sg in(1,-1):
    x=sg*5.78;xx=sorted((x,x-sg*.42));B((xx[0],-9.8,0),(xx[1],-6.4,.92),'walnut',bev=.01);B((xx[0],-9.8,.92),(xx[1],-9.76,2.2),'walnut',bev=0);B((xx[0],-6.44,.92),(xx[1],-6.4,2.2),'walnut',bev=0);B((xx[0],-9.8,2.16),(xx[1],-6.4,2.2),'walnut',bev=0);B((xx[0],-9.76,1.55),(xx[1],-6.44,1.57),'white',bev=0);sol(xx[0],-9.8,xx[1],-6.4)
    for i in range(11):
        y=-9.55+i*.29;h=R.uniform(.14,.30);z=.92 if i%2 else 1.57;LA([(0,0),(.05,0),(.05,.03),(.014,.05),(.014,h*.55),(.055,h*.72),(.062,h),(.05,h),(.03,h*.75),(0,h*.7)],R.choice(['ylw','ylw','steel','cush']),c=(x-sg*.2,y,z),n=14)
    y0=-4.6;B((min(x,x-sg*.5),y0-.9,.38),(max(x,x-sg*.5),y0+.9,.45),'walnut',bev=.01);[B((min(x-sg*.05,x-sg*.45),y0+q,0),(max(x-sg*.05,x-sg*.45),y0+q+.05,.38),'metal',bev=0) for q in(-.8,.75)];sol(x,y0-.9,x-sg*.5,y0+.9,.45)
poster('board','y',-5.8,-4.6,1.35,1.9,1.42,1);poster('p3','y',5.8,-4.6,1.4,.66,1.0,-1);poster('p2','y',5.8,-3.6,1.4,.66,1.0,-1)
for x in(-5.1,5.1):plant((x,-10.7,0),.24,.42,16,.8,'cream');sol(x-.24,-10.94,x+.24,-10.46)
# schodisko: hore vpravo (x>0), podesta, späť vľavo
sy0,sy1,sy2=2.7,6.7,8.8;W3=2.9;n_=10;rz=H1/2/n_;rx=(sy1-sy0)/n_
def stairs():
    for i in range(n_):
        y=sy0+i*rx;z=(i+1)*rz;B((.12,y-.02,z-.04),(W3,y+rx,z),'concr',bev=0);wx(y,.12,W3,z-rz,z-.04,'dado',-1)
        y=sy1-i*rx;z=H1/2+(i+1)*rz;B((-W3,y-rx,z-.04),(-.12,y+.02,z),'concr',bev=0);wx(y,-W3,-.12,z-rz,z-.04,'dado',1)
    B((-W3,sy1,H1/2-.15),(W3,sy2,H1/2),'concr',bev=0);q=[(.12,sy0,0),(.12,sy1,H1/2),(.12,sy1,H1/2-.2),(.12,sy0+.3,0)]
    for x in(.12,-.12):
        for i in range(n_+1):
            t=i/n_;yy=sy0+t*(sy1-sy0) if x>0 else sy1-t*(sy1-sy0);z=t*H1/2+(0 if x>0 else H1/2);CY((x,yy,z),(x,yy,z+.92),.010,'dark',n=5)
        a=((x,sy0,.92),(x,sy1,H1/2+.92)) if x>0 else((x,sy1,H1/2+.92),(x,sy0,H1+.92));CY(*a,.026,'walnut',n=8)
    P([(.12,sy0,0),(.12,sy1,0),(.12,sy1,H1/2-.1),(.12,sy0,.02)],'dado');P([(-.12,sy1,H1/2-.1),(-.12,sy1,0),(-.12,sy0,0),(-.12,sy0,H1-.1)],'dado')
    P([(-W3,sy1,H1/2-.12),(-.12,sy1,H1/2-.12),(-.12,sy0,H1-.12),(-W3,sy0,H1-.12)][::-1],'cream')
stairs();hq(-3,3,CY1,sy2,0,'lino')
wall('y',-3.,CY1,sy2,H1*2-.2,1,lo='dado',skirt=False);wall('y',3.,CY1,sy2,H1*2-.2,-1,skirt=False);wall('x',sy2,-3.,3.,H1*2-.2,-1,[(-1.6,1.6,3.6,6.1)],skirt=False);wind('x',sy2,1,-1.6,1.6,3.6,6.1,.3);hq(-3,3,CY1,sy2,H1*2-.2,'ceil',False);light(0,7.6,H1*2-.2,1.5)
wx(CY1,-3.,-.1,0,1.2,'dado',-1);wx(CY1,-3.,-.1,1.2,H,'cream',-1);sol(-3,2.1,-.1,2.3);poster('p6','x',CY1,-1.5,1.3,.8,1.2,-1);wx(CY1,-3,3,H,H1,'cream',-1)
sol(-.1,2.3,.12,sy1);sol(-.1,2.3,.12,sy1,f=1);sol(.1,2.1,3,2.3,f=1)
for f in(0,1):sol(-3.1,2.2,-2.98,9,f=f);sol(2.98,2.2,3.1,9,f=f);sol(-3,8.78,3,9,f=f)
sol(-3,2.3,-.1,sy1,f=0);sol(.1,2.3,3,sy1,f=0) if 0 else None
# ---- miestnosti na sever
NY0,NY1=CY1+Q,8.8
def room(x0,x1,dr,y1=NY1,win=(),lo='dado',up='cream',fl='lino',nl=2):
    hq(x0,x1,NY0,y1,0,fl);hq(x0,x1,NY0,y1,H,'ceil',False);wall('x',NY0,x0,x1,H,1,[(*dr,0,2.15)] if dr else [],lo,up);wall('y',x0,NY0,y1,H,1,(),lo,up);wall('y',x1,NY0,y1,H,-1,(),lo,up);wall('x',y1,x0,x1,H,-1,[(a,b,.95,2.6) for a,b in win],lo,up)
    for a,b in win:wind('x',y1,1,a,b,.95,2.6)
    for i in range(nl):light(x0+(x1-x0)*(i+.5)/nl,(NY0+y1)/2,H,1.5)
# zborovňa
room(-29,-20.2,ND['staff'][:2],win=[(-27.6,-25.6),(-23.8,-21.8)],up='warm',fl='carpet')
BS_((-26.4,4.6,.70),(-22.6,6.0,.75),'walnut',.75,bev=.01);[B((x,y,0),(x+.07,y+.07,.70),'walnut',bev=0) for x in(-26.2,-22.9) for y in(4.7,5.8)]
for i in range(4):chair_(-25.9+i*.95,4.25,math.pi,'cush');chair_(-25.9+i*.95,6.35,0,'cush')
BS_((-28.95,3.2,0),(-28.45,7.4,.9),'white',.9,bev=.01);B((-28.8,4.,.9),(-28.5,4.35,1.25),'dark',bev=.02);B((-28.8,5.2,.9),(-28.55,5.45,1.1),'steel',bev=.03);BS_((-21.0,5.6,0),(-20.25,6.3,1.8),'white',bev=.02);books_(-20.7,-20.4,3.,5.2,.92,'y');BS_((-20.75,2.9,0),(-20.25,5.3,.9),'walnut',.9,bev=.01)
# riaditeľňa
room(-20.,-12.4,ND['prin'][:2],win=[(-18.6,-16.6),(-15.4,-13.4)],lo='walnut',up='green',fl='carpet')
BS_((-18.0,5.9,.74),(-15.6,6.9,.79),'walnut',.79,bev=.012);B((-17.9,6.0,0),(-17.3,6.8,.74),'walnut',bev=.01);B((-16.3,6.0,0),(-15.7,6.8,.74),'walnut',bev=.01);B((-17.95,5.93,.1),(-15.65,5.97,.74),'walnut',bev=0)
soft((-17.15,7.2,.42),(-16.45,7.8,.56),'leather',14,3.2,0,.006,g=GG);soft((-17.15,7.72,.5),(-16.45,7.9,1.35),'leather',14,3.2,0,.006,g=GG);B((-16.85,7.45,0),(-16.75,7.55,.45),'metal',bev=0);chair_(-17.4,5.1,math.pi,'leather');chair_(-16.2,5.1,math.pi,'leather')
for i in range(3):B((-17.6+i*.03,6.2+i*.02,.79+i*.02),(-17.3+i*.03,6.6+i*.02,.81+i*.02),'paper',bev=0)
BS_((-19.95,3.2,0),(-19.6,7.,2.3),'walnut',bev=.01);[books_(-19.62,-19.40,3.3,6.9,.35+i*.48,'y') for i in range(4)];sol(-19.95,3.2,-19.4,7.);LA([(0,0),(.09,0),(.09,.02),(.02,.06),(.02,.2),(.08,.26),(.085,.36),(0,.36)],'ylw',c=(-16.0,6.35,.79),n=18);plant((-12.8,8.3,0),.2,.36,14,.7,'cream')
# chlapčenské záchody
room(-12.2,-3.2,ND['boys'][:2],win=[(-9.,-7.4)],lo='tile',up='cream',fl='tilef')
for i in range(5):
    x=-12.15+i*1.12;B((x+1.08,6.95,.15),(x+1.12,8.8,2.0),'lkr',bev=0);sol(x+1.06,6.95,x+1.14,8.8);LA([(0,0),(.11,0),(.10,.12),(.12,.30),(.19,.38),(.19,.41),(.14,.41),(.10,.30),(0,.26)],'porc',c=(x+.56,8.25,0),n=20);B((x+.36,8.5,.36),(x+.76,8.72,.78),'porc',bev=.02);sol(x+.34,8.05,x+.78,8.8,.8)
    B((x+.02,6.93,.15),(x+.16,6.97,2.0),'lkr',bev=0);B((x+.94,6.93,.15),(x+1.10,6.97,2.0),'lkr',bev=0);sol(x,6.9,x+.18,7.);sol(x+.92,6.9,x+1.12,7.)
for i in range(5):
    x=-5.9+i*.0;y=3.4+i*.86
for i in range(4):
    x=-3.24;y=3.2+i*.95;B((x-.30,y-.17,.42),(x,y+.17,1.05),'porc',bev=.05,seg=3);sol(x-.3,y-.17,x,y+.17,1.)
B((-12.15,3.0,.78),(-11.65,6.2,.84),'counter',bev=.01);sol(-12.2,3.,-11.6,6.2,.9);wy(-12.19,3.0,6.2,1.15,1.95,'steel',1)
for i in range(4):LA([(0,0),(.05,0),(.17,.10),(.19,.115),(.16,.115),(.04,.02)],'porc',c=(-11.88,3.4+i*.8,.76),n=20);CY((-12.08,3.4+i*.8,.84),(-12.08,3.4+i*.8,1.0),.014,'metal',n=8);CY((-12.08,3.4+i*.8,1.0),(-11.95,3.4+i*.8,1.0),.012,'metal',n=8)
poster('p8','x',NY0,-9.6,1.4,.6,.9,1);poster('gr2','y',-3.2,7.6,1.4,.6,.6,-1);bin_(-11.9,2.75)
# školník
room(3.2,7.5,ND['jan'][:2],lo=None,up='concr',fl='concr',nl=1)
for z in(.4,1.,1.6):B((6.9,3.,z),(7.45,8.6,z+.03),'steel',bev=0)
sol(6.9,3,7.5,8.7);[LA([(0,0),(.09,0),(.09,.2),(.03,.25),(.03,.29),(0,.29)],R.choice(['red','teal','yellow','white','pad']),c=(7.2,3.2+i*.42,z+.03),n=12) for i in range(12) for z in(.4,1.,1.6) if R.random()<.6]
bin_(3.6,8.3,'grey',.26,.8);LA([(0,0),(.16,0),(.19,.28),(.17,.28),(0,.05)],'yellow',c=(4.,5.6,0),n=16);CY((3.95,5.6,.1),(3.5,5.75,1.5),.014,'birch',n=6);B((3.25,3.0,1.2),(3.3,4.0,2.0),'plank',bev=0)
# ošetrovňa
room(7.7,15.5,ND['nurse'][:2],win=[(9.2,11.2),(12.6,14.6)],lo='white',up='hallw')
for x in(8.0,10.6):BS_((x,6.4,.40),(x+.9,8.4,.55),'white',.6,bev=.04);B((x+.05,7.9,.55),(x+.85,8.3,.66),'paper',bev=.05,seg=3);[CY((x+a,6.4+b,0),(x+a,6.4+b,.4),.02,'metal',n=6) for a in(.05,.85) for b in(.1,1.9)]
BS_((13.6,4.,.72),(15.3,4.8,.76),'birch',.76,bev=.01);chair_(14.4,5.2,0);BS_((15.0,5.6,0),(15.45,7.6,1.9),'white',bev=.01);B((14.985,6.3,1.2),(14.995,6.7,1.32),'red',bev=0);B((14.985,6.44,1.06),(14.995,6.56,1.46),'red',bev=0)
# trest po škole
room(15.7,24.7,ND['det'][:2],win=[(17.,19.),(21.,23.)],lo='grey')
for i in range(4):
    for j in range(3):desk_(19.3+i*1.3,3.9+j*1.5,math.pi/2);chair_(19.75+i*1.3,3.9+j*1.5,-math.pi/2,'grey');sol(19.0+i*1.3,3.55+j*1.5,19.95+i*1.3,4.25+j*1.5,.8)
wy(15.71,3.6,7.4,1.0,2.3,'front',1);[B((15.7,a,b),(15.74,c,d),'birch',bev=0) for a,b,c,d in((3.55,.95,7.45,1.),(3.55,2.3,7.45,2.35),(3.55,1.,3.6,2.3),(7.4,1.,7.45,2.3))];BS_((16.8,5.,.74),(17.5,6.4,.79),'walnut',.8,bev=.01);B((16.85,5.05,0),(17.45,5.1,.74),'walnut',bev=0);B((16.85,6.3,0),(17.45,6.35,.74),'walnut',bev=0);poster('gr3','x',NY0,21.5,1.5,1.5,.75,1)
# zadný východ
hq(25.,27.6,CY1,9.,0,'lino');hq(25.,27.6,CY1,9.,H,'ceil',False);wall('y',25.,CY1+.0,9.,H,1);wall('y',27.6,CY1,9.,H,-1);wall('x',9.,25.,27.6,H,-1,[(25.6,27.,0,2.3)]);wx(CY1+.001,25,25.6,0,H,'cream',1);wx(CY1+.001,27,27.6,0,H,'cream',1);light(26.3,5.6,H,1.5,'y');jamb('x',9.,9.3,25.6,27.,2.3,'dark');DO.append(dict(i='back',f=0,ax='x',p=9.15,a=25.6,b=27.,w='d',s=1,l=0,n='the back door'));poster('exit','x',9.,26.3,2.42,.7,.5,-1);wx(CY1,25.6,27,2.3,H,'cream',-1)
bin_(24.9,1.5) if 0 else None;bin_(-4.9,2.9-1.1+.0) if 0 else None;bin_(-3.4,1.9);bin_(29.6,-1.7);bin_(5.4,-2.7)
# ================================================================ poschodie
GG='scB';ZO=H1;corridor(1)
wall('x',CY0,-30,30,H,1,[(*D(c),0,2.15) for c in CLS]+[(-4.4,-1.6,0,2.5),(1.6,4.4,0,2.5)])
for i,c in enumerate(CLS):door('c20%d'%(i+1),'x',CY0-Q,CY0,*D(c),side=-1,n='room 20%d'%(i+1));poster('r20%d'%(i+1),'x',CY0,D(c)[1]+.32,1.55,.34,.34,1)
for a,b in segs(-29.8,29.8,[(D(c)[0],D(c)[1]+.45) for c in CLS]+[(-5.6,5.6)]):lockers('x',CY0,a,b,1)
UD={'club':(-27.6,-26.65,-29.,-20.2),'lab':(-10.6,-9.65,-20.,-3.2),'lib':(6.4,8.2,3.2,29.)}
wall('x',CY1,-30,-3.,H,-1,[(*UD['club'][:2],0,2.15),(*UD['lab'][:2],0,2.15)]);wall('x',CY1,3.,30,H,-1,[(6.4,8.2,0,2.3)])
door('club','x',CY1,CY1+Q,*UD['club'][:2],lock=1,n='the club room');door('lab','x',CY1,CY1+Q,*UD['lab'][:2],n='the science lab');jamb('x',CY1,CY1+Q,6.4,8.2,2.3);DO.append(dict(i='lib',f=1,ax='x',p=2.3,a=6.4,b=8.2,w='d',s=1,l=0,n='the library'))
poster('club','x',CY1,-25.9,1.45,.6,.6,-1);poster('lab','x',CY1,-9.3,1.55,.34,.34,-1);poster('lib','x',CY1,8.6,1.55,.4,.4,-1)
for a,b in segs(-29.8,-3.2,[(-28,-25.4),(-10.8,-8.9)],.1)+segs(3.4,29.8,[(6.2,9.0)],.1):lockers('x',CY1,a,b,-1)
wall('y',-30,CY0,CY1,H,1,[(-1.,1.,.9,2.6)]);wall('y',30,CY0,CY1,H,-1,[(-1.,1.,.9,2.6)]);wind('y',-30,-1,-1,1,.9,2.6);wind('y',30,1,-1,1,.9,2.6)
CY((.1,CY1+.06,.95),(3.,CY1+.06,.95),.026,'walnut',n=8);[CY((.1+i*.29,CY1+.06,0),(.1+i*.29,CY1+.06,.95),.010,'dark',n=5) for i in range(11)];wx(CY1+.1,-3,3,-.3,0,'cream',1);hq(-3.,-.1,CY1,sy0+.02,0,'lino')
# galéria nad halou
hq(-5.8,5.8,hy,CY0,0,'carpet');hq(-5.8,5.8,hy,CY0,H,'ceil',False);wall('y',-5.8,hy,CY0-Q,H,1);wall('y',5.8,hy,CY0-Q,H,-1);wall('x',hy,-5.8,5.8,H,1,[(-5.,-2.,.8,2.7),(-1.5,1.5,.8,2.7),(2.,5.,.8,2.7)]);wall('x',CY0-Q,-5.8,5.8,H,-1,[(-4.4,-1.6,0,2.5),(1.6,4.4,0,2.5)]);[jamb('x',CY0-Q,CY0,a,b,2.5) for a,b in((-4.4,-1.6),(1.6,4.4))]
for a,b in((-5.,-2.),(-1.5,1.5),(2.,5.)):wind('x',hy,-1,a,b,.8,2.7)
for x in(-3,3):
    light(x,-7.,H,1.5);soft((x-1.1,-7.6,.1),(x+1.1,-6.7,.46),'sofa',14,3.2,0,.006,g=GG) if 0 else soft((x-1.1,-7.6,ZO+.1),(x+1.1,-6.7,ZO+.46),'sofa',14,3.2,0,.006,g=GG);soft((x-1.1,-6.85,ZO+.3),(x+1.1,-6.55,ZO+.85),'sofa',14,3.2,0,.006,g=GG);sol(x-1.1,-7.6,x+1.1,-6.5,.9)
for i,n in enumerate(('p5','p2','p7','p3')):poster(n,'y',-5.8 if i<2 else 5.8,-9.4+(i%2)*4.4,1.3,.8,1.2,1 if i<2 else -1)
BS_((-.6,-9.4,.0),(.6,-8.2,.8),'walnut',bev=.02);LA([(0,0),(.12,0),(.10,.08),(.16,.3),(.22,.55),(.12,.8),(.16,.95),(0,1.0)],'cush',c=(0,-8.8,.8),n=20)
# klub, laboratórium, knižnica
room(-29,-20.2,UD['club'][:2],win=[(-27.4,-25.4),(-23.6,-21.6)],up='warm',fl='plank')
BS_((-28.95,4.,.80),(-28.2,8.4,.85),'counter',.85,bev=.01);[B((-28.9,y,0),(-28.25,y+.05,.8),'plank',bev=0) for y in(4.05,6.2,8.3)];BS_((-25.6,5.2,.76),(-23.,6.8,.81),'plank',.81,bev=.01);[B((x,y,0),(x+.08,y+.08,.76),'plank',bev=0) for x in(-25.5,-23.2) for y in(5.3,6.6)];poster('p4','y',-20.2,5.6,1.3,.9,1.35,-1)
for z in(.5,1.1,1.7):B((-21.4,3.,z),(-20.25,3.4,z+.03),'steel',bev=0)
sol(-21.4,2.4,-20.2,3.4);[B((-21.3+i*.2,3.05,z+.03),(-21.18+i*.2,3.3,z+.03+R.uniform(.1,.3)),R.choice(['card' if 'card' in MAT else 'birch','red','teal','dark']),bev=0) for i in range(5) for z in(.5,1.1,1.7)]
room(-20.,-3.2,UD['lab'][:2],win=[(-18.4,-16.),(-14.6,-12.2),(-10.8,-8.4),(-7.,-4.6)],lo='white',nl=4)
for i in range(3):
    for j in range(2):
        x=-17.4+i*3.6;y=4.0+j*2.4;BS_((x,y,.0),(x+2.3,y+.9,.86),'white',.86,bev=.01);B((x-.04,y-.04,.86),(x+2.34,y+.94,.90),'counter',bev=.006);LA([(0,0),(.035,0),(.035,.08),(.012,.13),(.012,.17),(0,.17)],'glass' if 'glass' in MAT else 'frost',c=(x+.4,y+.45,.9),n=12);CY((x+1.15,y+.45,.9),(x+1.15,y+.45,1.2),.012,'metal',n=6);LA([(0,0),(.04,0),(.012,.02),(.012,.12),(0,.12)],'dark',c=(x+1.8,y+.4,.9),n=10)
        for k_ in range(3):LA([(0,0),(.14,0),(.02,.03),(.02,.5),(.15,.52),(.15,.56),(0,.56)],'dark',c=(x+.35+k_*.8,y-.35,0),n=12)
wy(-19.99,3.6,7.6,1.0,2.4,'ptab',1);BS_((-3.8,3.,0),(-3.25,8.2,.9),'white',.9,bev=.01);[LA([(0,0),(.05,0),(.05,.16),(.02,.2),(0,.2)],R.choice(['red','teal','yellow','pad','front']),c=(-3.5,3.3+i*.4,.9),n=10) for i in range(11)]
room(3.2,29.,(6.4,8.2),win=[(4.6,7.),(9.,11.4),(13.4,15.8),(17.8,20.2),(22.2,24.6),(26.,28.4)],lo='walnut',up='warm',fl='carpet',nl=5)
wx(NY0+.001,6.4,8.2,2.15,2.3,'warm',1)
for i in range(6):
    x=10.6+i*2.3;BS_((x,3.2,0),(x+.5,6.6,2.05),'walnut',bev=.008)
    for sg in(0,1):
        for z in(.12,.6,1.08,1.56):B((x-.012 if not sg else x+.5,3.25,z),(x if not sg else x+.512,6.55,z+.42),'dark',bev=0);books_((x-.14) if not sg else x+.42,(x+.02) if not sg else x+.64,3.3,6.5,z+.01,'y',.34)
        sol(x-.14,3.2,x+.64,6.6)
for i in range(4):
    x=5.6+i*0;
for x,y in((4.6,5.0),(4.6,7.2),(25.8,4.6),(25.8,6.8)):
    BS_((x-.6,y-.45,.72),(x+1.0,y+.45,.76),'birch',.76,bev=.01);[B((x+a,y+b,0),(x+a+.05,y+b+.05,.72),'birch',bev=0) for a in(-.55,.9) for b in(-.4,.35)]
    for a in(-.2,.6):chair_(x+a,y-.7,math.pi,'cush');chair_(x+a,y+.7,0,'cush')
BS_((8.4,6.9,0),(9.9,7.5,1.05),'walnut',1.05,bev=.02);B((8.9,7.05,1.05),(9.3,7.3,1.35),'dark',bev=.02)
# ================================================================ trieda (modul v 101: x -15..-6, y -9.4..-2.4)
def klass(g,x0,z,first=False):
    global GG,ZO
    GG=g;ZO=z;x1=x0+9;y0,y1=-9.4,-2.4
    hq(x0,x1,y0,y1,0,'lino');hq(x0,x1,y0,y1,H,'ceil',False);W_=[(x0+.6+i*2.75,x0+.6+i*2.75+2.3) for i in range(3)];sv={k:list(v) for k,v in SOL.items()}
    wall('x',y0,x0,x1,H,1,[(a,b,.95,2.75) for a,b in W_],up='hallw');wall('x',y1,x0,x1,H,-1,[(x0+.7,x0+1.65,0,2.15)],up='hallw');wall('y',x0,y0,y1,H,1,up='hallw');wall('y',x1,y0,y1,H,-1,up='hallw')
    for a,b in W_:wind('x',y0,-1,a,b,.95,2.75)
    for x in(x0+3.,x0+6.5):
        for y in(-7.6,-4.3):light(x,y,H,1.5,'y')
    yb=(-8.2,-4.2);wy(x0+.02,*yb,.95,2.35,'front',1);[B((x0,a,b),(x0+.05,c,d),'birch',bev=0) for a,b,c,d in((yb[0]-.05,.90,yb[1]+.05,.95),(yb[0]-.05,2.35,yb[1]+.05,2.40),(yb[0]-.05,.95,yb[0],2.35),(yb[1],.95,yb[1]+.05,2.35))];B((x0,yb[0],.88),(x0+.12,yb[1],.90),'birch',bev=0)
    BS_((x0+1.15,-7.2,.74),(x0+1.85,-5.6,.79),'walnut',.8,bev=.01);B((x0+1.2,-7.15,0),(x0+1.8,-7.1,.74),'walnut',bev=0);B((x0+1.2,-5.7,0),(x0+1.8,-5.65,.74),'walnut',bev=0);B((x0+1.8,-7.1,.2),(x0+1.83,-5.7,.74),'walnut',bev=0);B((x0+1.3,-6.9,.79),(x0+1.55,-6.55,.85),'red',bev=.004);LA([(0,0),(.03,0),(.034,.09),(.03,.09),(0,.01)],'cush',c=(x0+1.6,-5.9,.79),n=12)
    for i in range(5):
        for j in range(4):
            x=x0+3.1+i*1.22;y=y0+.95+j*1.45;desk_(x,y,math.pi/2);chair_(x+.46,y,-math.pi/2,['teal','teal','cush'][(i*3+j)%3]);sol(x-.27,y-.36,x+.66,y+.36,.8)
            if first:SEAT.append((round(x+.44-x0,2),round(y,2)))
            if R.random()<.55:B((x-.12,y-.16,.72),(x+.10,y+.12,.735),R.choice(['paper','red','teal','yellow']),bev=0)
    for x in(x1-.40,):BS_((x,-9.2,0),(x1-.02,-6.4,1.15),'birch',bev=.008);[B((x-.005,-9.15+i*.68,.08),(x,-8.52+i*.68,1.08),R.choice(['teal','cush','front']),bev=0) for i in range(4)];books_(x+.05,x1-.08,-9.1,-7.6,1.15,'y')
    poster('p7','y',x1,-5.4,1.45,.6,.9,-1);poster('p5','y',x1,-4.5,1.45,.6,.9,-1);poster('p6','y',x1,-3.6,1.45,.6,.9,-1);LA([(0,0),(.17,0),(.17,.03),(0,.03)],'white',c=(x0+.03,-3.4,2.7),n=24,M=Matrix.Rotation(math.pi/2,3,'Y'));LA([(0,0),(.1,0),(.13,.28),(.12,.28),(0,.02)],'dark',c=(x0+.4,-8.9,0),n=14)
    if not first:SOL.clear();SOL.update(sv)
FL=0;klass('scC',-15.,0.,True);CS=[r for r in SOL[0] if r[0]>=-15.12 and r[2]<=-5.88 and r[3]<=-2.29 and r[1]>=-9.55];SOL[0]=[r for r in SOL[0] if r not in CS]
for i,c in enumerate(CLS):
    for f in(0,1):SOL[f]+=[[round(r[0]+15+c[0],2),r[1],round(r[2]+15+c[0],2),r[3],r[4]] for r in CS]
# ================================================================ telocvičňa
GG='scG';ZO=0.;FL=0;gx0,gx1,gy0,gy1,gh=-52.,-30.2,-10.,12.,7.2
hq(gx0,gx1,gy0,gy1,0,'gymf');hq(gx0,gx1,gy0,gy1,gh,'cream',False)
HW=[(-7.+i*4.4,-4.+i*4.4,4.2,6.4) for i in range(4)]
wall('y',gx1,gy0,gy1,gh,-1,[(-1.,1.,0,2.3)],lo='dado',up='brick');wall('y',gx0,gy0,gy1,gh,1,HW,up='brick')
VW=[(-50.+i*5.,-46.6+i*5.,4.2,6.4) for i in range(4)];wall('x',gy0,gx0,gx1,gh,1,VW,up='brick');wall('x',gy1,gx0,gx1,gh,-1,VW,up='brick')
for a,b,c,d in HW:wind('y',gx0,-1,a,b,c,d,.3)
for a,b,c,d in VW:wind('x',gy0,-1,a,b,c,d,.3);wind('x',gy1,1,a,b,c,d,.3)
def ln(x0,y0,x1,y1,m='white',w=.05):
    L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L*w/2,(x1-x0)/L*w/2;P([(x0-nx,y0-ny,.004),(x1-nx,y1-ny,.004),(x1+nx,y1+ny,.004),(x0+nx,y0+ny,.004)],m)
cx,cy=-41.1,1.
def court(cx,cy,L,W_,z=0,m='white'):
    a,b,c,d=cx-L/2,cx+L/2,cy-W_/2,cy+W_/2
    for q in((a,c,b,c),(a,d,b,d),(a,c,a,d),(b,c,b,d),(cx,c,cx,d)):ln(*q,m)
    for k_ in range(28):t0,t1=k_*2*math.pi/28,(k_+1)*2*math.pi/28;ln(cx+1.6*math.cos(t0),cy+1.6*math.sin(t0),cx+1.6*math.cos(t1),cy+1.6*math.sin(t1),m)
    for sg in(1,-1):
        e=cx+sg*L/2
        for q in((e,cy-1.8,e-sg*4.6,cy-1.8),(e,cy+1.8,e-sg*4.6,cy+1.8),(e-sg*4.6,cy-1.8,e-sg*4.6,cy+1.8)):ln(*q,m)
        for k_ in range(18):t0,t1=-math.pi/2+k_*math.pi/18,-math.pi/2+(k_+1)*math.pi/18;ln(e-sg*(1.0+5.2*math.cos(t0)),cy+5.2*math.sin(t0),e-sg*(1.+5.2*math.cos(t1)),cy+5.2*math.sin(t1),m)
def hoop(x,y,sg,wall_=True,z=0):
    B((min(x,x+sg*.04),y-.9,2.75+z),(max(x,x+sg*.04),y+.9,3.85+z),'white',bev=.01);[B((min(x+sg*.04,x+sg*.045),y+a,3.02+z),(max(x+sg*.04,x+sg*.045),y+b,3.47+z),'red',bev=0) for a,b in((-.3,-.26),(.26,.3))];B((min(x+sg*.04,x+sg*.045),y-.3,3.45+z),(max(x+sg*.04,x+sg*.045),y+.3,3.49+z),'red',bev=0)
    tube([(x+sg*(.28+.23*math.cos(t)),y+.23*math.sin(t),3.05+z) for t in[k_*2*math.pi/16 for k_ in range(17)]],[.012]*17,'red',6)
    for k_ in range(10):t=k_*2*math.pi/10;CY((x+sg*(.28+.225*math.cos(t)),y+.225*math.sin(t),3.04+z),(x+sg*(.28+.13*math.cos(t+.35)),y+.13*math.sin(t+.35),2.62+z),.004,'white',n=4)
    if wall_:[B((min(x,x-sg*.9),y+a-.03,3.3+z),(max(x,x-sg*.9),y+a+.03,3.36+z),'dark',bev=0) for a in(-.5,.5)]
court(cx,cy,19.,12.);hoop(gx0+.95+.6,cy,1);hoop(gx1-.95-.6,cy,-1)
for i in range(4):  # tribúna pri severnej stene
    B((-48,gy1-.75*(4-i)+.0,0),(-36,gy1-.75*(3-i),.42*(i+1)),'plank',bev=.01)
sol(-48,gy1-3.05,-36,gy1)
for x in range(-50,-32,6):
    for y in(-5.5,1.,7.5):light(x+1.5,y,gh,2.)
for sg in(1,-1):
    for i in range(5):x=gx0 if sg>0 else gx1;y0_=-9.4+i*1.25;(B((min(x,x+sg*.08),y0_,.1),(max(x,x+sg*.08),y0_+1.2,1.9),'pad',bev=.03) if y0_<-2.4 else None)
sg_('score',(-39,gy0+.05,4.5),(-43.2,gy0+.05,5.8)) if 0 else poster('score','x',gy0,-41.1,3.1,3.4,1.0,1)
BS_((-34.6,-9.8,0),(-31.6,-8.6,.32),'pad',.32,bev=.05);BS_((-34.4,-9.7,.32),(-31.8,-8.7,.6),'pad',.6,bev=.05);B((-37.4,-9.6,0),(-36.0,-9.0,1.05),'leather',bev=.06);sol(-37.4,-9.6,-36,-9.)
for x in(-45,-44,-43):CY((x,-9.75,0),(x,-9.75,gh-.1),.02,'birch',n=8)
# ================================================================ jedáleň
GG='scK';kx0,kx1,ky0,ky1,kh=30.2,50.,-10.,9.,4.2
hq(kx0,kx1,ky0,ky1,0,'lino');hq(kx0,kx1,ky0,ky1,kh,'ceil',False);SW=[(32.+i*3.6,34.8+i*3.6,.8,3.3) for i in range(5)];EW=[(-8.6+i*3.6,-5.8+i*3.6,.8,3.3) for i in range(3)]
wall('y',kx0,ky0,ky1,kh,1,[(-1.,1.,0,2.3)],up='warm');wall('y',kx1,ky0,ky1,kh,-1,EW,up='warm');wall('x',ky0,kx0,kx1,kh,1,SW,up='warm');wall('x',ky1,kx0,kx1,kh,-1,(),up='warm')
for a,b,c,d in SW:wind('x',ky0,-1,a,b,c,d,.3)
for a,b,c,d in EW:wind('y',kx1,1,a,b,c,d,.3)
TB=[]
for i in range(4):
    for j in range(3):
        x=32.6+i*4.3;y=-7.6+j*3.6;TB.append((x,y));BS_((x,y-.45,.70),(x+3.0,y+.45,.75),'birch',.76,bev=.015)
        for a in(.4,2.5):B((x+a,y-.35,0),(x+a+.08,y+.35,.70),'metal',bev=0)
        for sg in(1,-1):B((x,y+sg*.80-.15,.40),(x+3.,y+sg*.80+.15,.44),'teal',bev=.01);[B((x+a,y+sg*.8-.1,0),(x+a+.05,y+sg*.8+.1,.40),'metal',bev=0) for a in(.3,2.6)];sol(x,y+sg*.65,x+3.,y+sg*.95,.45)
        if R.random()<.8:B((x+.6,y-.3,.75),(x+1.,y+.0,.765),R.choice(['cush','grey','red']),bev=0)
for i in range(5):
    for j in range(3):light(32.4+i*3.9,-6.6+j*5.4,kh,1.5)
BS_((34.,5.9,0),(46.,6.8,.92),'steel',1.0,bev=.01);B((33.9,5.75,.92),(46.1,6.9,.96),'steel',bev=.01);B((34.2,6.6,1.35),(45.8,6.9,1.38),'glass' if 'glass' in MAT else 'steel',bev=0) if 0 else None
for i in range(7):B((34.6+i*1.6,6.05,.955),(35.9+i*1.6,6.65,.985),['cush','front','leather','ylw','grey','red','paper'][i],bev=.01)
for x in(34.1,40.,45.9):CY((x,6.75,.96),(x,6.75,1.5),.014,'metal',n=6)
B((34.,6.45,1.48),(46.,6.95,1.51),'steel',bev=0);BS_((34.,8.35,0),(39.,8.95,.95),'steel',bev=.01);BS_((39.4,8.2,0),(41.2,8.95,2.0),'white',bev=.02);BS_((41.6,8.3,0),(43.4,8.95,.95),'steel',bev=.01);[LA([(0,0),(.16,0),(.17,.22),(.15,.22),(0,.02)],'metal',c=(41.95+i*.45,8.6,.95),n=14) for i in range(3)];poster('menu','x',ky1,36.6,1.7,1.9,1.42,-1);sol(33.,6.,34.,9.) ;B((33.0,6.0,0),(33.9,6.1,1.0),'dado',bev=0);sol(46.,5.9,50,6.1);B((46.1,5.95,0),(50,6.05,1.0),'dado',bev=0);poster('p2','y',kx0,-5.,1.4,.8,1.2,1);poster('p3','y',kx0,-3.6,1.4,.8,1.2,1);poster('p5','y',kx0,4.,1.4,.8,1.2,1);bin_(31.,-9.4);bin_(31.,4.9);bin_(49.4,4.9)
# ================================================================ vonkajšok
GG='scX';FL=0;GZ=-.45;ZO=GZ
FX0,FX1=-60.,60.;FY0,FY1=-30.,42.
mt('facs',s('b9b2a0'),.9,nrm='concr_n.jpg',scale=(2.,2.))
def fac(ax,p,a,b,z0,z1,sg,ops,m='brick'):
    ops=[(o[0],o[1],o[2]-GZ,o[3]-GZ) for o in ops];zs=sorted({z0,z1}|{v for o in ops for v in(o[2],o[3])});fn=wxo if ax=='x' else wyo
    for z,y in zip(zs,zs[1:]):  # po pásoch, lebo okná sú v dvoch radoch
        fn(p,a,b,z,y,m,sg,[(o[0],o[1],z,y) for o in ops if o[2]<=z+1e-4 and o[3]>=y-1e-4])
    for o in ops:
        if o[2]>.5:
            t0,t1=sorted((p-sg*.02,p+sg*.08));q=((o[0]-.08,t0,o[2]-.10),(o[1]+.08,t1,o[2])) if ax=='x' else((t0,o[0]-.08,o[2]-.10),(t1,o[1]+.08,o[2]));B(*q,'facs',bev=0);q=((o[0]-.05,min(p,p+sg*.03),o[3]),(o[1]+.05,max(p,p+sg*.03),o[3]+.22)) if ax=='x' else((min(p,p+sg*.03),o[0]-.05,o[3]),(max(p,p+sg*.03),o[1]+.05,o[3]+.22));B(*q,'facs',bev=0)
TP=7.6-GZ;w2=[]
for c in CLS:
    for i in range(3):a=c[0]+.6+i*2.75;w2+=[(a,a+2.3,.95,2.75),(a,a+2.3,.95+H1,2.75+H1)]
fac('x',-9.7,-30.2,-6.1,0,TP,-1,[w for w in w2 if w[0]<0]);fac('x',-9.7,6.1,30.2,0,TP,-1,[w for w in w2 if w[0]>0])
fac('x',-11.7,-6.1,6.1,0,TP+.8,-1,[(-5.,-2.9,.9,2.7),(-2.1,-.05,GZ,2.55),(.05,2.1,GZ,2.55),(2.9,5.,.9,2.7),(-5.,-2.,.8+H1,2.7+H1),(-1.5,1.5,.8+H1,2.7+H1),(2.,5.,.8+H1,2.7+H1)])
for sg in(1,-1):wy(sg*6.1,-11.7,-9.7,0,TP+.8,'brick',sg)
nw=[(-27.6,-25.6),(-23.8,-21.8),(-18.6,-16.6),(-15.4,-13.4),(-9.,-7.4),(9.2,11.2),(12.6,14.6),(17.,19.),(21.,23.)];nu=[(-27.4,-25.4),(-23.6,-21.6),(-18.4,-16.),(-14.6,-12.2),(-10.8,-8.4),(-7.,-4.6),(4.6,7.),(9.,11.4),(13.4,15.8),(17.8,20.2),(22.2,24.6),(26.,28.4)]
fac('x',9.3,-30.2,30.2,0,TP,1,[(a,b,.95,2.6) for a,b in nw]+[(a,b,.95+H1,2.6+H1) for a,b in nu]+[(-1.6,1.6,3.6,6.1),(25.6,27.,GZ,2.3)]);wx(9.1,-30.2,30.2,TP-.5,TP,'brick',1) if 0 else None
fac('y',-30.2,-9.7,9.3,TP-3.7,TP,-1,[(-1,1,.9+H1,2.6+H1)]);fac('y',30.2,-9.7,9.3,TP-3.7,TP,1,[(-1,1,.9+H1,2.6+H1)])
hq(-30.2,30.2,-9.7,9.3,TP-.35,'dark');hq(-6.1,6.1,-11.7,-9.7,TP-.35,'dark')
for a,b in(((-30.35,-9.85),(-6.1,-9.45)),((6.1,-9.85),(30.35,-9.45)),((-30.35,9.05),(30.35,9.45)),((-30.35,-9.8),(-29.95,9.4)),((29.95,-9.8),(30.35,9.4))):B((*a,TP-.02),(*b,TP+.14),'facs',bev=.02)
B((-6.35,-11.95,TP+.78),(6.35,-11.4,TP+1.0),'facs',bev=.03);B((-6.3,-11.76,3.55-GZ-.35),(6.3,-11.7,3.55-GZ-.05),'facs',bev=0);wx(-9.7,-6.1,6.1,TP,TP+.8,'brick',1)
sg_('name',(-4.2,-11.79,TP-.05),(4.2,-11.79,TP+.70));B((-4.35,-11.78,TP-.12),(4.35,-11.70,TP+.77),'dark',bev=.01)
# strieška vchodu so stĺpmi
for x in(-2.9,2.9):CY((x,-13.5,.45),(x,-13.5,3.35),.17,'facs',n=20);B((x-.24,-13.74,0),(x+.24,-13.26,.45),'facs',bev=.02);sol(x-.24,-13.74,x+.24,-13.26)
B((-3.4,-14.,3.35),(3.4,-11.7,3.68),'facs',bev=.02)
for i in range(3):B((-3.4-i*0,-14.0-i*.34,0),(3.4,-11.7,.45-i*.15),'concr',bev=.01)
for sg in(1,-1):sol(sg*3.4,-14.6,sg*3.6,-11.7,.9);CY((sg*3.3,-14.6,.0),(sg*3.3,-14.6,1.0),.02,'dark',n=8);CY((sg*3.3,-12.,.45),(sg*3.3,-12.,1.45),.02,'dark',n=8);CY((sg*3.3,-14.6,1.0),(sg*3.3,-12.,1.45),.024,'dark',n=8)
for i in range(3):B((25.2,9.3,0),(27.4,10.2+i*.34,.45-i*.15),'concr',bev=.01)
# telocvičňa a jedáleň zvonku
gt=gh+.6-GZ;fac('x',-10.3,-52.3,-30.2,0,gt,-1,VW);fac('x',12.3,-52.3,-30.2,0,gt,1,VW);fac('y',-52.3,-10.3,12.3,0,gt,-1,HW);fac('y',-30.2,-10.3,-9.7,0,gt,1,());fac('y',-30.2,9.3,12.3,0,gt,1,());fac('y',-30.2,-9.7,9.3,TP,gt,1,());hq(-52.3,-30.2,-10.3,12.3,gt-.3,'dark')
for a,b in(((-52.45,-10.45),(-30.05,-10.1)),((-52.45,12.1),(-30.05,12.45)),((-52.45,-10.4),(-52.1,12.4)),((-30.4,-10.4),(-30.05,12.4))):B((*a,gt-.02),(*b,gt+.12),'facs',bev=.02)
kt=kh+.5-GZ;fac('x',-10.3,30.2,50.3,0,kt,-1,SW,'facb' if 'facb' in MAT else 'facade');fac('x',9.3,30.2,50.3,0,kt,1,(),'facb');fac('y',50.3,-10.3,9.3,0,kt,1,EW,'facb');hq(30.2,50.3,-10.3,9.3,kt-.25,'dark');fac('y',30.2,-10.3,-9.7,0,kt,-1,(),'facb')
for a,b in(((30.2,-10.45),(50.45,-10.1)),((30.2,9.1),(50.45,9.45)),((50.1,-10.4),(50.45,9.4))):B((*a,kt-.02),(*b,kt+.12),'facs',bev=.02)
for q in((-30.3,-9.8,-6.1,-9.6),(6.1,-9.8,30.3,-9.6),(-6.2,-11.8,-2.1,-11.5),(2.1,-11.8,6.2,-11.5),(-6.2,-11.8,-6.,-9.6),(6.,-11.8,6.2,-9.6),(-30.3,9.1,25.6,9.4),(27.,9.1,30.3,9.4),(-52.4,-10.4,-30.1,-10.1),(-52.4,12.1,-30.1,12.4),(-52.4,-10.4,-52.1,12.4),(-30.3,9.3,-30.,12.4),(30.1,-10.4,50.4,-10.1),(30.1,9.1,50.4,9.4),(50.1,-10.4,50.4,9.4)):sol(*q,h=5)
# pozemok
def gr(x0,x1,y0,y1,z,m):
    nx=max(1,int((x1-x0)/12));ny=max(1,int((y1-y0)/12))
    for i in range(nx):
        for j in range(ny):hq(x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx,y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny,z,m)
gr(-75,75,-30.4,60,0,'grass')
gr(-3.4,3.4,-30.4,-14.6,.012,'slab');gr(-30,-3.4,-18,-15.4,.012,'slab');gr(3.4,52,-18,-15.4,.012,'slab');gr(50.4,54.5,-18,14.,.012,'slab');gr(20,54.5,11.,14.,.012,'slab');gr(25,27.6,10.2,11.,.012,'slab') if 0 else hq(25,27.6,10.,11.,.012,'slab')
gr(-20,12,17,35,.012,'asph');gr(-24,-20,11,35,.012,'slab') if 0 else None;gr(-20,20,11.,13.6,.012,'slab');gr(-2,1,13.6,17,.012,'slab')
ZO=GZ+.012;court(-4.,26.,28.,15.)
for sg in(1,-1):
    x=-4.-sg*14.6;CY((x-sg*.9,26.,0),(x-sg*.9,26.,3.3),.08,'dark',n=12);B((min(x-sg*.9,x),25.96,3.25),(max(x-sg*.9,x),26.04,3.33),'dark',bev=0);hoop(x,26.,sg,False);sol(x-sg*.9-.1,25.9,x-sg*.9+.1,26.1)
ZO=GZ
for i in range(4):B((14.0+i*.7,18.,0),(14.7+i*.7,33.,.40*(i+1)),'plank',bev=.01) if 0 else B((14.+i*.7,18.,.40*i),(14.72+i*.7,33.,.40*(i+1)),'plank',bev=.01)
wy(16.82,18,33,0,1.6,'dark',1);sol(14.,18.,16.85,33.)
# kontajnery, kút, kde čaká partia
for x in(31.4,34.4):BS_((x,10.2,.12),(x+2.4,11.6,1.25),'front',1.3,bev=.03);B((x-.05,10.1,1.25),(x+2.45,11.65,1.36),'dark',bev=.03)
wall('x',14.4,30.,40.,2.0,-1,lo=None,up='brick',skirt=False);wx(14.6,30.,40.,0,2.0,'brick',1);B((29.9,14.3,2.),(40.1,14.7,2.1),'facs',bev=.02);sol(30,14.3,40,14.7);poster('gr1','x',14.4,34.,.6,1.3,1.3,-1);poster('gr3','x',14.4,37.,.6,2.,1.,-1)
# plot, brána, cesta
def fence(ax,p,a,b):
    n=max(1,round((b-a)/3.));
    for i in range(n+1):
        u=a+(b-a)*i/n;q=(u,p) if ax=='x' else(p,u);B((q[0]-.18,q[1]-.18,0),(q[0]+.18,q[1]+.18,1.75),'brick',bev=0);B((q[0]-.22,q[1]-.22,1.75),(q[0]+.22,q[1]+.22,1.85),'facs',bev=.02)
    for z in(.35,1.5):B(*(((a,p-.02,z),(b,p+.02,z+.05)) if ax=='x' else((p-.02,a,z),(p+.02,b,z+.05))),'dark',bev=0)
    m=int((b-a)/.16)
    for i in range(m):u=a+(b-a)*(i+.5)/m;q=(u,p) if ax=='x' else(p,u);B((q[0]-.010,q[1]-.010,.15),(q[0]+.010,q[1]+.010,1.68),'dark',bev=0)
    sol(*((a,p-.2,b,p+.2) if ax=='x' else(p-.2,a,p+.2,b)))
fence('x',-30.,-57,-3.4);fence('x',-30.,3.4,57)
for q in((-57.2,-30,-56.8,42),(56.8,-30,57.2,42),(-57,39.8,57,42)):sol(*q)
for x in(-57,57):
    for y in range(-30,40,6):B((x-.04,y,0),(x+.04,y+.08,2.),'grey',bev=0)
    for z in(.1,1.,1.95):B((x-.015,-30,z),(x+.015,40,z+.04),'grey',bev=0)
for sg in(1,-1):B((sg*3.4-.3,-30.3,0),(sg*3.4+.3,-29.7,2.6),'brick',bev=0);B((sg*3.4-.36,-30.36,2.6),(sg*3.4+.36,-29.64,2.75),'facs',bev=.03);SP_=None;LA([(0,0),(.12,0),(.14,.1),(.17,.25),(.12,.38),(0,.42)],'glow',c=(sg*3.4,-30.,2.75),n=16)
gr(-75,75,-33.,-30.4,.02,'slab');gr(-75,75,-40.,-33.15,-.10,'asph');B((-75,-33.15,-.14),(75,-33.,.02),'concr',bev=0);gr(-75,75,-70,-40.,-.02,'grass');gr(-75,75,-42,-40.15,.02,'slab') 
for x in range(-72,75,5):hq(x,x+2.4,-36.6,-36.45,-.092,'paper')
sol(-75,-34.5,75,-33.);B((7.,-32.6,0),(7.06,-32.54,2.6),'steel',bev=0);B((6.7,-32.62,2.1),(7.36,-32.56,2.6),'yellow',bev=.01)
# parkovisko pre učiteľov (vpravo vpredu)
gr(30,52,-28,-19,.012,'asph')
for i in range(7):hq(32+i*3.,32.08+i*3.,-28,-23.5,.02,'paper')
_grab(S5,'car') if 'def car(' in S5 else None
exec("""
for x,y,a,m in((33.5,-25.7,math.pi/2,'suit'),(39.6,-25.6,math.pi/2,'red'),(45.4,-25.8,-math.pi/2,'cream')):
    ZO=GZ+.12
    try:car(x,y,a,m);sol(x-.95,y-2.1,x+.95,y+2.1,1.4)
    except Exception as e:print('CAR',e)
""");ZO=GZ
# lavičky, koše, stojany na bicykle, vlajka
for x,y in((-9,-14.7),(-15,-14.7),(9,-14.7),(15,-14.7),(-7,-24),(7,-24)):B((x-.9,y-.22,.40),(x+.9,y+.22,.45),'plank',bev=.01);B((x-.9,y+.20,.55),(x+.9,y+.24,.90),'plank',bev=.01);[B((x+a,y-.2,0),(x+a+.05,y+.22,.42),'dark',bev=0) for a in(-.8,.75)];sol(x-.9,y-.25,x+.9,y+.25,.9)
for x,y in((-4.2,-15.),(4.2,-15.),(-4.6,-27.),(20.,14.2),(28.6,10.8)):bin_(x,y,'front',.26,.85)
for i in range(7):tube([(-20+i*.6,-13.2,0),(-20+i*.6,-13.2,.75),(-20+i*.6,-12.9,.9),(-20+i*.6,-12.6,.75),(-20+i*.6,-12.6,0)],[.022]*5,'steel',6)
sol(-20.1,-13.3,-16.2,-12.5,.9);CY((-11,-22,0),(-11,-22,8.),.05,'steel',n=10);B((-10.95,-22.01,6.6),(-9.2,-21.99,7.7),'pad',bev=0);B((-10.95,-22.015,7.05),(-9.2,-21.985,7.25),'yellow',bev=0);sol(-11.1,-22.1,-10.9,-21.9)
# domy cez ulicu
for i,(x,m) in enumerate(((-58,'facr'),(-42,'facg'),(-26,'facb'),(-10,'facade'),(8,'facr'),(24,'facg'),(40,'facade'),(56,'facb'))):
    h=R.uniform(5.2,6.4);wd=R.uniform(10,13);y=-45.;B((x-wd/2,y-8,0),(x+wd/2,y,h),m,bev=0)
    P([(x-wd/2-.4,y+.4,h-.1),(x+wd/2+.4,y+.4,h-.1),(x+wd/2+.4,y-4,h+3.),(x-wd/2-.4,y-4,h+3.)],'roof');P([(x+wd/2+.4,y-8.4,h-.1),(x-wd/2-.4,y-8.4,h-.1),(x-wd/2-.4,y-4,h+3.),(x+wd/2+.4,y-4,h+3.)],'roof')
    for a in(-.34,-.1,.34,.1):
        for z in(.9,3.4):
            if z+1.3>h:continue
            B((x+wd*a-.5,y,z),(x+wd*a+.5,y+.03,z+1.25),'winx',bev=0);B((x+wd*a-.58,y,z-.1),(x+wd*a+.58,y+.08,z),'white',bev=0)
    B((x-.5+wd*.22,y,0),(x+.45+wd*.22,y+.05,2.1),'front',bev=0)
# stromy a kríky
LF_=[]
for x,y,r in((-10,-19.5,1.7),(10,-19.5,1.6),(-18,-23.5,1.9),(18,-24,1.8),(-28,-21,1.7),(-38,-20,2.0),(-46,-25,1.8),(26,-14.0,1.3),(-52,-16,1.6),(-30,20,1.9),(-34,30,2.1),(-26,36,1.7),(24,20,1.8),(26,31,2.),(44,24,2.1),(38,34,1.9),(50,32,1.7),(-46,20,1.9),(-50,34,2.),(12,38,1.8),(-8,38,1.6),(-66,0,2.4),(66,4,2.3),(-68,20,2.4),(68,28,2.5)):
    tube([(x,y,-.1),(x+.03,y,.9),(x+.06,y+.05,1.9),(x,y+.05,3.0)],[.20,.14,.11,.06],'bark',8);LF_+=blob_((x,y,3.4+r*.25),(r,r,r*.9),int(80*r));sol(x-.2,y-.2,x+.2,y+.2)
    if r>1.8:LF_+=blob_((x+.3*r,y-.3*r,3.6+r*.9),(r*.6,r*.6,r*.5),int(34*r))
for a,b,y in((-29,-7,-10.6),(7,29,-10.6),(-50,-32,-11.2)):
    for i in range(int((b-a)/1.0)):LF_+=blob_((a+i*1.0,y,.42),(.56,.42,.46),14)
sol(-29.5,-11.1,-6.6,-10.1,.9);sol(6.6,-11.1,29.4,-10.1,.9);sol(-50.6,-11.7,-31.5,-10.7,.9)
cards(LF_,'foliage',.36,'scL')
# ================================================================ sklá a pohyblivé kusy (počiatok = pánt)
ZO=0.;gl=G2('scW')
GGW=[]
def gls(ax,p,a,b,z0,z1):
    global GG;sv=GG;GG='scW';(wx(p,a,b,z0,z1,'glass',1) if ax=='x' else wy(p,a,b,z0,z1,'glass',1));GG=sv
for a,b,z0,z1 in w2:gls('x',-9.63,a,b,z0,z1)
for a,b in((-5.,-2.9),(2.9,5.)):gls('x',-11.63,a,b,.9,2.7)
for a,b in((-5.,-2.),(-1.5,1.5),(2.,5.)):gls('x',-11.63,a,b,.8+H1,2.7+H1)
for a,b in nw:gls('x',9.03,a,b,.95,2.6)
for a,b in nu:gls('x',9.03,a,b,.95+H1,2.6+H1)
gls('x',9.03,-1.6,1.6,3.6,6.1)
for x in(-30.13,30.13):gls('y',x,-1,1,.9+H1,2.6+H1)
for a,b,c,d in VW:gls('x',-10.23,a,b,c,d);gls('x',12.23,a,b,c,d)
for a,b,c,d in HW:gls('y',-52.23,a,b,c,d)
for a,b,c,d in SW:gls('x',-10.23,a,b,c,d)
for a,b,c,d in EW:gls('y',50.23,a,b,c,d)
b_=G2('scd')   # krídlo triedy .95
for q in((0,.13,0,2.14),(.82,.95,0,2.14),(.13,.82,0,1.15),(.13,.82,1.95,2.14)):b_((q[0],-.022,q[2]),(q[1],.022,q[3]),'front',bev=0)
b_((.13,-.006,1.15),(.82,.006,1.95),'frost',bev=0);b_((.02,-.024,.02),(.93,.024,.24),'steel',bev=0)
for sg in(1,-1):cyl((.87,sg*.022,1.02),(.87,sg*.07,1.02),.012,'metal','scd');cyl((.87,sg*.07,1.02),(.76,sg*.07,1.02),.011,'metal','scd')
b_=G2('scdd')  # polovica dvojkrídla 1.0
for q in((0,.10,0,2.29),(.90,.995,0,2.29),(.10,.90,0,1.05),(.10,.90,2.05,2.29)):b_((q[0],-.022,q[2]),(q[1],.022,q[3]),'red',bev=0)
b_((.10,-.006,1.05),(.90,.006,2.05),'glass',bev=0);[b_((.08,sg*.03-.006,.98),(.92,sg*.03+.006,1.04),'metal',bev=0) for sg in(1,-1)]
b_=G2('scdg')  # vchodové krídlo 1.02
for q in((0,.09,0,2.54),(.93,1.02,0,2.54),(.09,.93,0,.30),(.09,.93,2.40,2.54)):b_((q[0],-.022,q[2]),(q[1],.022,q[3]),'dark',bev=0)
b_((.09,-.006,.30),(.93,.006,2.40),'glass',bev=0);[cyl((.88,sg*.06,.9),(.88,sg*.06,1.35),.013,'metal','scdg') for sg in(1,-1)]
b_=G2('sclk')  # dvierka hrdinovej skrinky (pánt vľavo, .36 široké, čelom -y)
b_((0,-.012,.13),(.356,0,1.84),'lkr',bev=.004);[b_((.09,-.014,z),(.27,-.012,z+.012),'dark',bev=0) for z in(1.58,1.63,1.68)];b_((.30,-.030,.98),(.325,-.012,1.10),'metal',bev=0);u=AT['freak'];quad([(.09,-.0135,1.12),(.27,-.0135,1.12),(.27,-.0135,1.42),(.09,-.0135,1.42)],'sgn','sclk',uv=((u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])))
b_=G2('scst')  # dvierka kabínky .76
b_((0,-.014,.15),(.76,.014,1.98),'lkr',bev=0)
b_=G2('scbn');lathe([(0,0),(.20,0),(.245,.72),(.257,.72),(.257,.74),(.226,.74),(.21,.05),(0,.04)],'dark','scbn',(0,0,0),18)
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
for g in GR:o=bpy.data.objects[g];o.data.calc_loop_triangles();print('TRI',g,len(o.data.loop_triangles),len(o.material_slots))
k=src.index("def lm(n,ang,mar):");exec(src[k:src.index("lm('shell'",k)])
for n,m in(('scA',.0006),('scB',.0006),('scC',.0010),('scG',.0010),('scK',.0010),('scX',.0005)):lm(n,1.15,m);print('LM',n,flush=True)
json.dump(dict(sol=SOL,do=DO,seat=SEAT,cls=CLS,sk=SK,tb=TB,lt=LT),open('/home/claude/g/sch.json','w'))
print('OBJ',[o.name for o in bpy.data.objects]);bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/sch.blend')
