# nová hlavná ulica: objekty 'strt' (svetelná mapa), 'folis' (listy), 'tufs' (steblá) – rovnaké miesta ako v home5.py
src=open('/home/claude/g/room.py').read();exec(src.split("# --- shell")[0]);a=src.index("def soft(a,b");OB.clear()
import json
R=random.Random(23);GG='S';ZO=-2.67;zz=lambda p:(p[0],p[1],p[2]+ZO)
def M(n,sc=(2,2),c=(1,1,1),r=.9,t=None,nr=1,dbl=False,emit=None):
    t=t or n;ext='webp' if t in('u_line','u_lf1','u_lf2','u_tuf') else 'jpg'
    mt(n,c,r,tex=f'{t}.{ext}',nrm=f'{t}_n.jpg' if nr else None,scale=sc,dbl=dbl)
    if ext=='webp':
        m=MAT[n][0];T=m.node_tree;x=[k for k in T.nodes if k.type=='TEX_IMAGE'][0];T.links.new(x.outputs[1],T.nodes['Principled BSDF'].inputs['Alpha'])
COL=json.load(open('/home/claude/g/ulcol.json'))
for n,(t,sc,c) in COL.items():M(n,tuple(sc),s(c) if c else (1,1,1),t=t)
M('u_win',nr=0,r=.12);M('u_ttb',nr=0,r=.4);M('u_line',nr=0);M('u_lf1',nr=0,dbl=True);M('u_lf2',nr=0,dbl=True);M('u_tuf',nr=0,dbl=True)
for n,c,r in(('steel','d3d5d6',.35),('dark','26282c',.45),('red','b4412f',.42),('yellow','dba23a',.5),('leaf','4f7a45',.6),('paper','e8e2d2',.9),('rose','d67a86',.6),('cush','c98f4a',.9),('u_blk','17181a',.55),('u_brs','8a6a34',.35),('u_plg','1f3a2c',.5),('u_plb','2b2e31',.5),('u_grl','60666a',.45)):
    if n not in MAT:mt(n,s(c),r)
'glow' in MAT or mt('glow',s('ffffff'),.5,emit=(1,.96,.88));mt('bstop',tex='bstop.jpg',r=.4);'glass' in MAT or mt('glass',(1,1,1),.05,alpha=.18)
LFC=1. # hustota svetelnej mapy ďalších objektov
class Mb: # hromadí plochy jedného materiálu do jedného objektu
    def __init__(s_,m):s_.m=m;s_.v=[];s_.f=[];s_.u=[]
    def add(s_,ps,uv=None):
        i=len(s_.v);s_.v+=[zz(p) for p in ps];s_.f.append(tuple(range(i,i+len(ps))));s_.u.append(uv or wuv(ps,s_.m));return s_
    def end(s_,sm=False):
        me=bpy.data.meshes.new(s_.m);me.from_pydata(s_.v,[],s_.f);l=me.uv_layers.new(name='UVMap');k=0
        for u in s_.u:
            for q in u:l.data[k].uv=q;k+=1
        o=bpy.data.objects.new(s_.m,me);S.collection.objects.link(o)
        if sm:
            bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-4);bm.to_mesh(me);bm.free();smooth(o,.75)
        fin(o,s_.m,GG,None);o['lf']=LFC;return o
def wuv(ps,m): # svetové súradnice: steny vodorovne, zem xy
    sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);a,b,c=(Vector(p) for p in ps[:3]);n=(b-a).cross(c-b)
    if n.length<1e-9:n=Vector((0,0,1))
    k=max(range(3),key=lambda i:abs(n[i]));I=((1,2),(0,2),(0,1))[k];return [(p[I[0]]/sc[0],p[I[1]]/sc[1]) for p in ps]
def F1(ps,m,uv=None):return Mb(m).add(ps,uv).end()
def bx(a,b,m,bev=0,L=None,mb=None,skip=''): # kváder; textúra pozdĺž najdlhšej strany (V)
    a,b=[min(p,q) for p,q in zip(a,b)],[max(p,q) for p,q in zip(a,b)];d=[q-p for p,q in zip(a,b)];sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);L=max(range(3),key=lambda i:d[i]) if L is None else L;of=(R.random(),R.random());own=mb is None;mb=mb or Mb(m)
    X,Y=a,b;C=lambda i,j,k:((X,Y)[i][0],(X,Y)[j][1],(X,Y)[k][2])
    def fc(nm,ps,k):
        if nm in skip:return
        o=[i for i in range(3) if i!=k and i!=L] if L!=k else None
        if L!=k:u=o[0];uv=[(p[u]/sc[0]+of[0],p[L]/sc[1]+of[1]) for p in ps]
        else:
            q=[i for i in range(3) if i!=k];uv=[(p[q[0]]/sc[0]+of[0],p[q[1]]/sc[1]+of[1]) for p in ps]
        mb.add(ps,uv)
    if not bev:
        fc('b',[C(0,0,0),C(0,1,0),C(1,1,0),C(1,0,0)],2);fc('t',[C(0,0,1),C(1,0,1),C(1,1,1),C(0,1,1)],2);fc('s',[C(0,0,0),C(1,0,0),C(1,0,1),C(0,0,1)],1);fc('n',[C(1,1,0),C(0,1,0),C(0,1,1),C(1,1,1)],1);fc('w',[C(0,1,0),C(0,0,0),C(0,0,1),C(0,1,1)],0);fc('e',[C(1,0,0),C(1,1,0),C(1,1,1),C(1,0,1)],0)
        return mb.end() if own else mb
    o=box(zz(a),zz(b),m,GG,bev=bev,seg=1);l=o.data.uv_layers[0]
    for p in o.data.polygons:
        k=max(range(3),key=lambda i:abs(p.normal[i]));q=[i for i in range(3) if i!=k];q=[[i for i in q if i!=L][0],L] if L!=k else q
        for li in p.loop_indices:c=o.data.vertices[o.data.loops[li].vertex_index].co;l.data[li].uv=(c[q[0]]/sc[0]+of[0],c[q[1]]/sc[1]+of[1])
    o['lf']=LFC;return o
def cy(a,b,r,m,n=10,r2=None):o=cyl(zz(a),zz(b),r,m,GG,n=n,r2=r2);o['lf']=LFC;return o
def la(p,m,c=(0,0,0),n=16,Mx=None):o=lathe(p,m,GG,zz(c),n,Mx);o['lf']=LFC;return o
def tb(pts,r,m,n=6): # rúrka po bodoch
    mb=Mb(m);ro=[];rr=r if isinstance(r,(list,tuple)) else [r]*len(pts);ln=0
    for i,p in enumerate(pts):
        d=(Vector(pts[min(i+1,len(pts)-1)])-Vector(pts[max(0,i-1)])).normalized();a=d.cross(Vector((0,.02,1)) if abs(d.z)<.9 else Vector((0,1,0))).normalized();b=d.cross(a);ro.append([tuple(Vector(p)+(a*math.cos(k*2*math.pi/n)+b*math.sin(k*2*math.pi/n))*rr[i]) for k in range(n)])
    for i,(u,v) in enumerate(zip(ro,ro[1:])):
        L=(Vector(pts[i+1])-Vector(pts[i])).length;sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1)
        for k in range(n):q=(k+1)%n;w=2*math.pi*rr[i]/n/sc[0];mb.add([u[k],v[k],v[q],u[q]][::-1],[(k*w,ln/sc[1]),(k*w,(ln+L)/sc[1]),((k+1)*w,(ln+L)/sc[1]),((k+1)*w,ln/sc[1])][::-1])
        ln+=L
    o=mb.end(True);return o
hq=lambda x0,x1,y0,y1,z,m,mb=None:(mb.add([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]) if mb else F1([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m))
# ================= stena s otvormi. ax='x': rovina x=c (os u=y), ax='y': rovina y=c (os u=x); sg = smer normály; z otvorov výklenky
def pt(ax,c,u,z,off=0):return (c+off,u,z) if ax=='x' else (u,c+off,z)
def wall(ax,c,u0,u1,z0,z1,m,sg,ops=(),dp=.12,rm=None,top=None):
    mb=Mb(m);fl=(sg>0)==(ax=='x');us=sorted({u0,u1,*[o[0] for o in ops],*[o[1] for o in ops]})
    q=lambda a,b,za,zb,o=0:mb.add([pt(ax,c,a,za),pt(ax,c,b,za),pt(ax,c,b,zb),pt(ax,c,a,zb)][::1 if fl else -1])
    for a,b in zip(us,us[1:]):
        o=sorted([(k[2],k[3]) for k in ops if k[0]<=a+1e-6 and k[1]>=b-1e-6]);z=z0
        for za,zb in o:
            if za>z:q(a,b,z,za)
            z=zb
        if z<z1:q(a,b,z,z1)
    mb.end();r=Mb(rm or m)
    for a,b,za,zb in ops: # ostenia dovnútra
        d=-sg*dp
        for p,s_ in(([(a,za,0),(a,za,d),(a,zb,d),(a,zb,0)],1),([(b,za,0),(b,zb,0),(b,zb,d),(b,za,d)],1),([(a,zb,0),(a,zb,d),(b,zb,d),(b,zb,0)],1),([(a,za,0),(b,za,0),(b,za,d),(a,za,d)],1)):
            ps=[pt(ax,c,u,z,o) for u,z,o in p];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));ce=Vector(pt(ax,c,(a+b)/2,(za+zb)/2,d/2));v=ce-sum((Vector(k) for k in ps),Vector())/4;r.add(ps if n.dot(v)>0 else ps[::-1])
    if ops:r.end()
WN=[0]
def win(ax,c,u0,u1,z0,z1,sg,fr='u_wht',k=None,mull=1,sill='u_conc',dp=.10,sur=None,shut=None,tr=0): # okno vo výklenku
    B=lambda ua,ub,za,zb,oa,ob,m,bev=0,**k_:bx(pt(ax,c,ua,za,oa),pt(ax,c,ub,zb,ob),m,bev,**k_)
    WN[0]+=1;k=WN[0]*7%4 if k is None else k;d=-sg*dp;f=.055;fl=(sg>0)==(ax=='x');ku,kv=k%2*.5,(1-k//2)*.5
    ps=[pt(ax,c,a,z,d) for a,z in((u0,z0),(u1,z0),(u1,z1),(u0,z1))];uv=[(ku+.004,kv+.004),(ku+.496,kv+.004),(ku+.496,kv+.496),(ku+.004,kv+.496)];uv=uv if fl else [uv[1],uv[0],uv[3],uv[2]];F1(ps if fl else ps[::-1],'u_win',uv if fl else uv[::-1])
    o0,o1=d-sg*.0,d+sg*.045
    for a,b,za,zb in((u0,u0+f,z0,z1),(u1-f,u1,z0,z1),(u0+f,u1-f,z0,z0+f),(u0+f,u1-f,z1-f,z1)):B(a,b,za,zb,o0,o1,fr)
    n=mull+1
    for i in range(1,n):x=u0+(u1-u0)*i/n;B(x-.035,x+.035,z0+f,z1-f,o0,d+sg*.05,fr)
    if tr:z=z0+(z1-z0)*.70;B(u0+f,u1-f,z-.025,z+.025,o0,d+sg*.047,fr)
    for i in range(n): # krídla: tenký vnútorný rám
        a=u0+(u1-u0)*i/n+.045;b=u0+(u1-u0)*(i+1)/n-.045;B(a,a+.018,z0+f,z1-f,o0,d+sg*.022,'u_blk') if LFC>.6 else None
    if sill:B(u0-.07,u1+.07,z0-.055,z0-.004,d,sg*.075,sill,.008 if LFC>.6 else 0)
    if sur: # šambrána
        w=.095
        for a,b,za,zb in((u0-w,u0,z0-.004,z1+w),(u1,u1+w,z0-.004,z1+w),(u0,u1,z1,z1+w)):B(a,b,za,zb,0,sg*.022,sur)
    if shut:
        w=(u1-u0)*.5
        for a in(u0-w-.03,u1+.03):
            B(a,a+w,z0-.02,z1+.02,sg*.01,sg*.045,shut)
            if LFC>.6:
                mb=Mb(shut)
                for q in range(int((z1-z0-.18)/.075)):z=z0+.09+q*.075;ps=[pt(ax,c,a+.05,z,sg*.047),pt(ax,c,a+w-.05,z,sg*.047),pt(ax,c,a+w-.05,z+.05,sg*.062),pt(ax,c,a+.05,z+.05,sg*.062)];mb.add(ps if fl else ps[::-1]);ps=[ps[3],ps[2],pt(ax,c,a+w-.05,z+.05,sg*.046),pt(ax,c,a+.05,z+.05,sg*.046)];mb.add(ps if fl else ps[::-1])
                mb.end()
def dvere(ax,c,u0,u1,z0,z1,sg,m,gl=1,dp=.16,num=1): # domové dvere s kazetami
    B=lambda ua,ub,za,zb,oa,ob,m,bev=0,**k_:bx(pt(ax,c,ua,za,oa),pt(ax,c,ub,zb,ob),m,bev,**k_)
    d=-sg*dp;f=.07;w=u1-u0;fl=(sg>0)==(ax=='x')
    for a,b,za,zb in((u0,u0+f,z0,z1),(u1-f,u1,z0,z1),(u0+f,u1-f,z1-f,z1)):B(a,b,za,zb,d,d+sg*.09,'u_wht')
    a,b=u0+f,u1-f;B(a,b,z0,z1-f,d-sg*.02,d+sg*.03,m,L=2);st=.11
    for q in((a,a+st,z0,z1-f),(b-st,b,z0,z1-f),(a+st,b-st,z0,z0+.2),(a+st,b-st,z0+.86,z0+1.0),(a+st,b-st,z1-f-.12,z1-f)):B(*q,d+sg*.03,d+sg*.048,m)
    cu=(a+b)/2;B(cu-.045,cu+.045,z0+.2,z0+.86,d+sg*.03,d+sg*.046,m)
    if gl:
        ps=[pt(ax,c,x,z,d+sg*.034) for x,z in((a+st,z0+1.0),(b-st,z0+1.0),(b-st,z1-f-.12),(a+st,z1-f-.12))];uv=[(.55,.12),(.68,.12),(.68,.42),(.55,.42)];F1(ps if fl else ps[::-1],'u_win',uv if fl else uv[::-1]);B(cu-.014,cu+.014,z0+1.0,z1-f-.12,d+sg*.03,d+sg*.046,m);z=(z0+1.0+z1-f-.12)/2;B(a+st,b-st,z-.014,z+.014,d+sg*.03,d+sg*.046,m)
    x=b-.055;p=lambda u,z,o:pt(ax,c,u,z,d+sg*o);cy(p(x,z0+1.02,.045),p(x,z0+1.02,.10),.012,'u_brs',8);cy(p(x+.005,z0+1.02,.095),p(x-.11,z0+1.02,.095),.010,'u_brs',8);B(x-.022,x+.022,z0+.92,z0+1.10,d+sg*.047,d+sg*.053,'u_brs');B(cu-.11,cu+.11,z0+.905,z0+.945,d+sg*.047,d+sg*.055,'u_brs')
def strecha(x0,x1,y0,y1,h,rh,m,ov=(.42,.32),rid=True,lod=0): # sedlová, hrebeň pozdĺž y; x0,x1 steny
    xm=(x0+x1)/2;ox,oy=ov;t=.075;sl=rh/((x1-x0)/2);Ls=math.hypot((x1-x0)/2+ox,rh+sl*ox);sc=MAT[m][1];ya,yb=y0-oy,y1+oy
    for sg in(-1,1):
        xe=(x0-ox) if sg<0 else(x1+ox);ze=h-sl*ox;top=[(xe,ya,ze+t),(xe,yb,ze+t),(xm,yb,h+rh+t),(xm,ya,h+rh+t)];uv=[(ya/sc[0],0),(yb/sc[0],0),(yb/sc[0],Ls/sc[1]),(ya/sc[0],Ls/sc[1])]
        if sg>0:F1(top,m,uv)
        else:F1(top[::-1],m,uv[::-1])
        q=[(xe,ya,ze),(xe,yb,ze),(xm,yb,h+rh),(xm,ya,h+rh)];F1(q[::-1] if sg>0 else q,'u_sof')
        # prvý rad škridiel vystupuje; štítové dosky
        bx((xe-.012,ya,ze-.10),(xe+.012,yb,ze+t-.005),'u_wht',L=1)
        for y in(ya,yb):
            a,b=y-.014,y+.014;p=[(xe,ze-.09),(xm,h+rh-.09),(xm,h+rh+t+.012),(xe,ze+t+.012)];mb=Mb('u_wht')
            for yy_,s_ in((a,-1),(b,1)):
                ps=[(x,yy_,z) for x,z in p];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));mb.add(ps if n.y*s_>0 else ps[::-1])
            for i,j in((0,1),(2,3)):
                ps=[(p[i][0],a,p[i][1]),(p[j][0],a,p[j][1]),(p[j][0],b,p[j][1]),(p[i][0],b,p[i][1])];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));mb.add(ps if n.z*(1 if i==2 else -1)>0 else ps[::-1])
            mb.end()
        # odkvap: polkruhový žľab
        gx=xe+sg*.055;gz=ze-.015;n=6;mb=Mb('u_zin');A=[(gx+.062*math.cos(math.pi+math.pi*k/n),gz+.062*math.sin(math.pi+math.pi*k/n)) for k in range(n+1)];I=[(gx+.054*math.cos(math.pi+math.pi*k/n),gz+.054*math.sin(math.pi+math.pi*k/n)) for k in range(n+1)]
        for k in range(n):mb.add([(A[k][0],ya,A[k][1]),(A[k+1][0],ya,A[k+1][1]),(A[k+1][0],yb,A[k+1][1]),(A[k][0],yb,A[k][1])][::-1]);mb.add([(I[k][0],ya,I[k][1]),(I[k+1][0],ya,I[k+1][1]),(I[k+1][0],yb,I[k+1][1]),(I[k][0],yb,I[k][1])]) if LFC>.6 else None
        for i in(0,n):mb.add([(A[i][0],ya,A[i][1]),(A[i][0],yb,A[i][1]),(I[i][0],yb,I[i][1]),(I[i][0],ya,I[i][1])][::-1 if i==0 else 1])
        for y in(ya,yb):ps=[(q[0],y,q[1]) for q in A];mb.add(ps if y==ya else ps[::-1])
        mb.end(True)
        if LFC>.6:
            y=ya+.4
            while y<yb-.2:bx((xe-sg*.0,y-.012,ze-.09),(gx+sg*.0,y+.012,ze-.07),'u_zin');y+=.9
    if rid: # hrebenáče
        L=.36;y=ya;mb=Mb(m);n=6;of=.013
        while y<yb-.02:
            e=min(y+L+.03,yb);r0,r1=.105,.118
            for k in range(n):
                a0,a1=math.pi*k/n,math.pi*(k+1)/n;P_=lambda r,a,y_:(xm+r*math.cos(a),y_,h+rh+t-.045+r*.85*math.sin(a));mb.add([P_(r1,a0,y),P_(r1,a1,y),P_(r0,a1,e),P_(r0,a0,e)][::-1],[(k*.05+y,.02),(k*.05+.05+y,.02),(k*.05+.05+y,.16),(k*.05+y,.16)][::-1])
            y+=L
        mb.end(True)
def komin(x,y,z0,z1,m='u_brk',w=.30,d=.36,pots=2):
    bx((x-w,y-d,z0),(x+w,y+d,z1),m,L=2);bx((x-w-.05,y-d-.05,z1-.24),(x+w+.05,y+d+.05,z1-.14),m,L=1);bx((x-w-.07,y-d-.07,z1),(x+w+.07,y+d+.07,z1+.075),'u_conc',.012)
    for i in range(pots):yy_=y+(i-(pots-1)/2)*.34;la([(.10,0),(.095,.22),(.125,.25),(.125,.30),(.085,.30),(.075,.02)],'u_cly',(x,yy_,z1+.07),12)
def zvod(x,y,h,sg,ox=.42):
    X=x+sg*.07;tb([(x+sg*(ox+.055),y,h-.12),(x+sg*(ox+.055),y,h-.2),(X,y,h-.55),(X,y,.18),(X+sg*.10,y,.08)],.038,'u_zin',8)
    for z in(.6,1.7,h-.8):cy((X,y,z),(X,y,z+.03),.046,'u_zin',10)
def hs(x,y0,y1,h,m,sg,ds,rm='u_roof',pl='u_plth',sur=None,shut=None,dm='u_dgr',fr='u_wht',ww=1.0,k=None,lf=1.,can=1,box_=0,gab=None,ch=1,tr=0): # dom: priečelie x, hĺbka 6.5, sg smer k ulici
    global LFC
    LFC=lf;d=6.5;xb=x-sg*d;L=y1-y0;k=k or max(2,int(L/2.3));ops=[];W_=[];rh=2.6;fl2=h>=3.6
    for fl in range(2 if fl2 else 1):
        for i in range(k):
            c=y0+(i+.5)*L/k;z=.95+fl*2.7
            if fl==0 and i==ds:D=(c-.5,c+.5,.12,2.22);ops.append(D);continue
            o=(c-ww/2,c+ww/2,z,z+1.2);ops.append(o);W_.append(o)
    wall('x',x,y0,y1,.42,h,m,sg,[o if o[2]>.42 else(o[0],o[1],.42,o[3]) for o in ops],.12);wall('x',xb,y0,y1,.42,h,m,-sg)
    X0,X1=min(x,xb),max(x,xb)
    for y,s_ in((y0,-1),(y1,1)):
        go=[]
        if gab and lf>.6:
            for f_ in range(2 if fl2 else 1):xx=x-sg*3.0;go.append((xx-.45,xx+.45,1.0+f_*2.7,2.15+f_*2.7))
        wall('y',y,X0,X1,.42,h,m,s_,go)
        for o in go:win('y',y,*o,s_,fr,sur=sur)
        xm=(X0+X1)/2;t=[(X0,y,h),(X1,y,h),(xm,y,h+rh)];F1(t if s_<0 else t[::-1],m)
        if lf>.6:la([(0,0),(.17,0),(.17,.03),(.14,.03),(.13,.012),(0,.012)],'u_wht',(xm,y,h+1.25),18,(Matrix.Rotation(math.pi/2*(1 if s_<0 else -1),3,'X')))
    # sokel
    p=.03;yA,yB=y0-p,y1+p;dd=[o for o in ops if o[2]<.42]
    a=y0-p
    for o in dd+[(y1+p,)]:bx((min(x,x+sg*p),a,-.1),(max(x,x+sg*p),o[0],.44),pl,.0,L=1);a=o[1] if len(o)>1 else 0
    for y in(y0,y1):bx((X0-p,min(y,y+(p if y==y1 else -p)),-.1),(X1+p,max(y,y+(p if y==y1 else -p)),.44),pl,L=0)
    bx((min(xb,xb-sg*p),yA,-.1),(max(xb,xb-sg*p),yB,.44),pl,L=1)
    for o in W_:win('x',x,*o,sg,fr,sur=sur,shut=shut,tr=tr)
    for o in dd:
        dvere('x',x,*o,sg,dm,1);c=(o[0]+o[1])/2;bx((min(x-sg*.16,x+sg*.62),c-.78,-.1),(max(x-sg*.16,x+sg*.62),c+.78,.12),'u_conc',.012,L=1);bx((min(x+sg*.62,x+sg*.95),c-.78,-.1),(max(x+sg*.62,x+sg*.95),c+.78,.01),'u_conc',.012,L=1)
        if can: # strieška nad dverami
            a_,b_=x,x+sg*.95;q=[(a_,c-.85,2.78),(b_,c-.85,2.48),(b_,c+.85,2.48),(a_,c+.85,2.78)];q=q if sg>0 else q[::-1];sc=MAT[rm][1];uv=[(((p_[1])/sc[0]),(0 if abs(p_[0]-b_)<1e-6 else 1.0/sc[1])) for p_ in q];F1(q,rm,uv);F1([(p_[0],p_[1],p_[2]-.06) for p_ in q[::-1]],'u_sof');bx((min(b_,b_+sg*.03),c-.87,2.40),(max(b_,b_+sg*.03),c+.87,2.50),'u_wht',L=1)
            for yy_ in(c-.80,c+.80):tb([(x+sg*.02,yy_,2.02),(x+sg*.30,yy_,2.14),(x+sg*.72,yy_,2.44)],.028,'u_wht',5);mb=Mb('u_wht');ps=[(a_,yy_,2.44),(b_,yy_,2.44),(b_,yy_,2.48),(a_,yy_,2.76)];mb.add(ps);mb.add(ps[::-1]);mb.end()
        else:bx((min(x,x+sg*.05),c-.62,2.24),(max(x,x+sg*.05),c+.62,2.36),'u_conc')
        u=o[1]+.24;la([(0,0),(.05,.0),(.055,.03),(.05,.14),(.0,.15)],'glow',(x+sg*.10,u,1.92),10);bx((min(x,x+sg*.10),u-.02,2.06),(max(x,x+sg*.10),u+.02,2.09),'u_blk');la([(.075,0),(.02,.05),(0,.05)],'u_blk',(x+sg*.10,u,2.07),10);bx((min(x+sg*.002,x+sg*.012),u-.07,1.52),(max(x+sg*.002,x+sg*.012),u+.07,1.66),'u_num')
    strecha(X0,X1,y0,y1,h,rh,rm);xm=(X0+X1)/2
    if ch:cy0=y0+L*.68;komin(xm+sg*.95,cy0,h+rh*.55,h+rh+.72,'u_brk')
    zvod(x,y1-.10,h-.05,sg)
    if box_: # truhlíky s kvetmi
        for o in W_:
            if o[2]>3 or box_>1:
                bx((min(x+sg*.05,x+sg*.24),o[0]+.02,o[2]-.10),(max(x+sg*.05,x+sg*.24),o[1]-.02,o[2]+.08),'u_wod',.006,L=1)
                for q in range(16):
                    yy_=R.uniform(o[0]+.06,o[1]-.06);z=o[2]+.08;xx=x+sg*R.uniform(.09,.22);FL.append((xx,yy_,z+R.uniform(.03,.12),R.uniform(.022,.036),R.choice(['red','rose','red','paper'])));LFs.append((xx,yy_,z+.02))
    LFC=1.
FL=[];LFs=[]
X_=(4.52,8.9);yS,yN=-45.,9.
# ================= zem
g=Mb('u_grass')
for i in range(3):
    for j in range(6):hq(5.4+i*1.1667,5.4+(i+1)*1.1667,-17.1+j*2.9,-17.1+(j+1)*2.9,0,0,g)
hq(4.4,5.4,-17.1,.3,0,0,g);hq(8.05,8.9,yS,-17.1,0,0,g);hq(5.4,8.9,.3,yN,0,0,g)
hq(17.8,20.7,yS,-3.7,.005,0,g);hq(17.8,20.7,5.7,yN,.005,0,g);hq(20.7,43.5,-14,-3.7,.004,0,g);hq(20.7,43.5,5.7,16,.004,0,g);hq(41.8,43.5,-3.7,5.7,.004,0,g);hq(-4,8.9,yS-30,yS-.3,0,0,g);hq(17.8,32,yS-30,yS-.3,0,0,g);g.end()
bx((4.52,-13.3,-.05),(5.35,-11.4,.145),'u_conc',.012);bx((5.2,-13.0,-.05),(5.65,-11.75,.07),'u_conc',.012)
for i in range(9):
    for a,b in((-12.95,-12.39),(-12.36,-11.8)):o=bx((5.62+i*.37,a+R.uniform(-.012,.012),-.05),(5.62+i*.37+.345,b+R.uniform(-.012,.012),.018+R.uniform(0,.012)),'u_stn',.012,L=1)
# chodníky, cesta (rovnaké delenie ako predtým, kvôli predĺženiu ulice)
pv=Mb('u_pave');A1=Mb('u_asph');A2=Mb('u_asph2');rs=lambda:A2 if R.random()<.42 else A1
for j in range(-10,18):
    y=yS+j*3;hq(9.0,10.4,y,y+3,.02,0,pv)
    for i in range(2):hq(10.55+i*2.75,10.55+(i+1)*2.75,y,y+3,-.10,0,rs())
    if j<0:hq(16.2,17.7,y,y+3,.02,0,pv)
for a,b in((yS,-2.35),(4.35,yN)):
    y=a
    while y<b-1e-3:hq(16.2,17.7,y,min(b,y+3),.02,0,pv);y+=3
for y0,y1 in((-3.7,-2.35),(4.35,5.7)):
    for x in range(8):hq(17.7 if x==0 else 17.8+x*3,17.8+(x+1)*3,y0,y1,.021,0,pv)
for x in range(9):
    for q in(0,1):hq(16.05+x*3,16.05+(x+1)*3,-2.2+q*3.2,1.0+q*3.2,-.10,0,rs())
pv.end();A1.end();A2.end()
def obr(ax,c,a,b,sg,lf=1.,st=1.): # obrubník z metrových kusov, sg smer do cesty, c = zadná hrana (šírka .15)
    global LFC
    LFC=lf;mb=Mb('u_curb');u=a;pr=[(.15,-.14),(.15,-.012),(.128,.022),(0,.024)]
    while u<b-.02:
        e=min(u+st,b)-.005;q=[(c+sg*o,z) for o,z in pr];of=R.random()*3
        for (o0,z0),(o1,z1) in zip(q,q[1:]):
            P_=lambda o,w,z:(o,w,z) if ax=='y' else(w,o,z);ps=[P_(o0,u,z0),P_(o0,e,z0),P_(o1,e,z1),P_(o1,u,z1)];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));t=Vector(P_(sg,0,.35));L=math.hypot(o1-o0,z1-z0)
            uv=[(u*.5+of,z0*.5),(e*.5+of,z0*.5),(e*.5+of,z0*.5+L*.5),(u*.5+of,z0*.5+L*.5)];mb.add(ps if n.dot(t)>0 else ps[::-1],uv if n.dot(t)>0 else uv[::-1])
        u+=st
    mb.end();P_=lambda o,w,z:(o,w,z) if ax=='y' else(w,o,z);bx(P_(c+sg*.002,a,-.13),P_(c+sg*.143,b,.014),'u_plth',skip='b');LFC=1.
obr('y',10.4,yS,yN,1);obr('y',16.2,yS,-2.35,-1);obr('y',16.2,4.35,yN,-1);obr('y',10.4,yS-30,yS,1,.4,3.);obr('y',16.2,yS-30,yS,-1,.4,3.);obr('x',-2.35,16.05,41.8,1,.6);obr('x',4.35,16.05,41.8,-1,.6)
# záhonový obrubník medzi chodníkom a trávou
mb=Mb('u_curb')
for x0,x1,a,b in((8.92,9.0,yS-30,yN),(17.7,17.78,yS-30,-3.7),(17.7,17.78,5.7,yN)):
    y=a
    while y<b-.01:e=min(y+3,b);bx((x0,y,-.05),(x1,e-.006,.035),'u_curb',L=1,mb=mb,skip='b');y+=3
mb.end()
# žľab pri obrubníku a vpuste
mb=Mb('u_gut')
for x0,x1,a,b in((10.552,10.80,yS-30,yN),(15.80,16.048,yS-30,-2.2),(15.80,16.048,4.2,yN)):
    y=a
    while y<b-.01:e=min(y+3,b);hq(x0,x1,y,e,-.0965,0,mb);y+=3
mb.end()
for x,y in((10.62,-24.),(10.62,-4.6),(15.98-.30,-12.9),(10.62,-36.),(15.68,-33.)):
    bx((x,y,-.12),(x+.30,y+.45,-.094),'u_irn');[bx((x+.03,y+.03+q*.052,-.094),(x+.27,y+.055+q*.052,-.0925),'u_blk',skip='bnsew') for q in range(8)]
# záplaty v asfalte
for x0,x1,a,b in((11.3,12.9,-21.6,-18.9),(13.0,14.3,-33.5,-29.0),(11.0,12.0,-10.2,-6.9),(12.2,14.1,1.2,3.0),(20.,22.4,-1.6,.4),(29.5,31,1.6,3.4),(10.85,11.7,-41,-37.4)):hq(x0,x1,a,b,-.0975,'u_aspd')
# čiary: stred, priechod, bočná ulica, okraj zastávky
mb=Mb('u_line')
for j in range(15):hq(13.245,13.365,yS+j*3.2+.6,yS+j*3.2+2.2,-.0955,0,mb)
for i in range(7):hq(10.85+i*.74,11.27+i*.74,-6.2,-3.6,-.0953,0,mb)
for i in range(8):hq(17.6+i*3.2,19.2+i*3.2,.94,1.06,-.0955,0,mb)
for a,b in((-14.9,-14.78),(-8.4,-8.28)):hq(15.05,15.8,a,b,-.0955,0,mb)
mb.end()
for x,y in((13.0,-20.3),(13.0,-31.),(12.0,-8.),(24.,1.9)):
    n=28;mb=Mb('u_iron');mb.add([(x+.33*math.cos(6.2832*k/n),y+.33*math.sin(6.2832*k/n),-.0945) for k in range(n)],[(.5+.5*math.cos(6.2832*k/n),.5+.5*math.sin(6.2832*k/n)) for k in range(n)]);mb.end()
# ================= vlastný dom: východná strana (rozmery z home5)
WE=((-3.55,-2.25,3.62,4.72),(-6.6,-5.7,3.9,4.6),(-.6,.8,3.62,4.72),(-9.6,-8.3,.9,2.1),(-6.2,-4.9,.9,2.1),(-3.2,-1.9,.9,2.1),(-.4,.9,.9,2.1))
wall('x',5.5,-11.1,2.0,.30,5.55,'u_plw',1,WE,.10)
for o in WE:win('x',5.5,*o,1,'u_wht',sill='u_conc',sur='u_trm',tr=1 if o[3]<3 else 0,dp=.085)
wall('y',2.0,-2.3,5.5,.30,5.55,'u_plw',1);wall('y',-11.0,4.52,5.5,.30,2.75,'u_plw',-1)
bx((5.5,-11.13,-.1),(5.535,2.03,.32),'u_plth',L=1);bx((-2.3,2.0,-.1),(5.53,2.035,.32),'u_plth',L=0);bx((4.52,-11.035,-.1),(5.53,-11.0,.32),'u_plth',L=0)
F1([(5.5,-11.1,5.5),(5.5,2.0,5.5),(5.5,-4.6,8.5)],'u_plw')
sc=MAT['u_roof'][1];q=[(-2.8,2.5,5.35),(-2.8,-4.6,8.6),(6.0,-4.6,8.6),(6.0,2.5,5.35)][::-1];Ls=math.hypot(7.1,3.25);F1(q,'u_roof',[(p[0]/sc[0],0 if p[1]>0 else Ls/sc[1]) for p in q]);F1([(p[0],p[1],p[2]-.07) for p in q[::-1]],'u_sof')
for (ya,za),(yb,zb) in(((-11.6,5.30),(-4.6,8.55)),((2.5,5.30),(-4.6,8.55))): # záveterné dosky
    for x,s_ in((6.03,1),(5.985,-1)):q=[(x,ya,za-.06),(x,yb,zb-.06),(x,yb,zb+.14),(x,ya,za+.14)];n=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1]));F1(q if n.x*s_>0 else q[::-1],'u_wht',[(k*.4,l) for k,l in((0,0),(0,3.6),(.25,3.6),(.25,0))])
    q=[(6.03,ya,za+.14),(6.03,yb,zb+.14),(5.94,yb,zb+.14),(5.94,ya,za+.14)];n=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1]));F1(q if n.z>0 else q[::-1],'u_wht')
    q=[(5.52,ya,za),(5.52,yb,zb),(6.0,yb,zb),(6.0,ya,za)];n=(Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1]));F1(q if n.z<0 else q[::-1],'u_sof')
bx((-2.8,2.5,5.24),(6.0,2.53,5.36),'u_wht',L=0);tb([(5.62,1.86,5.25),(5.60,1.80,4.9),(5.58,1.80,.2),(5.70,1.80,.08)],.042,'u_zin',8);[cy((5.58,1.80,z),(5.58,1.80,z+.03),.05,'u_zin',10) for z in(.7,2.2,3.8)]
# závetrie pri dverách
bx((4.40,-13.45,2.44),(5.80,-11.25,2.54),'u_wht',.008);bx((4.40,-13.50,2.54),(5.86,-11.20,2.565),'u_zin');bx((5.72,-13.45,2.34),(5.80,-11.25,2.44),'u_wht',.006);[bx((4.42,y,2.34),(5.72,y+.07,2.44),'u_wht') for y in(-13.45,-11.32)]
for y in(-13.32,-11.38):bx((5.555,y-.05,.145 if 0 else 0),(5.655,y+.05,2.34),'u_wht',.01);bx((5.53,y-.075,0),(5.68,y+.075,.14),'u_wht',.008);bx((5.535,y-.07,2.24),(5.675,y+.07,2.30),'u_wht',.006)
la([(0,0),(.075,.0),(.085,.02),(.085,.05),(0,.05)],'glow',(5.0,-12.38,2.39),16);la([(.095,0),(.095,.03),(0,.03)],'u_blk',(5.0,-12.38,2.42),16)
bx((4.60,-12.86,.146),(5.10,-11.94,.160),'u_mat',.004) # rohožka
# plot: latky so špicom, stĺpiky, priečky
def lat(mb,x,y,z0,z1,ax,w=.050,t=.010):
    of=(R.random(),R.random());sc=MAT['u_fen'][1];P_=(lambda u,v,z:(x+v,y+u,z)) if ax=='y' else(lambda u,v,z:(x+u,y+v,z));zt=z1-.055+R.uniform(-.006,.006);tl=R.uniform(-.006,.006)
    sh=[(-w,z0),(w,z0),(w+tl,zt),(tl,zt+.055),(-w+tl,zt)];U=lambda u,z:(u/sc[0]+of[0],z/sc[1]+of[1])
    for v,s_ in((-t,-1),(t,1)):
        ps=[P_(u,v,z) for u,z in sh];uv=[U(*k) for k in sh];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));k=(n.x if ax=='y' else n.y)*s_>0;mb.add(ps if k else ps[::-1],uv if k else uv[::-1])
    for i in range(1,5):
        a,b=sh[i],sh[(i+1)%5];ps=[P_(a[0],-t,a[1]),P_(b[0],-t,b[1]),P_(b[0],t,b[1]),P_(a[0],t,a[1])];n=(Vector(ps[1])-Vector(ps[0])).cross(Vector(ps[2])-Vector(ps[1]));m_=Vector(P_((a[0]+b[0])/2,0,(a[1]+b[1])/2))-Vector(P_(0,0,.5));k=n.dot(m_)>0;uv=[(of[0],a[1]/sc[1]),(of[0],b[1]/sc[1]),(of[0]+.02,b[1]/sc[1]),(of[0]+.02,a[1]/sc[1])];mb.add(ps if k else ps[::-1],uv if k else uv[::-1])
def plot(a,b):
    a,b=Vector(a),Vector(b);ax='y' if abs((b-a).y)>abs((b-a).x) else 'x';L=(b-a).length;n=int(L/.135);d=(b-a)/n;mb=Mb('u_fen');o=.032 if ax=='y' else .032
    for i in range(n):p=a+d*(i+.5);lat(mb,p.x+(o if ax=='y' else 0),p.y+(o if ax=='x' else 0),.055,.94,ax)
    mb.end()
    for z in(.24,.68):bx((min(a.x,b.x)-(.018 if ax=='y' else 0),min(a.y,b.y)-(.018 if ax=='x' else 0),z),(max(a.x,b.x)+(.018 if ax=='y' else 0),max(a.y,b.y)+(.018 if ax=='x' else 0),z+.085),'u_fen')
    k=max(1,round(L/2.4))
    for i in range(k+1):
        p=a+(b-a)*i/k;q=-.055;X=p.x+(q if ax=='y' else 0);Y=p.y+(q if ax=='x' else 0);bx((X-.045,Y-.045,-.05),(X+.045,Y+.045,1.0),'u_fen',.006,L=2);bx((X-.058,Y-.058,1.0),(X+.058,Y+.058,1.025),'u_fen')
plot((8.85,-17.1,0),(8.85,-13.05,0));plot((8.85,-11.7,0),(8.85,.2,0));plot((5.5,.25,0),(8.85,.25,0))
for y in(-13.05,-11.7):
    bx((8.76,y-.09,-.05),(8.94,y+.09,1.12),'u_fen',.01,L=2);bx((8.735,y-.115,1.12),(8.965,y+.115,1.155),'u_wht',.01);la([(0,0),(.05,0),(.045,.02),(.075,.06),(.085,.10),(.07,.15),(.03,.178),(0,.18)],'u_wht',(8.85,y,1.155),16)
# schránka
bx((8.60,-11.45,-.05),(8.66,-11.39,1.0),'u_wod',.004);bx((8.60,-11.60,.86),(8.655,-11.24,.92),'u_wod',.004)
mb=Mb('u_pob');n=8;A=[(8.52+.0,1.0)]+[(8.63-.11*math.cos(math.pi*k/n),1.14+.11*math.sin(math.pi*k/n)) for k in range(n+1)]+[(8.74,1.0)];y0,y1=-11.60,-11.24
for (xa,za),(xb,zb) in zip(A,A[1:]):mb.add([(xa,y0,za),(xa,y1,za),(xb,y1,zb),(xb,y0,zb)][::-1])
mb.add([(8.52,y0,1.0),(8.74,y0,1.0),(8.74,y1,1.0),(8.52,y1,1.0)][::-1]);mb.add([(x,y0,z) for x,z in A]);mb.add([(x,y1,z) for x,z in A][::-1]);mb.end(True);bx((8.56,-11.612,1.05),(8.70,-11.60,1.17),'u_pob',.003);bx((8.605,-11.618,1.13),(8.655,-11.61,1.145),'u_blk');bx((8.742,-11.50,1.10),(8.752,-11.36,1.12),'u_wht');bx((8.742,-11.50,1.10),(8.752,-11.48,1.30),'red')
# ================= domy
hs(20.2,-30,-22.5,3.0,'u_plb1',-1,1,shut='u_dbl',dm='u_dbl',can=1)
hs(20.6,-21.3,-13.2,5.6,'u_brk',-1,1,pl='u_conc',sur='u_trm',dm='u_dgr',tr=1,box_=1,rm='u_rofd')
hs(20.2,-12,-4.6,3.1,'u_plc',-1,2,dm='u_dwd',shut='u_dgr',box_=2,gab=1)
hs(20.4,6.4,13,5.6,'u_sidb',-1,1,sur='u_wht',dm='u_drd',rm='u_rofd',gab=1)
hs(43.5,-9,1.0,5.6,'u_plo',-1,1,lf=.45,sur='u_trm');hs(43.5,2.0,10.5,3.1,'u_plr',-1,1,lf=.45)
hs(6.4,2.6,8.8,3.1,'u_brw',1,1,dm='u_dgr',pl='u_conc',gab=1,sur=None)
hs(20.4,-38.5,-31.5,5.6,'u_plo',-1,1,sur='u_trm',dm='u_dwd',lf=.8);hs(7.6,-38,-31,3.0,'u_sidw',1,1,dm='u_dbl',shut='u_dbl',lf=.8)
# satelit, elektrické skrinky, vetráky
la([(0,0),(.12,.012),(.24,.05),(.31,.095),(.30,.098),(.23,.058),(.12,.02),(0,.008)],'u_grl',(20.05,-20.7,4.7),18,Matrix.Rotation(-1.9,3,'Y'));tb([(20.6,-20.7,4.6),(20.2,-20.7,4.55),(20.12,-20.7,4.7)],.018,'u_grl',5);tb([(20.02,-20.7,4.55),(19.72,-20.7,4.72)],.01,'u_grl',5)
for x,y in((20.17,-5.0),(20.57,-13.6),(20.17,-29.7)):bx((x-.13,y-.0,.75),(x+.01,y+.32,1.25),'u_grl',.01)
# cestičky k domom, múriky medzi záhradami s tehlovou hlavicou
for y,x in((-26.25+0,20.2),(-17.25+0,20.6),(-6.45+.0,20.2)):pass
def cesta(y,x):
    i=17.8
    while i<x-.95:bx((i,y-.55,-.05),(i+.44,y+.55,.022+R.uniform(0,.01)),'u_stn',.01,L=1);i+=.47
for h_ in((-30,-22.5,1,20.2),(-21.3,-13.2,1,20.6),(-12,-4.6,2,20.2),(-38.5,-31.5,1,20.4)):L=h_[1]-h_[0];k=max(2,int(L/2.3));cesta(h_[0]+(h_[2]+.5)*L/k,h_[3])
for y in(-22,-12.6,-4.0,6.0):
    bx((17.95,y-.11,-.1),(20.0,y+.11,.74),'u_brk',L=0);bx((17.90,y-.15,.74),(20.0,y+.15,.80),'u_conc',.012,L=0);bx((17.86,y-.17,-.1),(18.2,y+.17,.95),'u_brk',L=2);bx((17.82,y-.21,.95),(18.24,y+.21,1.02),'u_conc',.014)
# kovový plôtik pred východnými domami (nízky, za okrajom chodníka)
def kov(a,b):
    n=int((b-a)/.13);mb=Mb('u_blk')
    for i in range(n+1):y=a+(b-a)*i/n;bx((17.993,y-.007,.06),(18.007,y+.007,.70),'u_blk',mb=mb,skip='bt')
    for z in(.12,.62):bx((17.988,a,z),(18.012,b,z+.025),'u_blk',mb=mb)
    mb.end();k=max(1,round((b-a)/2.2))
    for i in range(k+1):y=a+(b-a)*i/k;bx((17.975,y-.025,-.05),(18.025,y+.025,.78),'u_blk');la([(0,0),(.03,.02),(.03,.04),(0,.065)],'u_blk',(18.,y,.78),8)
for a,b in((-29.8,-27.0),(-25.5,-22.25),(-21.7,-18.1),(-16.4,-12.85),(-12.3,-7.2),(-5.7,-4.25)):kov(a,b)
# južný múr
LFC=.7
for x0,x1 in((2,8.9),(17.8,26)):
    bx((x0,yS-.25,-.1),(x1,yS,2.05),'u_brk',L=0);bx((x0-.03,yS-.31,2.05),(x1+.03,yS+.06,2.14),'u_conc',.012,L=0)
    n=3
    for i in range(n+1):x=x0+(x1-x0)*i/n;bx((x-.22,yS-.34,-.1),(x+.22,yS+.09,2.3),'u_brk',L=2);bx((x-.27,yS-.39,2.3),(x+.27,yS+.14,2.38),'u_conc',.014)
for x,s_ in((8.9,1),(17.8,-1)):wall('x',x-s_*.12,yS-6,yS-.3,-.1,2.05,'u_brk',1);wall('x',x-s_*.36,yS-6,yS-.3,-.1,2.05,'u_brk',-1);bx((x-.42 if s_>0 else x+.06,yS-6,2.05),(x-.06 if s_>0 else x+.42,yS-.3,2.14),'u_conc',L=1)
LFC=1.
# ================= lampy
for x,y in((9.15,-26.),(9.15,-16.),(9.15,-6.),(9.15,4.),(17.5,-21.),(17.5,-9.),(17.5,-4.4)):
    sg=1 if x<13 else -1;la([(0,0),(.115,0),(.115,.02),(.085,.035),(.078,.05),(.074,.62),(.060,.68),(.050,.70)],'u_lmp',(x,y,.02),16);cyl(zz((x,y,.70)),zz((x,y,4.35)),.050,'u_lmp',GG,r2=.034,n=14);bx((x+sg*.066,y-.035,.22),(x+sg*.078,y+.035,.50),'u_lmp',.003)
    P_=[(x,y,4.33),(x+sg*.03,y,4.50),(x+sg*.13,y,4.62),(x+sg*.32,y,4.69),(x+sg*.62,y,4.71),(x+sg*.95,y,4.71)];tb(P_,[.034,.033,.031,.029,.027,.025],'u_lmp',8)
    a,b=sorted((x+sg*.90,x+sg*1.52));o=bx((a,y-.115,4.66),(b,y+.115,4.735),'u_lmp',.022);bx((min(x+sg*1.02,x+sg*1.46),y-.085,4.648),(max(x+sg*1.02,x+sg*1.46),y+.085,4.662),'glow')
# elektrické vedenie na drevených stĺpoch za domami východnej strany + prípojky
for x,y in((19.6,-31.0),(19.6,-12.3),(19.7,5.9)):
    cy((x,y,-.1),(x,y,6.6),.10,'u_wod',10,.075);bx((x-.7,y-.045,6.15),(x+.7,y+.045,6.25),'u_wod');[la([(0,0),(.03,0),(.035,.04),(.02,.07),(0,.08)],'u_grl',(x+k,y,6.25),8) for k in(-.6,0,.6)]
def vis(a,b,s_,r=.008):n=9;tb([tuple(a[i]+(b[i]-a[i])*k/n-(s_*4*(k/n)*(1-k/n) if i==2 else 0) for i in range(3)) for k in range(n+1)],r,'u_blk',3)
for (a,b) in(((19.6,-31.),(19.6,-12.3)),((19.6,-12.3),(19.7,5.9))):[vis((a[0]+k,a[1],6.33),(b[0]+k,b[1],6.33),.45) for k in(-.6,0,.6)]
vis((19.6,-12.3,6.3),(5.55,-9.9,5.0),.5);vis((19.6,-31.,6.3),(7.7,-33.5,3.2),.4)
# koše
def kos(x,y,m,rot):
    c=Vector((x+.21,y+.23));X=Matrix.Rotation(rot,2)
    def T_(u,v,z):q=X@Vector((u,v));return (c.x+q.x,c.y+q.y,z+.02)
    w0,d0,w1,d1=.20,.21,.245,.275;H=.90;mb=Mb(m);ring=lambda w,d,z,r=.035:[(a*(w-(r if k in(1,2,5,6) else 0)),b*(d-(r if k in(0,3,4,7) else 0)),z) for k,(a,b) in enumerate(((1,-1),(1,-1),(-1,-1),(-1,-1),(-1,1),(-1,1),(1,1),(1,1)))]
    def ring(w,d,z,r=.03):return [T_(*p,z) for p in((w,-d+r),(w,d-r),(w-r,d),(-w+r,d),(-w,d-r),(-w,-d+r),(-w+r,-d),(w-r,-d))]
    S_=[ring(w0,d0,.06),ring(w1,d1,H),ring(w1+.022,d1+.022,H),ring(w1+.022,d1+.022,H+.035)]
    for p,q in zip(S_,S_[1:]):
        for k in range(8):mb.add([p[k],p[(k+1)%8],q[(k+1)%8],q[k]])
    mb.add(S_[0][::-1]);tp=[ring(w1+.03,d1+.03,H+.036),ring(w1+.03,d1+.03,H+.055),ring(w1-.03,d1-.02,H+.095)]
    for p,q in zip(tp,tp[1:]):
        for k in range(8):mb.add([p[k],p[(k+1)%8],q[(k+1)%8],q[k]])
    mb.add(tp[-1]);mb.end(True)
    for u in(-.19,.19):cy(T_(u-.03,d0+.05,.09),T_(u+.03,d0+.05,.09),.09,'u_blk',14)
    cy(T_(-.19,d1+.075,H+.02),T_(.19,d1+.075,H+.02),.014,m,8);[bx(T_(u-.02,d1+.0,H-.02),T_(u+.02,d1+.08,H+.03),m) if abs(math.sin(rot))<.5 else None for u in(-.18,.18)]
kos(9.25,-14.4,'u_plg',math.pi/2);kos(9.25,-13.85,'u_plt',math.pi/2+.05);kos(17.4,-14.0,'u_plb',-math.pi/2-.06)
# ================= zastávka
for y in(-7.93,-6.95,-5.97):bx((16.92,y-.03,.02),(16.98,y+.03,2.32),'u_grl',.004);bx((16.87,y-.07,.02),(17.03,y+.07,.035),'u_grl')
bx((16.25,-8.08,2.36),(17.12,-5.82,2.42),'u_lmp',.01);bx((16.23,-8.10,2.30),(16.29,-5.80,2.44),'u_lmp',.008);[bx((16.28,y-.02,2.30),(16.98,y+.02,2.36),'u_grl') for y in(-7.93,-6.95,-5.97)]
for a,b in((-7.89,-6.99),(-6.91,-6.01)):
    for x,s_ in((16.945,-1),(16.955,1)):q=[(x,a,.30),(x,b,.30),(x,b,2.22),(x,a,2.22)];F1(q if s_>0 else q[::-1],'glass')
    for z in(.26,2.22):bx((16.93,a,z),(16.97,b,z+.04),'u_grl')
for i in range(4):bx((16.50+i*.095,-7.65,.46),(16.58+i*.095,-6.25,.49),'u_wod',.005,L=1)
bx((16.86,-7.65,.62),(16.885,-6.25,.72),'u_wod',.005,L=1);bx((16.87,-7.65,.78),(16.895,-6.25,.88),'u_wod',.005,L=1)
for y in(-7.4,-6.5):bx((16.50,y-.02,.42),(16.90,y+.02,.46),'u_blk');bx((16.66,y-.025,.02),(16.72,y+.025,.42),'u_blk');bx((16.88,y-.02,.42),(16.91,y+.02,.90),'u_blk')
bx((16.90,-5.95,1.0),(16.94,-5.93,1.75),'u_grl') if 0 else None
cy((10.15,-13.9,.02),(10.15,-13.9,2.80),.030,'u_grl',12);la([(0,0),(.09,0),(.09,.015),(.035,.03),(.03,.05)],'u_grl',(10.15,-13.9,.02),14);bx((9.86,-13.925,2.28),(10.44,-13.875,2.76),'yellow',.01);bx((9.99,-13.93,1.35),(10.31,-13.87,1.85),'u_grl',.006)
for y,rv in((-13.866,1),(-13.934,0)):q=[(9.90,y,2.32),(10.40,y,2.32),(10.40,y,2.72),(9.90,y,2.72)];uv=[(0,0),(1,0),(1,1),(0,1)];F1(q[::-1] if rv else q,'bstop',([(1,0),(0,0),(0,1),(1,1)][::-1]) if rv else uv)
q=[(10.02,-13.934,1.38),(10.28,-13.934,1.38),(10.28,-13.934,1.82),(10.02,-13.934,1.82)];F1(q,'u_ttb',[(0,0),(1,0),(1,1),(0,1)])
# ================= stromy a kry
TR_=json.load(open('/tmp/npx/tr/trees.json'));LVS={'u_lf1':[],'u_lf2':[]}
def strom(n,x,y,H=1.,sq=.72,rot=0,z=0.,bark=True,lf=.8):
    t=TR_[n];k=t['s']*H;c,s_=math.cos(rot),math.sin(rot);f=lambda p,i:(x+(p[i]*c-p[i+2]*s_)*k*sq,y+(p[i]*s_+p[i+2]*c)*k*sq,z+p[i+1]*k)
    if bark:
        B_=t['B'];me=bpy.data.meshes.new('b');V=[zz(f(B_['p'],i)) for i in range(0,len(B_['p']),3)];I=B_['i'];me.from_pydata(V,[],[(I[i],I[i+1],I[i+2]) for i in range(0,len(I),3)]);l=me.uv_layers.new(name='UVMap')
        for q in me.loops:u=B_['u'][q.vertex_index*2:q.vertex_index*2+2];l.data[q.index].uv=(u[0]*2,u[1]*.25*(5.2/6) if 0 else (V[q.vertex_index][2])*.55)
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('b',me);S.collection.objects.link(o);fin(o,'u_bark',GG,None);o['lf']=lf*.5
    L=t['L'];hh=max(L['p'][1::3])*k;ce=Vector((x,y,z+hh*.52));m='u_lf1' if (n[1] in '12' and n[0]=='t') or n=='l1' or n[0]=='b' else 'u_lf2'
    LVS[m].append(([f(L['p'],i) for i in range(0,len(L['p']),3)],L['u'],L['i'],ce))
TS=((7.2,-15.4,'t3',.98),(7.3,-7.0,'t1',1.0),(7.2,-1.8,'t4',.95),(18.9,-22.0,'t2',1.02),(18.9,-12.9,'t4',1.0),(18.9,-4.45,'t1',1.0),(7.4,1.6,'l1',.86),(7.4,-42.5,'l2',1.0),(19.2,-42.5,'l1',1.05),(7.2,-52,'l1',1.1),(19.6,-53,'l2',1.12),(7.0,-62,'l2',1.05),(19.8,-64,'l1',1.08),(23.5,-5.3,'l1',.95),(30,-5.6,'l2',1.),(36.5,-5.4,'l1',.9),(28.8,7.4,'l2',.95),(33,7.6,'l1',1.),(19.0,-31,'l1',.92))
for i,(x,y,n,H) in enumerate(TS):strom(n,x,y,H,.66 if n[0]=='t' else .74,i*1.7+.4,lf=1. if n[0]=='t' else .5)
for i in range(9):strom(('b1','b2')[i%2],5.98,-10.4+i*1.15,R.uniform(.62,.86),.95,i*2.1,bark=False)
for x,y,H in((19.6,-28.9,.8),(19.6,-23.4,.9),(20.0,-20.6,.9),(20.0,-13.9,.75),(19.55,-11.2,.85),(19.55,-7.6,.9),(19.0,-3.95 if 0 else -8.9,.6),(7.1,3.4,.8),(7.1,8.2,.9),(8.3,-31.6,.8),(8.4,-37.2,.95),(19.8,-37.9,.95),(19.8,-32.2,.8)):strom(R.choice(('b1','b2')),x,y,H,1.,R.uniform(0,6),bark=False)
for m,Ls_ in LVS.items():
    V=[];Fc=[];U=[];Nn=[]
    for P_,u,I,ce in Ls_:
        b=len(V);V+=[zz(p) for p in P_]
        for p in P_:
            d=Vector(p)-ce;d.z*=.8;d=d.normalized()+Vector((R.uniform(-.35,.35),R.uniform(-.35,.35),.35));Nn.append(d.normalized())
        U+=[(u[i],u[i+1]) for i in range(0,len(u),2)]
        for i in range(0,len(I),3):Fc.append((I[i]+b,I[i+1]+b,I[i+2]+b))
    me=bpy.data.meshes.new(m);me.from_pydata(V,[],Fc);l=me.uv_layers.new(name='UVMap');[setattr(l.data[q.index],'uv',U[q.vertex_index]) for q in me.loops]
    o=bpy.data.objects.new(m,me);S.collection.objects.link(o);o.data.materials.append(MAT[m][0]);o['g']='folis';o['nl']=1;OB.append(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.normals_split_custom_set_from_vertices(Nn)
# kvety pri dome a v truhlíkoch
for i in range(90):
    x=6.42+R.uniform(0,.45);y=-10.6+R.random()*9.6;h=R.uniform(.14,.30);tb([(x,y,0),(x+R.uniform(-.03,.03),y+R.uniform(-.03,.03),h)],.0045,'leaf',3);FL.append((x,y,h,R.uniform(.022,.036),R.choice(['red','yellow','rose','paper','cush'])))
FB={}
for x,y,z,r,m in FL: # päť lupeňov a stred
    mb=FB.setdefault(m,Mb(m));a0=R.uniform(0,6);tl=Vector((R.uniform(-.5,.9),R.uniform(-.5,.5),1)).normalized();ta=tl.cross(Vector((0,1,.01))).normalized();tb_=tl.cross(ta)
    for k in range(5):
        a=a0+k*1.2566;d=ta*math.cos(a)+tb_*math.sin(a);e=ta*math.cos(a+1.5708)+tb_*math.sin(a+1.5708);c=Vector((x,y,z));mb.add([tuple(c),tuple(c+d*r*.7-e*r*.42+tl*r*.15),tuple(c+d*r*1.25+tl*r*.1),tuple(c+d*r*.7+e*r*.42+tl*r*.15)])
for mb in FB.values():mb.end()
# ================= steblá trávy
bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');tn=[]
def tuf(x,y,w,h,z=0):
    for a in(R.uniform(0,1.5),R.uniform(1.6,3.1)):
        dx,dy=math.cos(a)*w,math.sin(a)*w;k=R.randrange(4)*.25;f=bm.faces.new([bm.verts.new(zz(p)) for p in((x-dx,y-dy,z-.01),(x+dx,y+dy,z-.01),(x+dx*1.1,y+dy*1.1,z+h),(x-dx*1.1,y-dy*1.1,z+h))])
        for l,t in zip(f.loops,((k+.004,0),(k+.246,0),(k+.246,1),(k+.004,1))):l[uv].uv=t
        tn.extend([(0,0,1)]*4)
def oblast(n,fx,fy,w=(.09,.15),h=(.05,.12),z=0):
    for _ in range(n):
        x,y=fx(),fy()
        if x<8.76 and -13.05<y<-11.72:continue
        if 17.8<x<20.6 and any(abs(y-c)<.62 for c in(-26.88,-17.93,-5.83,-35.6)):continue
        tuf(x,y,R.uniform(*w),R.uniform(*h),z)
U_=R.uniform
for x,y,z in LFs[::2]:tuf(x,y,.055,U_(.09,.15),z)
oblast(620,lambda:8.80+U_(-.10,.06),lambda:U_(-17,0),h=(.10,.24));oblast(900,lambda:U_(6.3,8.75),lambda:U_(-17,-.1));oblast(260,lambda:8.88-R.random()*.10,lambda:U_(-44,-17.3),h=(.10,.22));oblast(520,lambda:17.86+R.random()*.22,lambda:U_(-44,-4),h=(.09,.22));oblast(900,lambda:U_(18.05,20.1),lambda:U_(-31,-4));oblast(120,lambda:U_(8.1,8.8),lambda:U_(-30,-17.4));oblast(140,lambda:U_(6.7,8.8),lambda:U_(.5,7));oblast(70,lambda:9.03+R.random()*.03,lambda:U_(-40,5),w=(.04,.08),h=(.03,.08),z=.02);oblast(60,lambda:17.66,lambda:U_(-40,-4),w=(.04,.08),h=(.03,.08),z=.02)
o=new('u_tuf',bm);o.data.materials.append(MAT['u_tuf'][0]);o['g']='tufs';o['nl']=1;OB.append(o);o.data.normals_split_custom_set(tn)
# ================= spojenie, svetelná mapa
for o in OB:
    if o['g']=='S':
        v=float(o.get('lf',1.));ys=[q.co for q in o.data.vertices]
        y=sum(q.y for q in ys)/len(ys);x=sum(q.x for q in ys)/len(ys)
        if y<-46 or x>27:v=min(v,.4)
        a=o.data.attributes.new('lf','FLOAT','FACE');a.data.foreach_set('value',[v]*len(o.data.polygons))
exec(src[src.index("GR={}"):src.index("for g,n in(('S','shell')")])
for g,n in(('S','strt'),('folis','folis'),('tufs','tufs')):join(g,n)
o=bpy.data.objects['strt'];me=o.data;print('TRI',{q.name:sum(len(p.vertices)-2 for p in q.data.polygons) for q in S.objects})
import collections
C=collections.Counter()
for p in me.polygons:C[me.materials[p.material_index].name]+=len(p.vertices)-2
print(C.most_common(60))
if 'nolm' not in sys.argv:
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;l=me.uv_layers.new(name='LM');me.uv_layers.active=l
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0003,area_weight=0,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
    l=me.uv_layers['LM'].data;n=len(me.loops);uvs=np.zeros(n*2,np.float32);l.foreach_get('uv',uvs);uvs=uvs.reshape(-1,2);vi=np.zeros(n,np.int32);me.loops.foreach_get('vertex_index',vi);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);ls=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('loop_start',ls);w=np.zeros(len(me.polygons),np.float32);me.attributes['lf'].data.foreach_get('value',w)
    a=uvs[ls]-uvs[ls+1];L2=((co[vi[ls]]-co[vi[ls+1]])**2).sum(1);ok=L2>1e-5;W=1/np.sqrt(L2[ok]);x=np.linalg.lstsq((a[ok]**2)*W[:,None],L2[ok]*W,rcond=None)[0];x=np.sqrt(np.abs(x));print('scale',x)
    lt=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',lt);fw=np.repeat(w,lt);uvs=uvs*x*.02*fw[:,None];l.foreach_set('uv',uvs.astype(np.float32).ravel())
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');import time;t=time.time();bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=.00045);bpy.ops.object.mode_set(mode='OBJECT');print('pack',time.time()-t)
    l.foreach_get('uv',uvs.ravel()) if 0 else None
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/ulica.blend');print('OK')
