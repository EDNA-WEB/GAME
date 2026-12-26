# zvuky šrotoviska: modálna syntéza plechu → web/a/scrs.json {meno: mp3 base64}
import numpy as np,subprocess,base64,json,gzip,os
from scipy.signal import lfilter,butter
sr=32000;R=np.random.default_rng(7);os.makedirs('/tmp/sc',exist_ok=True)
def bp(x,a,b,o=2):B=butter(o,[a/(sr/2),min(.98,b/(sr/2))],'band');return lfilter(*B,x)
def modes(ex,F,T,A):
    y=np.zeros_like(ex)
    for f,t,a in zip(F,T,A):
        r=np.exp(-6.9/(t*sr));w=2*np.pi*f/sr;y+=a*lfilter([np.sin(w)],[1,-2*r*np.cos(w),r*r],ex)
    return y
def plate(n,f0,f1,t0,t1):F=np.sort(np.exp(R.uniform(np.log(f0),np.log(f1),n)));return F,t0+(t1-t0)*(f0/F)**.5,R.uniform(.3,1,n)*(f0/F)**.45
def crunch(d,den,lo,hi,seed): # dav drobných zlomov plechu
    n=int(d*sr);t=np.arange(n)/sr;ex=np.zeros(n);env=np.interp(t/d,[0,.06,.3,.7,1],[0,1,.75,.6,0])
    k=0
    while k<n:
        e=env[k];ex[k]+=R.standard_t(2.2)*(.25+e)*(.15+e);k+=int(R.exponential(sr/den/(.25+e)))+1
    y=modes(ex,*plate(34,lo,hi,.16,.5))+.5*modes(ex,*plate(16,lo*.35,lo*1.3,.12,.22));nz=bp(R.normal(size=n),900,7000)*np.convolve(np.abs(ex),np.exp(-np.arange(900)/160),'full')[:n];y=y/np.abs(y).max()+.55*nz/np.abs(nz).max();return np.tanh(2.2*y/np.abs(y).max())*np.minimum(1,(d-t)/.12)
def hit(d,lo,hi,T,nn=.4,sub=0):
    n=int(d*sr);t=np.arange(n)/sr;ex=np.zeros(n);ex[:90]=R.normal(size=90)*np.hanning(90);y=modes(ex,*plate(40,lo,hi,T*.4,T));y/=np.abs(y).max();y+=nn*bp(R.normal(size=n),300,6000)*np.exp(-t/.035)
    if sub:y+=sub*np.sin(2*np.pi*(52*t+22*(1-np.exp(-t/.05))*.05*20))*np.exp(-t/.16)
    return np.tanh(1.7*y/np.abs(y).max())*np.minimum(1,(d-t)/.08)
def groan(d):
    n=int(d*sr);t=np.arange(n)/sr;f=np.cumsum(np.interp(t,[0,d*.4,d*.7,d],[95,128,88,112])*(1+.03*np.convolve(R.normal(size=n),np.ones(1600)/40,'same')))/sr;ex=np.sign(np.sin(2*np.pi*f))*(.6+.4*R.random(n));ex=np.diff(ex,prepend=0)*np.interp(t/d,[0,.15,.8,1],[0,1,.8,0]);y=modes(ex,*plate(22,180,2400,.1,.35));return np.tanh(1.8*y/np.abs(y).max())
def glass(d):
    n=int(d*sr);t=np.arange(n)/sr;y=np.zeros(n)
    for _ in range(150):
        s=int(min(d*.8,R.exponential(.16))*sr);m=n-s;f=R.uniform(2600,11500);T=R.uniform(.015,.13);y[s:]+=R.uniform(.1,1)*np.sin(2*np.pi*f*t[:m]+R.uniform(0,6))*np.exp(-t[:m]/T)
    y+=2.5*bp(R.normal(size=n),2500,12000)*np.exp(-t/.05);return np.tanh(1.5*y/np.abs(y).max())
S=dict(cr1=crunch(1.7,170,260,4200,1),cr2=crunch(1.25,240,330,5200,2),cr3=crunch(2.3,110,190,3200,3),gro=groan(1.9),snap=np.concatenate([hit(.9,140,3600,.5,.9,1.1),np.zeros(1)]),gls=glass(1.1),thd=hit(.9,70,1500,.35,.6,1.3),clg=hit(1.3,380,4800,1.0,.35,.2),clk=hit(.25,700,5200,.10,.5))
S['snap'][:]=np.tanh(S['snap']+np.pad(.8*S['cr2'],(0,max(0,len(S['snap'])-len(S['cr2']))))[:len(S['snap'])])
import soundfile as sf
o={}
for k,x in S.items():
    x=x/np.abs(x).max();q=.17 if k!='gro' else .14
    for _ in range(6):x=np.tanh(x*max(1,q/np.sqrt((x**2).mean())))
    x=x/np.abs(x).max()*.9;sf.write(f'/tmp/sc/{k}.wav',x.astype(np.float32),sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/sc/{k}.wav','-b:a','56k',f'/tmp/sc/{k}.mp3'],check=True);o[k]=base64.b64encode(open(f'/tmp/sc/{k}.mp3','rb').read()).decode();print(k,round(len(x)/sr,2),'rms',round(float(np.sqrt((x**2).mean())),3))
json.dump([o],open('web/a/scrs.json','w'));print(os.path.getsize('web/a/scrs.json'))
