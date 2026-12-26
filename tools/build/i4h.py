# spoločné pomôcky štyroch interiérov (nemocnica, kino, knižnica, garáž)
PN='i4sg';exec(open('/home/claude/g/plh.py').read())
cols((('crm','d8cdb0',.9),('crmd','b9a987',.85),('wntt','4a2d1c',.45),('wntd','2e1c12',.5),('mrbl','cfc8ba',.25),('mrbd','6e6a62',.3),('gldn','c59a45',.3),('ceil','e6e0d0',.95),('grnw','5d6b58',.9),('grnd','36443a',.75),('blgw','a8a488',.9),('blgd','6b5a44',.7),('carr','7a1f1c',.95),('carg','31473a',.95),('leth','3a1c14',.45),('letg','20382c',.45),('fabr','6a2a26',.95),('brss','c79a4a',.3),('chrm','cfd4da',.25),('blkp','141416',.45),('papw','e8e2d0',.9),('papy','d8c48a',.9),('boxb','a07a4c',.95),('boxd','7c5c38',.95),('redp','b02a20',.5),('grnp','3a6a4a',.6),('nvyp','1c2a4a',.8),('conf','8b887f',.95),('conw2','a9a498',.95),('rubb','222326',.9),('ptrs','2f5a34',.9),('glob','4a7a9a',.4)))
def setH(h):
    global H;H=h;side.__defaults__=(h,1.1)
def panels(ax,p,a,b,sg,n,m='wntd',z0=.16,z1=1.0): # kazetové obloženie
    w=(b-a)/n
    for i in range(n):
        u,v=a+i*w+.10,a+(i+1)*w-.10
        for q in(((u,z0),(v,z0+.03)),((u,z1-.03),(v,z1)),((u,z0),(u+.03,z1)),((v-.03,z0),(v,z1))):
            A_,B_=q;lo=(A_[0],min(p,p+sg*.016),A_[1]);hi=(B_[0],max(p,p+sg*.016),B_[1]);Bx(*((lo,hi) if ax=='x' else((lo[1],lo[0],lo[2]),(hi[1],hi[0],hi[2]))),m,.004)
def cornice(x0,y0,x1,y1,h,m='crm'):
    for a,b in((.16,.10),(.08,.20)):
        for c,d in(((x0,y0,h-b),(x1,y0+a,h)),((x0,y1-a,h-b),(x1,y1,h)),((x0,y0,h-b),(x0+a,y1,h)),((x1-a,y0,h-b),(x1,y1,h))):Bx(c,d,m,.01)
def column(x,y,h,r=.30):
    Bx((x-r*1.45,y-r*1.45,0),(x+r*1.45,y+r*1.45,.22),'mrbd',.02);La([(0,.22),(r*1.3,.22),(r*1.34,.30),(r*1.12,.38),(r*1.06,.44),(r,.50),(r*.92,h-.62),(r*1.0,h-.56),(r*1.0,h-.50),(r*1.25,h-.36),(r*1.32,h-.28)],'mrbl',(x,y,0),28);Bx((x-r*1.45,y-r*1.45,h-.28),(x+r*1.45,y+r*1.45,h),'crm',.02);sol(x-r*1.3,y-r*1.3,x+r*1.3,y+r*1.3,4)
def flag(x,y,m,sg=1,h=2.9):
    La([(0,0),(.22,0),(.22,.04),(.06,.09),(.03,.14)],'gldn',(x,y,0),18);Cy((x,y,.1),(x,y,h),.018,'wntt',8);La([(0,0),(.035,.02),(.04,.06),(0,.15)],'gldn',(x,y,h),8);rows=[]
    for i in range(12):
        z=h-.10-i*.12;rows.append([(x+sg*(.02+j*.075*(1-.035*i)),y-.05*math.sin(j*1.25+.2)*(1+.06*i)-.03*j*.4,z-.055*j-.004*j*j) for j in range(9)])
    grid(rows,m,lambda i,j:(j*.1,i*.1));grid([r_[::-1] for r_ in rows],m,lambda i,j:(j*.1,i*.1));sol(x-.2,y-.2,x+.2,y+.2,1.8)
def chandel(x,y,z,r,n,top):
    Cy((x,y,z+.5),(x,y,top),.012,'gldn',6);La([(0,0),(.05,.02),(.10,.14),(.05,.26),(.03,.5),(0,.52)],'gldn',(x,y,z),14)
    for i in range(n):
        a=i/n*6.283;c,s_=math.cos(a),math.sin(a);Tb([(x+.05*c,y+.05*s_,z+.18),(x+r*.55*c,y+r*.55*s_,z-.02),(x+r*c,y+r*s_,z+.14)],.013,'gldn',6);La([(0,0),(.05,.0),(.055,.03),(.02,.05)],'gldn',(x+r*c,y+r*s_,z+.13),10);La([(0,0),(.035,.02),(.07,.10),(.075,.16),(.0,.17)],'litw',(x+r*c,y+r*s_,z+.18),12)
def door2(ax,p,u,v,h,sg,m='wntt',shut=1): # zavreté dvere s kazetami
    k=lambda A,B_:Bx(*((A,B_) if ax=='x' else((A[1],A[0],A[2]),(B_[1],B_[0],B_[2]))),m,.006)
    k((u,p-.03,0),(v,p+.03,h))
    for a,b in((.12,.42),(.50,.93)):
        for sd in(-1,1):Bx(*(((u+.12,p+sd*.03-.01,h*a),(v-.12,p+sd*.03+.01,h*b)) if ax=='x' else((p+sd*.03-.01,u+.12,h*a),(p+sd*.03+.01,v-.12,h*b))),'wntd',.012)
    q=(v-.09,p+sg*.07,1.02);La([(0,-.035),(.03,-.02),(.035,0),(.03,.02),(0,.035)],'brss',q if ax=='x' else(q[1],q[0],q[2]),12);q=(v-.09,p-sg*.07,1.02);La([(0,-.035),(.03,-.02),(.035,0),(.03,.02),(0,.035)],'brss',q if ax=='x' else(q[1],q[0],q[2]),12)
    sol(u,p-.06,v,p+.06,2) if ax=='x' else sol(p-.06,u,p+.06,v,2)
def papers(x,y,z,n,w=.21,d=.297):
    for i in range(n):a,b=R.uniform(-.014,.014),R.uniform(-.014,.014);Bx((x-w/2+a,y-d/2+b,z+i*.006),(x+w/2+a,y+d/2+b,z+i*.006+.005),R.choice(['papw','papw','papw','papy']))
def lamp(x,y,z,m='grnp'): # bankárska lampa
    La([(0,0),(.09,0),(.09,.015),(.02,.03)],'brss',(x,y,z),16);Cy((x,y,z+.02),(x,y,z+.32),.009,'brss',8);n=14;rows=[[(x-.13+.26*i,y+.07*math.cos(a),z+.31+.055*math.sin(a)) for a in[k/8*math.pi for k in range(9)]] for i in(0,1)];grid(rows,m,lambda i,j:(j*.1,i*.1));grid(rows[::-1],'litw',lambda i,j:(j*.1,i*.1))
def leather(x,y,yaw,m='leth'): # kreslo na nohe s vysokým operadlom
    global OX,OY,ROT;o=(OX,OY,ROT);OX,OY=T_((x,y,0))[:2];ROT={0:0,90:1,180:2,-90:-1}[yaw];Bx((-.27,-.26,.36),(.27,.26,.47),m,.05);Bx((-.27,.20,.44),(.27,.32,1.18),m,.05);[Bx((sg*.31-.045,-.20,.60),(sg*.31+.045,.24,.67),m,.03) or Bx((sg*.31-.02,-.02,.40),(sg*.31+.02,.06,.61),'blkp') for sg in(-1,1)];Cy((0,0,.08),(0,0,.37),.035,'blkp',10);[Tb([(0,0,.10),(.30*math.cos(q),.30*math.sin(q),.05)],.022,'blkp',6) for q in[i*1.2566 for i in range(5)]];sol(-.3,-.26,.3,.32,1.0);OX,OY,ROT=o
cols((('hwh','e6ebea',.6),('hgr','8fb0ae',.85),('hup','dfe6e2',.92),('teal','2f7f86',.6),('blnk','a8c8d4',.95),('shee','eef0ee',.9),('skyb','6a9ac0',.7),('yelp','e0b83a',.5),('orng','e0702c',.5),('velr','8a1a20',.95),('veld','56101a',.95),('blkw','191518',.95),('burg','4a1a20',.92),('nvyw','1a2036',.9),('oakk','7a5230',.5),('oakd','55351e',.55),('grnl','4a6a50',.9),('crmw','d6cbae',.92),('rugr','7a2a2a',.95),('gbl','56646e',.8),('gbu','a4a8a4',.92),('rubt','17181a',.85),('irn','5a5e64',.45),('grea','2a2622',.35),('tarp','4a6a8a',.9),('panr','c8302a',.3),('beig','c8b898',.9)))
if not hs('concr'):mt('concr',tex='concr.jpg',nrm='concr_n.jpg',r=.62,scale=(3.,3.))
if not hs('cink'):mt('cink',tex='cink.jpg',r=.95,scale=(2.6,2.6))
def rot(x,y,yaw):
    global OX,OY,ROT;o=(OX,OY,ROT);OX,OY=T_((x,y,0))[:2];ROT={0:0,90:1,180:2,-90:-1}[yaw];return o
def back(o):
    global OX,OY,ROT;OX,OY,ROT=o
def wave(x0,y0,x1,y1,z0,z1,m,a=.05,n=None,both=1): # záves so záhybmi
    L=math.hypot(x1-x0,y1-y0);n=n or max(6,int(L/.09));nx,ny=-(y1-y0)/L,(x1-x0)/L;P=[(x0+(x1-x0)*i/n+nx*a*math.sin(i*1.9),y0+(y1-y0)*i/n+ny*a*math.sin(i*1.9)) for i in range(n+1)];rows=[[(p[0],p[1],z) for p in P] for z in(z0,(z0+z1)/2,z1)];grid(rows,m,lambda i,j:(j*.1,i*.3));both and grid(rows[::-1],m,lambda i,j:(j*.1,i*.3))
def slide(g,m='chrm'): # presklené krídlo vchodu 1.08 x 2.68
    global GG;GG=g;Bx((0,-.025,0),(1.08,.025,.12),m,.004);Bx((0,-.025,2.56),(1.08,.025,2.68),m);Bx((0,-.025,.1),(.06,.025,2.6),m);Bx((1.02,-.025,.1),(1.08,.025,2.6),m);face([(.06,0,.12),(1.02,0,.12),(1.02,0,2.56),(.06,0,2.56)],'glass',[(0,0)]*4);[Cy((.96,s_*.06,.9),(.96,s_*.06,1.5),.014,m,8) for s_ in(-1,1)]
def crop(n,p,d,w,h,a=1.): # výrez a (0..1) šírky obrázka
    x,y,z=p;r={'s':(1,0),'n':(-1,0),'e':(0,1),'w':(0,-1)}[d];q=lambda u,v:(x+r[0]*u*w/2,y+r[1]*u*w/2,z+v*h/2);poly(n,[q(-1,-1),q(1,-1),q(1,1),q(-1,1)],[(0,0),(a,0),(a,1),(0,1)],PN)
def bsh(x0,y0,x1,y1,h,fc,m='oakd',gap=.40): # regál s knihami; fc = strany s knihami
    ax='x' if x1-x0>y1-y0 else 'y';n=int((h-.12)/gap);Bx((x0,y0,0),(x1,y1,.10),m,.006);Bx((x0-.02,y0-.02,h-.05),(x1+.02,y1+.02,h),m,.01);L=(x1-x0) if ax=='x' else (y1-y0);k=max(1,round(L/1.45))
    for i in range(k+1):
        q=i*(L-.04)/k;Bx((x0+q,y0,.1),(x0+q+.04,y1,h-.04),m) if ax=='x' else Bx((x0,y0+q,.1),(x1,y0+q+.04,h-.04),m)
    c=((y0+y1)/2) if ax=='x' else((x0+x1)/2)
    if len(fc)>1:Bx((x0+.02,c-.012,.1),(x1-.02,c+.012,h-.04),m) if ax=='x' else Bx((c-.012,y0+.02,.1),(c+.012,y1-.02,h-.04),m)
    else:
        Bx((x0+.02,y1-.02 if fc=='s' else y0,.1),(x1-.02,y1 if fc=='s' else y0+.02,h-.04),m) if ax=='x' else Bx((x1-.02 if fc=='w' else x0,y0+.02,.1),(x1 if fc=='w' else x0+.02,y1-.02,h-.04),m)
    for j in range(n):
        z=.10+j*gap;j and Bx((x0+.01,y0+.01,z-.03),(x1-.01,y1-.01,z),m)
        for i in range(k):
            w=(L-.04)/k-.04;q=i*(L-.04)/k+.04+w/2
            for d in fc:
                e=.055;p={'s':(x0+q,y0+e,z),'n':(x0+q,y1-e,z),'e':(x1-e,y0+q,z),'w':(x0+e,y0+q,z)}[d];hh=gap-.09;crop(f'bk{R.randrange(6)}',(p[0],p[1],z+hh/2),d,w,hh,min(1.,w/1.45*R.uniform(.9,1.)))
    sol(x0,y0,x1,y1,h)
def tyre(x,y,z,r=.31,w=.19):La([(r*.6,0),(r*.92,0),(r,.03),(r,w-.03),(r*.92,w),(r*.6,w),(r*.55,w*.8),(r*.55,w*.2),(r*.6,0)],'rubt',(x,y,z),24)
def barrel(x,y,m):La([(0,0),(.28,0),(.29,.02),(.28,.04),(.28,.29),(.295,.31),(.28,.33),(.28,.56),(.295,.58),(.28,.60),(.28,.84),(.29,.86),(.28,.88),(.26,.86),(0,.86)],m,(x,y,0),22);sol(x-.28,y-.28,x+.28,y+.28,.9)
