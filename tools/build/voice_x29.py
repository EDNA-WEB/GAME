"""Hlasy pre v0.85: doplní game/a/voice_x.json. Vstup: tools/build/lines77.json [[kto, anglicky, česky]]"""
import base64, json, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/g')
import tts7 as tts
tts.V.update(rich=(27, .95, .93, .97, 1.08), brun=(15, .92, .82, .94, 1.12), mill=tts.V["gran"], boyd=(17, .93, .84, .93, 1.12), med1=(16, .95, .92, .97, 1.), med2=(12, 1.0, .88, .95, 1.), trev=(14, .90, .80, .92, 1.15), teod=(11, 1.0, 2.0, 1.2, 1.15), mdad=(11, .9, .78, .92, 1.05), tuck=(15, 1.0, .97, 1.0, 1.0), hay=(6, 1.0, 1.0, 1.0, 1.0), kidn=(17, .88, .78, .92, 1.1), oper=(2, 1.0, 1.03, 1.0, 1.0), mmom=(4, .97, 1.06, 1.0, 1.0))
tts.V.update(taxi=(21,1.02,1.02,1.0,1.2),door=(23,.92,.80,.90,1.),fred=(20,.92,.88,.94,1.2),gson=(13,1.02,1.72,1.15,1.15),tea=(6,1.0,1.,1.,1.))
tts.V.update(pa13=(16,.94,.9,.95,1.1),ma13=(4,.98,1.02,1.0,1.0),wo13=(6,1.02,1.08,1.02,1.0))
tts.V.update(mric=(2,1.04,1.05,1.0,1.05))
tts.V.update(gbk=(6,1.0,1.28,1.08,1.1))
ALT = {}
WH = ()
P = 'game/a/voice_x.json'
M = json.load(open(P))
for w, t, _ in json.load(open('tools/build/lines77.json')):
    if f'{w}|{t}' in M: continue
    if w == 'dad' and 'EDWARD' in t: ALT[t] = t.replace('EDWARD', 'Edward')
    if w == 'kid': M[f'{w}|{t}'] = [0]; continue
    x, sr = tts.speak(w, ALT.get(t, t)); a = np.abs(x); k = np.where(a > .02)[0]; x = x[max(0, k[0] - 600):k[-1] + 2500]
    x = x * np.minimum(1, (len(x) - np.arange(len(x))) / 1500); sf.write('/tmp/tv.wav', x, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/tv.wav', '-af', f'highpass=f={260 if w in WH else 70},acompressor=threshold=-20dB:ratio=3:makeup=2,loudnorm=I={-22 if w in WH else -17}:TP=-2,aresample=24000', '-ac', '1', '-b:a', '40k', '/tmp/tv.mp3'], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', '/tmp/tv.mp3'], capture_output=True, text=True).stdout)
    M[f'{w}|{t}'] = [round(d, 2), base64.b64encode(open('/tmp/tv.mp3', 'rb').read()).decode()]
    print(round(d, 1), w, t, flush=True)
json.dump(M, open(P, 'w'), ensure_ascii=False)
