import sys;A=sys.argv[1:];DG=float(A[0]);sys.argv=['x']
s=open('ulpost.py').read();exec(s[:s.index("F=[fbm")])
G='/home/claude/repo/game/a/'
z=np.load('lm5_hosn.npz')['a'];m=z[...,3]>0;a=np.maximum(z[...,:3],0)**.80*DG
print('hosn',round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3));a=np.clip(a,0,6);a=dil(a,m,8).astype(np.float32);a=den(a);a=dil(a.astype(np.float32),m,8)
im=Image.fromarray(np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8)).resize((3072,3072),Image.LANCZOS);im.save(G+'lm_i1H.jpg',quality=88,subsampling=0);print(os.path.getsize(G+'lm_i1H.jpg')//1024)
