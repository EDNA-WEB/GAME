import sys;_a=sys.argv[1:];sys.argv=['x'];exec(open('postc.py').read())
F=dict(kmG=1.,kmX=1.05,kmL=1.9,kmS=1.7,kmW=1.8,kmE=1.8,ptG=1.,ptX=.92,ptA=1.75,ptB=1.75,ptC=1.8,ceA=1.8,ceB=1.8,ceX=1.,ceG=1.,mkA=1.22,mkP=1.28,mkS=1.6,cfA=1.5,cfF=1.6,chA=1.08,chF=1.22,muA=2.0,muF=1.5,i1A=1.12,i1F=1.12,i2A=1.9,i2F=1.8,i3A=1.3,i3F=1.3,i4A=1.12,i4F=1.15,thA=1.35,thF=1.35,thU=1.5,thC=1.7,liv=1.)
for n in _a:
    nm,mode=n.split(':');z=np.load(f'lm5_{nm}_{mode}.npz')['a'];a=z[...,:3]*(F[nm] if mode=='day' else 1.9 if nm in('kmG','kmX','ptG','ptX') else dict(ceA=2.2,ceB=2.0,ceX=1.3,ceG=1.3).get(nm,1.35));m=(z[...,3]>0)&(a.max(-1)>(1e-5));a=np.where(m[...,None],a,0)
    if mode=='night':a=np.repeat((a*np.array([1.,1/.74,1/.47],np.float32)).mean(-1,keepdims=True),3,-1)*float(os.environ.get('NG','1'))/1.35
    else:a=a**.80*float(os.environ.get('DG','1.3'))
    if mode=='day' and nm in('kmX','ptX'):a=1.12*a**.72
    if mode=='day' and nm in('kmG','ptG'):a=1.05*a**.88
    if mode=='day' and nm in('kmL','kmS','kmW','kmE','ceA','ptA','ptB','ptC'):a=a**.85
    if mode=='night' and nm in('kmG','kmX','ptG','ptX','ceA','ceB','ceX','ceG'):a=a**.86
    print(n,np.percentile(a[m],[5,50,95,99.5]).round(3))
    LK=cv2.imread(f'lvmask{a.shape[0]}.png',0)>0;a[LK]=(1.5,1.22,.86) if mode=='day' else (.10,)*3;m=m|LK
    a=np.clip(a,0,6).astype(np.float32);al=z[...,3]>0;_,lab=cv2.connectedComponents(al.astype(np.uint8),connectivity=4);dt=cv2.distanceTransform(al.astype(np.uint8),cv2.DIST_L2,3);mx=np.zeros(lab.max()+1,np.float32);np.maximum.at(mx,lab.ravel(),dt.ravel())
    num=np.zeros_like(a);den_=np.zeros(a.shape[:2],np.float32) # vyhladenie len v rámci jednej plochy
    for dy in range(-4,5):
        for dx in range(-4,5):
            w=np.exp(-(dx*dx+dy*dy)/9.);k=(np.roll(lab,(dy,dx),(0,1))==lab)&np.roll(m,(dy,dx),(0,1))&al;num+=np.roll(a,(dy,dx),(0,1))*(k*w)[...,None];den_+=k*w
    lb=num/np.maximum(den_,1e-6)[...,None];big=den(dil(np.where(den_[...,None]>0,np.where(m[...,None],a,lb),0),al&(den_>0),8));k=np.clip((dt-1.5)/3,0,1)*(mx[lab]>7);a=lb*(1-k[...,None])+big*k[...,None];a=dil(a.astype(np.float32),al&(den_>0),6);e=np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8);f=f'web/a/lm_{nm}{"_n" if mode=="night" else ""}.jpg';Image.fromarray(e).save(f,quality=91,subsampling=0);print(f,os.path.getsize(f))
