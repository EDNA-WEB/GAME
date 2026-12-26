exec(open('rtex.py').read().split("# floor: oak planks")[0])
# obklad 4x4 dlaždice (0.8 m) a dlažba
def tiles(n,N,k,c,g,var,seed,rough=.0):
    r=np.random.default_rng(seed);t=N//k;col=np.zeros((N,N,3),np.float32);h=np.zeros((N,N),np.float32)
    y,x=np.mgrid[0:N,0:N];fx,fy=x%t,y%t;e=np.minimum(np.minimum(fx,t-1-fx),np.minimum(fy,t-1-fy));m=np.clip((e-2.5)/2,0,1);v=r.uniform(-1,1,(k,k))[y//t%k,x//t%k]
    f=fbm(N,N,7,7,4,seed);col[:]=np.array(c);col*=(1+var*v+.05*(f-.5))[...,None];col=col*m[...,None]+np.array(g)*(1-m[...,None]);h=np.clip(e/6,0,1)*3+fbm(N,N,20,20,2,seed+1)*.4
    save(n+'.jpg',col,88);save(n+'_n.jpg',nm(h,1.1),86)
tiles('tile',1024,4,(214,226,224),(176,180,178),.025,5);tiles('tilef',1024,4,(92,104,110),(66,72,76),.07,6)
h=fbm(512,512,150,150,2,71)*3+fbm(512,512,14,14,3,72)*4;save('carpet.jpg',np.array([158,150,138])*(.8+.4*fbm(512,512,120,120,2,73)[...,None]),86);save('carpet_n.jpg',nm(h,1.2),84)
