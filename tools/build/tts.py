import sherpa_onnx as so,numpy as np,pyworld as pw,soundfile as sf,os
D='/tmp/dl/tts/'
def mk(d,f,ns=.6,nw=.75):
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=D+d+'/'+f,tokens=D+d+'/tokens.txt',data_dir=D+d+'/espeak-ng-data',noise_scale=ns,noise_scale_w=nw),num_threads=1)))
_c={}
def lili():return _c.setdefault('l',None) or _c.__setitem__('l',mk('vits-piper-sk_SK-lili-medium','sk_SK-lili-medium.onnx')) or _c['l']
def jirka():return _c.setdefault('j',None) or _c.__setitem__('j',mk('vits-piper-cs_CZ-jirka-medium','jirka_sk.onnx')) or _c['j']
def shift(x,sr,f0m,fm,rng=1.0,br=0):
    x=x.astype(np.float64);f0,t=pw.harvest(x,sr,f0_floor=65,f0_ceil=600);sp=pw.cheaptrick(x,f0,t,sr);ap=pw.d4c(x,f0,t,sr)
    n=sp.shape[1];ix=np.clip(np.arange(n)/fm,0,n-1);i0=ix.astype(int);w=ix-i0;i1=np.minimum(i0+1,n-1)
    sp2=np.exp(np.log(sp[:,i0]+1e-16)*(1-w)+np.log(sp[:,i1]+1e-16)*w);v=f0>0;m=np.exp(np.log(f0[v]).mean()) if v.any() else 1
    g=np.where(v,m*(np.maximum(f0,1)/m)**rng*f0m,0);ap=np.clip(ap+br,0,1);return pw.synthesize(g,sp2.copy(order='C'),ap,sr)
# hlas: (model, rýchlosť, f0, formanty, rozsah melódie)
V=dict(drv=('j',.94,.88,.96,1.15),vg1=('l',1.0,1.34,1.12,1.2),vg2=('l',.96,1.42,1.16,1.05),vk1=('l',1.0,1.20,1.05,1.2),vb3=('j',1.0,1.55,1.13,1.2),mom=('l',.93,1.0,1.0,1.1),kid=('l',.95,1.30,1.13,1.15),dad=('j',.98,1.0,1.0,1.1),fire=('j',1.03,.90,.94,1.0),dispatch=('j',1.08,1.12,1.03,1.),b1=('j',1.0,1.5,1.10,1.2),b2=('l',1.02,.86,.97,1.1),b3=('l',.97,1.12,1.06,1.25),evka=('l',.92,.88,.95,1.1),guard=('j',.92,.82,.90,.9))
def speak(who,txt):
    m,sp,f,fm,r=V[who]
    if m=='j':txt=txt.translate(str.maketrans({'ľ':'l','Ľ':'L','ä':'e','ĺ':'l','ŕ':'r','ô':'o'})) if 0 else txt.translate(str.maketrans({'ľ':'l','Ľ':'L','ä':'e'}))
    t=lili() if m=='l' else jirka();a=t.generate(txt,sid=0,speed=sp);x=np.array(a.samples,np.float32);sr=a.sample_rate
    if (f,fm,r)!=(1.,1.,1.):x=shift(x,sr,f,fm,r)
    x=x/max(1e-4,np.abs(x).max())*.85;return x.astype(np.float32),sr
