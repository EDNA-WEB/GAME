# LETNÝ KEMP Blackpine: kmG terén+mólo, kmX exteriéry, kmL jedáleň, kmS malé interiéry, kmW/kmE chatky, dynamické: kmP ihličnan, kmF papraď, kmT tráva, kmC kanoe, kmB bójka
import bpy,math,random,json,numpy as np
_h=open('/home/claude/g/home.py').read();exec(_h[:_h.index("hx0,hx1,hy1,hy0,HH=")])
S5=open('/home/claude/g/home5.py').read()
for l in S5.split('\n')[1:4]:
    if l.startswith('mt('):exec(l)
for l in open('/home/claude/g/home2.py').read().split('\n')[2:7]:
    if l.startswith('mt(') or l.startswith('alpham') or l.startswith('def alpham') or l.startswith('    mt(n'):pass
_g=open('/home/claude/g/home2.py').read().split('\n')
for l in _g[2:4]:exec(l)
exec('\n'.join(_g[4:7]))
import bmesh
R=random.Random(11);AT=json.load(open('cpsg.json'));CX=-430.
mt('log',tex='log.jpg',nrm='log_n.jpg',r=.8,scale=(1.6,1.6));mt('logd',tex='log.jpg',c=(.82,.78,.74),r=.85,scale=(1.6,1.6));mt('ston',tex='ston.jpg',nrm='ston_n.jpg',r=.9,scale=(2.,2.));mt('pnl',tex='plank.jpg',nrm='plank_n.jpg',c=(1.7,1.5,1.28),r=.8,scale=(1.12,1.12));mt('flo',tex='plank.jpg',nrm='plank_n.jpg',c=(1.45,1.22,1.0),r=.42,scale=(1.12,1.12));mt('roofk',tex='roof.jpg',nrm='roof_n.jpg',c=(.34,.62,.46),r=.85,scale=(2.,2.));mt('canv',tex='canv.jpg',r=.95,scale=(1.,1.),dbl=True);mt('cpsg',tex='cpsg.jpg',r=.6);mt('dirt',tex='dirt.jpg',nrm='dirt_n.jpg',r=1.,scale=(2.4,2.4));mt('kgnd',tex='grass.jpg',r=1.,scale=(2.4,2.4))
mt('wtl',tex='wtl.jpg',nrm='wtl_n.jpg',r=.2,scale=(1.2,1.2));alpham('pineb','pineb.png');alpham('fern','fern.png')
for n_,c_,r_ in(('rop','a98f62',.95),('rubb','17181a',.8),('grn','3c5a40',.7),('blk','23262b',.55),('gold','c79a3e',.3),('orgp','d9702c',.45),('navy','22344c',.5),('mstd','d8a437',.5),('milk','f2f0ea',.4),('soot','2a2420',.95),('wool','8a3a32',.95),('wool2','3f5a4a',.95),('wool3','44546e',.95),('ember','ff7a20',.9),('cream','e4dfd0',.55),('sand','cbb48a',1.),('grey','9aa0a3',.6),('lred','c22a20',.4),('card2','b5895a',.9),('steel2','aeb3b5',.35),('bulb','ffe2b0',.5)):mt(n_,s(c_),r_,emit=dict(bulb=(9,6.2,3.4),ember=(6,1.6,.25)).get(n_))
# ---- rýchly staviteľ sietí
GM={};GG='kmX';OX=OY=OZ=0.;ROT=0
def T_(p):
    x,y,z=p
    if ROT==1:x,y=-y,x
    elif ROT==-1:x,y=y,-x
    elif ROT==2:x,y=-x,-y
    return (x+OX,y+OY,z+OZ)
def face(ps,m,uv=None,sm=0,rot=0,of=None,nl=None):
    g=GM.setdefault((GG,m),dict(v=[],f=[],u=[],s=[],n=[]));b=len(g['v']);sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1)
    if uv is None:
        a,c,d=[Vector(q) for q in ps[:3]];n=(c-a).cross(d-a)
        k=max(range(3),key=lambda i:abs(n[i]));ax=[i for i in range(3) if i!=k];e=[max(q[i] for q in ps)-min(q[i] for q in ps) for i in ax]
        if e[1]>e[0]:ax=ax[::-1]
        if rot:ax=ax[::-1]
        o=of or (0,0);uv=[(q[ax[0]]/sc[0]+o[0],q[ax[1]]/sc[1]+o[1]) for q in ps]
    g['v']+=[T_(q) for q in ps];g['f'].append(tuple(range(b,b+len(ps))));g['u']+=uv;g['s'].append(sm);g['n']+=nl or [None]*len(ps)
def grid(rows,m,uv=None,close=False,sm=1): # rows: zoznam radov bodov, spoločné vrcholy
    g=GM.setdefault((GG,m),dict(v=[],f=[],u=[],s=[],n=[]));b=len(g['v']);nr,nc=len(rows),len(rows[0]);sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1)
    for r in rows:g['v']+=[T_(q) for q in r];g['n']+=[None]*len(r)
    for i in range(nr-1):
        for j in range(nc if close else nc-1):
            j2=(j+1)%nc;g['f'].append((b+i*nc+j,b+i*nc+j2,b+(i+1)*nc+j2,b+(i+1)*nc+j));g['u']+=[uv(i,j),uv(i,j+1),uv(i+1,j+1),uv(i+1,j)] if uv else [(rows[a][c][0]/sc[0],rows[a][c][1]/sc[1]) for a,c in((i,j),(i,j2),(i+1,j2),(i+1,j))];g['s'].append(sm)
def Bx(a,b,m,c=0.,rot=0): # kváder, c = zrazené hrany
    a,b=[min(p,q) for p,q in zip(a,b)],[max(p,q) for p,q in zip(a,b)];d=[q-p for p,q in zip(a,b)];o=(R.random(),R.random());c=min(c,min(d)*.35)
    e=sorted(range(3),key=lambda i:-d[i])
    def uvf(ps,k):
        sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);ax=[i for i in e if i!=k];ax=ax[::-1] if rot else ax;return [(q[ax[0]]/sc[0]+o[0],q[ax[1]]/sc[1]+o[1]) for q in ps]
    F=[]
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3
        for sg in(0,1):
            P=[]
            for u,v in((0,0),(1,0),(1,1),(0,1)):
                q=[0,0,0];q[k]=b[k] if sg else a[k];q[i]=(b[i]-c) if u else a[i]+c;q[j]=(b[j]-c) if v else a[j]+c;P.append(tuple(q))
            if not sg:P=P[::-1]
            face(P,m,uvf(P,k))
    if c>0:
        for k in range(3):
            i,j=(k+1)%3,(k+2)%3
            for u in(0,1):
                for v in(0,1):
                    def pt(end,w):
                        q=[0,0,0];q[k]=(b[k]-c) if end else a[k]+c;q[i]=b[i] if u else a[i];q[j]=b[j] if v else a[j]
                        if w:q[i]+=(-c if u else c)
                        else:q[j]+=(-c if v else c)
                        return tuple(q)
                    P=[pt(0,0),pt(1,0),pt(1,1),pt(0,1)]
                    if u!=v:P=P[::-1]
                    P=P[::-1];face(P,m,uvf(P,i))
def basis(d):
    d=Vector(d).normalized();a=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))).normalized();return d,a,d.cross(a)
def Cy(a,b,r,m,n=10,r2=None,cap='log' ,sm=1,capm=None):
    a,b=Vector(a),Vector(b);d,u,v=basis(b-a);r2=r if r2 is None else r2;L=(b-a).length;sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);o=(R.random(),R.random());ph=R.random() if n>6 else 0
    ra=[tuple(a+(u*math.cos((k+ph)/n*6.28318)+v*math.sin((k+ph)/n*6.28318))*r) for k in range(n)];rb=[tuple(b+(u*math.cos((k+ph)/n*6.28318)+v*math.sin((k+ph)/n*6.28318))*r2) for k in range(n)]
    per=6.28318*r/sc[1];grid([ra,rb],m,lambda i,j:(o[0]+i*L/sc[0],o[1]+j/n*max(per,.02)),close=True,sm=sm)
    if cap:
        cm=capm or m;q=lambda t:(o[0]+.5+.12*math.cos(t),o[1]+.5+.12*math.sin(t))
        face(ra[::-1],cm,[q(k/n*6.283) for k in range(n)][::-1]);face(rb,cm,[q(k/n*6.283) for k in range(n)])
def Tb(ps,r,m,n=8):
    ps=[Vector(p) for p in ps];rs=r if isinstance(r,(list,tuple)) else [r]*len(ps);rows=[];L=[0]
    for a,b in zip(ps,ps[1:]):L.append(L[-1]+(b-a).length)
    for i,p in enumerate(ps):
        d,u,v=basis(ps[min(i+1,len(ps)-1)]-ps[max(0,i-1)]);rows.append([tuple(p+(u*math.cos(k/n*6.28318)+v*math.sin(k/n*6.28318))*rs[i]) for k in range(n)])
    sc=MAT[m][1];sc=sc if isinstance(sc,tuple) else(1,1);grid(rows,m,lambda i,j:(L[i]/sc[0],j/n*6.283*rs[0]/sc[1]),close=True)
def La(prof,m,c=(0,0,0),n=16): # profil (r,z) zdola hore, vonku
    rows=[[(c[0]+r*math.cos(k/n*6.28318),c[1]+r*math.sin(k/n*6.28318),c[2]+z) for k in range(n)] for r,z in prof];grid(rows,m,lambda i,j:(j/n*2,prof[i][1]+i*.1),close=True)
def Sg(n,p,d,w,h,off=0.): # tabuľa/obrázok: stred p, smer pohľadu d ('n','s','e','w','u'), šírka, výška
    u=AT[n];x,y,z=p;t={'s':((-1,0,0),(0,0,1)),'n':((1,0,0),(0,0,1)),'e':((0,-1,0),(0,0,1)),'w':((0,1,0),(0,0,1)),'u':((1,0,0),(0,1,0))}
    # 's' = líce smeruje k -y ... pozorovateľ stojí na tej strane
    r={'s':(1,0,0),'n':(-1,0,0),'e':(0,1,0),'w':(0,-1,0),'u':(1,0,0)}[d];up=t[d][1];q=lambda a,b:(x+r[0]*a*w/2+up[0]*b*h/2,y+r[1]*a*w/2+up[1]*b*h/2,z+r[2]*a*w/2+up[2]*b*h/2);face([q(-1,-1),q(1,-1),q(1,1),q(-1,1)],'cpsg',[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])])
def Pl(n,p,d,w,h,m='logd',t=.03): # obrázok v ráme
    x,y,z=p;v={'s':(0,-1),'n':(0,1),'e':(1,0),'w':(-1,0)}[d];hx=(w/2+.02) if v[0]==0 else t/2;hy=(w/2+.02) if v[1]==0 else t/2;Bx((x-hx,y-hy,z-h/2-.02),(x+hx,y+hy,z+h/2+.02),m);Sg(n,(x+v[0]*(t/2+.004),y+v[1]*(t/2+.004),z),d,w,h)
SOL=[];FLR=[];RMP=[];LTS=[]
def w2(x0,y0,x1,y1):
    a,b=T_((x0,y0,0)),T_((x1,y1,0));return [round(v,2) for v in(min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1]))]
def sol(x0,y0,x1,y1,h=2.):SOL.append(w2(x0,y0,x1,y1)+[h])
def flr(x0,y0,x1,y1,z):FLR.append(w2(x0,y0,x1,y1)+[round(z+OZ,3)])
def lit(x,y,z,k,g=None):q=T_((x,y,z));LTS.append([g or GG,round(q[0],2),round(q[1],2),round(q[2],2),k])
# ---- terén
def shore(x):return 20.+1.8*math.sin(x*.11+.6)+1.1*math.sin(x*.27+2.)
from mathutils import noise
BLD=[(-10,-25,10,-11),(-28,-18,-16,-8),(17,-25,27,-16),(29,-30,40,-20),(16,12,24,21)]+[(x0,y-3.6,x0+7.6,y+3.6) for x0,ys in((-34.5,(-3,6,14.4)),(26.6,(-12,-3,6))) for y in ys]
def hgt(x,y):
    d=min([math.hypot(max(a-x,0,x-c),max(b-y,0,y-e)) for a,b,c,e in BLD]);k=min(1,d/4);z=.16*noise.noise((x*.11,y*.11,3.))*k+.05*noise.noise((x*.5,y*.5,1.))*k
    e=max(-44-x,x-44,-36-y,0);z+=.030*e*e*(1 if e<9 else 9/e)*(.7+.6*noise.noise((x*.07,y*.07,9.)))
    s_=y-shore(x)
    if s_>-3:
        t=min(1,(s_+3)/9);z=z*(1-min(1,(s_+3)/3))-1.9*t*t*(3-2*t)
        if y>58:z+=min(5,(y-58)*.45)
    return z
GG='kmG';OX=CX;NX,NY=132,112;gx=[-66+i for i in range(NX+1)];gy=[-54+j*1.1 for j in range(NY+1)]
Hg=[[hgt(x,y) for x in gx] for y in gy];grid([[(x,y,Hg[j][i]) for i,x in enumerate(gx)] for j,y in enumerate(gy)],'kgnd',lambda i,j:(gx[j]/2.4,gy[i]/2.4))
def gz(x,y):
    i=min(max((x+66),0),NX-1e-3);j=min(max((y+54)/1.1,0),NY-1e-3);a,b=int(i),int(j);u,v=i-a,j-b;return (Hg[b][a]*(1-u)+Hg[b][a+1]*u)*(1-v)+(Hg[b+1][a]*(1-u)+Hg[b+1][a+1]*u)*v
# maska: R cestička, G piesok, B hrabanka/les
import cv2;MS=2048;ms=np.zeros((MS,MS,3),np.float32);X0,Y0,SZ=-66.,-54.,132.;px=lambda x,y:(int((x-X0)/SZ*MS),int((1-(y-Y0)/SZ)*MS));pw=lambda w:max(1,int(w/SZ*MS))
PATHS=[([(-33,-48),(-32,-36),(-31,-28),(-29.6,-20),(-28.9,-10),(-27,-7.2),(-22,-6.8),(-14,-6),(-6,-6),(0,-8),(0,-11)],2.0),([(0,-8),(0,-2),(0,4)],1.8),([(-14,-6),(-20,-3),(-26.4,-3)],1.5),([(-20,-3),(-22,3),(-26.4,6)],1.4),([(-22,3),(-22.5,11),(-26.4,14.4)],1.4),([(0,-8),(10,-9),(20,-12),(22,-15.6)],1.6),([(20,-12),(24,-12),(26.4,-12)],1.4),([(24,-12),(23,-5),(26,-3)],1.4),([(23,-5),(22.5,3),(26,6)],1.4),([(22,-14),(26,-18.4),(28.9,-25)],1.4),([(0,4),(4,12),(6,17.5)],1.7),([(4,12),(14,11),(20,11.6)],1.4),([(-22.5,11),(-12,14),(4,12)],1.3),([(-24.5,-3),(-25,-7),(-36,-8),(-40,-8)],1.2),([(-22.5,10.2),(-30,10.2),(-36,10.2),(-38.4,13)],1.2)]
for p,w in PATHS:
    q=[]
    for (a,b),(c,d) in zip(p,p[1:]):
        for t in np.linspace(0,1,12):q.append((a+(c-a)*t+.35*math.sin((a+c)*.7+t*5),b+(d-b)*t+.35*math.cos((b+d)*.6+t*4)))
    cv2.polylines(ms,[np.array([px(*v) for v in q],np.int32)],False,(1,0,0),pw(w),cv2.LINE_AA)
cv2.circle(ms,px(0,4),pw(5.6),(1,0,0),-1);cv2.rectangle(ms,px(-41,-22),px(-24.5,-35),(1,0,0),-1);cv2.rectangle(ms,px(-20.5,15.4),px(-11.5,-.4),(0,1,0),-1);cv2.rectangle(ms,px(-42.5,9),px(-37.5,-10),(.55,0,0),-1);cv2.rectangle(ms,px(10.5,9.4),px(17.6,2.4),(.0,0,1),-1)
YY,XX=np.mgrid[0:MS,0:MS];wx_=X0+XX/MS*SZ;wy_=Y0+(1-YY/MS)*SZ;sd=wy_-(20.+1.8*np.sin(wx_*.11+.6)+1.1*np.sin(wx_*.27+2.));ms=cv2.GaussianBlur(ms,(0,0),pw(.28))
ms[...,1]=np.maximum(ms[...,1],np.clip((sd+3.2)/1.6,0,1)*np.clip((56-wy_)/2,0,1));ms[...,2]=np.maximum(ms[...,2],np.clip((wy_-55)/2,0,1));e=np.maximum.reduce([-40-wx_,wx_-40,-33-wy_]);ms[...,2]=np.maximum(ms[...,2],np.clip((e+3)/5,0,1));Image_=__import__('PIL.Image',fromlist=['x']);Image_.fromarray((np.clip(ms,0,1)*255).astype(np.uint8)).resize((1024,1024)).save('web/a/cpmask.png');Image_.open('web/a/cpmask.png').save('rt/cpmask.png')
# Cycles materiál zeme podľa masky
def gmat():
    m=MAT['kgnd'][0];t=m.node_tree;b=t.nodes['Principled BSDF'];x0=[n for n in t.nodes if n.type=='TEX_IMAGE'][0];gm=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs[1].default_value=((-(CX+X0))/SZ,-Y0/SZ,0);mp.inputs[3].default_value=(1/SZ,1/SZ,1);t.links.new(gm.outputs[0],mp.inputs[0]);k=t.nodes.new('ShaderNodeTexImage');k.image=img('cpmask.png','Non-Color');t.links.new(mp.outputs[0],k.inputs[0]);sp=t.nodes.new('ShaderNodeSeparateColor');t.links.new(k.outputs[0],sp.inputs[0]);d=t.nodes.new('ShaderNodeTexImage');d.image=img('dirt.jpg','sRGB');cur=x0.outputs[0]
    for ch,src_ in((0,d.outputs[0]),(2,d.outputs[0]),(1,None)):
        mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(sp.outputs[ch],mx.inputs[0]);t.links.new(cur,mx.inputs[6])
        if src_:t.links.new(src_,mx.inputs[7])
        else:mx.inputs[7].default_value=(*s('cbb48a'),1)
        cur=mx.outputs[2]
    t.links.new(cur,b.inputs['Base Color'])
gmat()
exec(open('camp_b.py').read())
