"""Hluk plnej jedálne: veľa zmiešaných hlasov, príbory a ozvena. Výstup game/a/babble.mp3 (slučka 14 s)"""
import json, base64, gzip, subprocess, numpy as np, glob
R = np.random.default_rng(4); SR = 24000; N = SR * 14; V = {}
for p in sorted(glob.glob('game/a/voice*.json')):
    q = json.load(open(p)); q = json.loads(gzip.decompress(base64.b64decode(q[0]))) if isinstance(q, list) else q; V.update(q)
W = 'vk1 vg1 vg2 vb3 b2 b3 lin mike kelk maya patr cu2 csh'.split()
K = [k for k in V if k.split('|')[0] in W and isinstance(V[k], list) and len(V[k]) > 1 and V[k][0] > 1.2]; print(len(K))
L = np.zeros((N, 2), np.float32)
for k in R.choice(K, min(150, len(K)), replace=False):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', '-', '-f', 'f32le', '-ac', '1', '-ar', str(int(SR * R.uniform(.86, 1.12))), '-'], input=base64.b64decode(V[k][1]), capture_output=True).stdout, np.float32)
    near = R.random() < .16; g = R.uniform(.5, .8) if near else R.uniform(.14, .34); p = R.uniform(.15, .85); i = (R.integers(N) + np.arange(len(a))) % N
    if not near: a = np.convolve(a, np.ones(9) / 9, 'same')
    np.add.at(L[:, 0], i, a * g * (1 - p)); np.add.at(L[:, 1], i, a * g * p)
for _ in range(70): # príbory a tácky
    n = int(SR * .16); t = np.arange(n) / SR; f = R.uniform(1900, 5200); a = sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * R.uniform(35, 90)) for m in (1, 1.52, 2.31)) * R.uniform(.02, .07); p = R.uniform(.1, .9); i = (R.integers(N) + np.arange(n)) % N
    np.add.at(L[:, 0], i, a * (1 - p)); np.add.at(L[:, 1], i, a * p)
n = int(SR * 1.1); h = R.normal(size=(n, 2)) * np.exp(-np.arange(n) / SR * 5.5)[:, None]; h /= np.sqrt((h ** 2).sum(0)) # ozvena haly, kruhovo
F = np.fft.rfft; O = np.stack([np.fft.irfft(F(L[:, c]) * F(h[:, c], N), N) for c in (0, 1)], 1); X = L + O * .55; X = X / np.abs(X).max() * .9
# mp3 nemá presnú slučku: hra prelína konce
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'highpass=f=140,lowpass=f=7000,acompressor=threshold=-18dB:ratio=3:makeup=2', '-b:a', '64k', 'game/a/babble.mp3'], input=np.concatenate([X, X[:SR]]).astype(np.float32).tobytes(), check=True)
