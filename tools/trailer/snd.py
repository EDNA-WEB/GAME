import numpy as np,soundfile as sf,subprocess,json,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;BT=60/148;N=int(224*BT*SR);rng=np.random.default_rng(5)
P=lambda b:int(b*BT*SR)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'bp',fs=SR,output='sos'),x)
hp=lambda x,f,o=2:sosfilt(butter(o,f,'hp',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'lp',fs=SR,output='sos'),x)
m,_=sf.read('mus/mus.wav');M=np.zeros((N,2));M[:min(N,len(m))]=m[:N]
X=np.zeros((N,2));V=np.zeros((N,2));D=np.zeros(N)
def put(B,x,b,g=1,pan=0):
    i=P(b) if b>=0 else 0;x=np.asarray(x);x=x if x.ndim==2 else np.stack([x*np.sqrt((1-pan)/2)*1.41,x*np.sqrt((1+pan)/2)*1.41],1);e=min(len(x),N-i)
    if e>0:B[i:i+e]+=x[:e]*g
T=lambda s:np.arange(int(s*SR))/SR
nz=lambda s:rng.normal(0,1,int(s*SR))
ir=np.stack([hp(lp(nz(1.6),5500),200)*np.exp(-T(1.6)/.38) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum())
def rev(x,w=.35):
    x=np.asarray(x);x=np.stack([x,x],1) if x.ndim==1 else x;return np.stack([np.pad(x[:,c],(0,len(ir)-1))+w*fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1)
def rain(s):
    a=np.stack([bp(nz(s),900,9000)*.05+lp(nz(s),500)*.05 for _ in(0,1)],1)
    for _ in range(int(s*90)):
        i=int(rng.uniform(0,s-.02)*SR);n=int(.008*SR);a[i:i+n,rng.integers(2)]+=np.sin(2*np.pi*rng.uniform(1800,5200)*T(.008)[:n])*np.exp(-np.arange(n)/60)*rng.uniform(.01,.05)
    return a
def fade(x,a,b):x=x.copy();n=int(a*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=int(b*SR);x[-n:]*=np.linspace(1,0,n)[:,None];return x
def step(v):n=.12;return (lp(nz(n),420)*np.exp(-T(n)/.02)*1.6+bp(nz(n),1500,6000)*np.exp(-T(n)/.03)*.35)*v
def whoosh(s=.28,v=.5):t=T(s);e=np.sin(np.pi*(t/s)**1.7)**2;return bp(nz(s),500,5200)*e*v
def hit(v=1,f=62):t=T(.9);y=np.sin(2*np.pi*np.cumsum(f*.45+f*1.4*np.exp(-t/.03))/SR)*np.exp(-t/.22);return np.tanh((y*1.5+lp(nz(.9),900)*np.exp(-t/.03)*.8)*1.6)*v
def metal(s=1.3,v=1):
    t=T(s);y=sum(np.sin(2*np.pi*f*t*(1+.002*rng.normal())+rng.uniform(0,6))*np.exp(-t/rng.uniform(.08,.5))*rng.uniform(.3,1) for f in(143,211,317,463,611,877,1230,1733,2410,3180));c=np.zeros(len(t))
    for _ in range(46):i=int(rng.beta(1.2,2.4)*(s-.06)*SR);n=int(.05*SR);c[i:i+n]+=bp(nz(.05),700,7000)*np.exp(-np.arange(n)/SR/.012)*rng.uniform(.3,1.4)
    return np.tanh(y*.22+c*.7+lp(nz(s),200)*np.exp(-t/.2)*1.2)*v
def glass(v=1):
    y=np.zeros(int(1.4*SR));y+=hp(nz(1.4),3000)*np.exp(-T(1.4)/.05)*.9
    for _ in range(70):
        i=int(rng.beta(1,3.2)*1.2*SR);n=int(.15*SR);y[i:i+n]+=np.sin(2*np.pi*rng.uniform(2600,9500)*T(.15)[:n])*np.exp(-T(.15)[:n]/rng.uniform(.01,.05))*rng.uniform(.05,.3)
    return y*v
def boom(v=1):
    s=4.2;t=T(s);y=np.sin(2*np.pi*np.cumsum(26+60*np.exp(-t/.09))/SR)*np.exp(-t/.7)*1.6+lp(nz(s),700)*np.exp(-t/.45)*2.2+lp(nz(s),160)*np.exp(-t/1.3)*4+bp(nz(s),1200,8000)*np.exp(-t/.06)*1.2
    for _ in range(40):i=int(rng.uniform(.3,3.6)*SR);n=int(.03*SR);y[i:i+n]+=bp(nz(.03),800,5000)*np.exp(-np.arange(n)/300)*rng.uniform(.1,.6)
    return np.tanh(y*.9)*v
def thunder(v):s=3.5;t=T(s);e=np.exp(-t/.9)*(1+.7*np.sin(2*np.pi*1.7*t+1)*np.exp(-t/1.2));return np.tanh(lp(nz(s),190,2)*e*7)*v
# ---- prostredie
put(X,fade(rain(36.2*BT),1.6,.12),0,1.15)
put(X,rev(thunder(.55)),3);put(X,rev(thunder(.4)),24.5)
for k in np.arange(3,8,.80):put(X,step(.12),k,1,-.1)
for k in np.arange(8,21,.78):put(X,step(.30),k,1,-.2);put(X,step(.16),k+.33,1,.3);put(X,step(.13),k+.55,1,.5)
put(X,rev(metal(.7,.5),.6),19.6,.5)
put(X,rev(hit(1.2,48)),32);put(X,fade(rain(8*BT),.05,.4),60,.75);put(X,thunder(.6),60)
# ---- udalosti (upravene podla zaberov)
EV=json.load(open('ev.json')) if os.path.exists('ev.json') else []
Q=dict(metal=lambda v:rev(metal(1.4,v)),glass=lambda v:rev(glass(v)),hit=lambda v:hit(v),whoosh=lambda v:whoosh(.28,v),flick=lambda v:bp(nz(.05),900,5000)*np.exp(-T(.05)/.008)*v,tray=lambda v:rev(metal(.6,v),.5),pen=lambda v:bp(nz(.22),1800,6000)*np.sin(np.pi*T(.22)/.22)*v,ball=lambda v:hit(v,120),
 rainl=lambda v:fade(rain(2.2),.02,.2)*v,engine=lambda v:np.tanh(lp(nz(1.2),240)*3)*np.linspace(.3,1,int(1.2*SR))*v,siren=lambda v:np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*1.1*T(1.8)))/SR)*np.exp(-T(1.8)/1.2)*v)
for b,k,v in EV:put(X,Q[k](v),b)
for a in(152,154,156,158,160,162,164,166):put(X,whoosh(.2,.35),a-.45)
for a in(70,72,74,76,78,110,160,162,164,166):put(X,hit(.5),a)
for a in(180,181.5,183):put(X,hit(1.1),a)
put(X,rev(boom(1.25),.4),184)
t=T(5);put(X,np.sin(2*np.pi*3400*t)*np.exp(-t/2.2)*.028,185)
put(X,rev(hit(1.3,50),.8),191);put(X,rev(hit(1.5,44),.9),193);put(X,rev(hit(.9,50),.8),218)
fire=np.stack([lp(nz(18*BT),420)*.09+bp(nz(18*BT),1500,7000)*.012*(rng.random(int(18*BT*SR))>.0)*np.repeat(rng.random(int(18*BT*SR)//2400+1)**5,2400)[:int(18*BT*SR)]*8 for _ in(0,1)],1);put(X,fade(fire,.3,.2),198.5,.9)
# ---- hlasy
VO=json.load(open('vot.json'))
for n,b,g,pan in VO:
    x,_=sf.read(f'v/{n}.wav');x=hp(x,90);x=x/np.sqrt(np.mean(x[np.abs(x)>.01]**2))*.16;x=np.tanh(x*1.5)/1.35+.10*bp(x,2500,7000);y=rev(x,.16 if n not in('zero','chg','pretty') else .34);put(V,y,b,g,0)
    i=P(b);D[i:i+len(x)]=1
from scipy.ndimage import uniform_filter1d,maximum_filter1d
duck=uniform_filter1d(maximum_filter1d(D,int(.12*SR)),int(.16*SR));loud=np.interp(np.arange(N)/SR/BT,[0,60,64,128,152,224],[.35,.35,.70,.45,.68,.3])
M*=(1-duck*loud)[:,None]
if os.path.exists('nomus'):M*=0
rm=lambda q:20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
for n,b,g,p in VO:
    i=P(b);j=i+len(sf.read(f'v/{n}.wav')[0]);print(n,'hlas-hudba',round(rm(V[i:j]*1.55)-rm(M[i:j]*.8+X[i:j]*.42),1),end=' | ')
x=M*.80+X*.42+V*1.55
pk=maximum_filter1d(np.abs(np.tanh(x)).max(1),480);x=np.tanh(x*1.05);e=np.maximum(uniform_filter1d(maximum_filter1d(np.abs(x).max(1),480),480),1e-6);x*=np.minimum(1,.93/e)[:,None]
x[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];sf.write('mix0.wav',x,SR)
r=subprocess.run('ffmpeg -hide_banner -i mix0.wav -af loudnorm=I=-14:TP=-1:LRA=14:print_format=json -f null - 2>&1 | tail -12',shell=True,capture_output=True,text=True).stdout;J=json.loads(r[r.index('{'):]);print(J['input_i'],J['input_tp'],J['input_lra'])
g=-14-float(J['input_i']);subprocess.run(f'ffmpeg -y -loglevel error -i mix0.wav -af "volume={g}dB,alimiter=limit=0.89:level=false:attack=2:release=60" -ar 48000 mix.wav',shell=True)
print(subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -4',shell=True,capture_output=True,text=True).stdout)
