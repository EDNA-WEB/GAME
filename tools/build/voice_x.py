import sys;sys.path.insert(0,'/home/claude/g')
import tts7 as tts,json,subprocess,base64,numpy as np,soundfile as sf
M={}
for t in json.load(open('tools/build/tourlines.json')):
    x,sr=tts.speak('kid',t);a=np.abs(x);k=np.where(a>.02)[0];x=x[max(0,k[0]-600):k[-1]+2500];x=x*np.minimum(1,(len(x)-np.arange(len(x)))/1500);sf.write('/tmp/tv.wav',x,sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/tv.wav','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=3:makeup=2,loudnorm=I=-17:TP=-2,aresample=24000','-ac','1','-b:a','40k','/tmp/tv.mp3'],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','/tmp/tv.mp3'],capture_output=True,text=True).stdout);M['kid|'+t]=[round(d,2),base64.b64encode(open('/tmp/tv.mp3','rb').read()).decode()];print(round(d,1),t)
json.dump(M,open('game/a/voice_x.json','w'),ensure_ascii=False)
