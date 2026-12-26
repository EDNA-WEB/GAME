# ---- zrubová budova (lokálne súradnice)
LS,LR=.235,.135
def house(x0,x1,y0,y1,fz,h,ops,ridge='x',rise=2.,ov=.6,ovg=.5,ig=None,panel='pnl',front=0.,floor='flo',ceil=None,rafters=True,rm='roofk'):
    global GG;eg=GG;ig=ig or eg;n=int(math.ceil(h/LS));z=lambda k,o:fz+.10+o+k*LS
    def seg(a,b,L,zz_): # úseky mimo otvorov
        o=[];c=a
        for q in sorted(L):
            if zz_+LR*.8>fz+q[2] and zz_-LR*.8<fz+q[3]:
                if q[0]-c>.05:o.append((c,q[0]))
                c=q[1]
        if b-c>.05:o.append((c,b))
        return o
    for side,p,a,b,ax in(('S',y0,x0,x1,0),('N',y1,x0,x1,0),('W',x0,y0,y1,1),('E',x1,y0,y1,1)):
        L=ops.get(side,[])
        for k in range(n):
            zc=z(k,ax*LS/2)
            if zc>fz+h+.05:continue
            for u,v in seg(a-.24,b+.24,L,zc):
                r=LR*R.uniform(.94,1.05);P=((u,p,zc),(v,p,zc)) if ax==0 else((p,u,zc),(p,v,zc));Cy(P[0],P[1],r,'log' if R.random()<.75 else 'logd',9,r*R.uniform(.93,1.),capm='card')
        # vnútorný obklad a ostenia
        sg={'S':1,'N':-1,'W':1,'E':-1}[side];ip=p+sg*.15;GG=ig
        def wal(u,v,za,zb):
            if v-u<.01 or zb-za<.01:return
            q=[(u,ip,za),(v,ip,za),(v,ip,zb),(u,ip,zb)] if ax==0 else [(ip,u,za),(ip,v,za),(ip,v,zb),(ip,u,zb)]
            if (sg>0)==(ax==0):q=q[::-1]
            sc=MAT[panel][1];sc=sc if isinstance(sc,tuple) else(1,1);face(q,panel,[(w[2]/sc[0],w[ax]/sc[1]) for w in q] if panel in('plank','pnl') else [(w[ax]/sc[0],w[2]/sc[1]) for w in q])
        c=a+.15
        for q in sorted(L):wal(c,q[0],fz,fz+h);wal(q[0],q[1],fz,fz+q[2]);wal(q[0],q[1],fz+q[3],fz+h);c=q[1]
        wal(c,b-.15,fz,fz+h)
        for q in L:
            u,v,za,zb=q[0],q[1],fz+q[2],fz+q[3];d0,d1=p-.17,p+.17;f=lambda A,B_,m='walnut',c=.008:Bx(*(((A[0],d0+A[1],A[2]),(B_[0],d0+B_[1],B_[2])) if ax==0 else((d0+A[1],A[0],A[2]),(d0+B_[1],B_[0],B_[2]))),m,c)
            GG=eg if ig!=eg and q[4]=='w' and 0 else ig;D=d1-d0
            f((u-.02,0,za),(u+.05,D,zb));f((v-.05,0,za),(v+.02,D,zb));f((u-.02,0,zb-.05),(v+.02,D,zb+.02))
            for yy in((-.02,.02),(D-.02,D+.02)):f((u-.10,yy[0],za-(.08 if q[4]=='w' else 0)),(u+.0,yy[1],zb+.09));f((v,yy[0],za-(.08 if q[4]=='w' else 0)),(v+.10,yy[1],zb+.09));f((u-.10,yy[0],zb),(v+.10,yy[1],zb+.10))
            if q[4]=='w':
                f((u-.12,-.06,za-.05),(v+.12,D+.05,za));m=(u+v)/2;dm=D/2
                for A,B_ in(((u+.05,dm-.02,za),(u+.10,dm+.02,zb-.05)),((v-.10,dm-.02,za),(v-.05,dm+.02,zb-.05)),((u+.05,dm-.02,za),(v-.05,dm+.02,za+.05)),((u+.05,dm-.02,zb-.10),(v-.05,dm+.02,zb-.05)),((m-.02,dm-.018,za),(m+.02,dm+.018,zb-.05)),((u+.05,dm-.014,(za+zb)/2-.015),(v-.05,dm+.014,(za+zb)/2+.015))):f(A,B_,'cream',.004)
                g=p;w=[(u+.05,g,za),(v-.05,g,za),(v-.05,g,zb),(u+.05,g,zb)] if ax==0 else [(g,u+.05,za),(g,v-.05,za),(g,v-.05,zb),(g,u+.05,zb)];face(w,'glass',[(0,0)]*4)
            elif q[4]=='d': # otvorené dverné krídlo dovnútra
                w=v-u-.10;hx,hy=(u+.05,p+sg*.17) if ax==0 else(p+sg*.17,u+.05)
                A=((hx,min(hy,hy+sg*w),fz+.02),(hx+.05,max(hy,hy+sg*w),zb-.06)) if ax==0 else((min(hx,hx+sg*w),hy,fz+.02),(max(hx,hx+sg*w),hy+.05,zb-.06));Bx(*A,'walnut',.008)
                for zq in(.25,1.5):
                    B0,B1=list(A[0]),list(A[1]);k=0 if ax==0 else 1;B0[k]-=.02;B1[k]+=.02;B0[2]=fz+zq;B1[2]=fz+zq+.14;Bx(B0,B1,'logd',.006)
                e=(hx+.025,hy+sg*(w-.08),fz+1.02) if ax==0 else(hx+sg*(w-.08),hy+.025,fz+1.02);Cy(tuple(e[i]-(.06 if i==(0 if ax==0 else 1) else 0) for i in range(3)),tuple(e[i]+(.06 if i==(0 if ax==0 else 1) else 0) for i in range(3)),.018,'steel',8)
                sol(*( (hx-.03,hy,hx+.08,hy+sg*w) if ax==0 else(hx,hy-.03,hx+sg*w,hy+.08) ))
        GG=eg
        # kolízie
        c=a-.2
        for q in sorted(L):
            if q[2]<.1:
                sol(*((c,p-.17,q[0],p+.17) if ax==0 else(p-.17,c,p+.17,q[0])),3);c=q[1]
        sol(*((c,p-.17,b+.2,p+.17) if ax==0 else(p-.17,c,p+.17,b+.2)),3)
    # kamenný základ
    for A,B_ in(((x0-.1,y0-.1,-.6),(x1+.1,y0+.1,fz-.02)),((x0-.1,y1-.1,-.6),(x1+.1,y1+.1,fz-.02)),((x0-.1,y0,-.6),(x0+.1,y1,fz-.02)),((x1-.1,y0,-.6),(x1+.1,y1,fz-.02))):Bx(A,B_,'ston')
    GG=ig;face([(x0,y0,fz),(x1,y0,fz),(x1,y1,fz),(x0,y1,fz)],floor);flr(x0-.17,y0-.17,x1+.17,y1+.17,fz)
    if ceil:face([(x0,y0,fz+h),(x1,y0,fz+h),(x1,y1,fz+h),(x0,y1,fz+h)][::-1],ceil)
    # strecha
    rx=ridge=='x';a0,a1=(x0,x1) if rx else(y0,y1);b0,b1=(y0,y1) if rx else(x0,x1);bm=(b0+b1)/2;hw=(b1-b0)/2;sl=rise/hw;zt=fz+h+rise+.10;A0,A1=a0-ovg-(front if front>0 else 0),a1+ovg+(-front if front<0 else 0);P=lambda a,b,z_:(a,b,z_) if rx else(b,a,z_);zf=lambda b:zt-abs(b-bm)*sl
    for sg in(-1,1):
        e=bm+sg*(hw+ov);t=.09
        def q4(a,b,c,d,m,fl,rot=0):
            w=[a,b,c,d];w=w[::-1] if fl else w;sc=MAT[m][1];L=math.hypot(1,sl);face(w,m,[((p_[0 if rx else 1])/sc[0],abs((p_[1 if rx else 0])-bm)*L/sc[1]) for p_ in w] if not rot else [(abs((p_[1 if rx else 0])-bm)*L/sc[0],(p_[0 if rx else 1])/sc[1]) for p_ in w])
        up=(sg>0)!=rx;nseg=max(2,int((A1-A0)/3))
        GG=eg
        for i in range(nseg):u,v=A0+(A1-A0)*i/nseg,A0+(A1-A0)*(i+1)/nseg;q4(P(u,bm,zt+t),P(v,bm,zt+t),P(v,e,zf(e)+t),P(u,e,zf(e)+t),rm,up)
        # podhľad: presah vonku, vnútro dnu
        GG=ig if not ceil else eg;q4(P(a0,bm,zt),P(a1,bm,zt),P(a1,bm+sg*hw,zf(b1)),P(a0,bm+sg*hw,zf(b1)),'pnl',not up);GG=eg
        for u,v,b_,c_ in((A0,A1,bm+sg*hw,e),(A0,a0,bm,bm+sg*hw),(a1,A1,bm,bm+sg*hw)):q4(P(u,b_,zf(b_)),P(v,b_,zf(b_)),P(v,c_,zf(c_)),P(u,c_,zf(c_)),'plank',not up)
        f=[P(A0,e,zf(e)-.10),P(A1,e,zf(e)-.10),P(A1,e,zf(e)+t),P(A0,e,zf(e)+t)];face(f if up else f[::-1],'walnut') if 0 else None
        Bx(P(A0,e-.02,zf(e)-.10),P(A1,e+.02,zf(e)+t+.005),'walnut')
        for A in(A0,A1): # štítové dosky
            d=.03;p=[P(A,bm,zt-.12),P(A,e,zf(e)-.12),P(A,e,zf(e)+t+.02),P(A,bm,zt+t+.02)];o=.04 if A==A0 else -.04;p2=[P(A+o,*( (bm,zt-.12) )),P(A+o,e,zf(e)-.12),P(A+o,e,zf(e)+t+.02),P(A+o,bm,zt+t+.02)]
            nrm=lambda w:(Vector(w[1])-Vector(w[0])).cross(Vector(w[2])-Vector(w[0]))[0 if rx else 1]
            sA=-1 if A==A0 else 1;face(p if nrm(p)*sA>0 else p[::-1],'walnut');face(p2 if nrm(p2)*sA<0 else p2[::-1],'walnut');e2=[p[0],p[1],p2[1],p2[0]];n_=(Vector(e2[1])-Vector(e2[0])).cross(Vector(e2[2])-Vector(e2[0]));face(e2 if n_.z<0 else e2[::-1],'walnut')
    Bx(P(A0-.02,bm-.09,zt+.03),P(A1+.02,bm+.09,zt+.16),'logd',.02)
    for A,sg in((a0,-1),(a1,1)): # štíty
        for off,g_,fl in((-.02*1+sg*.05,eg,0),(-sg*.15,ig,1)):
            GG=g_
            if fl and ceil:continue
            nb=int((b1-b0)/.16)
            if fl:
                [R.random() for _ in range(nb)]
                for u,v in((b0+.15,bm),(bm,b1-.15)):
                    w=[P(A+off,u,fz+h),P(A+off,v,fz+h),P(A+off,v,zf(v)),P(A+off,u,zf(u))];w=w if ((sg>0)==rx)!=True else w[::-1];face(w,'pnl',[(q[2]/1.12,q[1 if rx else 0]/1.12) for q in w])
                continue
            for i in range(nb):
                u,v=b0+(b1-b0)*i/nb,b0+(b1-b0)*(i+1)/nb;dd=(0,.012)[i%2]*sg*(0 if fl else 1);w=[P(A+off+dd,u,fz+h-.05),P(A+off+dd,v,fz+h-.05),P(A+off+dd,v,zf(v)+.01),P(A+off+dd,u,zf(u)+.01)];o=R.random();face(w if ((sg>0)==rx)!=bool(fl) else w[::-1],'pnl' if fl else 'plank',[(q[2]/1.12+o,(q[1 if rx else 0]-u)/1.12+i*.143) for q in(w if ((sg>0)==rx)!=bool(fl) else w[::-1])])
    GG=ig
    if rafters and not ceil:
        L=a1-a0;nr=max(2,int(L/2.4))
        for i in range(1,nr):
            a=a0+L*i/nr;Cy(P(a,b0,fz+h+.02),P(a,b1,fz+h+.02),.10,'logd',9);Cy(P(a,bm,fz+h),P(a,bm,zt-.05),.07,'logd',8)
            for sg in(-1,1):Cy(P(a,bm+sg*hw,zf(b1)-.05),P(a,bm,zt-.08),.075,'logd',8)
        Cy(P(a0,bm,zt-.10),P(a1,bm,zt-.10),.09,'logd',9)
    GG=eg
def deck(x0,x1,y0,y1,z,m='plank',ax='x',posts=True): # doskový podest
    w=.15;L=(y1-y0) if ax=='x' else(x1-x0);n=max(1,int(L/w))
    for i in range(n):
        u=i*L/n;g_=.006;A=((x0,y0+u+g_,z-.035),(x1,y0+u+L/n-g_,z-R.uniform(0,.004))) if ax=='x' else((x0+u+g_,y0,z-.035),(x0+u+L/n-g_,y1,z-R.uniform(0,.004)));Bx(*A,m)
    for y in(y0+.05,y1-.13):Bx((x0+.03,y,z-.20),(x1-.03,y+.08,z-.036),'logd')
    for x in(x0+.03,x1-.11):Bx((x,y0+.05,z-.20),(x+.08,y1-.05,z-.036),'logd')
    flr(x0,y0,x1,y1,z)
def steps(x0,x1,y0,y1,z0,z1,n,d='y'): # od z0 (y0) po z1 (y1)
    for i in range(n):
        u,v=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;z=z0+(z1-z0)*(i+1)/n
        if d=='y':Bx((x0,min(u,v),z-.05),(x1,max(u,v)+.02,z),'plank',.006);Bx((x0+.05,min(u,v)+.02,min(z0,z1)-.1),(x1-.05,max(u,v),z-.05),'logd')
    a=w2(x0,y0,x1,y1);RMP.append([*a,round(z0+OZ,3),round(z1+OZ,3),1 if d=='y' and ROT in(0,2) else 0,1 if (T_((0,y1,0))[1]>T_((0,y0,0))[1] if ROT in(0,2) else T_((0,y1,0))[0]>T_((0,y0,0))[0]) else -1])
def rail(x0,y0,x1,y1,z,h=.92):
    L=math.hypot(x1-x0,y1-y0);n=max(1,round(L/1.5));q=lambda t,k:(x0+(x1-x0)*t,y0+(y1-y0)*t,z+k)
    for i in range(n+1):Cy(q(i/n,0),q(i/n,h),.05,'log',8)
    Cy(q(-.03,h),q(1.03,h),.05,'log',8);Cy(q(0,.42),q(1,.42),.032,'log',7)
    sol(min(x0,x1)-.05,min(y0,y1)-.05,max(x0,x1)+.05,max(y0,y1)+.05,1.)
def lamp(x,y,z,g=None):La([(.0,.0),(.05,.0),(.06,.02),(.06,.05)],'dark',(x,y,z+.18),10);La([(.045,0),(.075,.03),(.075,.14),(.05,.18)],'bulb',(x,y,z),10);La([(.13,.17),(.03,.26),(0,.26)],'dark',(x,y,z),12);lit(x,y,z-.02,1,g)
def bench(x0,x1,y,z=.45,m='plank',d=.30):
    for k in(0,1):Bx((x0,y-d/2+k*d/2+.005,z-.045),(x1,y-d/2+(k+1)*d/2-.005,z),m,.008)
    for x in(x0+.25,x1-.32):Bx((x,y-d/2+.03,0),(x+.07,y+d/2-.03,z-.045),'logd',.006)
def table(x0,x1,y0,y1,z=.75,m='plank'):
    n=max(2,round((y1-y0)/.17))
    for i in range(n):Bx((x0,y0+(y1-y0)*i/n+.003,z-.045),(x1,y0+(y1-y0)*(i+1)/n-.003,z),m,.006)
    for x in(x0+.3,x1-.38):
        Bx((x,y0+.08,0),(x+.08,y0+.17,z-.045),'logd',.006);Bx((x,y1-.17,0),(x+.08,y1-.08,z-.045),'logd',.006);Bx((x,y0+.05,z-.14),(x+.08,y1-.05,z-.045),'logd',.006)
    Bx((x0+.34,(y0+y1)/2-.035,.28),(x1-.34,(y0+y1)/2+.035,.36),'logd',.006)
def mug(x,y,z,m='milk'):La([(0,0),(.036,0),(.04,.01),(.04,.085),(.034,.085),(.032,.015),(0,.015)],m,(x,y,z),12);Tb([(x+.038,y,z+.02),(x+.068,y,z+.03),(x+.068,y,z+.06),(x+.038,y,z+.07)],.005,m,5)
def plate(x,y,z,f=None):La([(0,0),(.07,0),(.115,.02),(.112,.025),(.07,.008),(0,.008)],'milk',(x,y,z),20);f and La([(0,.034),(.05,.030),(.075,.010)][::-1],f,(x,y,z),12)
def pot(x,y,z,r,h,m='steel2',lid=0):La([(0,0),(r,0),(r,h),(r+.012,h+.006),(r-.012,h+.006),(r-.014,.012),(0,.012)],m,(x,y,z),20);[Tb([(x+sg*r,y-.05,z+h*.75),(x+sg*(r+.05),y,z+h*.75),(x+sg*r,y+.05,z+h*.75)],.008,'dark',6) for sg in(-1,1)];lid and La([(r,h+.007),(r*.6,h+.04),(.02,h+.05),(.02,h+.08),(0,h+.08)],m,(x,y,z),20)
def books(x0,x1,y,z,d=.18):
    x=x0
    while x<x1-.03:t=R.uniform(.025,.055);h=R.uniform(.17,.25);Bx((x,y,z),(x+t-.002,y+d*R.uniform(.8,1),z+h),R.choice(['wool','wool2','wool3','navy','mstd','cream','walnut','orgp']));x+=t
def cloth(x0,x1,y0,y1,z,h,m,s=.012): # deka s mäkkými vlnami cez hrany
    n=14;k=10;rows=[]
    for i in range(k+1):
        v=i/k;rows.append([(x0+(x1-x0)*j/n,y0+(y1-y0)*v,z+h*min(1,6*min(v,1-v,j/n,1-j/n)+.25)+s*math.sin(j*1.9+i*1.3)*math.sin(i*.9)) for j in range(n+1)])
    grid(rows,m);
    for a,b in((0,0),):pass
    ed=[[*rows[0]],[(x_,y_,z-.02) for x_,y_,_ in rows[0]]];grid(ed[::-1],m);ed=[[*rows[-1]],[(x_,y_,z-.02) for x_,y_,_ in rows[-1]]];grid(ed,m);
    c0=[r[0] for r in rows];grid([c0,[(p[0],p[1],z-.02) for p in c0]],m);c1=[r[-1] for r in rows];grid([[(p[0],p[1],z-.02) for p in c1],c1],m)
def bed(x0,y0,z,m,w=.80,L=1.86,head=1,mess=0): # matrac+vankúš+deka; hlava pri y1 ak head
    Bx((x0,y0,z),(x0+w,y0+L,z+.12),'linen',.03);hy=(y0+L-.40,y0+L-.05) if head else(y0+.05,y0+.40)
    n=10;rows=[[(x0+.10+(w-.20)*j/n,hy[0]+(hy[1]-hy[0])*i/6,z+.12+.10*(math.sin(math.pi*j/n)*math.sin(math.pi*i/6))**.45) for j in range(n+1)] for i in range(7)];grid(rows,'milk')
    a,b=(y0+.02,y0+L-.50) if head else(y0+.50,y0+L-.02)
    if mess:a,b=a+.1,b-.35
    cloth(x0-.02,x0+w+.02,a,b,z+.125,.04 if not mess else .07,m,.010 if not mess else .03)
def bunk(x0,y0,ms,head=1,w=.86,L=1.96):
    for x in(x0,x0+w-.08):
        for y in(y0,y0+L-.08):Bx((x,y,0),(x+.08,y+.08,1.72),'log',.01)
    for z in(.36,1.26):
        Bx((x0+.01,y0+.02,z-.12),(x0+.04,y0+L-.02,z+.02),'plank',.004);Bx((x0+w-.04,y0+.02,z-.12),(x0+w-.01,y0+L-.02,z+.02),'plank',.004)
        for y in(y0+.02,y0+L-.05):Bx((x0+.02,y,z-.12),(x0+w-.02,y+.03,z+.02),'plank',.004)
        for i in range(8):Bx((x0+.03,y0+.12+i*.23,z-.05),(x0+w-.03,y0+.20+i*.23,z-.02),'plank')
    for y in(y0+.02,y0+L-.05):Bx((x0+.05,y,1.52),(x0+w-.05,y+.03,1.64),'plank',.004)
    bed(x0+.03,y0+.05,.34,ms[0],w-.06,L-.10,head,ms[2]);bed(x0+.03,y0+.05,1.24,ms[1],w-.06,L-.10,head)
    sol(x0,y0,x0+w,y0+L,1.7)
def ladder(x,y,z0,z1,d='y',w=.34):
    for sg in(-1,1):Cy((x+(sg*w/2 if d=='x' else 0),y+(sg*w/2 if d=='y' else 0),z0),(x+(sg*w/2 if d=='x' else 0),y+(sg*w/2 if d=='y' else 0),z1),.022,'log',7)
    for i in range(int((z1-z0)/.28)):z=z0+.2+i*.28;Cy((x-(w/2 if d=='x' else 0),y-(w/2 if d=='y' else 0),z),(x+(w/2 if d=='x' else 0),y+(w/2 if d=='y' else 0),z),.016,'log',6)
def trunk(x,y,m,z=0,w=.62,d=.38,h=.34):Bx((x,y,z),(x+w,y+d,z+h*.72),m,.01);Bx((x-.01,y-.01,z+h*.73),(x+w+.01,y+d+.01,z+h),m,.03);[Bx((x+q,y-.014,z),(x+q+.04,y+d+.014,z+h+.004),'dark',.004) for q in(.10,w-.14)];Bx((x+w/2-.03,y-.02,z+h*.55),(x+w/2+.03,y-.005,z+h*.80),'gold',.004);sol(x,y,x+w,y+d,.4)
def crate(x,y,z,w,d,h,m='plank'):
    for i in range(3):zz_=z+i*h/3+.006;Bx((x,y,zz_),(x+w,y+.018,zz_+h/3-.02),m);Bx((x,y+d-.018,zz_),(x+w,y+d,zz_+h/3-.02),m);Bx((x,y,zz_),(x+.018,y+d,zz_+h/3-.02),m);Bx((x+w-.018,y,zz_),(x+w,y+d,zz_+h/3-.02),m)
    Bx((x+.01,y+.01,z),(x+w-.01,y+d-.01,z+.02),m)
def shelf(x0,x1,y0,y1,zs,m='plank'):
    for z in zs:Bx((x0,y0,z-.03),(x1,y1,z),m,.004)
    for x in(x0,x1-.04):
        for y in(y0,y1-.04):Bx((x,y,0),(x+.04,y+.04,zs[-1]+.02),'logd',.004)
def canoe(cx,cy,cz,m,ax='y',L=4.4,up=0,g=None):
    n=16;k=9;out=[];inn=[]
    for i in range(n+1):
        t=i/n*2-1;w=.42*(1-abs(t)**2.6)+.012;h=.34+.20*abs(t)**3;ro=[];ri=[]
        for j in range(k+1):
            a=j/k*math.pi;x=-math.cos(a)*w;z=(1-math.sin(a)**.7)*h
            p=lambda s_,dz:(cx+x*s_*(1 if ax=='y' else 0)+(0 if ax=='y' else t*L/2),cy+(t*L/2 if ax=='y' else x*s_),cz+((z+dz) if not up else (.55-(z+dz))))
            ro.append(p(1,0));ri.append(p(.95,.016))
        out.append(ro);inn.append(ri)
    fl=(ax=='y')!=bool(up);grid(out if not fl else out[::-1],m);grid(inn[::-1] if not fl else inn,'birch')
    for j in(0,k):Tb([r[j] for r in out],.017,'walnut',6)
    for t in(-.45,.1,.5):
        w=.42*(1-abs(t)**2.6);z=cz+(.29 if not up else .26);A=((cx-w,cy+t*L/2-.10,z),(cx+w,cy+t*L/2+.10,z+.02)) if ax=='y' else((cx+t*L/2-.10,cy-w,z),(cx+t*L/2+.10,cy+w,z+.02));Bx(*A,'walnut',.004)
def paddle(a,b,m='birch'):
    a,b=Vector(a),Vector(b);d,u,v=basis(b-a);Cy(a,a+(b-a)*.72,.014,m,7);p=a+(b-a)*.70;q=[p+u*.02,p+(b-p)*.35+u*.08,b+u*.06,b-u*.06,p+(b-p)*.35-u*.08,p-u*.02];face([tuple(t+v*.008) for t in q],m,[(0,0)]*6);face([tuple(t-v*.008) for t in q][::-1],m,[(0,0)]*6)
exec(open('camp_c.py').read())
