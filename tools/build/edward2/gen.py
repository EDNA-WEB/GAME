"""Nový Edward: topánky a vlasy. Vstup: /tmp/ed/p*.npz (súčasný model z hry), výstup: game/a/ed2.json + ed2_hair.webp
python3 tools/build/edward2/gen.py"""
import numpy as np, json, sys, base64
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
rng = np.random.default_rng(7)
import os
OUT = '/home/claude/repo/game/a/'
CH = os.environ.get('CH', 'ed2')                     # ed2 = Edward, b1 = Kevin, b2 = Rusty, b3 = Micky
PRE = '' if CH == 'ed2' else CH + '_'
OUTN = CH + '_' if CH == 'ed2' else CH + 'n_'
P = lambda n: np.load(f'/tmp/ed/{PRE}p{7 if CH != "ed2" and n == 8 else n}.npz')
# prepočet súradníc postavy na Edwardove (oči, ústa, temeno sú na iných miestach)
_e = P(3)['position']; _t = P(1)['position']; ER = (_e[:, 2].max() - _e[:, 2].min()) / 2; EC = np.array([_e[:, 0].max() - ER, (_e[:, 1].max() + _e[:, 1].min()) / 2, (_e[:, 2].max() + _e[:, 2].min()) / 2]); TC = (_t[:, 2].max() + _t[:, 2].min()) / 2
E0 = np.array([.02847, -.12284, 1.25212]); T0 = 1.19046; _h = P(0)['position']; _h = _h[(_h[:, 2] > 1.29) & (_h[:, 2] < 1.31)]; XW = abs(_h[:, 0]).max(); XW0 = .0790
if CH == 'ed2': XW0 = XW
_zc = [0, 1.05, TC - .0255 * (EC[2] - TC) / (E0[2] - T0), TC, EC[2], 1.36, 1.5]; _zE = [0, 1.05, T0 - .0255, T0, E0[2], 1.36, 1.5]; _xc = [0, EC[0], XW, XW + 1]; _xE = [0, E0[0], XW0, XW0 + 1]
def c2e(p):
    p = np.asarray(p, float); q = p.copy()
    if CH == 'ed2': return q
    f = ss(1.10, 1.16, p[..., 2]); q[..., 2] = np.interp(p[..., 2], _zc, _zE); q[..., 0] = p[..., 0] + f * (np.sign(p[..., 0]) * np.interp(abs(p[..., 0]), _xc, _xE) - p[..., 0]); q[..., 1] = p[..., 1] + f * (E0[1] - EC[1]) * ss(.02, -.06, p[..., 1]); return q
def e2c(x, z): return np.sign(x) * np.interp(abs(x), _xE, _xc), np.interp(z, _zE, _zc)
lerp = lambda a, b, t: a + (b - a) * t
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def norm(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

class Mesh:
    def __init__(s): s.p, s.i, s.a, s.n = [], [], [], 0          # a: 4 vlastné čísla na vrchol
    def add(s, p, f, a):
        p = np.asarray(p, float).reshape(-1, 3); a = np.broadcast_to(np.asarray(a, float), (len(p), 4))
        s.p.append(p); s.a.append(a); s.i.append(np.asarray(f).reshape(-1, 3) + s.n); s.n += len(p)
    def out(s): return np.concatenate(s.p), np.concatenate(s.i), np.concatenate(s.a)
def grid(n, m, closed=False):
    f = []
    for i in range(n - 1):
        for j in range(m if closed else m - 1):
            a, b = i * m + j, i * m + (j + 1) % m; c, d = a + m, b + m
            f += [[a, b, d], [a, d, c]]
    return np.array(f)
def normals(p, f):
    n = np.zeros_like(p); fn = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]])
    for k in range(3): np.add.at(n, f[:, k], fn)
    return norm(n)
def tube(M, C, r, a, m=8, flat=1.0, up=None):
    C = np.asarray(C, float); n = len(C); T = norm(np.gradient(C, axis=0)); U = np.array([0, 0, 1.]) if up is None else up
    r = np.broadcast_to(r, n); V = []
    for i in range(n):
        u = U if U.ndim == 1 else U[i]; s = norm(np.cross(T[i], u)); w = np.cross(s, T[i])
        for j in range(m):
            q = 2 * np.pi * j / m; V.append(C[i] + r[i] * (np.cos(q) * s + flat * np.sin(q) * w))
    V += [C[0], C[-1]]; f = list(grid(n, m, True)[:, ::-1])
    k = n * m
    for j in range(m): f += [[k, j, (j + 1) % m], [k + 1, (n - 1) * m + (j + 1) % m, (n - 1) * m + j]]
    M.add(V, f, a)
def weights(p, src, k=4):
    t = cKDTree(src['position']); d, i = t.query(p, k); w = 1 / (d + 1e-4) ** 2; w /= w.sum(1, keepdims=True)
    W = np.zeros((len(p), 64)); si, sw = src['skinIndex'], src['skinWeight'] / 255.
    for a in range(k):
        for b in range(4): np.add.at(W, (np.arange(len(p)), si[i[:, a], b]), w[:, a] * sw[i[:, a], b])
    o = np.argsort(-W, 1)[:, :4]; v = np.take_along_axis(W, o, 1); v /= v.sum(1, keepdims=True)
    q = np.round(v * 255).astype(int); q[:, 0] += 255 - q.sum(1)
    return o.astype('u1'), q.astype('u1')

def level(pos, uv, W, MO, F, sel):
    # zvarené vrcholy (UV švy) pre hladké delenie
    key = np.round(pos * (1e4 if not MO else 2e5)).astype(np.int64); _, w = np.unique(key, axis=0, return_inverse=True); w = w.ravel(); nw = w.max() + 1
    rep = np.zeros(nw, int); rep[w] = np.arange(len(pos)); X = np.concatenate([pos[rep]] + [m[rep] for m in MO], 1)      # poloha aj výrazy naraz
    Fw = w[F]; E = {}
    for t, f in enumerate(Fw):
        for k in range(3):
            a, b = f[k], f[(k + 1) % 3]; E.setdefault((min(a, b), max(a, b)), []).append((t, f[(k + 2) % 3]))
    split = set()
    for t in np.where(sel)[0]:
        f = Fw[t]
        for k in range(3): a, b = f[k], f[(k + 1) % 3]; split.add((min(a, b), max(a, b)))
    mid = {}
    for e in split:
        q = E[e]; a, b = e
        mid[e] = .375 * (X[a] + X[b]) + .125 * (X[q[0][1]] + X[q[1][1]]) if len(q) == 2 else .5 * (X[a] + X[b])
    # staré vrcholy, ktorých všetky trojuholníky sa delia
    nb = [set() for _ in range(nw)]; bd = [set() for _ in range(nw)]
    for (a, b), q in E.items():
        nb[a].add(b); nb[b].add(a)
        if len(q) != 2: bd[a].add(b); bd[b].add(a)
    full = np.ones(nw, bool); full[Fw[~sel].ravel()] = False; Y = X.copy()
    for v in range(nw):
        if not full[v] or not nb[v]: continue
        if bd[v]:
            if len(bd[v]) == 2 and MO: a, b = bd[v]; Y[v] = .75 * X[v] + .125 * (X[a] + X[b])
        else:
            n = len(nb[v]); be = 3 / 16 if n == 3 else 3 / (8 * n); Y[v] = (1 - n * be) * X[v] + be * X[list(nb[v])].sum(0)
    V = [Y[w]]; U = [uv]; WW = [W]; new = {}; n0 = len(pos); R = []; Xn, Un, Wn = [], [], []
    def m(a, b):
        k = (min(a, b), max(a, b)); e = (min(w[a], w[b]), max(w[a], w[b]))
        if e not in split: return -1
        if k not in new: new[k] = n0 + len(new); Xn.append(mid[e]); Un.append((uv[a] + uv[b]) / 2); Wn.append((W[a] + W[b]) / 2)
        return new[k]
    for f in F:
        a, b, c = f; ab, bc, ca = m(a, b), m(b, c), m(c, a); s = (ab >= 0) + (bc >= 0) + (ca >= 0)
        if s == 0: R.append(f)
        elif s == 3: R += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]
        else:
            for _ in range(3):
                if s == 1 and ab >= 0: R += [[a, ab, c], [ab, b, c]]; break
                if s == 2 and ca < 0: R += [[ab, b, bc], [a, ab, bc], [a, bc, c]]; break
                a, b, c, ab, bc, ca = b, c, a, bc, ca, ab
    X2 = np.concatenate([V[0], np.array(Xn)]); U2 = np.concatenate([uv, np.array(Un)]); W2 = np.concatenate([W, np.array(Wn)])
    return X2[:, :3], U2, W2, [X2[:, 3 + 3 * i:6 + 3 * i] for i in range(len(MO))], np.array(R)

# ================================================================ topánky
# časti (a.x): 0 podrážka, 1 plátno, 2 šnúrka, 3 kov, 4 jazyk, 5 guma špičky
def shoe():
    M = Mesh()
    # pôdorys: stred a polovičná šírka podľa vzdialenosti od päty k špičke
    ys = np.array([.043, .030, .010, -.020, -.055, -.090, -.125, -.150, -.166, -.1745])
    xl = np.array([.150, .1345, .1275, .1265, .1240, .1190, .1185, .1245, .1350, .1500])
    xr = np.array([.168, .1845, .1920, .1960, .2000, .2035, .2020, .1935, .1800, .1620])
    t = np.linspace(0, 1, len(ys)); d = np.linspace(0, 1, 90)
    L = np.stack([PchipInterpolator(t, xl)(d), PchipInterpolator(t, ys)(d)], 1); R = np.stack([PchipInterpolator(t, xr)(d), PchipInterpolator(t, ys)(d)], 1)
    C = np.concatenate([L, R[::-1]]); C = np.concatenate([C, C[:1]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    N = 80; u = np.linspace(0, s[-1], N, endpoint=False); O = np.stack([np.interp(u, s, C[:, k]) for k in (0, 1)], 1)
    for _ in range(4): O = .5 * O + .25 * (np.roll(O, 1, 0) + np.roll(O, -1, 0))
    c0 = O.mean(0); nr = np.stack([-(np.roll(O, -1, 0) - np.roll(O, 1, 0))[:, 1], (np.roll(O, -1, 0) - np.roll(O, 1, 0))[:, 0]], 1); nr = norm(nr)
    if ((O - c0) * nr).sum() < 0: nr = -nr
    spring = lambda y: .006 * ss(-.115, -.175, y) + .002 * ss(.02, .045, y)
    # podrážka
    prof = [(-.010, -.0035), (-.002, -.0040), (.0026, -.0022), (.0036, .002), (.0032, .009), (.0036, .0155), (.0026, .0185), (.0002, .0192), (-.006, .0190)]
    V = [np.c_[O + nr * a, z + spring(O[:, 1])] for a, z in prof]; mid = np.array([[*c0, -.0035]])
    f = grid(len(prof), N, True); V = np.concatenate(V); M.add(V, f, [0, 0, 0, 0])
    cap = np.concatenate([V[:N], mid]); M.add(cap, [[N, (j + 1) % N, j] for j in range(N)], [0, 0, 0, 0])
    # zvršok ako kupola nad pôdorysom
    H = PchipInterpolator([-.18, -.165, -.150, -.130, -.112, -.095, -.075, -.055, -.035, -.01, .02, .05], [.030, .0375, .0425, .0465, .0510, .0590, .0705, .0815, .0900, .0945, .0985, .0985])
    xs = PchipInterpolator(ys[::-1], ((xl + xr) / 2)[::-1])
    K = 17; rows = []
    sy = np.clip(O[:, 1], -.128, .012); S = np.stack([xs(sy), sy], 1)
    for j in range(K):
        v = j / (K - 1); a = 1 - np.cos(v * np.pi / 2) ** 1.35; b = np.sin(v * np.pi / 2) ** .92
        q = O - nr * .0012 + (S - O) * a[None] if np.ndim(a) else O - nr * .0012 + (S - (O - nr * .0012)) * a
        z0 = .012 + spring(O[:, 1]); z = z0 + (H(q[:, 1]) + spring(q[:, 1]) - z0) * b
        # päta sa hore zužuje, boky pri členku sú strmšie
        rows.append(np.c_[q, z])
    U = np.concatenate(rows); fu = grid(K, N, True)
    # guma na špičke je o chlp vyššie
    capm = ss(-.1335, -.1355, U[:, 1] + 9.0 * (U[:, 0] - xs(np.clip(U[:, 1], -.17, .04))) ** 2)
    nn = normals(U, fu); U = U + nn * (.0011 * capm)[:, None]
    M.add(U, fu, np.c_[np.ones(len(U)), np.zeros(len(U)), np.zeros(len(U)), np.zeros(len(U))])
    kt = cKDTree(U[:, :2]); 
    def top(x, y):
        dd, ii = kt.query([x, y], 6); w = 1 / (dd + 1e-5); return (U[ii, 2] * w).sum() / w.sum()
    # jazyk vyčnieva nad členok
    # šnúrky: päť priečok, krížom, a mašľa
    ey = np.linspace(-.108, -.056, 5); off = np.linspace(.0135, .0175, 5); r = .00175
    E = [[np.array([xs(y) + sgn * o, y, top(xs(y) + sgn * o, y)]) for y, o in zip(ey, off)] for sgn in (-1, 1)]
    def path(a, b, lift=.0026, n=14):
        q = np.linspace(0, 1, n)[:, None]; c = a[:2] * (1 - q) + b[:2] * q
        z = np.array([top(*k) for k in c]); e = np.sin(np.pi * q[:, 0]) ** .5
        return np.c_[c, z + lift * e + .0002]
    for i in range(5): tube(M, path(E[0][i], E[1][i], .0022), r, [2, i, 0, 0], 8, .62)
    for i in range(4):
        tube(M, path(E[0][i], E[1][i + 1], .0040), r, [2, i, 1, 0], 8, .62); tube(M, path(E[1][i], E[0][i + 1], .0052), r, [2, i, 2, 0], 8, .62)
    for sd in E:
        for e in sd:
            q = np.linspace(0, 2 * np.pi, 17); n_ = nn[kt.query(e[:2])[1]]; a = norm(np.cross(n_, [0, 1, 0])); b = np.cross(n_, a)
            tube(M, e + n_ * .0007 + .0030 * (np.cos(q)[:, None] * a + np.sin(q)[:, None] * b), .00085, [3, 0, 0, 0], 6)
    y = -.0640; x = float(xs(y)); k0 = np.array([x, y, top(x, y) + .0045])
    q = np.linspace(0, 2 * np.pi, 13); tube(M, k0 + np.c_[.0036 * np.cos(q), .0022 * np.sin(q), .0012 * np.sin(2 * q)], .0019, [2, 0, 3, 0], 8)
    for sgn in (-1, 1):
        q = np.linspace(0, 1, 26); lx = .024 * np.sin(np.pi * q) ** .8; ly = -.004 - .011 * np.sin(2 * np.pi * q) * .9 - .006 * np.sin(np.pi * q)
        pts = np.c_[x + sgn * lx, y + ly, np.zeros(26)]
        for i in range(26): pts[i, 2] = max(top(pts[i, 0], pts[i, 1]) + .0026, k0[2] - .001 - .006 * np.sin(np.pi * q[i]) + .004 * np.sin(np.pi * q[i]) ** 2)
        tube(M, pts, .0017, [2, 0, 4, 0], 8, .6)
        q = np.linspace(0, 1, 18); pts = np.c_[x + sgn * (.003 + .024 * q ** .9), y - .004 - .026 * q, np.zeros(18)]
        for i in range(18): pts[i, 2] = max(top(pts[i, 0], pts[i, 1]) + .0022, .0)
        tube(M, pts, np.r_[np.full(15, .0017), .0021, .0021, .0016], [2, 0, 5, 0], 8, .62)
    p, f, a = M.out(); n = normals(p, f); return p, n, f, a

# účesy
STY = dict(
    ed2=dict(front=0, den=1, mess=.30, sweep=1.45, L=.066, Lf=.069, Ls=.74, Ln=.74, lift=1, quiff=1, ls=1, w=1, curl=1, cf=1, g=1),
    b1=dict(front=.004, den=.80, mess=.34, sweep=-.55, L=.040, Lf=.044, Ls=.52, Ln=.54, lift=1.5, quiff=2.1, ls=.42, w=.74, curl=.8, cf=1, g=.10),
    b2=dict(front=.003, den=.78, mess=.95, sweep=.2, L=.044, Lf=.042, Ls=.62, Ln=.60, lift=1.35, quiff=1.25, ls=1.0, w=.62, curl=5.2, cf=2.3, g=.25),
    b3=dict(front=-.001, den=.96, mess=.50, sweep=-1.25, L=.080, Lf=.078, Ls=.88, Ln=.98, lift=1.45, quiff=1.1, ls=1.25, w=.95, curl=1.7, cf=1.2, g=.85))
ST = STY[CH]
# ================================================================ vlasy
sk = P(0); SP = sk['position'].astype(float); SF = sk['ix'].reshape(-1, 3).astype(int); SN = normals(SP, SF)
HC = np.array([0, -.050 + (EC[1] - E0[1]) * .5, 1.285])                     # stred hlavy
hm = (SP[:, 2] > 1.17) & (SP[:, 1] < .07); hv = np.where(hm)[0]
# pôvodná lebka bez uší: hladká funkcia vzdialenosti podľa smeru
inner = []
def skullfn():
    q = SP[hv]; keep = ~((abs(q[:, 0]) > .066) & (q[:, 2] < 1.277) & (q[:, 1] > -.085) & (q[:, 1] < -.015)); q = q[keep]
    d = q - HC; r = np.linalg.norm(d, axis=1); t = cKDTree(d / r[:, None])
    # dutiny (ústa, nos) nevadia, berieme len vlasovú časť
    def R(v):
        v = norm(np.atleast_2d(v)); dd, ii = t.query(v, 14); w = np.exp(-(dd / .07) ** 2) + 1e-9; return (r[ii] * w).sum(1) / w.sum(1)
    return R
SKR = skullfn()
def proj(p, h):                                      # vytlač bod nad lebku aspoň o h
    d = p - HC; r = np.linalg.norm(d, axis=-1); m = SKR(d) + h; k = r < m; q = p.copy(); q[k] = HC + d[k] / r[k, None] * m[k, None]; return q
def hairline(p):
    """>0 = vnútri vlasov"""
    p = c2e(p); x, y, z = abs(p[..., 0]), p[..., 1], p[..., 2]
    ang = np.arctan2(x, -(y - HC[1]))                # 0 vpredu, pi vzadu
    z0 = PchipInterpolator([0, .35, .62, .85, 1.05, 1.2, 1.36, 1.5, 1.75, 2.1, 2.6, np.pi], [1.3185, 1.3165, 1.313, 1.301, 1.281, 1.262, 1.2475, 1.262, 1.268, 1.232, 1.203, 1.195])(np.clip(ang, 0, np.pi)) + ST['front'] * ss(1.0, .5, ang)
    return z - z0
def hair():
    # korene
    tri = SP[SF]; ar = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2; cen = tri.mean(1)
    ok = (cen[:, 2] > 1.19) & (hairline(cen) > -.002) & ((SN[SF[:, 0]] * norm(cen - HC)).sum(1) > .25) & ~((abs(cen[:, 0]) > .0735) & (cen[:, 2] < 1.275) & (cen[:, 1] > -.08) & (cen[:, 1] < -.02))
    ar = ar * ok; pr = ar / ar.sum(); n0 = 9000; c = rng.choice(len(SF), n0, p=pr); u, v = rng.random((2, n0)); k = u + v > 1; u[k], v[k] = 1 - u[k], 1 - v[k]
    R = tri[c, 0] + u[:, None] * (tri[c, 1] - tri[c, 0]) + v[:, None] * (tri[c, 2] - tri[c, 0])
    def poisson(R, r):
        keep = []; t = cKDTree(R); dead = np.zeros(len(R), bool)
        for i in range(len(R)):
            if dead[i]: continue
            keep.append(i); dead[t.query_ball_point(R[i], r)] = True
        return R[keep]
    base = poisson(R[:4500], .0072 * ST['den']); top = poisson(R[4500:], .0050 * ST['den']); print('korene', len(base), len(top))
    cl = R[rng.permutation(len(R))[:95]]; clt = cKDTree(cl); cla = rng.normal(0, ST['mess'], len(cl)); cll = rng.uniform(.7, 1.45, len(cl)); clL = rng.uniform(.88, 1.10, len(cl))
    whorl = norm(np.array([.012, .058, .088]))
    V, F, UV, A, N_, cnt = [], [], [], [], [], 0
    def card(root, layer, k):
        nonlocal cnt
        n = norm(root - HC); ang = np.arctan2(root[0], -(root[1] - HC[1])); aa = abs(ang); upz = n[2]
        # smer česania: od víru von, vpredu do ofiny prečesanej na jednu stranu
        d = n - whorl; d = d - n * (d @ n); d = norm(d)
        front = ss(1.25, .5, aa) * ss(.25, .8, upz) ; crown = ss(.80, .95, upz)
        sweep = np.array([.95, -.75, .0]) - n * (np.array([.95, -.75, 0]) @ n)
        d = norm(d + ST['sweep'] * front * norm(sweep) + rng.normal(0, .10, 3)); d = norm(d - n * (d @ n)); ci = clt.query(root)[1]; ca = cla[ci] * (1 - .5 * front); d = norm(d * np.cos(ca) + np.cross(n, d) * np.sin(ca))
        side = ss(.9, 1.2, aa) * (1 - ss(.55, .85, upz)); nape = ss(2.0, 2.6, aa) * (1 - ss(.3, .7, upz))
        d = norm(d + np.array([0, .25 * side, -.9 * side - 1.1 * nape]) - n * 0); 
        L = clL[ci] * lerp(ST['L'], ST['Lf'], front) * lerp(1, ST['Ls'], side) * lerp(1, ST['Ln'], nape) * lerp(1, .92, crown) * rng.uniform(.80, 1.12)
        lift = ST['lift'] * lerp(1, ST['quiff'], front) * [.0025, .0075, .0125][layer] * lerp(1, .55 * ST['ls'], max(side, nape)) * cll[ci] * rng.uniform(.8, 1.2); w = ST['w'] * [.0125, .0078, .0052][layer] * rng.uniform(.8, 1.2)
        if layer == 3: pass
        S = 8; q = root - n * .0015; pts = [q]; v = norm(d + n * [.45, .75, 1.0][layer]); step = L / (S - 1)
        ph = rng.uniform(0, 6.28); amp = rng.uniform(.04, .16) * ST['curl']; fr_ = 5.5 * ST['cf']; tw = norm(np.cross(d, n))
        for s in range(1, S):
            t = s / (S - 1); q = q + v * step * [.55, .85, 1.05, 1.1, 1.1, 1.1, 1.1, 1.1][s - 1]
            m = norm(q - HC); h = lift * np.sin(np.pi * min(1, t * 1.15) * .5 + .0) ** .8 * (1 - .35 * t * t) + .0012
            q = proj(q[None], h)[0]
            v = norm(v + np.array([0, 0, -(.10 + .30 * t) * ST['g']]) - m * (.42 * max(0, v @ m)) + tw * amp * np.cos(ph + fr_ * t) + m * amp * .6 * (ST['curl'] > 2) * np.sin(ph + fr_ * t)); pts.append(q)
        pts = np.array(pts); 
        for _ in range(1): pts[1:-1] = .5 * pts[1:-1] + .25 * (pts[:-2] + pts[2:])
        T = norm(np.gradient(pts, axis=0)); m = norm(pts - HC); sd = norm(np.cross(T, m)); a = rng.normal(0, .38 if layer else .2); 
        sd = norm(sd * np.cos(a) + np.cross(T, sd) * np.sin(a)); wd = w * np.interp(np.linspace(0, 1, S), [0, .15, .6, 1], [.75, 1, .9, .5])
        fl = norm(np.cross(sd, T)); fl *= np.sign((fl * m).sum(1, keepdims=True) + 1e-9)
        nn = norm(m * .80 + fl * .30); tile = rng.integers(0, 8); fx = rng.random() < .5; rnd = rng.random()
        bow = .16                                      # karta je mierne oblá
        for s in range(S):
            for j, e in enumerate((-1, 0, 1)):
                V.append(pts[s] + sd[s] * e * wd[s] / 2 - fl[s] * abs(e) * wd[s] * bow); uu = (e + 1) / 2; uu = 1 - uu if fx else uu
                UV.append([(tile + .02 + .96 * uu) / 8, s / (S - 1)]); A.append([rnd, layer / 2, min(1, np.linalg.norm(pts[s] - HC) - SKR(pts[s] - HC)[0]) / .018, k]); N_.append(norm(nn[s] + sd[s] * e * .35))
        for f in grid(S, 3): F.append(f + cnt)
        cnt += S * 3
    for r in base: card(r, 0, 0)
    for r in top: card(r, 1, 0)
    for r in top[rng.permutation(len(top))[:int(len(top) * .60)]]: card(r + rng.normal(0, .002, 3), 2, 0)
    return np.array(V), np.array(N_), np.array(F), np.array(UV), np.clip(np.array(A), 0, 1)

def hairtex():
    import cairocffi as cairo
    from PIL import Image
    W, H = 2048, 1024; G = np.zeros((H, W), 'f4'); AL = np.zeros((H, W), 'f4')
    for t in range(8):
        for ly in range(2):
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 256, H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND)
            n = [40, 34, 30, 44, 26, 36, 22, 30][t]
            for i in range(n):
                x0 = rng.uniform(14, 242); conv = rng.uniform(.25, .8); x1 = lerp(x0, 128 + rng.normal(0, 46), conv); x1 = np.clip(x1, 12, 244); y1 = H * rng.uniform(.72, 1.0) if rng.random() < .8 else H * rng.uniform(.45, .8)
                g = rng.uniform(.45, 1) * (.8 if ly == 0 else 1); w0 = rng.uniform(2.6, 5.2) if ly else rng.uniform(4, 8); b = rng.normal(0, 14); m = 26
                pr = None
                for k in range(m + 1):
                    u = k / m; x = lerp(x0, x1, u ** 1.4) + b * np.sin(np.pi * u) + 5 * np.sin(u * 7 + i); y = -4 + (y1 + 4) * u
                    if pr:
                        c.set_source_rgba(g, g, g, 1); c.set_line_width(max(1.1, w0 * (1 - .8 * u ** 2.2))); c.move_to(*pr); c.line_to(x, y); c.stroke()
                    pr = (x, y)
            a = np.frombuffer(bytes(s.get_data()), 'u1').reshape(H, 256, 4).astype('f4') / 255; al = a[..., 3]; v = a[..., 0]
            G[:, t * 256:t * 256 + 256] = G[:, t * 256:t * 256 + 256] * (1 - al) + v; AL[:, t * 256:t * 256 + 256] = 1 - (1 - AL[:, t * 256:t * 256 + 256]) * (1 - al)
    # farba pod priehľadnými miestami: rozliať, aby okraje nečerneli
    import cv2
    col = np.where(AL > .02, G / np.maximum(AL, .02), 0); bl = cv2.GaussianBlur(G, (0, 0), 9) / np.maximum(cv2.GaussianBlur(AL, (0, 0), 9), 1e-3); col = np.where(AL > .3, col, bl)
    r = (np.clip(col, 0, 1) * 255).astype('u1'); im = np.dstack([r, r, r, (AL * 255).astype('u1')])
    Image.fromarray(im, 'RGBA').save(OUT + 'ed2_hair.webp', quality=88, method=6, exact=True)

# ================================================================ zápis
def pack(o): return {k: [v.dtype.str[1:], list(v.shape), base64.b64encode(np.ascontiguousarray(v).tobytes()).decode()] for k, v in o.items()}
def q8(n): return np.c_[np.round(n * 127), np.zeros(len(n))].astype('i1')
if __name__ == '__main__':
    res = {}
    p, n, f, a = shoe(); so = {k: P(8)[k] for k in ('position', 'skinIndex', 'skinWeight')}; L = so['position'][:, 0] > 0; si, sw = weights(p, {k: v[L] for k, v in so.items()})
    pr = p * [-1, 1, 1]; si2, sw2 = weights(pr, {k: v[~L] for k, v in so.items()})
    res['shoes'] = pack(dict(position=np.r_[p, pr].astype('f4'), normal=q8(np.r_[n, n * [-1, 1, 1]]), ed=np.r_[a, a].astype('f4'), index=np.r_[f, f[:, ::-1] + len(p)].astype('u2').ravel(), skinIndex=np.r_[si, si2], skinWeight=np.r_[sw, sw2]))
    print('topánky', 2 * len(p), 2 * len(f))
    p, n, f, uv, a = hair(); si = np.tile(np.array([9, 0, 0, 0], 'u1'), (len(p), 1)); sw = np.tile(np.array([255, 0, 0, 0], 'u1'), (len(p), 1))
    res['hair'] = pack(dict(position=p.astype('f4'), normal=q8(n), uv=uv.astype('f4'), ed=(a * 255).astype('u1'), index=f.astype('u2' if len(p) < 65536 else 'u4').ravel(), skinIndex=si, skinWeight=sw)); print('vlasy', len(p), len(f))
    res['scalp'] = pack(dict(v=(np.clip(ss(-.004, .010, hairline(SP)) * (SP[:, 2] > 1.19) * ((SN * norm(SP - HC)).sum(1) > 0) * ~((abs(SP[:, 0]) > .0745) & (SP[:, 2] < 1.28) & (SP[:, 1] > -.085) & (SP[:, 1] < -.015)), 0, 1) * 255).astype('u1')))
    json.dump(res, open(OUT + OUTN + 'a.json', 'w'))
    if CH == 'ed2': hairtex()
