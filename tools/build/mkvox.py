from voices import S
import tts7 as tts,json,os,hashlib,subprocess,gzip,base64,numpy as np,soundfile as sf
os.makedirs('vox/o',exist_ok=True);M={}
FIX={}
for w,t in sorted(S):
    if t in('stopped.','is mine now!'):continue
    p='vox/o/'+hashlib.md5((w+t+str(tts.V[w])).encode()).hexdigest()[:12]
    if not os.path.exists(p+'.mp3'):
        q=t
        for a,b in FIX.items():q=q.replace(a,b)
        if not q[-1] in '.!?…':q+='.'
        x,sr=tts.speak(w,q);a=np.abs(x);k=np.where(a>.02)[0];x=x[max(0,k[0]-600):k[-1]+2500];x=x*np.minimum(1,(len(x)-np.arange(len(x)))/1500)
        sf.write(p+'.wav',x,sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-af',('highpass=f=420,lowpass=f=3100,volume=9dB,asoftclip=type=tanh,' if w=='rus' else '')+'highpass=f=70,acompressor=threshold=-20dB:ratio=3:makeup=2,loudnorm=I=-17:TP=-2,aresample=24000','-ac','1','-b:a','40k',p+'.mp3'],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p+'.mp3'],capture_output=True,text=True).stdout)
    M[w+'|'+t]=[round(d,2),base64.b64encode(open(p+'.mp3','rb').read()).decode()]
g=gzip.compress(json.dumps(M,ensure_ascii=False).encode(),6);open('web/a/voice.json','w').write(json.dumps([base64.b64encode(g).decode()]));print(len(M),sum(v[0] for v in M.values()),os.path.getsize('web/a/voice.json')/1e6)
