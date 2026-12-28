# nová chodba pri vchode: objekt 'vest' (svetelná mapa); rozmery ako predsieň v home2.py
import sys
_qs=open('/home/claude/g/kuch.py').read();exec(_qs[:_qs.index("WC=.98")]);R=random.Random(29);U=R.uniform
_f=lambda a,b:exec(_qs[_qs.index(a):_qs.index(b,_qs.index(a))],globals())
_f("def cas(","cas('y',KX[0],KD");_f("def rev(","rev('x',BD");_f("def cloth(","def tow(");_f("def sheet(","sheet(3.62");_f("def swi(","swi('y',KX[0]")
MM('ht_flr','ht_flr',(1.,1.),r=1,rt='ht_flr_r');MM('ht_wpp','ht_wpp',(1.06,1.06),r=.92);MM('ht_mat','ht_mat',(1,1),r=1.,nr=0);MM('ht_pap','ht_pap',(1,1),r=.8,nr=0,dbl=True);MM('ht_mir','ht_mir',(1,1),r=.1,nr=0);MM('lv_wal','lv_wal',(1.1,1.1),r=.5,rt='lv_wal_r');MM('lv_wak','lv_wal',(1.1,1.1),'b9a694',.5,'lv_wal_n',rt='lv_wal_r')
for n,c in(('ht_c1','2b3340'),('ht_c2','b8862e'),('ht_c3','7a2f2c'),('ht_c4','4b5238'),('ht_c5','8a7358'),('ht_c6','c47a8a')):MM(n,'k_lin',(.32,.32),c,.95,'k_lin_n',dbl=True)
for n,c,r in(('ht_lt1','2a1d14',.42),('ht_lt2','6a3f22',.45),('ht_lt3','8e1f2a',.25),('ht_sol','1c1a18',.8),('ht_swh','d9d6cc',.55),('ht_blu','2f5fa0',.5),('ht_old','6f6252',.9),('ht_rad','c9c2ae',.45),('ht_lam','f2e6cc',.6),('ht_ora','c8641e',.6)):mt(n,s(c),r)
X0,X1,Y0,Y1,H=2.17,4.4,-13.6,-11.12,2.45;AR=(-12.85,-11.95);FD=(-12.82,-11.94);PH=1.06
# ================= obal
hq(X0,X1,Y0,Y1,0,'ht_flr');F1([(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],'kt_cei')
wall('y',X0,Y0,Y1,0,H,'ht_wpp',1,[(*AR,0,2.07)]);wall('y',X1,Y0,Y1,0,H,'ht_wpp',-1,[(*FD,0,2.04)]);wall('x',Y0,X0,X1,0,H,'ht_wpp',1);wall('x',Y1,X0,X1,0,H,'ht_wpp',-1)
def pan(ax,p,sg,a,b,n): # drevené rámové obloženie
    bb=lambda c0,c1,z0,z1,d0,d1,m,L=None,bv=.003:bx(*(((c0,min(p+sg*d0,p+sg*d1),z0),(c1,max(p+sg*d0,p+sg*d1),z1)) if ax=='x' else ((min(p+sg*d0,p+sg*d1),c0,z0),(max(p+sg*d0,p+sg*d1),c1,z1))),m,bv,L=L)
    h=0 if ax=='x' else 1
    bb(a,b,.10,PH,0,.008,'lv_wak',2,0);bb(a,b,0,.125,.004,.026,'lv_wal',h,.005);bb(a,b,.125,.200,.004,.018,'lv_wal',h);bb(a,b,PH-.085,PH,.004,.018,'lv_wal',h);bb(a,b,PH,PH+.022,0,.040,'lv_wal',h,.006);bb(a,b,PH-.022,PH,0,.028,'lv_wal',h,.005)
    w=.062;xs=[a+(b-a-w)*i/n for i in range(n+1)]
    for x in xs:bb(x,x+w,.200,PH-.085,.004,.018,'lv_wal',2)
    for x,X in zip(xs,xs[1:]): # vypuklá výplň
        c0,c1,z0,z1=x+w+.022,X-.022,.222,PH-.107;m=Mb('lv_wak');P_=(lambda u,z,d:(u,p+sg*d,z)) if ax=='x' else (lambda u,z,d:(p+sg*d,u,z));N_=V((0,sg,0)) if ax=='x' else V((sg,0,0));k=.030
        A=[(c0,z0),(c1,z0),(c1,z1),(c0,z1)];B_=[(c0+k,z0+k),(c1-k,z0+k),(c1-k,z1-k),(c0+k,z1-k)]
        for i in range(4):j=(i+1)%4;pol(m,[P_(*A[i],.008),P_(*A[j],.008),P_(*B_[j],.018),P_(*B_[i],.018)],None,N_)
        pol(m,[P_(*q,.018) for q in B_],None,N_);m.end()
pan('x',Y0,1,X0,X1,5);pan('x',Y1,-1,X0,X1,5);pan('y',X0,1,Y0+.02,AR[0]-.094,2);pan('y',X0,1,AR[1]+.094,Y1-.02,2);pan('y',X1,-1,Y0+.02,FD[0]-.086,2);pan('y',X1,-1,FD[1]+.086,Y1-.02,2)
cas('y',X0,AR,2.07,1,'lv_wal',.095);cas('y',X1,FD,2.04,-1,'lv_wal')
for a,b in(((2.040,AR[0]-.001,0),(2.180,AR[0]+.012,2.07)),((2.040,AR[1]-.012,0),(2.180,AR[1]+.001,2.07))):bx(a,b,'lv_wal',.002,L=2) # vložené ostenie do obývačky
bx((2.040,AR[0],2.058),(2.180,AR[1],2.071),'lv_wal',.002,L=1);bx((2.045,AR[0]+.012,-.01),(2.175,AR[1]-.012,.012),'lv_wal',.004,L=1)
rev('y',FD,X1,X1+.12,2.04,'lv_wal');bx((X1-.01,FD[0],-.01),(X1+.12,FD[1],.012),'kt_stl',.004)
for (a,b) in(((X0,Y0),(X1,Y0+.035)),((X0,Y1-.035),(X1,Y1)),((X0,Y0+.035),(X0+.035,Y1-.035)),((X1-.035,Y0+.035),(X1,Y1-.035))):bx((*a,H-.055),(*b,H),'lv_wal',.012)
# ================= rohožka (číta sa pri príchode zvonka)
mx0,mx1,my0,my1=3.56,4.18,-12.90,-11.86
m=Mb('ht_mat');n=14
for i in range(n):
    for j in range(8):
        f=lambda a,b:((mx1-(mx1-mx0)*(1-b/8)*1.0+.006*math.sin(a*.8),my0+(my1-my0)*a/n,.014+.0018*math.sin(a*1.7+b*2)),(a/n,1-b/8));q=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)];pol(m,[k[0] for k in q],[k[1] for k in q],(0,0,1))
m.end(True)
for a,b in(((mx0,my0),(mx1,my0)),((mx1,my0),(mx1,my1)),((mx1,my1),(mx0,my1)),((mx0,my1),(mx0,my0))):pol(q:=Mb('ht_sol'),[(a[0],a[1],0),(b[0],b[1],0),(b[0],b[1],.015),(a[0],a[1],.015)],None,((a[0]+b[0])/2-(mx0+mx1)/2,(a[1]+b[1])/2-(my0+my1)/2,0));q.end()
# ================= lavica s topánkami
bx0,bx1,by0,by1=2.50,3.80,Y0+.028,Y0+.36
for x in(bx0,2.933-.011,3.367-.011,bx1-.022):bx((x,by0,.0),(x+.022,by1,.47),'lv_wal',.003,L=2)
bx((bx0-.02,Y0+.02,.47),(bx1+.02,by1+.02,.505),'lv_wal',.007,L=0);bx((bx0,by0,.06),(bx1,by1,.078),'lv_wal',.002,L=0);bx((bx0,by0,.262),(bx1,by1,.278),'lv_wal',.002,L=0);bx((bx0,by0,.02),(bx1,by0+.01,.47),'lv_wak',0,L=0);bx((bx0,by1-.03,.0),(bx1,by1-.014,.06),'lv_wal',.002,L=0)
bx((bx0+.02,by0,.505),(bx1-.25,by1-.0,.545),'ht_c4',.018) # sedák
ap=lambda a,b,c,d:(a/1024,1-d/1024,c/1024,1-b/1024)
def lab(x0,x1,z0,z1,y,uv,m='ht_pap',sg=1): # papierik na ploche kolmej na y (pohľad proti normále)
    a=(x1,x0) if sg>0 else (x0,x1);q=[(a[0],y,z0),(a[1],y,z0),(a[1],y,z1),(a[0],y,z1)];mb=Mb(m);pol(mb,q,[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(0,sg,0));mb.end()
for i in range(4):c=(2.71,3.00,3.30,3.60)[i];lab(c-.085,c+.085,.448-.0,.4905,by1+.0212,ap(i*250+1,1,i*250+239,59))
def shoe(x,y,z,yaw,L=.27,up='low',m='ht_lt1',so='ht_sol',roll=0,lace='ht_swh',toe=None): # topánka; +v = špička
    w=.092*L/.27;ca,sa=math.cos(yaw),math.sin(yaw);M=lambda p:(x+p[0]*ca-p[1]*sa,y+p[0]*sa+p[1]*ca,z+p[2])
    if roll:
        o_=M;cr,sr=math.cos(roll),math.sin(roll);M=lambda p:o_((p[0]*cr-(p[2]-.045)*sr,p[1],max(0,p[0]*sr+(p[2]-.045)*cr+.050)))
    n=18;W_=lambda t:w*.5*(.74+.26*math.sin(min(1,t*1.15)*math.pi*.5))*(1-max(0,(t-.72)/.28)**2.6)**.5*(1-.16*math.exp(-((t-.42)/.16)**2))*(1-max(0,(.10-t)/.10)**2*.45)
    hh=(lambda t:.078+.018*math.exp(-(t/.12)**2)-(.040*min(1,max(0,(t-.36)/.34)))) if up!='boot' else (lambda t:.100-.055*min(1,max(0,(t-.45)/.25)));hh2=lambda t:hh(t)*L/.27*(1-.35*max(0,(t-.86)/.14)**2)
    sole=lambda t:.020+(.012 if up=='heel' else .008)*(1 if t<.30 else 0)
    ring=[]
    for i in range(n+1):
        t=min(.998,max(.012,i/n));a=W_(t);h=hh2(t);r=[]
        for k in range(13):q=math.pi*k/12;r.append(M((a*math.copysign(abs(math.cos(q))**.62,math.cos(q)),(t-.42)*L,.018+(h-.018)*math.sin(q)**.72)))
        ring.append((t,r))
    mb=Mb(m);tc=Mb(toe) if toe else mb;cen=lambda t:V(M((0,(t-.42)*L,.03)))
    for (t,A),(T_,B) in zip(ring,ring[1:]):
        for k in range(12):
            if up!='boot' and .10<t<.44 and 4<=k<=7:continue
            if up=='boot' and t<.42 and 4<=k<=7:continue
            pol(tc if T_>.80 else mb,[A[k],A[k+1],B[k+1],B[k]],None,(V(A[k])+V(B[k+1]))/2-cen((t+T_)/2))
    pol(mb,ring[0][1],None,V(M((0,-1,0)))-V(M((0,0,0))));pol(tc,ring[-1][1],None,V(M((0,1,0)))-V(M((0,0,0))));mb.end(True)
    if toe:tc.end(True)
    sb=Mb(so);P0=[];P1=[]
    for sg in(1,-1):
        for i in (range(n+1) if sg>0 else range(n,-1,-1)):t=min(.998,max(.012,i/n));P0.append(M((sg*(W_(t)+.004),(t-.42)*L*1.02,0)));P1.append(M((sg*(W_(t)+.004),(t-.42)*L*1.02,.022)))
    c=V(M((0,0,.01)))
    for i in range(len(P0)):
        j=(i+1)%len(P0);d=(V(P0[i])+V(P1[j]))/2-c
        if (V(P0[i])-V(P0[j])).length>1e-4:pol(sb,[P0[i],P0[j],P1[j],P1[i]],None,d)
    pol(sb,P1,None,(0,0,1));sb.end()
    inn=Mb('ht_sol');pol(inn,[M((W_(.12)*.8,(.10-.42)*L,.030)),M((W_(.4)*.8,(.44-.42)*L,.030)),M((-W_(.4)*.8,(.44-.42)*L,.030)),M((-W_(.12)*.8,(.10-.42)*L,.030))],None,(0,0,1));inn.end()
    if up=='boot': # sára
        g=[]
        for z_,k_ in((.060,1.),(.12,.98),(.17,1.02),(.20,1.06),(.203,1.0),(.14,.90),(.07,.86)):g.append([M((w*.46*k_*math.cos(a),(-.27+.0)*L+.052*k_*L/.27*math.sin(a)+(.018 if math.sin(a)>0 else 0)*(1-min(1,z_/.15)),z_)) for a in[2*math.pi*i/20 for i in range(20)]])
        mb=Mb(m);cc=V(M((0,-.27*L,.1)))
        for q,(A,B) in enumerate(zip(g,g[1:])):
            for i in range(20):j=(i+1)%20;d=(V(A[i])+V(B[j]))/2-cc;d.z=0;pol(mb,[A[i],A[j],B[j],B[i]],None,d if q<3 else V((0,0,1)) if q==3 else -d)
        mb.end(True)
    if lace and up!='heel':
        for i in range(4):t=.47+.055*i;h=hh2(t)+.0035;tb([M((-W_(t)*.55,(t-.42)*L,h-.008)),M((0,(t-.41)*L,h+.001)),M((W_(t)*.55,(t-.42)*L,h-.008))],.0024,lace,5)
        t=.47;h=hh2(t)
        for sg in(-1,1):tb([M((0,(t-.42)*L,h+.003)),M((sg*.020,(t-.40)*L,h+.010)),M((sg*.034,(t-.44)*L,h-.004)),M((sg*.012,(t-.43)*L,h+.002))],.0018,lace,5)
def pair(x,y,z,L=.27,yaw=0,gap=.052,**k):
    for sg in(-1,1):shoe(x+sg*gap,y+U(-.008,.008),z,yaw+sg*U(.02,.07),L=L,**k)
fy=by0+.165 # špičkou von (k +y)
pair(2.71,fy,.078,.285,up='boot',m='ht_lt2',lace='ht_sol');pair(2.71,fy,.278,.285,m='ht_lt1',lace='ht_sol')
pair(3.00,fy,.078,.24,m='ht_lt3',up='heel',lace=None,gap=.047);pair(3.00,fy,.278,.24,m='ht_c5',gap=.047,lace='ht_swh')
pair(3.30,fy,.078,.235,m='ht_ora',so='ht_swh',toe='ht_swh',gap=.047);pair(3.30,fy,.278,.235,m='ht_swh',so='ht_blu',gap=.047,toe='ht_blu')
pair(3.60,fy,.078,.19,m='ht_c6',so='ht_swh',gap=.042,toe='ht_swh');pair(3.60,fy,.278,.19,m='ht_c3',up='boot',gap=.045,lace=None)
# Edward: na novinách vedľa lavice, stará tenisky s kusom kartónu
sheet(3.68,-13.075,.003,.34,.24,.22,ap(522,702,1008,1008),m='kt_pap',cu=.002);shoe(3.62,-13.08,.005,.25,L=.225,m='ht_old',so='ht_c5',toe='ht_c5',lace='ht_c5');shoe(3.75,-13.045,.005,-.35,L=.225,m='ht_old',so='ht_c5',toe='ht_c5',lace=None,roll=0)
def tilt(cx,cy_,w,h,uv,m='ht_pap'):q=[(cx+w/2,cy_+.0,.002),(cx-w/2,cy_,.002),(cx-w/2,cy_-.035,h),(cx+w/2,cy_-.035,h)];mb=Mb(m);pol(mb,q,[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(0,1,.3));mb.end();mb=Mb('k_crd2');pol(mb,[(a,b-.003,c) for a,b,c in q],None,(0,-1,-.3));mb.end()
MM('k_crd2','k_crd',(.5,.5),r=.95,nr=0);tilt(3.43,-13.10,.17,.060,ap(2,72,298,168))
# ================= stena nad lavicou: zrkadlo, fotky, diplom
def frm(x0,x1,z0,z1,y,sg,m,w=.035,d=.022,bv=.004):
    for a in((x0,x1,z0,z0+w),(x0,x1,z1-w,z1),(x0,x0+w,z0+w,z1-w),(x1-w,x1,z0+w,z1-w)):q=sorted((y,y+sg*d));bx((a[0],q[0],a[2]),(a[1],q[1],a[3]),m,bv)
def pic(x0,x1,z0,z1,y,sg,uv,m='kt_brs',w=.022,pp=.0):frm(x0-w,x1+w,z0-w,z1+w,y,sg,m,w+.004,.020);lab(x0,x1,z0,z1,y+sg*.007,uv,sg=sg)
pic(2.40,2.92,1.40,1.751,Y0,1,ap(1,191,519,540),'lv_wal',.034)
frm(3.09,3.55,1.20,1.92,Y0,1,'kt_brs',.030,.030,.008);lab(3.115,3.525,1.225,1.895,Y0+.010,(0,0,1,1),'ht_mir')
lab(3.42,3.52,1.80,1.886,Y0+.0125,ap(351,581,559,759))
pic(3.74,3.92,1.58,1.8125,Y0,1,ap(541,191,779,499));pic(3.98,4.16,1.44,1.6725,Y0,1,ap(791,191,1022,499));pic(3.72,3.93,1.32,1.46,Y0,1,ap(2,582,328,798),'kt_blk',.014)
la([(0,0),(.055,0),(.060,.006),(.105,.040),(.102,.043),(.055,.010),(0,.009)],'kt_blu',(3.67,Y0+.18,.505),32);tb([(3.655,Y0+.17,.517),(3.69,Y0+.20,.519)],.004,'kt_stl',6);la([(.012,-.0015),(.016,-.0015),(.016,.0015),(.012,.0015),(.012,-.0015)],'kt_brs',(3.645,Y0+.165,.518),14)
# ================= vešiaková stena
rz=1.60;bx((2.38,Y1-.024,rz-.06),(3.98,Y1,rz+.06),'lv_wal',.006,L=0);bx((2.34,Y1-.245,rz+.155),(4.02,Y1,rz+.178),'lv_wal',.005,L=0)
for x in(2.46,3.18,3.90):
    mb=Mb('lv_wal');pf=[(0,0),(-.20,.150),(-.21,.165),(0,.165),(0,-.05)];pf=[(-.024,-.02),(-.045,.03),(-.10,.085),(-.20,.125),(-.215,.155),(-.0,.155),(-.0,-.02)]
    for dx in(-.011,.011):pol(mb,[(x+dx,Y1+a,rz+b) for a,b in pf],None,(dx,0,0))
    for a,b in zip(pf,pf[1:]+pf[:1]):c_=V((0,-.09,.09));pol(mb,[(x-.011,Y1+a[0],rz+a[1]),(x+.011,Y1+a[0],rz+a[1]),(x+.011,Y1+b[0],rz+b[1]),(x-.011,Y1+b[0],rz+b[1])],None,V((0,(a[0]+b[0])/2,(a[1]+b[1])/2))-c_)
    mb.end()
HX=[2.58+i*.245 for i in range(6)]
for x in HX:
    tb([(x,Y1-.024,rz+.030),(x,Y1-.055,rz+.034),(x,Y1-.082,rz+.052),(x,Y1-.088,rz+.075)],[.006,.005,.005,.007],'kt_brs',8);la([(0,-.009),(.008,-.005),(.010,0),(.008,.006),(0,.009)],'kt_brs',(x,Y1-.089,rz+.080),12);tb([(x,Y1-.024,rz-.012),(x,Y1-.045,rz-.030),(x,Y1-.062,rz-.022),(x,Y1-.066,rz-.004)],[.005,.0045,.0045,.006],'kt_brs',8);bx((x-.013,Y1-.028,rz-.035),(x+.013,Y1-.0235,rz+.050),'kt_brs',.002)
def coat(x,m,L,w=.19,dp=.065,sl=.56,ph=0,open_=1,zi='kt_brs',hood=0,z0=None): # kabát zavesený za golier
    z0=z0 or rz+.055;yb=Y1-.030
    def body(u,v): # u 0..1 dookola, v zhora nadol
        a=2*math.pi*u;t=v;d=min(1,t/.10);sh=math.sin(min(1,t/.13)*math.pi/2)**.8;hw=.035+(w*.96-.035)*sh+w*.10*t+.012*math.sin(t*7+ph);th=(.020+(dp-.020)*min(1,t/.16)+.022*t);fo=1+.55*t*math.sin(a*6+ph+t*1.5)*.45+.25*t*math.sin(a*11+2*ph)*.4
        px=x+hw*math.copysign(abs(math.cos(a))**.75,math.cos(a))+.010*math.sin(t*5+ph);py=yb-th-.012+th*math.sin(a)*(fo if math.sin(a)<0 else .8)
        z=z0-.010-L*t-.105*(abs(math.cos(a))**1.5)*sh*(1-t*.75)+.010*math.sin(a*4+ph)*t+.030*math.exp(-(t/.04)**2)*(1 if math.sin(a)>0 else .2);return (px,min(py,Y1-.022),z),(u*(w*4.4),-v*L)
    cloth(lambda u,v:body(1-u,v),m,64,30)
    # vnútro golierového otvoru a kapucňa
    if hood:
        def hd(u,v):a=2*math.pi*u;r=.085*math.sin(max(.02,min(.98,v))*math.pi)**.6;return (x+r*math.cos(a)*1.05,yb-.075+.060*math.sin(a)*math.sin(v*math.pi)-.0,z0-.045-.16*v+.05),(u*.5,-v*.25)
        cloth(lambda u,v:hd(1-u,v),m,24,14)
    for sg in(-1,1): # rukávy
        def slv(u,v):
            a=2*math.pi*u;k=min(1,v/.10);kk=math.sqrt(max(0,1-(1-k)**2));r=(.054-.013*v+.0045*math.sin(v*16+ph+sg)*k+.004*math.sin(v*31+a*2)*k)*max(.03,kk)*(w/.19)**.5;zc=z0-.085-sl*v;xc=x+sg*(w*.80+.030*math.sin(min(1,v*2.2)*1.57)-.022*v+.006*math.sin(v*6+ph));yc=yb-dp-.010-.022*math.sin(min(1,v*1.6)*1.57)-.010*math.sin(v*2.6+ph)
            return (xc+r*math.cos(a)*.92,min(Y1-.022,yc+r*.84*math.sin(a)),zc+.012*math.sin(a)*k-.02*(1-k)*abs(math.cos(a))),(u*.34,-v*sl)
        cloth((lambda u,v:slv(1-u,v)),m,20,22);e=slv(0,1)[0];zc=z0-.085-sl;xc=x+sg*(w*.80+.030-.022+.006*math.sin(6+ph));la([(0,0),(.039*(w/.19)**.5,0)][::-1],'ht_sol',(xc,yb-dp-.032-.010*math.sin(2.6+ph),zc+.010),14,Matrix.Rotation(math.pi,3,'X')@Matrix.Diagonal((1,.82,1)))
    if open_: # zapínanie, gombíky, vrecká, golier
        ft=lambda t,du,off:(lambda p:(p[0]+du,p[1]-off,p[2]))(body(.75,t)[0]);k=16
        for du in(-.010,):
            mb=Mb(m)
            for i in range(k):
                a,b=.06+.92*i/k,.06+.92*(i+1)/k;q=[ft(a,-.018,.004),ft(b,-.018,.004),ft(b,.018,.004),ft(a,.018,.004)];mb.add(q[::1] if 1 else q,[(p[0],p[2]) for p in q])
            mb.end(True)
        for i in range(6):p=ft(.12+.14*i,.0,.0055);la([(0,0),(.009,0),(.010,.002),(.008,.0035),(0,.003)],zi,p,12,Matrix.Rotation(math.pi/2,3,'X'))
        for sg in(-1,1):
            p=body(.75+sg*.085,.60)[0];q=body(.75+sg*.085,.66)[0];tb([(p[0]-.040,p[1]-.004,p[2]+.012*sg),(p[0],p[1]-.007,p[2]),(p[0]+.040,p[1]-.004,p[2]-.012*sg)],[.004,.006,.004],m,6)
            c0=body(.75+sg*.05,.02)[0];mb=Mb(m);q=[(x+sg*.012,yb-.055,z0-.030),(x+sg*.058,yb-.048,z0-.045),(x+sg*.082,yb-.078,z0-.130),(x+sg*.010,yb-.088,z0-.118)];mb.add(q,[(p[0],p[2]) for p in q]);mb.end()
coat(HX[0],'ht_c1',.98,.205,.075,.60,.4);coat(HX[1]+.03,'ht_c5',.88,.18,.060,.55,2.1,zi='ht_sol');coat(HX[3]-.03,'ht_c3',.95,.185,.070,.57,1.2);coat(HX[4]+.0,'ht_ora',.60,.150,.055,.40,3.0,hood=1) if 0 else coat(HX[4]+.01,'ht_c2',.60,.150,.055,.40,3.0,hood=1)
coat(HX[5]+.03,'ht_c6',.46,.120,.045,.30,.9,hood=1)
def scarf(x,m,L1,L2):
    for sg,L in((-1,L1),(1,L2)):
        f=lambda u,v:((x+sg*(.012+.030*v)+(u-.5)*(.085+.02*v)+.006*math.sin(v*9+sg),Y1-.105-.016*math.sin(u*9+v*3)-.010*math.sin(v*5),rz+.075-.10*0-L*v-.02*(abs(u-.5)*2)**2),(u*.3,-v*L));cloth(lambda u,v:f(1-u,v),m,10,26)
    tb([(x-.03,Y1-.10,rz+.072),(x,Y1-.075,rz+.090),(x+.03,Y1-.10,rz+.072)],.018,m,8)
scarf(HX[2]+.005,'ht_c3',.62,.50) if 0 else scarf(HX[2]+.005,'ht_c4',.62,.50)
# polica: klobúk, čiapka, krabica od topánok, prilba
sz=rz+.178
la([(0,.0),(.155,.0),(.158,.004),(.150,.009),(.092,.010),(.088,.030),(.082,.085),(.066,.108),(.03,.104),(0,.098)],'ht_c5',(2.62,Y1-.125,sz),40);la([(.0905,.011),(.0915,.034),(.0885,.034)],'ht_c1',(2.62,Y1-.125,sz),40)
bx((2.86,Y1-.225,sz),(3.18,Y1-.03,sz+.115),'k_crd2',.002);bx((2.852,Y1-.232,sz+.090),(3.188,Y1-.023,sz+.122),'k_crd2',.002);lab(2.93,3.11,sz+.018,sz+.078,Y1-.2255,ap(541,191,779,300) if 0 else ap(501,1,739,59),sg=-1)
la([(0,.115),(.045,.106),(.082,.075),(.098,.030),(.100,0),(.094,0),(.090,.03),(0,.10)][::-1],'ht_blu',(3.42,Y1-.125,sz),28);la([(0,-.018),(.014,-.012),(.018,0),(.012,.014),(0,.018)],'ht_swh',(3.42,Y1-.125,sz+.128),14)
bx((3.62,Y1-.20,sz),(3.94,Y1-.04,sz+.045),'ht_c4',.018);bx((3.65,Y1-.19,sz+.045),(3.90,Y1-.05,sz+.085),'ht_c3',.018)
# ================= stojan na dáždniky, hokejka
ux,uy=4.18,-11.35
la([(0,0),(.098,0),(.104,.010),(.100,.03),(.112,.24),(.118,.46),(.124,.475),(.118,.482),(.111,.47),(.105,.24),(.094,.03),(0,.025)],'kt_blu',(ux,uy,0),40);[la([(r,z),(r+.004,z+.004),(r+.004,z+.018),(r,z+.022)],'kt_brs',(ux,uy,0),40) for r,z in((.1005,.05),(.1165,.42))]
def umb(a,b,m,hk='lv_wal'): # zložený dáždnik; a dole, b hore
    a,b=V(a),V(b);d=(b-a);p=lambda t,r=(0,0,0):tuple(a+d*t+V(r));tb([p(0),p(.05),p(.10),p(.35),p(.62),p(.70),p(.72)],[.003,.006,.020,.034,.026,.012,.006],m,14);tb([p(.70),p(.92)],.006,'kt_stl',8);n=d.normalized();e=V((1,.3,0)).normalized()
    tb([p(.90)]+[tuple(a+d*(.99)+n*.035*math.sin(k)+e*.035*(1-math.cos(k))) for k in np.linspace(0,3.5,9)],.0095,hk,10)
umb((ux+.03,uy+.03,.03),(ux-.05,uy+.07,.82),'ht_c1');umb((ux-.02,uy-.03,.03),(ux+.06,uy-.07,.80),'ht_lt3','ht_swh')
tb([(ux+.04,uy+.05,.03),(ux+.115,uy+.155,1.32)],.013,'kt_crm',8);tb([(ux+.115,uy+.155,1.32),(ux+.06,uy+.165,1.40),(ux-.06,uy+.170,1.425)],[.016,.022,.020],'ht_sol',8)
# ================= radiátor pri dverách, menovka kľúčov, pošta
for i in range(9):
    y=-13.50+i*.062
    for x in(X1-.095,X1-.052):cy((x,y,.12),(x,y,.70),.0125,'ht_rad',10)
    for z in(.115,.700):tb([(X1-.110,y,z),(X1-.074,y,z+(.018 if z>.4 else -.014)),(X1-.037,y,z)],.0205,'ht_rad',10)
for z in(.135,.682):cy((X1-.074,-13.51,z),(X1-.074,-12.995,z),.013,'ht_rad',10)
for y in(-13.50,-13.004):cy((X1-.074,y,0),(X1-.074,y,.12),.015,'ht_rad',10)
cy((X1-.074,-12.99,.135),(X1-.074,-12.955,.135),.010,'kt_brs',10);la([(0,0),(.018,0),(.020,.01),(.016,.035),(0,.037)],'kt_blk',(X1-.074,-12.955,.135),14,Matrix.Rotation(-math.pi/2,3,'X'));cy((X1-.074,-12.965,.135),(X1-.074,-12.965,0),.008,'ht_rad',8)
def laby(y0,y1,z0,z1,x,uv,sg,m='ht_pap'):a=(y0,y1) if sg>0 else (y1,y0);mb=Mb(m);pol(mb,[(x,a[0],z0),(x,a[1],z0),(x,a[1],z1),(x,a[0],z1)],[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],(sg,0,0));mb.end()
kx=X1;ky0,ky1=-11.80,-11.36;bx((kx-.020,ky0,1.38),(kx,ky1,1.56),'lv_wal',.005,L=1)
for i in range(4):
    y=ky1-.055-i*.110;laby(y-.042,y+.042,1.500,1.545,kx-.0205,ap(321+i*150,72,459+i*150,168),-1);tb([(kx-.02,y,1.478),(kx-.040,y,1.476),(kx-.044,y,1.488)],.0028,'kt_brs',6)
    if i<3 or 1:
        la([(.010,-.001),(.013,-.001),(.013,.001),(.010,.001),(.010,-.001)],'kt_stl',(kx-.034,y,1.462),14,Matrix.Rotation(math.pi/2,3,'Y'));m='kt_brs' if i!=3 else 'kt_irn';k=1 if i!=3 else 1.6;la([(.006*k,-.0012),(.011*k,-.0012),(.011*k,.0012),(.006*k,.0012),(.006*k,-.0012)],m,(kx-.032,y+.003,1.442),14,Matrix.Rotation(math.pi/2,3,'Y'));cy((kx-.032,y+.003,1.442-.010*k),(kx-.032,y+.004,1.442-.046*k),.0025*k,m,7);bx((kx-.0335,y+.003,1.442-.046*k),(kx-.0305,y+.004+.011*k,1.442-.034*k),m,0)
bx((kx-.075,ky0+.04,1.12),(kx-.041,ky1-.04,1.125),'lv_wal',.002);bx((kx-.041,ky0+.04,1.12),(kx-.037,ky1-.04,1.30),'lv_wal',0);bx((kx-.008+0,ky0+.04,1.10),(kx,ky1-.04,1.33),'lv_wal',.003,L=1);bx((kx-.075,ky0+.04,1.12),(kx-.070,ky1-.04,1.215),'lv_wal',.002,L=1);[bx((kx-.075,y,1.12),(kx,y+.006,1.24),'lv_wal',.002) for y in(ky0+.04,ky1-.046)]
def env_(y0,y1,z0,z1,x,uv):laby(y0,y1,z0,z1,x,uv,-1);bx((x+.0005,y0,z0),(x+.0025,y1,z1),'ht_swh',0)
env_(-11.70,-11.49,1.155,1.26,kx-.060,ap(801,581,1009,689));env_(-11.63,-11.42,1.150,1.285,kx-.050,ap(581,581,789,689));bx((kx-.034,-11.74,1.125),(kx-.028,-11.52,1.30),'kt_crm',0)
swi('y',X1,-11.86+.02,1.18,-1) if 0 else swi('y',X1,-11.30,1.18,-1);swi('y',X0,-11.80,1.18,1)
# svetlo: sklenená misa na mosadznom tanieri
LX_,LY_=3.3,-12.35
la([(0,H),(.150,H),(.158,H-.008),(.160,H-.020),(.148,H-.026)][::-1],'kt_brs',(LX_,LY_,0),44);la([(.146*math.cos(a),H-.024-.082*math.sin(a)) for a in np.linspace(0,math.pi/2,14)][::-1],'ht_lam',(LX_,LY_,0),48);la([(0,-.012),(.007,-.008),(.009,0),(.006,.006),(0,.008)],'kt_brs',(LX_,LY_,H-.112),12)
# ================= spojiť
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;o.name=o.data.name=n;return o
o=join(OB,'vest')
for x in list(bpy.data.objects):
    if x is not o and x.name!='vest':bpy.data.objects.remove(x)
def lm(o,mar):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;me=o.data;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=mar,area_weight=0,scale_to_bounds=False);bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
    K=dict(ht_flr=1.6,ht_wpp=1.2,kt_cei=1.,kt_brs=.45,kt_irn=.4,ht_sol=.5,ht_lam=.4,ht_rad=.7,lv_wal=1.);sc=np.array([K.get(m.name,.8) for m in me.materials],np.float32)
    mi=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mi);lt=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',lt);l=me.uv_layers['LM'];uv=np.zeros(len(me.loops)*2,np.float32);l.data.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(sc[mi],lt)[:,None];l.data.foreach_set('uv',uv.ravel())
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=mar,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
if 'nolm' not in sys.argv:lm(o,.0004)
import collections;ct=collections.Counter()
for p in o.data.polygons:ct[o.data.materials[p.material_index].name]+=len(p.vertices)-2
print('TRI',sum(ct.values()),ct.most_common(14));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/vest.blend');print('OK')
