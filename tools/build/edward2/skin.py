"""Nový Edward: jemnejšia hlava a ruky (Loop delenie) a maľovaná tvár. Výstup: game/a/ed2_skin.json, ed2_face.jpg, ed2_faceh.jpg"""
import numpy as np, json, cv2, cairocffi as cairo
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from gen import level, c2e, e2c, CH, OUTN, EC, ER, P, OUT, pack, normals, ss, lerp, norm, hairline, HC
rng = np.random.default_rng(3)
sk = P(0); pos = sk['position'].astype(float); F = sk['ix'].reshape(-1, 3).astype(int); uv = sk['uv'].astype(float)
MO = [sk[f'm{j}'].reshape(-1, 3).astype(float) for j in range(10)]
W = np.zeros((len(pos), 64)); 
for b in range(4): np.add.at(W, (np.arange(len(pos)), sk['skinIndex'][:, b]), sk['skinWeight'][:, b] / 255.)

def cen(): return pos[F].mean(1)
c = cen(); used = np.zeros(len(pos), bool)
head = (c[:, 2] > 1.14); hand = abs(c[:, 0]) > .345
pos, uv, W, MO, F = level(pos, uv, W, MO, F, head | hand)
c = cen(); face = (c[:, 2] > 1.165) & (c[:, 1] < -.075) & (c[:, 2] < 1.30) | (abs(c[:, 0]) > .072) & (c[:, 2] > 1.20) & (c[:, 2] < 1.28) & (c[:, 1] > -.085) & (c[:, 1] < -.01)
pos, uv, W, MO, F = level(pos, uv, W, MO, F, face)
key = np.round(pos * 2e5).astype(np.int64); _, w = np.unique(key, axis=0, return_inverse=True); w = w.ravel()
nw = np.zeros((w.max() + 1, 3)); fn = np.cross(pos[F[:, 1]] - pos[F[:, 0]], pos[F[:, 2]] - pos[F[:, 0]])
for k in range(3): np.add.at(nw, w[F[:, k]], fn)
N = norm(nw)[w]; o = np.argsort(-W, 1)[:, :4]; v = np.take_along_axis(W, o, 1); v /= v.sum(1, keepdims=True); q = np.round(v * 255).astype(int); q[:, 0] += 255 - q.sum(1)
ear = (abs(pos[:, 0]) > .0745) & (pos[:, 2] < 1.28) & (pos[:, 1] > -.085) & (pos[:, 1] < -.015)
scalp = np.clip(ss(-.004, .010, hairline(pos)) * (pos[:, 2] > 1.19) * ((N * norm(pos - HC)).sum(1) > 0) * ~ear, 0, 1)
sc = max(abs(m).max() for m in MO) / 32000
print('koža', len(pos), len(F), 'mierka', sc)
q8 = lambda n: np.c_[np.round(n * 127), np.zeros(len(n))].astype('i1')
res = dict(position=pos.astype('f4'), normal=q8(N), uv=uv.astype('f4'), scalp=(scalp * 255).astype('u1'), can=c2e(pos).astype('f4'), index=F.astype('u2' if len(pos) < 65536 else 'u4').ravel(), skinIndex=o.astype('u1'), skinWeight=q.astype('u1'))
for j, m in enumerate(MO): res[f'm{j}'] = np.round(m / sc).astype('i2')
json.dump(dict(skin=pack(res), mo=sc, eye=EC.tolist(), er=float(ER)), open(OUT + OUTN + 'skin.json', 'w'))

# ================================================================ tvár: maľba v kolmom priemete spredu
S = 2048; X0, X1, Z0, Z1 = -.075, .075, 1.165, 1.325       # Edwardove súradnice; postava sa na ne prepočíta (can)
CAN = c2e(pos); H = int(round(S * (Z1 - Z0) / (X1 - X0))); PX = S / (X1 - X0)
def ras():
    dep = np.full((H // 2, S // 2), np.nan, 'f4'); h, s = dep.shape; sx = (CAN[:, 0] - X0) / (X1 - X0) * s; sy = (Z1 - CAN[:, 2]) / (Z1 - Z0) * h; D0 = np.full((h, s), 9., 'f4')
    for a, b, cc in F:
        if N[a, 1] > .25 or CAN[[a, b, cc], 2].max() < Z0: continue
        x, y = sx[[a, b, cc]], sy[[a, b, cc]]; x0, x1, y0, y1 = int(max(0, x.min())), int(min(s - 1, x.max() + 1)), int(max(0, y.min())), int(min(h - 1, y.max() + 1))
        if x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); D = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
        if abs(D) < 1e-9: continue
        u = ((X - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (Y - y[0])) / D; vv = ((x[1] - x[0]) * (Y - y[0]) - (X - x[0]) * (y[1] - y[0])) / D; m = (u >= -.01) & (vv >= -.01) & (u + vv <= 1.01)
        z = pos[a, 1] * (1 - u - vv) + pos[b, 1] * u + pos[cc, 1] * vv; q = D0[y0:y1 + 1, x0:x1 + 1]; m &= z < q; q[m] = z[m]
    return D0
D = ras(); hole = D > 8; D[hole] = np.nan
XX, ZZ = np.meshgrid(X0 + (np.arange(S) + .5) / PX, Z1 - (np.arange(H) + .5) / PX); AX = abs(XX)
from scipy.ndimage import distance_transform_edt
_, ii = distance_transform_edt(np.isnan(D), return_indices=True); fill = D[tuple(ii)]; bl = lambda a, s: cv2.GaussianBlur(a.astype('f4'), (0, 0), s)
conc = np.clip((bl(fill, 3) - bl(fill, 22)) * 120, 0, 1); conc2 = np.clip((bl(fill, 8) - bl(fill, 60)) * 40, 0, 1)      # priehlbiny
conc = cv2.resize(conc, (S, H), interpolation=cv2.INTER_CUBIC); conc2 = cv2.resize(conc2, (S, H), interpolation=cv2.INTER_CUBIC)
def noise(cell, oct=1):
    o = np.zeros((H, S), 'f4'); a = 1; t = 0
    for i in range(oct):
        n = rng.normal(0, 1, (int(H / cell) + 4, int(S / cell) + 4)).astype('f4'); o += a * cv2.resize(n, (S + int(4 * cell), H + int(4 * cell)), interpolation=cv2.INTER_CUBIC)[int(cell):int(cell) + H, int(cell):int(cell) + S]; t += a; a *= .55; cell = max(1.2, cell / 2.1)
    return o / t
g = lambda x, z, rx, rz: np.exp(-(((AX - x) / rx) ** 2 + ((ZZ - z) / rz) ** 2))
FC = dict(                                           # základ pleti, červeň líc, pehy, farba a sila obočia, pery, uhry
    ed2=dict(base=(231, 187, 163), red=1, fr=330, fk=1, brow=(1, 1, 1), bn=620, bt=1, lip=1, sp=0, br=0),
    b1=dict(base=(222, 176, 148), red=.55, fr=14, fk=.6, brow=(.62, .60, .60), bn=980, bt=1.45, lip=.8, sp=5, br=-.0016),
    b2=dict(base=(234, 184, 160), red=1.35, fr=90, fk=.8, brow=(1.75, 1.85, 1.9), bn=760, bt=1.35, lip=1.05, sp=16, br=-.0006),
    b3=dict(base=(237, 196, 174), red=1.0, fr=1050, fk=1.25, brow=(1.15, 1.45, 2.05), bn=560, bt=.95, lip=.95, sp=3, br=.0004))[CH]
base = np.array(FC['base'], 'f4'); C = np.ones((H, S, 3), 'f4') * base
mul = lambda k, col: C.__imul__(1 + k[..., None] * (np.array(col, 'f4') / base - 1))
mul(np.clip(.10 * noise(150, 3) + .06, 0, .5), (222, 150, 128)); mul(np.clip(.10 * noise(90, 3), 0, .5), (226, 196, 158))
mul(.52 * FC['red'] * g(.036, 1.226, .017, .015) * (1 + .18 * noise(40, 3)), (223, 142, 122)); mul(min(.75, .50 * FC['red']) * g(0, 1.223, .012, .011), (220, 145, 124)); mul(.16 * g(0, 1.172, .014, .008), (224, 158, 138))
mul(.30 * g(.0, 1.30, .05, .02), (236, 198, 166)); mul(.30 * g(.029, 1.2395, .013, .0035) + .15 * g(.017, 1.243, .006, .006), (196, 146, 140)); mul(.32 * g(.029, 1.2605, .014, .0045), (212, 148, 130))
mul(np.clip(conc * .75, 0, .8), (166, 96, 80)); mul(np.clip(conc2 * .35, 0, .5), (196, 134, 114)); mul(.8 * g(.0068, 1.2125, .0030, .0020), (110, 52, 44))
# pehy
fr = np.zeros((H, S), 'f4')
for _ in range(FC['fr']):
    x = rng.normal(0, .025 if FC['fr'] < 500 else .031); z = 1.2315 + rng.normal(0, .0085 if FC['fr'] < 500 else .017) + .10 * abs(x) * rng.normal(0, 1) * .3; ax = abs(x)
    if ax > .056 or ((ax - .028) / .0135) ** 2 + ((z - 1.2505) / .0075) ** 2 < 1.1: continue
    r = rng.uniform(.00022, .00060) * PX; cx, cy = (x - X0) * PX, (Z1 - z) * PX; R = int(r * 3 + 3); ix, iy = int(cx), int(cy)
    if ix < R or iy < R or ix > S - R - 1 or iy > H - R - 1: continue
    Y, X = np.mgrid[-R:R + 1, -R:R + 1]; fr[iy - R:iy + R + 1, ix - R:ix + R + 1] += FC['fk'] * rng.uniform(.12, .42) * np.exp(-((X * rng.uniform(.8, 1.2)) ** 2 + Y ** 2) / (r * r))
mul(np.clip(fr, 0, .55), (165, 104, 74))
# uhry a začervenané miesta
for _ in range(FC['sp']):
    x, z = rng.normal(0, .034), rng.choice([rng.normal(1.305, .008), rng.normal(1.205, .014)]); mul(.55 * np.exp(-((XX - x) ** 2 + (ZZ - z) ** 2) / rng.uniform(.0009, .0017) ** 2), (196, 92, 80))
# pery
ax = np.abs(XX); top = PchipInterpolator([0, .0042, .0085, .014, .0205, .0225], [1.1962, 1.1978, 1.1972, 1.1938, 1.1888, 1.1880])(np.clip(ax, 0, .0225)); bot = PchipInterpolator([0, .006, .012, .018, .0205, .0225], [1.1788, 1.1792, 1.1815, 1.1858, 1.1880, 1.1880])(np.clip(ax, 0, .0225))
lip = np.clip((np.minimum(top - ZZ, ZZ - bot)) / .0011 + .35, 0, 1) * (ax < .0215); lip = bl(lip, 11); wr = bl(rng.normal(0, 1, (H, S)), 1.0); wr = cv2.GaussianBlur(wr, (0, 0), sigmaX=2.2, sigmaY=26); wr /= wr.std()
mul(np.clip(.62 * FC['lip'] * lip, 0, 1), (203, 128, 118)); C *= (1 + .035 * lip * wr)[..., None]; line = np.exp(-((ZZ - (1.1885 - 9 * ax ** 2 * .35)) / .0007) ** 2) * (ax < .021); mul(.42 * bl(line, 2), (120, 50, 46))
# okraj oka: riasy a vlhký kútik
eye = np.where(np.isnan(cv2.resize(D, (S, H), interpolation=cv2.INTER_NEAREST)) & (AX < .045) & (AX > .012) & (ZZ > 1.24) & (ZZ < 1.262), 1., 0.).astype('f4')
if eye.sum() > 0:
    rim = np.clip(bl(eye, 5) * 1.8, 0, 1) * (1 - eye); mul(np.clip(rim, 0, 1) * np.clip((ZZ - 1.2505) / .003, .25, 1) * .75, (92, 52, 42)); mul(.35 * bl(eye, 22), (204, 128, 116))
# obočie z jednotlivých chĺpkov
sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, H); ct = cairo.Context(sf); ct.set_line_cap(cairo.LINE_CAP_ROUND)
bz = PchipInterpolator([.010, .018, .030, .040, .050, .054], [1.2645, 1.2668, 1.2698, 1.2706, 1.2672, 1.2645]); bw = PchipInterpolator([.010, .016, .028, .040, .050, .054], [.0016, .0026, .0025, .0019, .0010, .0004])
for sgn in (-1, 1):
    for _ in range(FC['bn']):
        t = rng.random() ** .9; x = lerp(.0095, .053, t); e = rng.uniform(-1, 1); z = float(bz(np.clip(x, .01, .054))) + FC['br'] * (1 - t) + e * FC['bt'] * float(bw(np.clip(x, .01, .054))); L = rng.uniform(.0032, .0058) * lerp(1, .7, t); an = lerp(1.25, .02, min(1, t * 1.7)) - e * .30 + rng.normal(0, .12)
        x1 = x + L * np.cos(an); z1 = z + L * np.sin(an) * .75; k = rng.uniform(.75, 1.15); ct.set_source_rgba(min(1, .165 * k * 1.0 * FC['brow'][0]), min(1, .24 * k * .95 * FC['brow'][1]), min(1, .36 * k * .9 * FC['brow'][2]), rng.uniform(.35, .75))
        ct.set_line_width(rng.uniform(.9, 2.1)); f_ = lambda a, b: ((sgn * a - X0) * PX, (Z1 - b) * PX); ct.move_to(*f_(x, z)); xm, zm = (x + x1) / 2, (z + z1) / 2 + .0004; ct.curve_to(*f_(xm, zm), *f_(xm, zm), *f_(x1, z1)); ct.stroke()
a = np.frombuffer(bytes(sf.get_data()), 'u1').reshape(H, S, 4).astype('f4'); br = a[..., 3:] / 255; soft = bl(br[..., 0], 14)[..., None] * .35; C = C * (1 - soft) + np.clip(np.array([120, 82, 62], 'f4') * np.array(FC['brow'][::-1]), 0, 205) * soft; C = C * (1 - br) + a[..., :3]
# výška: póry, jemná kresba, pery
n1 = bl(rng.normal(0, 1, (H, S)), 1.6); n1 /= n1.std(); n2 = bl(rng.normal(0, 1, (H, S)), 3.4); n2 /= n2.std(); pz = .45 + .9 * g(0, 1.225, .018, .016) + .6 * g(.034, 1.225, .018, .016) + .35 * g(0, 1.30, .05, .02)
hh = -np.clip(n1 - .9, 0, 3) * .30 * pz + n2 * .10; hh = hh * (1 - lip) + lip * wr * .30; hh += br[..., 0] * .5
C *= (1 + .020 * (n2 * (1 - lip)))[..., None]; C *= (1 - .06 * np.clip(n1 - .9, 0, 2) * pz * (1 - lip))[..., None]
cv2.imwrite(OUT + OUTN + 'face.jpg', np.clip(C, 0, 255)[..., ::-1], [1, 93]); cv2.imwrite(OUT + OUTN + 'faceh.jpg', np.clip(128 + hh * 50, 0, 255), [1, 90])
