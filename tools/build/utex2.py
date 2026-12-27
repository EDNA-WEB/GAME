# okná (atlas 2x2), čiary na ceste, liatina
import sys;sys.argv=['x','none'];exec(open('/home/claude/g/utex.py').read())
from PIL import Image
# --- okná: každé 1.0 x 1.15 m, spodok obrázka = parapet
S_=512;r=np.random.default_rng(4);lin=lum(rd('/tmp/npx/tx/fabric.linen__diff.jpg.png',S_));lin/=lin.mean()
def cur(w,seed,col,light): # záves so záhybmi, šírka w px
    q=np.random.default_rng(seed);x=np.arange(w)/w;y=np.arange(S_)/S_;k=max(3,int(w/26));ph=x[None]*k*6.283+.5*np.sin(y[:,None]*3+q.random()*6)+.35*np.sin(x[None]*9);f=.5+.5*np.sin(ph);f=f**1.3
    return hx(col)[None,None]*((.42+.58*f)*light*(lin[:,:w]*.35+.65))[...,None]
C=np.zeros((1024,1024,3),np.float32);E=np.zeros_like(C)
for i in range(4):
    y,x=np.mgrid[0:S_,0:S_].astype(np.float32)/S_;wall=hx(('6d5f4d','55604f','6a5a5a','4f5866')[i]);d=1-y
    room=wall[None,None]*(.16+.26*np.exp(-((x-.55)**2*5+(y-.35)**2*7)))[...,None]
    em=wall[None,None]*(.55+1.1*np.exp(-((x-(.3,.62,.5,.7)[i])**2*6+(y-.38)**2*8)))[...,None]*np.array([.55,.85,1.15])
    def bx(a,b,c,e,col,k=1,ke=1):
        I=(slice(int(b*S_),int(e*S_)),slice(int(a*S_),int(c*S_)));room[I]=hx(col)*.32*k;em[I]=hx(col)*.8*ke
    if i==0:bx(.58,.28,.86,.52,'8a6b3a');bx(.61,.31,.83,.49,'41607a');bx(.25,.62,.55,1.,'3a2a1c')
    if i==1:bx(.12,.3,.42,1.,'4a3424');[bx(.15+.0*k,.34+.16*k,.39,.45+.16*k,('7a3a30','35506a','6a7a40','8a7a50')[k]) for k in range(4)]
    if i==2:bx(.3,.55,.9,1.,'5a2f2c')
    if i==3:bx(.55,.2,.6,.62,'2c2c2c')
    # lampa
    lx,ly=((.3,.40),(.62,.36),(.5,.30),(.7,.36))[i];g=np.exp(-(((x-lx)/.075)**4+((y-ly)/.06)**4))[...,None];room=room*(1-g)+hx('cdbb98')*.5*g;em=em*(1-g)+hx('ffe2b0')*1.25*g
    R=np.array(room);M=np.array(em)
    if i!=2:
        wl,wr_=((.30,.27),(.20,.33),(0,0),(.34,.22))[i];col=('d9d2c2','c9b99a','','b9c2c4')[i]
        a=cur(int(wl*S_),i,col,.62);b=cur(int(wr_*S_),i+9,col,.60);R[:,:a.shape[1]]=a;R[:,-b.shape[1]:]=b;M[:,:a.shape[1]]=a*np.array([.55,.82,1.05])*1.25;M[:,-b.shape[1]:]=b*np.array([.55,.82,1.05])*1.25
        for w in(a.shape[1],S_-b.shape[1]):
            sh=np.exp(-np.abs(np.arange(S_)-w)/9.);R*=(1-.45*sh)[None,:,None]
    else: # žalúzie
        n=26;ph=(y*n)%1;sl=np.clip(1-np.abs(ph-.42)*2.6,0,1);cov=(y<.66)[...,None];s_=hx('d8d6ce')[None,None]*(.28+.42*sl)[...,None];R=np.where(cov,np.where((sl>.05)[...,None],s_,R*.5),R);M=np.where(cov,np.where((sl>.05)[...,None],s_*np.array([.5,.8,1.]),M*1.1),M)
    if i in(0,3): # kvetináč na parapete
        px=(.52,.40)[i==3];g=(np.abs(x-px)<.052*(1.0-.25*(y-.86)/.14))&(y>.86);R[g]=hx('8f4f36')*.62;M[g]=hx('8f4f36')*.35
        for _ in range(46):
            a=r.uniform(-2.7,-.44);L=r.uniform(.06,.17);p0=np.array([px,.865])*S_;p1=p0+np.array([math.cos(a),math.sin(a)])*L*S_;cc=hx('4f7a38')*r.uniform(.45,.9);cv2.line(R,tuple(int(v) for v in p0),tuple(int(v) for v in p1),tuple(float(v) for v in cc),1,cv2.LINE_AA);cv2.ellipse(R,(int(p1[0]),int(p1[1])),(9,4),math.degrees(a),0,360,tuple(float(v) for v in cc),-1,cv2.LINE_AA);cv2.ellipse(M,(int(p1[0]),int(p1[1])),(9,4),math.degrees(a),0,360,tuple(float(v)*.35 for v in cc),-1,cv2.LINE_AA)
    e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y));R*=(.55+.45*np.clip(e/.05,0,1))[...,None]
    I=(slice(i//2*S_,i//2*S_+S_),slice(i%2*S_,i%2*S_+S_));C[I]=R;E[I]=M
wr('u_win',C*1.15,88);wr('u_win_e',cv2.resize(E,(512,512),interpolation=cv2.INTER_AREA),86)
# --- farba na ceste: opotrebovaná, 1024 = 2 m, priehľadnosť v alfe
h,t=stones(N,26000,2.2,6.2,3);f=fbm(N,6,4,71);fi=fbm(N,3,200,72);w=.55*f+.25*fi+.32*np.clip(h,0,1)*.6;al=np.clip((w-.30)*9+.5,0,1);cr=np.clip((fbm(N,5,10,73)-.68)*14,0,1);al*=1-cr
c=hx('d9d6cb')*((.86+.2*f)*(.90+.14*np.clip(h,0,1)))[...,None];Image.fromarray(np.dstack([np.clip(c[...,::-1],0,255),al*255]).astype(np.uint8)).save(O+'u_line.webp',quality=82,alpha_quality=80,exact=True)
# --- poklop
n=512;y,x=np.mgrid[0:n,0:n].astype(np.float32);u=(x-n/2)/(n/2);v=(y-n/2)/(n/2);rr=np.hypot(u,v);H=np.zeros((n,n),np.float32)
gx=(x/26)%2;gy=(y/26)%2;b=((gx.astype(int)+gy.astype(int))%2).astype(np.float32);p=np.where(b>0,np.abs((x%26)-13)<8,np.abs((y%26)-13)<8).astype(np.float32);H=np.where(rr<.74,p,0)+np.where((rr>.79)&(rr<.93),1,0);H[(np.abs(np.abs(u)-.55)<.05)&(np.abs(v)<.03)]=0;H=cv2.GaussianBlur(H,(0,0),1.3)
f=cv2.resize(fbm(1024,6,4,81),(n,n));fi=cv2.resize(fbm(1024,3,200,82),(n,n));c=(hx('4a4642')*(.55+.6*H)[...,None]*(1-f[...,None]*.5)+hx('5f4632')*(f*.55)[...,None]*(1-.3*H[...,None]))*(.8+.4*fi)[...,None];wr('u_iron',c,86);wr('u_iron_n',nrm(H*3+fi*.8,1.0),84)
