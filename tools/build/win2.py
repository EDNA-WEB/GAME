import bpy,sys;sys.path.insert(0,'.')
import anim,mocap,numpy as np
# okná státia: nohy na mieste, bez otáčania, ruky niečo robia
for n in sys.argv[2:]:
    L=float(sys.argv[1]);G,P=mocap.load(n);N=len(P['Hips']);w=int(L*30);h=P['LeftUpLeg']-P['RightUpLeg'];hd=np.unwrap(np.arctan2(h[:,1],h[:,0]));ll=np.linalg.norm(P['LeftLeg'][0]-P['LeftUpLeg'][0])*2;o=[]
    for a in range(0,N-w-8,10):
        s=slice(a,a+w);ft=max(np.ptp(P[q][s,:2],axis=0).max() for q in('LeftFoot','RightFoot'))/ll;ar=sum(np.linalg.norm(np.diff((P[q]-P['Hips'])[s],axis=0),axis=1).sum() for q in('LeftHand','RightHand'))/ll/L
        hy=np.ptp(P['Head'][s]-P['Hips'][s],axis=0).max()/ll;dz=np.ptp(P['Hips'][s,2])/ll;o.append((ft*2+np.ptp(hd[s])+dz-ar*.6,round(a/30,1),round(ft,2),round(float(np.ptp(hd[s])),2),round(float(dz),2),'ruky %.2f hlava %.2f'%(ar,hy)))
    o.sort();r=[]
    for q in o:
        if all(abs(q[1]-z[1])>=L*.8 for z in r):r.append(q)
        if len(r)>=5:break
    print(n,'%.0fs'%(N/30),*[z[1:] for z in r],sep='\n   ')
