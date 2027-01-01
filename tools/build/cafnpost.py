# lm5_cafn.npz -> lm_shok.jpg, lm5_prox.npz -> lm_shof.jpg (riadok = jedlo, x = zatienenie)
import sys;A=sys.argv[1:];DG=float(A[0]);sys.argv=['x']
s=open('ulpost.py').read();exec(s[:s.index("F=[fbm")])
import json
G='/home/claude/repo/game/a/'
def save(a,f,q):Image.fromarray(np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8)).save(f,quality=q,subsampling=0);print(f,os.path.getsize(f)//1024)
if os.path.exists('lm5_cafn.npz'):
    z=np.load('lm5_cafn.npz')['a'];m=z[...,3]>0;a=np.maximum(z[...,:3],0)**.80*DG
    print('cafn',round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3));a=np.clip(a,0,6);a=dil(a,m,8).astype(np.float32);a=den(a);a=dil(a.astype(np.float32),m,8);save(a,G+'lm_shok.jpg',88)
ML=json.load(open('cafn_m.json'))['meals'];z=np.load('lm5_prox.npz')['a'];N=z.shape[0];c=N//16;O=np.zeros((8*64,128,3),np.float32);u=((np.arange(128)+.5)/128)[:,None];Ls=[]
for i in range(len(ML)):
    x,y=i%16,i//16;q=z[N-(y+1)*c:N-y*c,x*c:(x+1)*c,:3][1:-1,1:-1].reshape(-1,3);L=np.maximum(q.mean(0),0)**.80*DG*(1.06 if ML[i][0][1]=='f' else .86);Ls.append(L);w=np.array([1.+0,1.,1.]);e=np.array([.94,1.,1.08]);O[i*8:i*8+8]=L*u**e
print('jedlo',np.percentile(np.array(Ls)[:,1],[0,50,100]).round(2));save(O,G+'lm_shof.jpg',96)
