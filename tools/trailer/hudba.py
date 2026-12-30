import numpy as np,ctypes,subprocess,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve,iirpeak,lfilter
import soundfile as sf
K=ctypes.CDLL('./ks.so').ks;D=ctypes.c_double
SR=48000;BPM=148.;S16=60/BPM/4;BAR=16*S16;NB=56;L=int((NB*BAR+3)*SR);rng=np.random.default_rng(4)
def string(f,n,t60,br,pick,seed,vib=0,vr=5.6,bend=0):
    o=np.zeros(n,np.float32);K(o.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),n,D(SR),D(f),D(t60),D(br),D(pick),seed,D(vib),D(vr),D(bend));return o
HZ=lambda m:440*2**((m-69)/12)
def bq(kind,f,g=0,q=.8): # EQ
    A=10**(g/40);w=2*np.pi*f/SR;c,s=np.cos(w),np.sin(w);a=s/2/q
    if kind=='pk':b=[1+a*A,-2*c,1-a*A];d=[1+a/A,-2*c,1-a/A]
    elif kind=='hs':r=2*np.sqrt(A)*a;b=[A*((A+1)+(A-1)*c+r),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-r)];d=[(A+1)-(A-1)*c+r,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-r]
    else:r=2*np.sqrt(A)*a;b=[A*((A+1)-(A-1)*c+r),2*A*((A-1)-(A+1)*c),A*((A+1)-(A-1)*c-r)];d=[(A+1)+(A-1)*c+r,-2*((A-1)+(A+1)*c),(A+1)+(A-1)*c-r]
    return np.array(b)/d[0],np.array(d)/d[0]
def eq(x,*L_):
    for q in L_:b,a=bq(*q);x=lfilter(b,a,x)
    return x
hp=lambda x,f,o=2:sosfilt(butter(o,f,'hp',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'lp',fs=SR,output='sos'),x)
def amp(x,g1=26,g2=5): # dvojstupňový high-gain + repro
    x=eq(hp(x,105),('pk',800,5,.7));u=resample_poly(x,4,1);u=np.tanh(u*g1+.18)-np.tanh(.18);u=sosfilt(butter(1,[90,9000],'bp',fs=SR*4,output='sos'),u);u=np.tanh(u*g2*.9)+.12*np.tanh(u*g2)**2;y=resample_poly(u,1,4)[:len(x)]
    y=lp(hp(y,82),5200,4);y=eq(y,('pk',115,3.5,1.1),('pk',420,-1.5,.9),('pk',700,1.5,.9),('pk',2300,4.5,1.),('pk',3600,2.5,2.),('hs',7000,-6));return y
# ---------- noty: (krok16, dĺžka16, poltón od D2, tlmené, akord)
d,F,Es,G,Gs,As,A,C=0,3,1,5,6,8,7,10
A1=[(0,1,d,1,0),(2,1,d,1,0),(3,1,d,1,0),(4,1,d,1,0),(6,2,F,0,1),(8,1,d,1,0),(10,1,d,1,0),(11,1,d,1,0),(12,2,Gs,0,1),(14,2,G,0,1)]
A2=[(0,1,d,1,0),(2,1,d,1,0),(3,1,d,1,0),(4,1,d,1,0),(6,2,F,0,1),(8,2,G,0,1),(10,2,F,0,1),(12,4,Es,0,1)]
A4=[(0,1,d,1,0),(2,1,d,1,0),(3,1,d,1,0),(4,2,C,0,1),(6,2,As,0,1),(8,2,G,0,1),(10,2,Gs,0,1),(12,2,A,0,1),(14,2,Es,0,1)]
V1=[(k,1,d,1,0) for k in(0,2,3,4,6,7,8,10,11,12)]+[(14,2,F,0,1)];V2=[(k,1,d,1,0) for k in(0,2,3,4,6,7,8,10)]+[(12,2,Es,0,1),(14,2,d,0,1)]
ch=lambda r:[(0,6,r,0,1),(6,4,r,0,1),(10,2,r,0,1),(12,4,r,0,1)]
BD=[(0,3,d,0,1),(4,1,d,1,0),(5,1,d,1,0),(6,1,d,1,0),(8,2,Gs,0,1),(10,2,G,0,1),(12,1,d,1,0),(13,1,d,1,0),(14,2,Es,0,1)]
RH=[[] for _ in range(NB)];SEC=['x']*NB
ST=[(0,4,d,0,1),(6,4,F,0,1),(12,4,Gs,0,1)]
for b in range(NB):
    if b<9:s_,p='q',([A1,A2,A1,A4][b%4] if 3<=b<8 else [])
    elif b<15:s_,p='in',[A1,A2,A1,A2,A1,A4][b-9]
    elif b<16:s_,p='x',[]
    elif b<24:s_,p='A',[A1,A2,A1,A4][b%4]
    elif b<32:s_,p='C',ch([d,As,F,C,d,As,G,A][b-24])
    elif b<38:s_,p='b',[V1,V1,V1,V2,V1,[]][b-32]
    elif b<45:s_,p='C',ch([d,As,F,C,d,As,G][b-38])
    elif b<46:s_,p='h',ST
    elif b<47:s_,p='o',[(0,62,d,0,1)]
    else:s_,p='x',[]
    RH[b]=p;SEC[b]=s_
RH[15]=[(0,1,d,1,0)]
RH[54]=[(8,8,d,0,1)];SEC[54]='h'
def rhythm(side,skip=()):
    x=np.zeros(L)
    for b,p in enumerate(RH):
        if SEC[b] in skip or (side==1 and b<11):continue
        for k,l,r,m,c in p:
            t=(b*16+k)*S16+rng.normal(0,.0028)+.002*side;n=int((l*S16+(.0 if m else .02))*SR);i=max(0,int(t*SR));v=rng.uniform(.88,1.05)*(1.06 if k%4==0 else 1)
            y=np.zeros(n+400)
            for q,(iv,a) in enumerate(((0,1),(7,.85),(12,.7)) if c else((0,1),) if not m else((0,1),(7,.55))):
                z=string(HZ(38+r+iv)*(1+rng.normal(0,.0009)),n+400,.16 if m else 3.2,.42 if m else .80,.12+.03*side,int(rng.integers(1e6)),bend=.12 if not m else .25);y+=z*a
            y[-400:]*=np.linspace(1,0,400);e=min(len(y),L-i);x[i:i+e]+=y[:e]*v*.5
    return amp(x,24 if side==0 else 28,4.6)
def bass():
    x=np.zeros(L)
    for b,p in enumerate(RH):
        if b<11:continue
        for k,l,r,m,c in p:
            n=int((l*S16*(.85 if m else 1.02))*SR);i=int((b*16+k)*S16*SR);y=string(HZ(26+r if r<9 else 14+r),n+300,.5 if m else 4,.55,.18,int(rng.integers(1e6)));y[-300:]*=np.linspace(1,0,300);e=min(len(y),L-i);x[i:i+e]+=y[:e]
    cl=lp(x,190,2)*1.5;dr=np.tanh(hp(x,150)*9);dr=lp(eq(dr,('pk',900,5,.8)),3200,3);return np.tanh(cl*1.3)*.8+dr*.150
# ---------- sólová gitara
N_=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def nt(s):return N_[s[0]]+(1 if '#' in s else -1 if 'b' in s else 0)+12*(int(s[-1])+1)
CH=[[('A4',1.5),('D5',.5),('E5',1),('F5',1)],[('F5',1.5),('E5',.5),('D5',1),('Bb4',1)],[('C5',1.5),('F5',.5),('A5',1),('G5',1)],[('E5',2.5),('D5',.5),('C5',.5),('E5',.5)],[('D5',1.5),('E5',.5),('F5',1),('A5',1)],[('Bb5',1.5),('A5',.5),('F5',1),('D5',1)],[('G5',1.5),('F5',.5),('D5',1),('Bb4',1)],[('A4',.5),('C#5',.5),('E5',1),('A5',2)]]
VL=[[('D5',3),('C5',1)],[('A4',4)],[('F4',1),('G4',1),('G#4',1),('G4',1)],[('F4',2),('Eb4',2)],[('D5',2),('F5',2)],[('Eb5',3),('D5',1)],[('A4',1),('G#4',1),('G4',1),('F4',1)],[('D4',4)]]
SO=[[('D5',.5),('F5',.5),('A5',.5),('D6',1.5),('C6',1)],[('A5',1),('G#5',.5),('G5',.5),('F5',2)],[('D5',.5),('F5',.5),('A5',.5),('F6',1.5),('D6',1)],[('C6',.5),('A5',.5),('G5',.5),('F5',.5),('Eb5',2)],[('D6',.25),('C6',.25),('A5',.25),('G5',.25),('A5',.25),('G5',.25),('F5',.25),('D5',.25),('F5',1),('G5',1)],[('G#5',1.5),('G5',.5),('F5',2)],[('A5',.25),('D6',.25),('F6',.5),('D6',.25),('A5',.25),('F5',.5),('A5',.5),('D6',1.5)],[('C6',.5),('As',0),('A5',.5),('G5',1),('A5',2)]]
def lead(pl,harm=0):
    x=np.zeros(L)
    for b0,M in pl:
        for i_,B_ in enumerate(M):
            t=(b0+i_)*BAR
            for q,l in B_:
                if l==0:continue
                m=nt(q);
                if harm:m={0:4,2:3,4:3,5:4,7:3,9:3,10:4,1:3,3:4,6:3,8:4,11:3}[m%12]+m
                n=int(l*4*S16*SR*1.01);y=string(HZ(m),n+500,5,.9,.16,int(rng.integers(1e6)),vib=.30 if l>=1 else .08,bend=-1. if l>=1.5 else -.25);y[-500:]*=np.linspace(1,0,500);i=int((t+rng.normal(0,.002))*SR);e=min(len(y),L-i);x[i:i+e]+=y[:e]*.55;t+=l*4*S16
    y=amp(x,30,4);y=eq(y,('pk',1200,3.5,.9),('pk',400,2,1));o=y.copy()
    for k,g in((1,.30),(2,.14),(3,.06)):s=int(k*3*S16*SR);o[s:]+=lp(y,2600)[:-s]*g
    return o
# ---------- bicie
def env(n,t):return np.exp(-np.arange(n)/SR/t)
def kick(v=1):n=int(.34*SR);t=np.arange(n)/SR;f=48+150*np.exp(-t/.018);y=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.10)*1.1;c=hp(rng.normal(0,1,n),2600)*env(n,.0045)*.55+np.sin(2*np.pi*3600*t)*env(n,.004)*.35;return np.tanh((y+c)*1.7)*v
def snare(v=1):n=int(.42*SR);t=np.arange(n)/SR;b=(np.sin(2*np.pi*(188+60*np.exp(-t/.012))*t)*env(n,.07)+.6*np.sin(2*np.pi*331*t)*env(n,.045));w=rng.normal(0,1,n);w=hp(w,900);w=eq(w,('pk',4200,5,.8))*(env(n,.085)*.55+env(n,.012)*.7);return np.tanh((b*.95+w*.62)*1.6)*v
MET=[317,421,539,633,797,1013,1297,1619,2137,2711,3203,4099]
def metal(n,tau,lo,seed):
    r=np.random.default_rng(seed);t=np.arange(n)/SR;y=np.zeros(n)
    for f in MET:
        for k in(1,1.483,2.09):y+=np.sign(np.sin(2*np.pi*f*k*r.uniform(.97,1.03)*t+r.uniform(0,6)))*.10
    y=y*.55+r.normal(0,1,n)*.5;return hp(y,lo,4)*env(n,tau)
def hat(o,v=1):n=int((.38 if o else .07)*SR);return lp(metal(n,.13 if o else .018,6800,int(rng.integers(20))),14000)*.42*v
CR=[lp(metal(int(2.6*SR),.62,3000,s),13000)*.42 for s in(101,102)];RD_=metal(int(.8*SR),.22,4200,7)*.16
def tom(f,v=1):n=int(.5*SR);t=np.arange(n)/SR;return np.tanh((np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t/.05))*4))*env(n,.16)+hp(rng.normal(0,1,n),1500)*env(n,.008)*.4)*1.5)*v
def drums():
    dl,dr=np.zeros(L),np.zeros(L);room=np.zeros(L)
    def put(y,t,pan=0,rm=.0):
        i=int(t*SR);e=min(len(y),L-i)
        if e<=0:return
        dl[i:i+e]+=y[:e]*np.sqrt((1-pan)/2)*1.2;dr[i:i+e]+=y[:e]*np.sqrt((1+pan)/2)*1.2;room[i:i+e]+=y[:e]*rm
    for b in range(NB):
        s=SEC[b];T=lambda k:(b*16+k)*S16+rng.normal(0,.0012);last=b in(23,31,44)
        soft=lambda v:lp(kick(v),170)*1.5
        if s=='q':
            if 1<=b<8:put(soft(.9),T(0),0,.35);put(soft(.6),T(3),0,.3);(b>=5) and (put(soft(.8),T(8),0,.35),put(soft(.55),T(11),0,.3))
            if b==8:[put(soft(.5+.06*k),T(k),0,.4) for k in(0,2,4,5,6,7)]
            continue
        if s=='in':
            [put(kick(.95),T(k),0,.15) for k in((0,6,10) if b<13 else (0,2,4,6,8,10,12,14))]
            if b>=11:[put(hat(0,.7+.3*(k%4==0)),T(k),.35) for k in range(0,16,2)]
            if b>=11:put(snare(.9),T(4),.03,.6);put(snare(.9),T(12),.03,.6)
            if b==9 or b==11 or b==13:put(CR[b//2%2],T(0),.3,.25)
            if b==14:[put(snare(.35+.04*k),T(k),0,.5) for k in range(0,16)]
            continue
        if s=='b':
            if b<37:put(kick(1),T(0),0,.6);put(tom(80,.9),T(10),-.2,.7);put(tom(66,.9),T(12),.2,.7);[put(hat(0,.45),T(k),.4) for k in range(0,16,4)]
            if b==32:put(CR[0],T(0),-.3,.3)
            if b==36:[put(snare(.18+.045*k),T(k),0,.5) for k in range(8,16)]
            continue
        if s in('h','o'):
            for k in((0,6,12) if s=='h' and b<50 else (8,) if s=='h' else (0,)):
                put(kick(1.1),T(k),0,.4);put(snare(1),T(k),0,.9);put(CR[k//6%2],T(k),-.3 if k else .3,.35);put(CR[1-k//6%2]*.7,T(k),.4,.3)
            if s=='o':[put(CR[q],T(0),(-.6,.6)[q],.5) for q in(0,1)];put(kick(1.3),T(0),0,1)
            continue
        if s=='x':
            if b==15:put(kick(1.1),T(0),0,.9);put(CR[1],T(0),.3,.5)
            continue
        if b in(16,20,24,28,38,42):put(CR[b//4%2],T(0),-.4 if b//4%2 else .4,.25)
        if s=='A':kk=(0,2,3,6,8,10,11,14);sn=(4,12);hh=[(k,1) for k in range(0,16,4)]
        else:kk=(0,2,6,8,10,14) if b<38 else (0,2,3,6,8,10,11,14);sn=(4,12);hh=[(k,2) for k in range(0,16,2)]
        end=12 if last else 16
        for k in kk:
            if k<end:put(kick(1 if k%4==0 else .88),T(k),0,.12)
        for k in sn:
            if k<end:put(snare(1),T(k),.03,.75)
        for k,o in hh:
            if k>=end:continue
            put(hat(1,1) if o==1 else RD_*(1.6+.5*(k%4==0)),T(k),.4,.08)
        if last:
            for q,(f,p) in enumerate(((0,0),(168,-.3),(130,0),(92,.35))):put(snare(.9) if q==0 else tom(f),T(12+q),p,.6)
            put(kick(),T(12),0,.1);put(kick(),T(14),0,.1)
    ir=rng.normal(0,1,(2,int(.9*SR)))*np.exp(-np.arange(int(.9*SR))/SR/.17);ir=np.stack([lp(hp(q,250),6500) for q in ir])*.028
    return dl+fftconvolve(room,ir[0])[:L],dr+fftconvolve(room,ir[1])[:L]
rl,rr=rhythm(0),rhythm(1);bs=bass();dl,dr=drums();LD=[(16,VL),(24,CH),(38,CH[:7])];ld=lead(LD);h=lead([(24,CH[4:]) if 0 else (28,CH[4:]),(38,CH[:7])],1)
nm=lambda x:x/np.sqrt(np.mean(x[int(26*SR):int(72*SR)]**2)+1e-9)
rl,rr,bs=nm(rl),nm(rr),nm(bs);ld=ld/np.sqrt(np.mean(ld[np.abs(ld)>1e-3]**2));h=h/np.sqrt(np.mean(h[np.abs(h)>1e-3]**2));g=np.sqrt(np.mean(((dl+dr)/2)[int(26*SR):int(72*SR)]**2));dl/=g;dr/=g
irv=np.stack([hp(lp(rng.normal(0,1,int(1.8*SR)),5000),300)*np.exp(-np.arange(int(1.8*SR))/SR/.42) for _ in(0,1)])*.012
wt=[fftconvolve(ld*.8+h*.5,q)[:L] for q in irv]
from scipy.ndimage import maximum_filter1d,uniform_filter1d
B=lambda b:int(b*BAR*SR)
def ramp(pts):
    t=np.arange(L)/SR/BAR;return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
gq=ramp([(0,0),(3,.25),(7.9,.9),(8,0),(31.99,0),(32,.95),(36.9,.95),(37,0),(56,0)]) # tlmené gitary
gf=ramp([(0,0),(8.99,0),(9,1),(14.99,1),(15.12,1),(15.2,0),(15.99,0),(16,1),(31.99,1),(32,.0),(37.99,0),(38,1),(49,1),(49.9,0),(54.4,0),(54.5,1),(55.5,1),(56,0)])
gb=ramp([(0,0),(10.9,0),(11,1),(15.1,1),(15.2,0),(15.99,0),(16,1),(31.99,1),(32,.8),(36.9,.8),(37,0),(37.99,0),(38,1),(49,1),(50,0),(54.4,0),(54.5,1),(56,0)])
f=lambda x,c:lp(lp(x,c,4),c,2)
RL=rl*gf+f(rl,620)*1.5*gq;RR=rr*gf+f(rl,620)*1.5*gq
# podklad: hlboký tón D, stúpajúci šum pred nástupmi
t=np.arange(L)/SR;dn=sum(np.sin(2*np.pi*36.71*k*t*(1+e)+k)*a for k,a,e in((1,1,0),(2,.55,.0011),(2,.5,-.0013),(3,.22,.0008),(4,.10,-.0009)))*(1+.25*np.sin(2*np.pi*.13*t))
gd=ramp([(0,0),(.6,.75),(7.9,1.0),(8.2,1.1),(8.9,.2),(9,.0),(15,.0),(15.05,.8),(15.95,.8),(16,0),(31.9,0),(32,.9),(37.4,1.05),(37.9,.6),(38,0),(46,.0),(46.1,.7),(50,.55),(54.3,.35),(54.5,.5),(56,0)])
def rise(b0,b1,v):
    n=B(b1)-B(b0);k=np.linspace(0,1,n);w=rng.normal(0,1,n);o=np.zeros(n);st=2400
    zi=None
    for i in range(0,n,st):
        so=butter(2,[300+5200*k[i]**2,min(700+9000*k[i]**2,18000)],'bp',fs=SR,output='sos')
        if zi is None:zi=np.zeros((so.shape[0],2))
        o[i:i+st],zi=sosfilt(so,w[i:i+st],zi=zi)
    y=np.zeros(L);y[B(b0):B(b1)]=o*k**2.2*v;return y
rs=rise(6,8,.9)+rise(13,15,.9)+rise(35.5,37,1.0)+rise(22.5,24,.5)+rise(44,45,.4)
def boom(b,v,f0=70,f1=27,T=1.5):
    n=int(T*2*SR);k=np.arange(n)/SR;fr=f1+(f0-f1)*np.exp(-k/.12);y=np.tanh(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-k/(T*.42))*2.2)*v;x=np.zeros(L);i=B(b);e=min(n,L-i);x[i:i+e]=y[:e];return x
bm=boom(8,1.5)+boom(9,.9)+boom(15,1.4)+boom(16,1.0)+boom(32,1.2)+boom(38,1.0)+boom(46,1.9,80,24,2.4)+boom(54.5,1.2)
np.savez_compressed('st.npz',rl=RL.astype('f4'),rr=RR.astype('f4'),bs=(bs*gb).astype('f4'),dl=dl.astype('f4'),dr=dr.astype('f4'),ld=ld.astype('f4'),h=h.astype('f4'),w0=wt[0].astype('f4'),w1=wt[1].astype('f4'),dn=(dn*gd).astype('f4'),rs=rs.astype('f4'),bm=bm.astype('f4'))
gl=ramp([(0,1),(45.0,1),(45.05,.0),(56,0)])
lf=.95*RL+.12*RR+.30*bs*gb+.72*dl+(.50*ld+.36*h+wt[0]*.55)*gl+.45*dn*gd+rs+bm
rt=.95*RR+.12*RL+.30*bs*gb+.72*dr+(.60*ld+.22*h+wt[1]*.55)*gl+.45*dn*gd+np.roll(rs,400)+bm
x=np.stack([lf,rt],1)*.20;x=np.stack([eq(hp(x[:,c],30),('ls',75,-3.5),('pk',1500,1.5,.7),('hs',7500,4)) for c in(0,1)],1)
x=np.tanh(x);w=int(.004*SR);e=np.maximum(uniform_filter1d(maximum_filter1d(np.abs(x).max(1),w*2),w*2),1e-6);x=x*np.minimum(1,.89/e)[:,None]
x=x[:int(NB*BAR*SR)];x[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]
sf.write('mus.wav',x,SR);print('dlzka',len(x)/SR,'takt',BAR)
for b in range(NB):print(b,SEC[b],round(20*np.log10(np.sqrt(np.mean(x[B(b):B(b+1)]**2))+1e-6),1),end=' | ')
