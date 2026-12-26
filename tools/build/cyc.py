import bpy,sys;sys.path.insert(0,'.')
import anim,mocap,numpy as np,math
from scipy.ndimage import gaussian_filter1d as gf
def cycs(n,run=False,k=6):
    G,P=mocap.load(n);h=P['LeftUpLeg']-P['RightUpLeg'];f=np.stack([h[:,1],-h[:,0]],1);f/=np.linalg.norm(f,axis=1)[:,None]
    x=gf(((P['LeftFoot']-P['Hips'])[:,:2]*f).sum(1),1.);H=P['Hips'];hd=np.unwrap(np.arctan2(f[:,0],-f[:,1]));w=5 if run else 9
    pk=[i for i in range(2,len(x)-2) if x[i]==x[max(0,i-w):i+w+1].max() and x[i]>x.max()*.4];o=[]
    ll=np.linalg.norm(P['LeftLeg'][0]-P['LeftUpLeg'][0])+np.linalg.norm(P['LeftFoot'][0]-P['LeftLeg'][0]);sc=.60/ll
    for a,b in zip(pk,pk[1:]):
        T=(b-a)/30;d=np.linalg.norm((H[b]-H[a])[:2])*sc;path=np.linalg.norm(np.diff(H[a:b+1,:2],axis=0),axis=1).sum()*sc
        if .4<T<2 and d>.15:o.append((abs(hd[b]-hd[a])*2+abs(path-d)+np.linalg.norm(P['LeftHand'][a]-H[a]-P['LeftHand'][b]+H[b])*sc*.5,round(a/30,3),round(b/30,3),round(T,2),round(d,2),round(d/T,2)))
    return sorted(o)[:k]
if __name__=='__main__':
    for n in sys.argv[1:]:
        try:print(n,[tuple(round(v,2) for v in q) for q in cycs(n,n in('16_35','16_45','09_01','09_02','09_03','35_18','16_46','16_36','35_17'))[:3]])
        except Exception as e:print(n,repr(e)[:90])
