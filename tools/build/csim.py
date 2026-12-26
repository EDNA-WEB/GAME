import bpy,sys,math,ctypes,numpy as np;sys.path.insert(0,'.')
bpy.ops.wm.open_mainfile(filepath='char.blend')
import anim;from mathutils import Vector;anim.init()
L=ctypes.CDLL('./cloth.so');fp=ctypes.POINTER(ctypes.c_float);A=lambda a:np.ascontiguousarray(a,np.float32).ctypes.data_as(fp)
BZ,BX=anim.BZ,anim.BX
def caps(p):
    O=anim.solve(p,{});R=anim.REST;tail=lambda b:O[b][0]+O[b][1]@(R[b][1]-R[b][0]);c=[]
    def add(a,b,r):c.append([*a,*b,r])
    X=lambda b,v:O[b][0]+O[b][1]@Vector(v)
    for sx in -.07,.07:
        add(X('hips',(sx*.9,-.03,.0)),X('spine03',(sx,-.02,0)),.088);add(X('spine03',(sx,-.02,0)),X('spine01',(sx,-.03,.08)),.085)
    add(O['neck01'][0],O['head'][0],.055);add(X('head',(0,-.01,.05)),X('head',(0,-.01,.08)),.09)
    for s in '.L','.R':
        add(O['thigh'+s][0],O['shin'+s][0],.072);add(O['shin'+s][0],O['foot'+s][0],.055);add(O['foot'+s][0],tail('toes'+s),.036)
        add(O['upperarm'+s][0],O['forearm'+s][0],.045);add(O['forearm'+s][0],O['hand'+s][0],.038);add(O['hand'+s][0],O['finger3-2'+s][0],.03)
    return np.array(c,np.float32),O
U,W=46,52;wx,wy=1.16,1.40;x0=-2.04;ytop=1.115
g=np.array([[x0+wx*i/(U-1),ytop-wy*j/(W-1),.80] for j in range(W) for i in range(U)],np.float32)
L.init(U,W,A(g));box=np.array([-2.07,-1.19,-.23,0,BZ-.005],np.float32);T=ctypes.c_float(.016)
F=ctypes.c_float;out=np.zeros((U*W,3),np.float32);frames=[];TT=[]
c0,_=caps(anim.sleep(0))
flat=c0.copy()
def st(a,b,dt=1/30,sub=24,fr=.8):
    L.step(F(dt),sub,len(a),A(a),A(b),A(box),T,F(fr),F(.026))
def drop():
    for i in range(130):st(c0,c0,fr=.8)
drop()
L.get(out.ctypes.data_as(fp));tuck=[(j,*map(float,out[j])) for j in range(U*(W-2),U*W) if out[j][0]<-1.35]
def tk():
    for j,x,y,z in tuck:L.pin(j,F(x),F(y),F(z))
tk();fl={};cor=None;pins={};prev=c0;rel=False
END=15.2;n=int(END*30)
for i in range(n+1):
    t=i/30;p=anim.wake(min(t,anim.wake.end));c,O=caps(p)
    if i%(3 if 8.4<t<11.6 else 6)==0:L.get(out.ctypes.data_as(fp));frames.append(out.copy());TT.append(t)
    if 8.5<=t<10.0:
        if not pins:
            L.get(out.ctypes.data_as(fp))
            for s in '.L','.R':
                h=np.array(O['finger3-1'+s][0]);d=np.linalg.norm(out-h,axis=1);
                k=np.argsort(d)[:14];pins[s]=[(j,O['hand'+s][1].inverted()@(Vector(out[j].tolist())-O['hand'+s][0])*.9) for j in k];print(s,d[k[0]],d[k[-1]])
        if t<9.3:
            for s,l in pins.items():
                for j,v in l:
                    q=O['hand'+s][0]+O['hand'+s][1]@v;fl[j]=np.array(q);L.pin(int(j),F(q.x),F(q.y),F(q.z))
            if t>=8.75:
                if cor is None:
                    L.get(out.ctypes.data_as(fp));cor={jj*U+ii:out[jj*U+ii].copy() for jj in range(5) for ii in range(U-7,U)}
                    cor={k:v for k,v in cor.items() if k not in fl}
        else:
            k=min(1,(t-9.3)/.6);e=k*k*(3-2*k)
            for j,p0 in fl.items():
                r=j%U/(U-1);tg=np.array([-2.0+.42*r,-.02+.10*(j//U)*wy/(W-1),BZ+.10+.02*(j%3)]);q=p0*(1-e)+tg*e+np.array([0,0,.10*math.sin(math.pi*k)]);L.pin(int(j),F(q[0]),F(q[1]),F(q[2]))
        if cor:
            k=min(1,(t-8.75)/1.1);e=k*k*(3-2*k)
            for j,p0 in cor.items():
                r=(U-1-j%U)/(U-1);tg=np.array([-1.50-.5*r,-.06-.6*(j//U)*wy/(W-1),BZ+.13]);q=p0*(1-e)+tg*e+np.array([.06,0,.34])*math.sin(math.pi*k);L.pin(int(j),F(q[0]),F(q[1]),F(q[2]))
    elif pins and not rel:L.unpin();tk();rel=True
    cc=c;pp=prev
    if pins and t<10.1: # ignore hands & arms while gripping
        cc=c.copy();pp=prev.copy();
        for k in(9,10,11,15,16,17):
            pass
        idx=[m for m in range(len(c)) if m in(9,10,11,15,16,17)]
        cc[idx,6]=0;pp[idx,6]=0;cc[idx,2]=cc[idx,5]=pp[idx,2]=pp[idx,5]=-5
    if 6.2<t<8.4 and not pins:
        cc=c.copy();pp=prev.copy()
        for m in(15,16,17):cc[m,6]=pp[m,6]=0;cc[m,2]=cc[m,5]=pp[m,2]=pp[m,5]=-5
    st(pp,cc);prev=c
fr=np.array(frames);print(fr.shape,fr.min((0,1)),fr.max((0,1)),np.isnan(fr).any())
np.savez('duvet.npz',f=fr,U=U,W=W,t=np.array(TT))
