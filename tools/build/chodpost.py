# lm5_{chod,chou}.npz -> game/a/lm_{shod,shou}.jpg
import sys;A=sys.argv[1:];DG=float(A[0]);sys.argv=['x']
s=open('ulpost.py').read();exec(s[:s.index("F=[fbm")])
G='/home/claude/repo/game/a/'
for n,t in(('chod','shod'),('chou','shou')):
    if not os.path.exists(f'lm5_{n}.npz'):continue
    z=np.load(f'lm5_{n}.npz')['a'];m=z[...,3]>0;a=np.maximum(z[...,:3],0)**.80*DG
    print(n,round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3));a=np.clip(a,0,6);a=dil(a,m,8).astype(np.float32);a=den(a);a=dil(a.astype(np.float32),m,8);f=G+f'lm_{t}.jpg'
    Image.fromarray(np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8)).save(f,quality=88,subsampling=0);print(f,os.path.getsize(f)//1024)
