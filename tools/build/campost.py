import sys;_a=sys.argv[1:];sys.argv=['x'];exec(open('postc.py').read())
F=dict(kmG=1.,kmX=1.05,kmL=1.9,kmS=1.7,kmW=1.8,kmE=1.8,ptG=1.,ptX=.92,ptA=1.75,ptB=1.75,ptC=1.8)
for n in _a:
    nm,mode=n.split(':');z=np.load(f'lm5_{nm}_{mode}.npz')['a'];a=z[...,:3]*(F[nm] if mode=='day' else 1.9 if nm in('kmG','kmX','ptG','ptX') else 1.35);m=(z[...,3]>0)&(a.max(-1)>(.0016 if mode=='day' else .0004));a=np.where(m[...,None],a,0)
    if mode=='day' and nm in('kmX','ptX'):a=1.12*a**.72
    if mode=='day' and nm in('kmG','ptG'):a=1.05*a**.88
    if mode=='day' and nm in('kmL','kmS','kmW','kmE','ptA','ptB','ptC'):a=a**.85
    if mode=='night' and nm in('kmG','kmX','ptG','ptX'):a=a**.86
    print(n,np.percentile(a[m],[5,50,95,99.5]).round(3))
    a=np.clip(a,0,6).astype(np.float32);al=z[...,3]>0;_,lab=cv2.connectedComponents(al.astype(np.uint8),connectivity=4);dt=cv2.distanceTransform(al.astype(np.uint8),cv2.DIST_L2,3);mx=np.zeros(lab.max()+1,np.float32);np.maximum.at(mx,lab.ravel(),dt.ravel())
    num=np.zeros_like(a);den_=np.zeros(a.shape[:2],np.float32) # vyhladenie len v rámci jednej plochy
    for dy in range(-4,5):
        for dx in range(-4,5):
            w=np.exp(-(dx*dx+dy*dy)/9.);k=(np.roll(lab,(dy,dx),(0,1))==lab)&np.roll(m,(dy,dx),(0,1))&al;num+=np.roll(a,(dy,dx),(0,1))*(k*w)[...,None];den_+=k*w
    lb=num/np.maximum(den_,1e-6)[...,None];big=den(dil(np.where(den_[...,None]>0,np.where(m[...,None],a,lb),0),al&(den_>0),8));k=np.clip((dt-1.5)/3,0,1)*(mx[lab]>7);a=lb*(1-k[...,None])+big*k[...,None];a=dil(a.astype(np.float32),al&(den_>0),6);e=np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8);f=f'web/a/lm_{nm}{"x" if mode=="night" else ""}.jpg';Image.fromarray(e).save(f,quality=91,subsampling=0);print(f,os.path.getsize(f))
