# lm5_ke_{day,night}.npz -> game/a/lm_kelk(.jpg|_n.jpg); sonda -> probek.json
import sys;A=sys.argv[1:];DG=float(A[0]);NG=float(A[1]);sys.argv=['x']
s=open('ulpost.py').read();exec(s[:s.index("F=[fbm")])
G='/home/claude/repo/game/a/'
for md in('day','night'):
    if not os.path.exists(f'lm5_ke_{md}.npz'):continue
    z=np.load(f'lm5_ke_{md}.npz')['a'];m=z[...,3]>0;a=z[...,:3]
    if md=='night':a=np.repeat((a*np.array([1.,1/.74,1/.47],np.float32)).mean(-1,keepdims=True),3,-1)*NG
    else:a=np.maximum(a,0)**.78*DG
    print(md,round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3));a=np.clip(a,0,6);a=dil(a,m,8).astype(np.float32);a=den(a);a=dil(a.astype(np.float32),m,8);f=G+'lm_kelk'+('_n' if md=='night' else '')+'.jpg'
    Image.fromarray(np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8)).save(f,quality=91,subsampling=0);print(f,os.path.getsize(f)//1024)
for n in('lm_liv.jpg','lm_liv_n.jpg','lm_shell.jpg','lm_furn.jpg','lm_shell_n.jpg','lm_furn_n.jpg'):
    o=np.asarray(Image.open(G+n).convert('RGB')).astype(float)/255;o=o*o*6;print(n,np.percentile(o[o.sum(2)>.01],[5,50,95,99.5]).round(3))
