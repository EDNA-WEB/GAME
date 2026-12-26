"""Zvuková stopa scény s autom a roklinou: hudba (MIDI, FluidR3), motor, pneumatiky, náraz, výbuch. Výstup game/a/roklina.mp3 a WAV vrstvy."""
import subprocess, sys, numpy as np, soundfile as sf, mido
from scipy.signal import butter, sosfilt, fftconvolve
W = '/tmp/vid/mus/'; SR = 44100; R = np.random.default_rng(3)
D = [5.4,4.2,3.4,5.6,3.6,2.9,3.5,4,1.7,2,3,3.2,5,2,5.6,2.6,2.3,3.4,3.5,1.7,3,2.5,1.1,2.3,.85,1.5,7.2,11.5]
import os, json
if os.environ.get('DUR'): D = json.loads(os.environ['DUR'])  # presné dĺžky záberov vo videu
S = {}; t = 0
for i, d in enumerate(D): S[6 + i] = t; t += d
END = t; N = int((END + .3) * SR); T = np.arange(N) / SR
# ---------------------------------------------------------------- hudba
mid = mido.MidiFile(ticks_per_beat=960); EV = []
def prog(ch, p, vol=100, pan=64, rev=60):
    EV.append((0, 0, mido.Message('program_change', channel=ch, program=p))); 
    for c, v in ((7, vol), (10, pan), (91, rev)): EV.append((0, 1, mido.Message('control_change', channel=ch, control=c, value=v)))
def n(ch, t, d, p, v):
    for q in (p if isinstance(p, (list, tuple)) else [p]):
        a = max(0, t + R.normal(0, .004)); EV.append((a, 3, mido.Message('note_on', channel=ch, note=int(q), velocity=int(np.clip(v + R.integers(-4, 5), 1, 127))))); EV.append((a + d, 2, mido.Message('note_off', channel=ch, note=int(q))))
def cc(ch, c, t0, t1, a, b):
    for k in range(25): EV.append((t0 + (t1 - t0) * k / 24, 1, mido.Message('control_change', channel=ch, control=c, value=int(a + (b - a) * k / 24))))
PZ, BN, CL, STR, TR, HN, TB, CEL, DR, CLO, CHO, TIM, TRB, OB, PN = 0, 1, 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12, 13, 14
for a in ((PZ,45,112,52),(BN,70,104,76),(CL,71,92,46),(STR,48,96,64),(TR,44,96,60),(HN,60,100,44),(TB,58,96,80),(CEL,8,96,70,90),(CLO,42,110,72),(CHO,52,84,64,100),(TIM,47,110,64),(TRB,57,96,84),(OB,68,96,54,90),(PN,0,96,60,90)): prog(*a)
EV.append((0, 0, mido.Message('program_change', channel=9, program=48)))
# A: prešibaný ironický pochod, d mol, 112 úderov
b = 60 / 112; bars = [[38,45,'m'],[38,45,'m'],[43,38,'g'],[45,40,'A'],[38,45,'m'],[34,41,'B'],[43,45,'A'],[38,45,'m'],[38,45,'m'],[43,38,'g'],[45,40,'A']]
CH = dict(m=[62,65,69], g=[62,67,70], A=[61,64,69], B=[62,65,70])
MEL = [[(0,.5,62),(.75,.25,62),(1,.5,65),(1.5,.5,69),(2,1,68),(3,.5,69)],[(0,.5,74),(.5,.5,73),(1,.5,69),(1.5,.5,65),(2,1.4,62)],[(0,.5,67),(.75,.25,67),(1,.5,70),(1.5,.5,74),(2,1,73),(3,.5,74)],[(0,.5,76),(.5,.5,73),(1,.5,69),(1.5,.5,64),(2,1.4,61)],[(0,.5,62),(.75,.25,62),(1,.5,65),(1.5,.5,69),(2,1,68),(3,.5,69)],[(0,.5,77),(.5,.5,74),(1,.5,70),(1.5,.5,69),(2,1.4,65)],[(0,.5,67),(.5,.5,70),(1,.5,69),(1.5,.5,64),(2,.5,61),(2.5,.5,64)],[(0,1.5,62)],[(0,.5,62),(.75,.25,62),(1,.5,65),(1.5,.5,69),(2,1,68),(3,.5,69)],[(0,.5,70),(.5,.5,69),(1,.5,67),(1.5,.5,65),(2,1,64),(3,.5,62)],[(0,.5,61),(.5,.5,64)]]
for i, (r, q, c) in enumerate(bars):
    t0 = i * 4 * b
    if t0 > 21.6: break
    for k in range(4):
        n(PZ, t0 + k * b, .2, (r if k % 2 == 0 else q) + 0, 88); 
        if t0 + (k + .5) * b < 22: n(PZ, t0 + (k + .5) * b, .16, CH[c], 58)
    if i >= 1:
        for o, l, p in MEL[i - 1]:
            if t0 + o * b > 21.9: break
            n(BN, t0 + o * b, l * b * .75, p - 12, 92); 
            if i > 4: n(CL, t0 + o * b, l * b * .7, p, 70)
f_ = S[9] + 2.62 # prostredník: krátke "ta-dá" plechov
n(TIM, f_, .6, 38, 118); n(TB, f_, .16, [50, 57, 62], 92); n(TB, f_ + .24, .7, [49, 55, 61, 64], 100); n(DR, f_ + .24, .3, 49, 58)
# B: šmyk a útek, 150 úderov
B0 = S[11] + .15; b = .4; k = 0
n(DR, B0, 1, 49, 96); n(TIM, B0, 1, 38, 120); n(TB, B0, .5, [38, 50, 57], 110)
def drive(t0, t1, root, v, br=0):
    t = t0; k = 0
    while t < t1 - .05:
        p = root[(k // 16) % len(root)]; x = [0, 0, 12, 0, 1, 0, 12, 0, 0, 0, 12, 0, 3, 1, 0, -2][k % 16]
        n(CLO, t, .085, p + x, v + 14 * (k % 4 == 0)); n(STR, t, .08, p + 12 + x, v - 18)
        if k % 8 == 0: n(TIM, t, .3, p, v + 8); n(DR, t, .1, 36, v)
        if k % 8 == 4: n(DR, t, .1, 40, v - 14)
        if k % 2 == 0: n(DR, t, .05, 42, v - 40)
        if br and k % 16 in (0, 6, 12): n(TB, t, .16, [p + 12, p + 19, p + 24], v - 4)
        t += b / 4 * 1.0; k += 1
drive(B0, S[13] - .05, [38, 41, 36], 88, 1)
n(TB, S[12] + 1.0, 1.1, [50, 53, 57, 62], 104); n(HN, S[12] + 1.0, 1.1, [50, 57], 104)
# dieťa: nevinná melódia, pod ňou hrozba
for i, (o, p) in enumerate([(0,74),(.31,77),(.62,81),(.93,77),(1.24,79),(1.55,76),(1.86,74),(2.48,74),(2.79,77),(3.1,81),(3.41,84)]): n(CEL, S[13] + o, .5, p, 74 - 2 * i)
n(TR, S[13] + 1.4, S[15] - S[13] - 1.2, [38, 39], 80); cc(TR, 11, S[13] + 1.4, S[15] + .1, 18, 127); n(TIM, S[14], .1, 38, 70)
for k in range(12): n(TIM, S[14] + k * S[14] * 0 + k * .142, .12, 38, 60 + 5 * k)
j = S[15] + .5; n(DR, j, 1.4, 49, 108); n(TB, j, .4, [38, 44, 50, 56], 118); n(TIM, j, 1, 38, 124); n(HN, j, .7, [50, 56], 112); cc(TR, 11, j + .1, j + .15, 0, 0)
drive(S[16] + .02, S[17] - .02, [38], 78, 1)
for o, p in ((.25, 58), (.7, 57), (1.15, 56), (1.6, 50)): n(BN, S[17] + o, .38 if p > 50 else 1.0, p - 6, 96)
n(PZ, S[17] + 2.75, .3, [38, 50], 92)
# C: horská cesta, stále tesnejšie
c0, c1 = S[18], S[31]
n(STR, c0, 11, [38, 45], 58); cc(STR, 11, c0, c0 + 3, 20, 110); n(CHO, c0 + 1, 6, [50, 57], 56)
t = c0 + .4; k = 0
RT = [(c0, 38), (S[20], 38), (S[21], 41), (S[22], 40), (S[23], 38), (S[24], 39), (S[26], 41), (S[27], 43), (S[29], 44)]
while t < c1 - .04:
    u = (t - c0) / (c1 - c0); st = .205 - .075 * u; p = [q for a, q in RT if a <= t + .01][-1]
    x = [0, 12, 7, 12, 1, 12, 7, 12][k % 8]; v = 50 + 58 * u; n(CLO, t, st * .8, p + x, v)
    if u > .35: n(STR, t, st * .8, p + 12 + x, v - 14)
    if u > .6 and k % 4 == 0: n(TIM, t, .2, p, v)
    if u > .5 and k % 8 == 0: n(DR, t, .2, 36, v + 6)
    if u > .72 and k % 8 in (0, 3, 6): n(TB, t, st, [p + 12, p + 18, p + 24], v - 8)
    t += st; k += 1
for a, z, p, v in ((S[20], S[21], [62, 65], 48), (S[21], S[23], [65, 68], 58), (S[23], S[24], [62, 63], 66), (S[24], S[26], [63, 66], 74), (S[26], S[27], [65, 68, 71], 86), (S[27], S[29], [67, 70, 73], 98), (S[29], c1, [68, 71, 74, 77], 112)): n(TR, a, z - a, p, v); cc(TR, 11, a, z, 70, 120)
n(CHO, S[26], S[31] - S[26], [50, 56, 62], 100); n(HN, S[27], S[31] - S[27], [43, 49], 104)
# D: po páde
d0 = S[33] - 1.4
n(STR, d0, 5, [38, 45, 53], 44); n(STR, d0 + 5, 4, [34, 46, 53], 46); n(STR, d0 + 9, 3.6, [38, 45, 50], 40); cc(STR, 11, d0, d0 + 2, 10, 90); cc(STR, 11, d0 + 10.2, d0 + 12.6, 90, 8)
for o, l, p in ((1.0, 1.1, 62), (2.2, .5, 65), (2.8, 1.3, 69), (4.2, .5, 68), (4.8, 1.0, 69), (5.9, .5, 74), (6.5, 1.6, 73), (8.2, .5, 69), (8.8, .5, 65), (9.4, 2.4, 62)): n(OB, d0 + o, l, p, 72)
for o, p in ((1.0, 86), (2.8, 81), (4.8, 77), (6.5, 82), (8.8, 81), (9.9, 74)): n(CEL, d0 + o, .8, p, 40)
n(PZ, END - 1.55, .2, [38, 50], 66); n(PZ, END - 1.2, .3, [38, 50], 78)
tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); EV.sort(key=lambda e: (e[0], e[1])); p = 0
for a, _, m in EV: q = int(a * 1920); tr.append(m.copy(time=max(0, q - p))); p = max(p, q)
mid.save(W + 'm.mid')
subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-r', str(SR), '-F', W + 'm.wav', '-R', '1', '/usr/share/sounds/sf2/FluidR3_GM.sf2', W + 'm.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
M, _ = sf.read(W + 'm.wav', dtype='float32'); M = np.pad(M, ((0, max(0, N - len(M))), (0, 0)))[:N]
cut = np.ones(N, 'f4'); i = int(S[31] * SR); q = int((S[33] - 1.45) * SR); cut[i:q] = np.exp(-np.arange(q - i) / SR * 14); M *= cut[:, None]; M /= np.abs(M).max()
# ---------------------------------------------------------------- zvuky
def bp(x, a, b_, o=2): return sosfilt(butter(o, [a, b_], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'highpass', fs=SR, output='sos'), x)
def cur(P): return np.interp(T, [a for a, _ in P], [v for _, v in P]).astype('f4')
nz = lambda m: R.normal(size=m).astype('f4'); s = S
X = np.zeros((N, 2), 'f4')
def add(t0, x, g=1, pan=0):
    i = int(t0 * SR); x = x[:max(0, N - i)]; X[i:i + len(x), 0] += x * g * np.sqrt((1 - pan) / 2) * 1.41; X[i:i + len(x), 1] += x * g * np.sqrt((1 + pan) / 2) * 1.41
# motor: jednotlivé zážihy cez rezonanciu výfuku
rpm = cur([(0,0),(1.5,0),(1.52,1500),(2.1,820),(s[9]+.2,820),(s[9]+4.2,1500),(s[9]+4.7,850),(s[11],900),(s[11]+.25,4700),(s[12]+.9,5200),(s[12]+1.3,3000),(s[12]+2.0,2600),(s[12]+2.2,5000),(s[12]+3.0,5600),(s[12]+3.2,3600),(s[13],4000),(s[13]+1.6,3200),(s[14],4300),(s[15],5200),(s[15]+.5,5200),(s[15]+.8,4300),(s[16],4300),(s[17],3900),(s[17]+3,3300),(s[18],3600),(s[19]+.9,4300),(s[19]+1.1,3700),(s[20],3500),(s[21],3600),(s[22],4300),(s[24],4200),(s[27],4600),(s[31],5000)])
vol = cur([(0,0),(1.49,0),(1.5,.45),(2.2,.17),(s[7],.13),(s[8],.12),(s[9],.11),(s[10],.08),(s[11],.12),(s[11]+.2,.55),(s[12],.6),(s[12]+1.2,.62),(s[12]+2.4,.6),(s[12]+3.5,.12),(s[13],0),(s[13]+1.6,0),(s[13]+4,.10),(s[14]+.01,.16),(s[15],.45),(s[15]+.55,.95),(s[15]+.9,.4),(s[15]+2,.12),(s[16]-.01,.12),(s[16],.42),(s[17]-.01,.42),(s[17],.12),(s[17]+2.4,0),(s[18],.03),(s[18]+4.9,.1),(s[19],.12),(s[19]+.95,.85),(s[19]+1.3,.4),(s[20]-.01,.14),(s[20],.12),(s[23],.12),(s[24],.15),(s[27],.22),(s[31]-.01,.32),(s[31],0)])
ph = np.cumsum(rpm / 30 / SR); fire = np.where(np.diff(np.floor(ph)) > 0)[0]; e = np.zeros(N, 'f4'); cyl = [1, .82, .95, .76]
for k, i in enumerate(fire): e[i] = cyl[k % 4] * R.uniform(.86, 1.12) * (1 if rpm[i] > 1200 else R.uniform(.7, 1.2))
m = int(.09 * SR); u = np.arange(m) / SR; ir = sum(a * np.sin(2 * np.pi * f * u + p) * np.exp(-u * d) for f, a, d, p in ((78,1,46,0),(156,.75,60,.6),(292,.42,85,1.1),(455,.22,110,.3),(820,.10,160,.9))) + nz(m) * .10 * np.exp(-u * 130)
E1 = fftconvolve(e, ir)[:N]; load = cur([(0,.2),(s[11],.3),(s[11]+.3,1),(s[12]+3,1),(s[20],.45),(s[31],.6)]); E1 = np.tanh(E1 * 1.3) + bp(nz(N), 900, 3200) * .16 * load * (.5 + .5 * np.abs(np.sin(np.pi * ph))) 
inn = cur([(0,0),(s[20]-.01,0),(s[20],1),(s[31],1)]); E2 = lp(E1, 420); E1 = E1 * (1 - inn) + E2 * inn * 1.5; E1 /= np.abs(E1).max(); add(0, E1 * vol, .8)
# štartér
m = int(.8 * SR); u = np.arange(m) / SR; st = (bp(nz(m), 300, 1400) * .6 + np.sin(2 * np.pi * np.cumsum(190 + 25 * np.sin(2 * np.pi * 7.5 * u)) / SR) * .25) * (.35 + .65 * np.abs(np.sin(np.pi * 7.5 * u))); add(.7, st, .30)
def thud(f=70, d=.25, c=700): m = int(d * 3 * SR); u = np.arange(m) / SR; return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.2 * np.exp(-u * 40))) / SR) * np.exp(-u / d * 3) + lp(nz(m), c) * np.exp(-u * 45) * .8
add(.02, thud(90, .2, 1600), .45)
# pneumatiky: trenie = viac blízkych tónov, ktorým kolíše výška, + úzky šum
def sq(d, P, A):
    m = int(d * SR); u = np.arange(m) / SR; f = np.interp(u, *zip(*P)); a = np.interp(u, *zip(*A)); o = np.zeros(m); j = lp(nz(m), 14) ; j /= np.abs(j).max(); j2 = lp(nz(m), 45); j2 /= np.abs(j2).max()
    for k, g in ((1, 1), (1.013, .8), (1.49, .32), (2.02, .5), (2.05, .3), (3.03, .16)): o += g * np.sin(2 * np.pi * np.cumsum(f * k * (1 + .045 * j + .02 * j2)) / SR + R.uniform(0, 6))
    am = lp(np.abs(nz(m)), 60); am = .55 + .45 * am / am.mean(); return (np.tanh(o * .9) * am * .6 + bp(nz(m), 700, 2600) * .7 + bp(nz(m), 2500, 7000) * .25) * a
add(s[11] + .12, sq(2.85, [(0,620),(.4,820),(2.8,900)], [(0,0),(.12,.8),(1.4,.62),(2.7,.75),(2.85,.7)]), .30, .1)
add(s[12], sq(3.3, [(0,900),(.8,780),(1.0,1080),(1.7,940),(2.05,700),(2.3,860),(3.2,760)], [(0,.7),(.75,.35),(.95,1.0),(1.75,1.0),(2.05,.45),(2.25,.8),(2.8,.35),(3.3,0)]), .36, .15)
add(s[26] + .1, sq(.7, [(0,700),(.7,640)], [(0,0),(.1,.5),(.7,0)]), .06); add(s[27] + 1.2, sq(1.3, [(0,760),(1.3,980)], [(0,0),(.3,.5),(1.3,.9)]), .12); add(s[29] + .5, sq(3.1, [(0,900),(2.6,1150)], [(0,.2),(1.7,.6),(2.6,1),(2.65,0),(3.1,0)]), .17)
# prejazd okolo dieťaťa a kamery
def whoosh(d, c, g=1): m = int(d * SR); u = np.arange(m) / SR; a = np.exp(-((u - c) / .16) ** 2) + .25 * np.exp(-((u - c - .25) / .4) ** 2); return (bp(nz(m), 180, 1500) + .5 * lp(nz(m), 140) * 2) * a * g
add(s[15], whoosh(2, .58), .9, -.1); add(s[19], whoosh(2, 1.0), .95, .15)
hn = int(1.05 * SR); u = np.arange(hn) / SR; h = sum(np.tanh(2.2 * np.sin(2 * np.pi * f * u)) for f in (392, 494)); add(s[14] + .45, bp(h, 350, 3200) * np.minimum(1, u * 60) * np.minimum(1, (1.05 - u) * 25), .16)
# lopta
for k in range(7): add(s[13] + k * .62, thud(135, .07, 900), .34, -.2)
m = int(.25 * SR); u = np.arange(m) / SR; add(s[15] + .51, nz(m) * np.exp(-u * 60) + bp(nz(m), 500, 1800) * np.exp(-u * 26), .75, -.1)
# vietor a cesta
w = cur([(0,0),(s[18],.05),(s[18]+5,.18),(s[19],.2),(s[20]-.01,.25),(s[20],.16),(s[24],.2),(s[27],.3),(s[30],.45),(s[31]-.01,.6),(s[31],0),(s[32],.0),(s[32]+1.5,.10),(s[33],.10),(END,.10)]); a = lp(nz(N), 260) * 2.6 + bp(nz(N), 300, 1100) * .7; g = lp(np.abs(nz(N)), 1.2); g = .6 + .4 * g / g.mean(); c = lp(nz(N), 260) * 2.6 + bp(nz(N), 300, 1100) * .7; X[:, 0] += a * w * g * .5; X[:, 1] += c * w * g * .5
# noc na ulici
am = cur([(0,.5),(s[18]-1,.5),(s[18],0),(s[32]+1,0),(s[33],.35),(END,.35)]); u = T; cr = np.sin(2 * np.pi * 4300 * u) * (np.sin(2 * np.pi * 27 * u) > .1) * (np.sin(2 * np.pi * 1.1 * u) > .25); X[:, 1] += lp(cr, 6000) * am * .010; X[:, 0] += np.sin(2 * np.pi * 3900 * u) * (np.sin(2 * np.pi * 24 * u) > .2) * (np.sin(2 * np.pi * .83 * u + 1) > .4) * am * .008
# pedál
for a, g in ((1.08, 1), (2.36, 1)): add(s[23] + a, thud(62, .16, 500), .55 * g); add(s[23] + a + .08, bp(nz(int(.4 * SR)), 1500, 4200) * np.exp(-np.arange(int(.4 * SR)) / SR * 9), .05)
for k in range(5): add(s[25] + .185 + k * .3696, thud(66, .12, 600), .55)
# srdce
t = s[26]
while t < s[31] - .2: add(t, lp(thud(48, .18, 120), 160), .8); add(t + .19, lp(thud(44, .16, 110), 150), .5); t += .74 - .22 * (t - s[26]) / (s[31] - s[26])
for k in range(5): m = int(.09 * SR); add(s[28] + k / 4.5, np.tanh(2 * np.sin(2 * np.pi * 1900 * np.arange(m) / SR)), .05)
# náraz
def metal(d, F, dec): m = int(d * SR); u = np.arange(m) / SR; return sum(R.uniform(.4, 1) * np.sin(2 * np.pi * f * u + R.uniform(0, 6)) * np.exp(-u * dec * R.uniform(.6, 1.6)) for f in F)
c = s[31]; m = int(1.5 * SR); u = np.arange(m) / SR; add(c, thud(46, .6, 900), 1.9); add(c, (nz(m) * np.exp(-u * 13) + bp(nz(m), 900, 5200) * np.exp(-u * 6) * 1.2), .8)
for k in range(16): a = R.uniform(0, .75) ** 1.5; add(c + a, metal(.9, R.uniform(280, 4200, 7), 9) / 5, .55 * (1 - a * .8), R.uniform(-.7, .7)); add(c + a, bp(nz(int(.2 * SR)), 1800, 9000) * np.exp(-np.arange(int(.2 * SR)) / SR * 30), .45 * (1 - a), R.uniform(-.8, .8))
# poklica: kotúľa sa a zakrúti
HF = np.array([1180, 1765, 2390, 3180, 4050, 5230]); t = s[32]
while t < s[32] + 1.7: add(t, metal(.22, HF * R.uniform(.98, 1.02), 22) / 4, .16, -.2); t += .15 * R.uniform(.8, 1.2)
dl = .19
while dl > .028: add(t, metal(.4, HF * R.uniform(.985, 1.015), 12) / 4, .24, .05); add(t, thud(210, .03, 2500), .10); t += dl; dl *= .915
# výbuch v rokline
c = s[32] + 4.35; m = int(6 * SR); u = np.arange(m) / SR; x = np.sin(2 * np.pi * np.cumsum(30 + 60 * np.exp(-u * 5)) / SR) * np.exp(-u * 1.3) * 1.5 + lp(nz(m), 130) * 7 * np.exp(-u * 1.0) + lp(nz(m), 700) * 2.2 * np.exp(-u * 3.4) + nz(m) * .5 * np.exp(-u * 16); add(c, np.tanh(x * 1.1), 1.35)
for a, g in ((.55, .35), (1.15, .22), (1.9, .12)): add(c + a, lp(np.tanh(x), 300), g, R.uniform(-.6, .6)) # ozvena údolia
cr = np.zeros(N, 'f4')
for i in R.uniform(c + .8, END, 260): j = int(i * SR); q = min(N - j, int(.02 * SR)); cr[j:j + q] += nz(q) * np.exp(-np.arange(q) / SR * 260) * R.uniform(.1, 1)
X += (bp(cr, 700, 6000) * cur([(0,1),(s[33],1),(END,.25)]) * .30)[:, None]
rv = int(1.6 * SR); I = np.stack([nz(rv), nz(rv)], 1) * np.exp(-np.arange(rv) / SR * 4.2)[:, None]; I = np.stack([lp(I[:, 0], 3500), lp(I[:, 1], 3500)], 1); I /= np.sqrt((I ** 2).sum(0)); wet = np.stack([fftconvolve(X[:, k], I[:, k])[:N] for k in (0, 1)], 1); X = X + wet * .16
fd = np.clip((END - .02 - T) / 1.0, 0, 1)[:, None]; mg = cur([(0,.85),(s[11],.85),(s[11]+.3,.6),(s[13],.6),(s[13]+.1,1.0),(s[15],.75),(s[16],.7),(s[17],.9),(s[18],1.5),(s[21],1.3),(s[24],1.0),(s[27],.7),(s[31],.66),(s[31]+.4,.6),(s[33]-1.4,1.2),(END,1.3)])
sf.write(W + 'x.wav', X, SR); sf.write(W + 'mu.wav', M, SR)
Z = np.tanh((X * .62 + M * mg[:, None] * 1.0) * 1.45) * fd; Z = Z / np.abs(Z).max() * .92; sf.write(W + 'z.wav', Z.astype('f4'), SR); print(END, {k: round(v, 2) for k, v in S.items()})
if not os.environ.get('DUR'): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', W + 'z.wav', '-b:a', '160k', '/home/claude/repo/game/a/roklina.mp3'], check=True)
