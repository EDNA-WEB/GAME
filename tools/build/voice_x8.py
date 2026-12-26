"""Hlasy pre v0.45 (kapitola 4): doplní game/a/voice_x.json. Vstup: tools/build/lines45.json [[kto, anglicky, česky]]"""
import base64, json, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/g')
import tts7 as tts
tts.V.update(emi=(4, .98, 1.5, 1.14, 1.15), grd2=(11, .96, .84, .94, 1.05))
P = 'game/a/voice_x.json'
M = json.load(open(P))
for w, t, _ in json.load(open('tools/build/lines45.json')):
    if f'{w}|{t}' in M: continue
    if w == 'kid': M[f'{w}|{t}'] = [0]; continue
    x, sr = tts.speak(w, t); a = np.abs(x); k = np.where(a > .02)[0]; x = x[max(0, k[0] - 600):k[-1] + 2500]
    x = x * np.minimum(1, (len(x) - np.arange(len(x))) / 1500); sf.write('/tmp/tv.wav', x, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/tv.wav', '-af', 'highpass=f=70,acompressor=threshold=-20dB:ratio=3:makeup=2,loudnorm=I=-17:TP=-2,aresample=24000', '-ac', '1', '-b:a', '40k', '/tmp/tv.mp3'], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', '/tmp/tv.mp3'], capture_output=True, text=True).stdout)
    M[f'{w}|{t}'] = [round(d, 2), base64.b64encode(open('/tmp/tv.mp3', 'rb').read()).decode()]
    print(round(d, 1), w, t, flush=True)
json.dump(M, open(P, 'w'), ensure_ascii=False)
