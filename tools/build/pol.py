# POLICAJNÁ STANICA Blackwood: ptG okolie, ptX fasáda, ptA vstup+predná časť, ptB detektívi+šéf, ptC výsluch+väzenie+návštevy, dynamické: plM prístroj, plN ihla, plD mreže, plH čiapka, plB odznak, ptT strom
import sys
_c=open('/home/claude/g/camp.py').read();exec(_c[:_c.index("# ---- terén")].replace("cpsg.json","ptsg.json").replace("CX=-430.","CX=-620."))
_b=open('/home/claude/g/camp_b.py').read();exec(_b[:_b.index("exec(open('camp_c.py')")])
def gz(x,y):return 0.
mt('ptsg',tex='ptsg.jpg',r=.55);mt('tilc',tex='tilc.jpg',r=.95,scale=(.6,.6));mt('terr',tex='terr.jpg',r=.24,scale=(2.,2.));mt('lino',tex='lino.jpg',r=.34,scale=(2.4,2.4));mt('grass',tex='grass.jpg',r=1.,scale=(2.4,2.4))if 'grass' not in MAT else 0
for n_,c_,r_ in(('wup','d9d6c8',.9),('wlo','5b7284',.7),('wgr','b9bdb8',.92),('wgd','6d7672',.8),('wch','cfc4a6',.9),('int1','8d989c',.92),('int2','3f4a50',.8),('stl','8b9298',.4),('bar','3b4148',.4),('pdk','1c2a48',.5),('pwh','e8eaec',.4),('pbl','2456c8',.3),('fabg','5d666c',.95),('fabb','2f4a78',.95),('orj','e07a2c',.9),('plas','cf4f34',.45),('scn','0c0e12',.2),('conw','a4a39c',.9),('band','c9c4b4',.85),('winx','1c2830',.08),('mirr','6a7880',.03),('litw','ffe6b8',.5),('blug','3a7cff',.3),('redg','ff3020',.3),('grng','30e060',.3),('tan','a07c50',.8),('chr','c9ced2',.25)):mt(n_,s(c_),r_,emit=dict(litw=(3.2,2.5,1.5),blug=(.3,.9,5.)).get(n_))
mt('glas1',s('cfe0e6'),.04,alpha=.10);mt('patt',s('4a2c1a'),.8)
if 'lblu' not in MAT:mt('lblu',s('2050d8'),.4)
Sg0=Sg
def Sg(n,p,d,w,h,off=0.):
    global AT;m=GM;u=AT[n];x,y,z=p;up={'u':(0,1,0)}.get(d,(0,0,1));r={'s':(1,0,0),'n':(-1,0,0),'e':(0,1,0),'w':(0,-1,0),'u':(1,0,0)}[d];q=lambda a,b:(x+r[0]*a*w/2+up[0]*b*h/2,y+r[1]*a*w/2+up[1]*b*h/2,z+up[2]*b*h/2);face([q(-1,-1),q(1,-1),q(1,1),q(-1,1)],'ptsg',[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])])
OX=CX;H=3.0;fz=.45;RM=[]
def pf(ax,p,u,v,za,zb,sg,m): # zvislá plocha; sg = kam pozerá
    if v-u<.004 or zb-za<.004:return
    q=[(u,p,za),(v,p,za),(v,p,zb),(u,p,zb)] if ax=='x' else [(p,u,za),(p,v,za),(p,v,zb),(p,u,zb)]
    if (sg<0)!=(ax=='x'):q=q[::-1]
    sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);k=0 if ax=='x' else 1;face(q,m,[(w[k]/sc[0],w[2]/sc[1]) for w in q])
def side(ax,p,a,b,ops,sg,lo,up,h=H,z1=1.1):
    def seg(u,v,za,zb):
        if zb<=z1 or not lo:pf(ax,p,u,v,za,zb,sg,lo if lo else up)
        elif za>=z1:pf(ax,p,u,v,za,zb,sg,up)
        else:pf(ax,p,u,v,za,z1,sg,lo);pf(ax,p,u,v,z1,zb,sg,up)
    c=a
    for o in sorted(ops):seg(c,o[0],0,h);seg(o[0],o[1],0,o[2]);seg(o[0],o[1],o[3],h);c=o[1]
    seg(c,b,0,h)
    c=a # lišty
    for o in [*sorted(q for q in ops if q[2]<.05),(b,b,0,0)]:
        if o[0]-c>.02:
            for z0,z1_,t,m in((0,.10,.014,'bar'),(z1-.02,z1+.03,.012,'bar') if lo else(0,0,0,'bar')):
                if z1_:Bx(*(((c,p,z0),(o[0],p+sg*t,z1_)) if ax=='x' else((p,c,z0),(p+sg*t,o[0],z1_))),m)
        c=o[1]
def fr(ax,p,t,o,m='bar',w=.06): # rám otvoru
    u,v,za,zb=o[:4];f=lambda A,B_:Bx(*((A,B_) if ax=='x' else((A[1],A[0],A[2]),(B_[1],B_[0],B_[2]))),m,.004);d0,d1=p-t-.012,p+t+.012
    f((u-w,d0,za-(w if za>.05 else 0)),(u+.012,d1,zb+w));f((v-.012,d0,za-(w if za>.05 else 0)),(v+w,d1,zb+w));f((u-w,d0,zb-.012),(v+w,d1,zb+w))
    if za>.05:f((u-w,d0-.02,za-w),(v+w,d1+.02,za+.012))
def bars(ax,p,u,v,z0,z1,st=.115,r=.013,m='bar'):
    n=max(1,round((v-u)/st))
    for i in range(n+1):q=u+(v-u)*i/n;Cy(*(((q,p,z0),(q,p,z1)) if ax=='x' else((p,q,z0),(p,q,z1))),r,m,6,cap=None)
    for z in(z0+.02,(z0+z1)/2,z1-.02):Bx(*(((u,p-.012,z-.02),(v,p+.012,z+.02)) if ax=='x' else((p-.012,u,z-.02),(p+.012,v,z+.02))),m)
def leaf(ax,p,o,hs,sg,m='stl',win=1,ang=0): # otvorené krídlo kolmo na stenu; hs=0 pánt vľavo
    u,v,za,zb=o[:4];w=v-u-.03;h=u+.012 if hs==0 else v-.052;k=lambda A,B_:Bx(*((A,B_) if ax=='x' else((A[1],A[0],A[2]),(B_[1],B_[0],B_[2]))),m,.004);q0,q1=p+sg*.09,p+sg*(.09+w)
    if win:
        for a,b,c,d in((0,1,0,.48),(0,1,.93,1),(0,.18,.48,.93),(.82,1,.48,.93)):k((h,q0+(q1-q0)*a,.01+c*(zb-.03)),(h+.04,q0+(q1-q0)*b,.01+d*(zb-.03)))
        z=[(h+.02,q0+(q1-q0)*a,.01+c*(zb-.03)) for a,c in((.18,.48),(.82,.48),(.82,.93),(.18,.93))];face([q if ax=='x' else(q[1],q[0],q[2]) for q in z],'glass',[(0,0)]*4)
    else:k((h,q0,.01),(h+.04,q1,zb-.02))
    e=q0+(q1-q0)*.9
    for s_ in(-1,1):a,b=(h+.02+s_*.02,e,1.0),(h+.02+s_*.07,e,1.0);c=(h+.02+s_*.07,e-(q1-q0)*.14,1.0);f=lambda q:q if ax=='x' else(q[1],q[0],q[2]);Cy(f(a),f(b),.010,'chr',7);Cy(f(b),f(c),.010,'chr',7)
    (sol(h,min(q0,q1),h+.05,max(q0,q1)) if ax=='x' else sol(min(q0,q1),h,max(q0,q1),h+.05))
def glas(ax,p,o,m='glass'):
    u,v,za,zb=o[:4];q=[(u,p,za),(v,p,za),(v,p,zb),(u,p,zb)];face([w if ax=='x' else(w[1],w[0],w[2]) for w in q],m,[(0,0)]*4)
def blind(ax,p,o,k=.62): # žalúzie
    u,v,za,zb=o[:4];n=int((zb-za)*k/.045)
    for i in range(n):z=zb-.03-i*.045;q=[(u+.02,p-.016,z-.012),(v-.02,p-.016,z-.012),(v-.02,p+.016,z+.012),(u+.02,p+.016,z+.012)];q=[w if ax=='x' else(w[1],w[0],w[2]) for w in q];face(q,'band',[(0,0)]*4);face(q[::-1],'band',[(0,0)]*4)
def wall(ax,p,a,b,ops,A,B_,t=.075): # priečka: A = strana -, B_ = strana +  (g,lo,up)
    global GG
    for sg,S_ in((-1,A),(1,B_)):
        if not S_:continue
        GG=S_[0];side(ax,p+sg*t,a,b,ops,sg,S_[1],S_[2])
    GG=(A or B_)[0]
    for o in ops:
        fr(ax,p,t,o)
        if len(o)>4 and o[4] in('w','wb'):glas(ax,p,o)
        if len(o)>4 and o[4]=='wb':blind(ax,p+.03,o)
    c=a
    for o in sorted(ops):
        if o[2]<.05:(sol(c,p-t,o[0],p+t,3) if ax=='x' else sol(p-t,c,p+t,o[0],3));c=o[1]
    (sol(c,p-t,b,p+t,3) if ax=='x' else sol(p-t,c,p+t,b,3))
def room(n,g,x0,y0,x1,y1,fl='lino',ce='tilc'):
    global GG;GG=g;RM.append([n,x0,y0,x1,y1]);face([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],fl);face([(x0,y0,H),(x0,y1,H),(x1,y1,H),(x1,y0,H)],ce)
def tl(x,y,l=1.2,ax='x',k=2,g=None): # stropné svetlo
    d=(l/2,.15) if ax=='x' else(.15,l/2);Bx((x-d[0]-.03,y-d[1]-.03,H-.05),(x+d[0]+.03,y+d[1]+.03,H-.002),'pwh');face([(x-d[0],y-d[1],H-.052),(x-d[0],y+d[1],H-.052),(x+d[0],y+d[1],H-.052),(x+d[0],y-d[1],H-.052)],'bulb',[(0,0)]*4);lit(x,y,H-.12,k,g)
def desk(x,y,yaw=0,w=1.5,d=.75,m='tan',seat=1,mon='s1',clut=1): # sediaci pozerá smerom yaw (0 = -y); stred stola
    global OX,OY,ROT
    o=(OX,OY,ROT);a={0:0,90:1,180:2,-90:-1}[yaw];OX,OY=T_((x,y,0))[:2];ROT=a
    Bx((-w/2,-d/2,.71),(w/2,d/2,.75),m,.008);Bx((-w/2+.02,-d/2+.03,.02),(-w/2+.44,d/2-.03,.71),'stl',.006);[Bx((-w/2+.03,d/2-.032,.06+k*.215),(-w/2+.43,d/2-.018,.255+k*.215),'wgr',.004) or Bx((-w/2+.17,d/2-.02,.17+k*.215),(-w/2+.29,d/2+.0,.185+k*.215),'bar') for k in range(3)];Bx((w/2-.06,-d/2+.03,0),(w/2-.02,d/2-.03,.71),'stl',.006);Bx((-w/2+.44,-d/2+.03,.30),(w/2-.05,-d/2+.05,.71),'stl')
    if mon:
        Bx((-.20,-.27,.75),(.20,-.03,.76),'bar',.004);Bx((-.22,-.30,.80),(.22,-.10,1.16),'wgr',.02);Bx((-.17,-.38,.84),(.17,-.29,1.12),'wgr',.03);Bx((-.19,-.102,.83),(.19,-.094,1.13),'scn');Sg(mon,(0,-.091,.98),'n',.36,.27);Bx((-.22,.02,.75),(.22,.17,.772),'wgr',.006);[Bx((-.205+c*.034,.03+r*.032,.772),(-.175+c*.034,.056+r*.032,.779),'pwh') for r in range(4) for c in range(12)];Bx((.28,.05,.75),(.34,.15,.772),'wgr',.01)
    if clut:
        for k in range(R.randrange(3,9)):Bx((.42+R.uniform(-.01,.01),-.28,.75+k*.008),(.64+R.uniform(-.01,.01),.02,.757+k*.008),R.choice(['milk','milk','cream','mstd']))
        mug(-.40+R.uniform(-.1,.1),.10,.75,R.choice(['milk','navy','lred','mstd']));Bx((-.62,-.25,.75),(-.44,-.05,.81),'blk',.01);Tb([(-.64,-.15,.84),(-.53,-.15,.86),(-.42,-.15,.84)],.022,'blk',7);La([(0,0),(.035,0),(.035,.09),(.03,.09),(.03,.01),(0,.01)],'bar',(.36,-.26,.75),10);[Cy((.36+.012*math.cos(q),-.26+.012*math.sin(q),.77),(.36+.03*math.cos(q),-.26+.03*math.sin(q),.90),.004,m_,5) for q,m_ in((0,'lred'),(2,'navy'),(4,'mstd'))]
    sol(-w/2,-d/2,w/2,d/2,1.0)
    if seat:chair(0,d/2+.42,0,seat if isinstance(seat,str) else 'fabg')
    OX,OY,ROT=o
def chair(x,y,yaw=0,m='fabg',base=1,arm=1,h=.46): # sediaci pozerá -y pri yaw 0
    global OX,OY,ROT
    o=(OX,OY,ROT);a={0:0,90:1,180:2,-90:-1}[yaw];OX,OY=T_((x,y,0))[:2];ROT=(ROT+a+4)%4 if 0 else a
    Bx((-.24,-.24,h-.07),(.24,.24,h),m,.03);Bx((-.22,.21,h+.10),(.22,.27,h+.55),m,.03);Bx((-.03,.22,h-.04),(.03,.27,h+.16),'bar')
    if base:
        Cy((0,0,.08),(0,0,h-.07),.03,'bar',8);[Bx((min(0,.28*math.cos(q))-.02,min(0,.28*math.sin(q))-.02,.05),(max(0,.28*math.cos(q))+.02,max(0,.28*math.sin(q))+.02,.085),'bar') for q in(0,1.5708,3.1416,4.7124)];[La([(0,0),(.03,.0),(.03,.05),(0,.05)],'blk',(.27*math.cos(q),.27*math.sin(q),0),8) for q in(0,1.5708,3.1416,4.7124)]
        if arm:[Bx((sg*.27-.025,-.16,h+.18),(sg*.27+.025,.14,h+.21),'bar',.01) or Bx((sg*.27-.012,-.02,h-.04),(sg*.27+.012,.03,h+.18),'bar') for sg in(-1,1)]
    else:[Cy((sx*.20,sy*.20,0),(sx*.20,sy*.20,h-.06),.013,'chr',7) for sx in(-1,1) for sy in(-1,1)];[Cy((sx*.20,.22,h-.1),(sx*.20,.24,h+.2),.013,'chr',7) for sx in(-1,1)]
    sol(-.24,-.24,.24,.27,.9);OX,OY,ROT=o
def cab(x0,y0,x1,y1,h,face_='n',n=4,m='stl'): # kartotéka
    Bx((x0,y0,0),(x1,y1,h),m,.008);z=(h-.06)/n
    for k in range(n):
        a,b=.04+k*z,.02+(k+1)*z
        if face_ in 'ns':y=y1 if face_=='n' else y0;s_=1 if face_=='n' else -1;Bx((x0+.02,y,a),(x1-.02,y+s_*.012,b),'wgr',.003);Bx(((x0+x1)/2-.06,y+s_*.012,(a+b)/2),((x0+x1)/2+.06,y+s_*.03,(a+b)/2+.015),'bar')
        else:x=x1 if face_=='e' else x0;s_=1 if face_=='e' else -1;Bx((x,y0+.02,a),(x+s_*.012,y1-.02,b),'wgr',.003);Bx((x+s_*.012,(y0+y1)/2-.06,(a+b)/2),(x+s_*.03,(y0+y1)/2+.06,(a+b)/2+.015),'bar')
    sol(x0,y0,x1,y1,h)
def plant(x,y,h=1.1):
    La([(0,0),(.13,0),(.17,.28),(.155,.28),(.12,.03),(0,.25)],'plas',(x,y,0),14)
    for i in range(16):a=i*2.4;L=h*R.uniform(.5,.85);d=R.uniform(.12,.36);p=[(x,y,.24),(x+d*.5*math.cos(a),y+d*.5*math.sin(a),.24+L*.75),(x+d*math.cos(a)*1.2,y+d*math.sin(a)*1.2,.24+L)];v=Vector((-math.sin(a),math.cos(a),0))*.035;q=[Vector(t) for t in p];f=[tuple(q[0]),tuple(q[1]-v),tuple(q[2]),tuple(q[1]+v)];face(f,'grn',[(0,0)]*4);face(f[::-1],'grn',[(0,0)]*4)
    sol(x-.17,y-.17,x+.17,y+.17,.9)
def bin2(x,y,m='bar'):La([(0,0),(.13,0),(.16,.36),(.15,.36),(.12,.02),(0,.02)],m,(x,y,0),14);sol(x-.15,y-.15,x+.15,y+.15,.35)
def board(n,p,d,w,h):Pl(n,p,d,w,h,'bar',.03)
_pl=Pl
def Pl(n,p,d,w,h,m='bar',t=.03):
    x,y,z=p;v={'s':(0,-1),'n':(0,1),'e':(1,0),'w':(-1,0)}[d];hx=(w/2+.02) if v[0]==0 else t/2;hy=(w/2+.02) if v[1]==0 else t/2;Bx((x-hx,y-hy,z-h/2-.02),(x+hx,y+hy,z+h/2+.02),m);Sg(n,(x+v[0]*(t/2+.004),y+v[1]*(t/2+.004),z),d,w,h)
exec(open('pol_b.py').read())
