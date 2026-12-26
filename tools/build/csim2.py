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

E0=np.zeros((1,7),np.float32);E0[0,2]=E0[0,5]=-9
def st(dt=1/30,sub=24,fr=.8):L.step(F(dt),sub,1,A(E0),A(E0),A(box),T,F(fr),F(.026))
g2=g.copy();g2[:,2]=.45
L.init(U,W,A(g2))
for i in range(120):st()
L.get(out.ctypes.data_as(fp));clean=out.copy()
z=np.load('duvet.npz');last=z['f'][-1].astype(np.float32)
L.init(U,W,A(g2)) # kľudové dĺžky
for j in range(U*W):L.pin(j,F(last[j,0]),F(last[j,1]),F(last[j,2]))
st();L.unpin()
frames=[last.copy()];TT=[0.]
p0=last[:2*U].copy();hz0=anim.hemz(0)
n=int(5.2*30)
for i in range(1,n+1):
    t=i/30;L.unpin();e=anim.bed_e(t);z_=anim.hemz(t)
    if t<3.55:
        for j in range(2*U):
            tg=clean[j];q=p0[j]*(1-e)+tg*e;near=np.exp(-((p0[j,0]+1.12)/.5)**2);lift=z_-(p0[j,2]*(1-e)*0+hz0*(1-e)+(anim.BZ+.03-.03)*e) if 1 else 0
            q=q.copy();q[2]=max(q[2],.02)+max(0,z_-(.03*(1-e)+anim.BZ*e))*(.45+.55*near);L.pin(j,F(q[0]),F(q[1]),F(q[2]))
        st()
    else:
        L.get(out.ctypes.data_as(fp));k=min(1,(t-3.55)/1.4);a=.02+.25*k**3
        w=np.clip(k*2.2-np.linspace(0,1.2,W).repeat(U),0,1)
        q=out+(clean-out)*(a*w+(1 if k>=1 else 0)*0)[:,None]
        for j in np.nonzero(w>.02)[0]:L.pin(int(j),F(q[j,0]),F(q[j,1]),F(q[j,2]))
        st()
    if i%3==0:L.get(out.ctypes.data_as(fp));frames.append(out.copy());TT.append(t)
print('err to clean',np.abs(frames[-1]-clean).max())
frames.append(clean.copy());TT.append(5.5)
fr=np.array(frames);print(fr.shape,fr.min((0,1)),fr.max((0,1)));np.savez('duvet2.npz',f=fr,U=U,W=W,t=np.array(TT))
