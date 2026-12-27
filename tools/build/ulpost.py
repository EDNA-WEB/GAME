# odšumenie svetelnej mapy ulice + ošúchanie a špina podľa polohy
import numpy as np,json,os,subprocess,sys,cv2
from PIL import Image
_a=sys.argv[1:];sys.argv=['x','none'];src=open('post.py').read();exec(src[src.index('import pyoidn'):src.index("for n,sz in")])
u=open('utex.py').read();exec(u[u.index('def fbm'):u.index('def bl(')])
def den(a):
    with open('/tmp/i.pfm','wb') as h:h.write(b'PF\n%d %d\n-1.0\n'%(a.shape[1],a.shape[0]));h.write(a[::-1].astype('<f4').tobytes())
    q=subprocess.run([OI+'/bin/oidnDenoise','-f','RTLightmap','--hdr','/tmp/i.pfm','-o','/tmp/o.pfm'],env={**os.environ,'LD_LIBRARY_PATH':OI+'/lib'},capture_output=True);assert q.returncode==0,q.stderr[-300:]
    b=open('/tmp/o.pfm','rb').read();return np.frombuffer(b[-a.size*4:],'<f4').reshape(a.shape)[::-1].copy()
F=[fbm(512,6,4,200+i) for i in range(5)]
def nz(i,a,b): # hladký šum, súradnice v dlaždiciach
    return cv2.remap(F[i],((a%1)*511).astype(np.float32),((b%1)*511).astype(np.float32),cv2.INTER_LINEAR)
def spina(N):
    P=np.load('lm5_ulica_pos.npz')['a'];Nn=np.load('lm5_ulica_nor.npz')['a'][...,:3]*2-1
    if P.shape[0]!=N:P=cv2.resize(P,(N,N),interpolation=cv2.INTER_NEAREST);Nn=cv2.resize(Nn,(N,N),interpolation=cv2.INTER_NEAREST)
    x,y,z=P[...,0],P[...,1],P[...,2]+2.67;nzv=np.abs(Nn[...,2]);gr=(Nn[...,2]>.8)&(z<.2);wl=(nzv<.45);W=np.zeros((N,N),np.float32)
    # zem
    g=.16*np.clip((nz(0,x/7,y/7)-.42)*3,0,1)+.14*np.clip((nz(1,x/2.3,y/2.3)-.55)*4,0,1);W=np.where(gr,g,W)
    rd=gr&(z<-.05)&(x>10.5)&(x<16.1);t=np.zeros_like(x)
    for c,w,k in((11.95,.55,.16),(14.65,.55,.16)):t+=k*np.exp(-((x-c)/w)**2)*(.6+.8*nz(2,x/3,y/11))
    for c in(11.15,12.75,13.85,15.45):t-=.07*np.exp(-((x-c)/.22)**2)
    ed=np.minimum(np.abs(x-10.55),np.abs(x-16.05));t+=.30*np.exp(-ed/.22)*(.5+nz(3,x/2,y/4));oil=np.clip((nz(4,x/1.7,y/3.1)-.66)*9,0,1)*.30*np.exp(-((x-11.95)/1.)**2);W=np.where(rd,W+t+oil,W)
    sw=gr&(z>0)&(((x>8.95)&(x<10.6))|((x>16)&(x<17.8)));W=np.where(sw,W+.22*np.exp(-np.minimum(np.abs(x-9.0),np.abs(x-17.7))/.10)*(.4+1.2*nz(3,x,y/3)),W)
    # steny: spodná špina, stekance
    h=np.where(np.abs(Nn[...,0])>np.abs(Nn[...,1]),y,x);big=wl&(((x>17.9)|(x<8.0)))
    s_=np.clip((nz(1,h/1.6,z/14)-.50)*4.5,0,1)*np.clip((z-.8)/1.6,0,1)*.26;b=.34*np.exp(-np.clip(z,0,9)/.34)*(.45+1.1*nz(2,h/1.3,z/2));m=.12*np.clip((nz(0,h/5,z/5)-.45)*3,0,1);W=np.where(big,W+s_+b+m,W);W=np.where(wl&~big,W+.20*np.exp(-np.clip(z,0,9)/.12),W)
    W=np.clip(W,-.1,.62)[...,None];return 1-W*np.array([.88,.97,1.10],np.float32)
for q in _a:
    mode,K=q.split(':');K=float(K);z=np.load(f'lm5_ulica_{mode}.npz')['a'];m=z[...,3]>0;a=z[...,:3];N=a.shape[0];print(mode,round(float(m.mean()),2),np.percentile(a[m],[5,50,95,99.5]).round(3))
    if mode=='night':a=a*np.array([1.,1/.74,1/.47],np.float32);a=np.repeat(a.mean(-1,keepdims=True),3,-1)
    a=np.clip(a*K,0,6)
    a=dil(a,m,8).astype(np.float32);a=den(a)*spina(N);a=dil(a.astype(np.float32),m,8);e=np.clip(np.sqrt(np.clip(a,0,6)/6)*255+.5,0,255).astype(np.uint8);f='/home/claude/repo/game/a/lm_uli'+('_n' if mode=='night' else '')+'.jpg'
    if mode=='night':Image.fromarray(e[...,0]).save(f,quality=88)
    else:Image.fromarray(e).save(f,quality=91,subsampling=0)
    print(f,os.path.getsize(f)//1024,'kB')
