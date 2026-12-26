# spoločná hlavička interiérov: exec s premennými PN (atlas), PX (x svetového posunu), PH (výška), OUT
import sys,math
_c=open('/home/claude/g/pol.py').read();_c=_c[:_c.index("exec(open('pol_b.py')")].replace('"ptsg.json"',f'"{PN}.json"').replace('"CX=-620."',f'"CX={PX}."').replace("mt('ptsg',tex='ptsg.jpg'",f"mt('{PN}',tex='{PN}.jpg'").replace("],'ptsg',[",f"],'{PN}',[").replace('H=3.0;fz=.45',f'H={PH};fz=0.');exec(_c)
OX=CX
def hs(n):return n in MAT
if not hs('brick'):mt('brick',tex='brick.jpg',nrm='brick_n.jpg',r=.9,scale=(2.4,2.4))
mt('glw',tex=PN+'.jpg',r=.3)
def cols(L):
    for n_,c_,r_ in L:
        if not hs(n_):mt(n_,s(c_),r_)
SEAT=[];FLR2=[]
def seat(x,y,yaw,k='c',z=0):SEAT.append([round(x,2),round(y,2),yaw,k,z])
def uvr(n,a,b):u=AT[n];return (u[0]+(u[2]-u[0])*a,u[1]+(u[3]-u[1])*b)
def poly(n,P,Q,m='glw'):face(P,m,[uvr(n,*q) for q in Q])
def arch(n,p,d,w,h,m='glw',fm='ston',fr_=.09): # lomený oblúk: p=stred spodnej hrany
    r={'s':(1,0),'n':(-1,0),'e':(0,1),'w':(0,-1)}[d];hs_=h*.66;K=[(-1,0),(1,0),(1,hs_/h)];n_=9;Rr=w*.92
    for i in range(1,n_+1):t=i/n_;K.append((1-t,hs_/h+(1-hs_/h)*math.sin(t*math.pi/2)**.85))
    for i in range(n_-1,-1,-1):t=i/n_;K.append((-(1-t),hs_/h+(1-hs_/h)*math.sin(t*math.pi/2)**.85))
    f=lambda a,z,o=0:(p[0]+r[0]*a*w/2-r[1]*0+(o*{'e':1,'w':-1}.get(d,0)),p[1]+r[1]*a*w/2+(o*{'n':1,'s':-1}.get(d,0)),p[2]+z*h)
    poly(n,[f(a,z,.02) for a,z in K],[((a+1)/2,z) for a,z in K],m)
    L=[f(a,z,.03) for a,z in K];Tb(L+[L[0],L[1]],fr_*.5,fm,6);Bx(tuple(min(q) for q in zip(f(-1.18,-.02,0),f(1.18,.012,.16))),tuple(max(q) for q in zip(f(-1.18,-.02,0),f(1.18,.012,.16))),fm)
    for z in(.25,.5):Tb([f(-1,z,.03),f(1,z,.03)],.012,'blk',5)
    Tb([f(0,0,.03),f(0,.97,.03)],.014,'blk',5)
def disk(n,c,d,r,m='glw',k=40):
    q={'s':(1,0),'n':(-1,0)}.get(d);P=[];Q=[]
    for i in range(k):
        a=i/k*6.28318;P.append((c[0]+q[0]*r*math.cos(a),c[1],c[2]+r*math.sin(a)) if q else (c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]));Q.append((.5+.5*math.cos(a),.5+.5*math.sin(a)))
    poly(n,P,Q,m)
def candle(x,y,z,h=.14,m='wax'):La([(0,0),(.018,0),(.018,h),(.012,h+.004),(0,h-.004)],m,(x,y,z),8);La([(0,0),(.007,.012),(.005,.028),(0,.042)],'bulb',(x,y,z+h+.004),6)
def finish(OUT,GR,dyn=()):
    g=dict(globals());_e=open('/home/claude/g/camp_e.py').read();_z=_e[_e.index("S.collection.objects;OBJ={}"):];_z=_z[:_z.index("import sys\nif 'nolm'")];exec(_z,g)
    if 'nolm' not in sys.argv:
        for n,m in GR:g['lm'](n,m)
    json.dump(dict(sol=[[round(v,2) for v in q] for q in SOL],lt=LTS,at=AT,seat=SEAT),open(f'/home/claude/g/{OUT}.json','w'));print('sol',len(SOL),'lt',len(LTS),'seat',len(SEAT));bpy.ops.wm.save_as_mainfile(filepath=f'/home/claude/g/{OUT}.blend');print('OK')
