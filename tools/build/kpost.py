import sys;K=float(sys.argv[1]);sys.argv=['x']
s=open('ulpost.py').read();exec(s[:s.index("F=[fbm")])
z=np.load('lm5_kom.npz')['a'];m=z[...,3]>0;a=z[...,:3];print(round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3));a=np.clip(a*K,0,6);a=dil(a,m,8).astype(np.float32);a=den(a);a=dil(a.astype(np.float32),m,8)
Image.fromarray(np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8)).save('/home/claude/repo/game/a/lm_cupn.jpg',quality=92,subsampling=0);print(os.path.getsize('/home/claude/repo/game/a/lm_cupn.jpg')//1024)
o=np.asarray(Image.open('/home/claude/repo/game/a/lm_c1A.jpg')).astype(float)/255;o=o*o*6;print('stara',np.percentile(o[o.sum(2)>.01],[5,50,95,99.5]).round(3))
