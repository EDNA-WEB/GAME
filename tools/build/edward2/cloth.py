"""Nový Edward: tričko a rifle – hladšia sieť a záhyby zo simulácie látky v Blenderi (bpy). Výstup game/a/ed2_cloth.json
python3 tools/build/edward2/cloth.py"""
import numpy as np, json, sys
from scipy.spatial import cKDTree
from gen import CH, OUTN, P, OUT, pack, normals, level, ss, norm
import bpy
def weld(p, F):
    key = np.round(p * 1e4).astype(np.int64); _, r, w = np.unique(key, axis=0, return_index=True, return_inverse=True); return r, w.ravel()
def prep(n, lv=1):
    d = P(n); p = d['position'].astype(float); F = d['ix'].reshape(-1, 3).astype(int); W = np.zeros((len(p), 64))
    for b in range(4): np.add.at(W, (np.arange(len(p)), d['skinIndex'][:, b]), d['skinWeight'][:, b] / 255.)
    uv = d['uv'].astype(float); uv = np.c_[uv, np.zeros(len(uv))]; tr = np.zeros(len(F), bool)
    for _ in range(lv): p, uv, W, _m, F = level(p, uv, W, [], F, np.ones(len(F), bool))
    # malé diery pri golieri zaplátať
    if n == 4:
        r, w = weld(p, F); G = w[F]; e = np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]); S = {(a, b) for a, b in e.tolist()}; nx = {}
        for a, b in S:
            if a != b and (b, a) not in S: nx.setdefault(b, []).append(a)
        seen = set(); add = []; X = p[r]
        for s0 in list(nx):
            if s0 in seen: continue
            L = [s0]; seen.add(s0); c = nx[s0][0]
            while c != s0 and c in nx and c not in seen and len(L) < 60: L.append(c); seen.add(c); c = nx[c][0]
            if c == s0 and len(L) > 2 and X[L][:, 2].min() > 1.05:
                per = np.linalg.norm(X[L] - X[np.roll(L, 1)], axis=1).sum()
                if per < .16: add += [[r[L[0]], r[L[i]], r[L[i + 1]]] for i in range(1, len(L) - 1)]; print('diera', len(L), round(per, 3), X[L].mean(0).round(3))
        if add: F = np.concatenate([F, np.array(add)])
    # vyhladené váhy kostí a okolie goliera: švy potom netvoria zuby
    r, w = weld(p, F); G = w[F]; e = np.unique(np.sort(np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]), 1), axis=0); e = e[e[:, 0] != e[:, 1]]; N = len(r)
    from scipy.sparse import coo_matrix, diags
    A = coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (N, N)).tocsr(); A = diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
    Q, X = W[r], p[r].copy(); X0 = X.copy(); k = ss(1.04, 1.075, X[:, 2])[:, None] if n == 4 else 0
    for _ in range(14): Q = .5 * Q + .5 * (A @ Q)
    bd = np.zeros(N, bool); E3 = np.sort(np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]), 1); u, c = np.unique(E3, axis=0, return_counts=True); bd[u[c == 1].ravel()] = True
    if n == 4:
        for i in range(0): f = .5 if i % 2 == 0 else -.53; X = X + (f * (A @ X - X)) * k * (~bd)[:, None]
    print('golier', abs(X - X0).max()); return X[w], F, Q[w], uv
def body():
    d = P(0); p = d['position'].astype(float); F = d['ix'].reshape(-1, 3).astype(int); r, w = weld(p, F); return p[r], w[F]
def sim(p, F, pin, shrink, frames, grav=.55, bend=.4, tens=12):
    r, w = weld(p, F); X, G = p[r], w[F]; G = G[(G[:, 0] != G[:, 1]) & (G[:, 1] != G[:, 2]) & (G[:, 0] != G[:, 2])]
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.frame_start, sc.frame_end = 1, frames; sc.gravity = (0, 0, -9.81 * grav)
    def ob(n, v, f): m = bpy.data.meshes.new(n); m.from_pydata(v.tolist(), [], f.tolist()); m.update(); o = bpy.data.objects.new(n, m); sc.collection.objects.link(o); return o
    S = 10.                                                                       # Blender lepšie počíta vo väčšej mierke
    bp, bf = body(); B = ob('b', bp * S, bf); m = B.modifiers.new('c', 'COLLISION'); B.collision.thickness_outer = .012; B.collision.cloth_friction = 12
    C = ob('c', X * S, G); vg = C.vertex_groups.new(name='pin'); pw = pin(X)
    for i in range(len(X)): vg.add([i], float(pw[i]), 'REPLACE')
    m = C.modifiers.new('cl', 'CLOTH'); s = m.settings; s.quality = 10; s.mass = .25; s.tension_stiffness = s.compression_stiffness = tens; s.shear_stiffness = tens * .5; s.bending_stiffness = bend; s.tension_damping = s.compression_damping = 8; s.shear_damping = 6; s.bending_damping = .8; s.air_damping = 2.5
    s.vertex_group_mass = 'pin'; s.pin_stiffness = 1.; s.shrink_min = -shrink; c = m.collision_settings; c.distance_min = .015; c.collision_quality = 4; c.use_self_collision = False; m.point_cache.frame_start, m.point_cache.frame_end = 1, frames
    for f in range(1, frames + 1): sc.frame_set(f)
    e = C.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; Y = np.zeros(len(X) * 3); e.vertices.foreach_get('co', Y); Y = Y.reshape(-1, 3) / S
    A = [set() for _ in X]
    for a, b, c_ in G: A[a] |= {b, c_}; A[b] |= {a, c_}; A[c_] |= {a, b}
    M_ = Y - X
    for _ in range(2): M_ = .55 * M_ + .45 * np.array([M_[list(q)].mean(0) if q else M_[i] for i, q in enumerate(A)])
    Y = X + M_
    print('posun', np.abs(Y - X).max(), np.abs(Y - X).mean()); return Y[w], Y, G
def rag(p, F):
    from scipy.sparse import coo_matrix, diags
    r, w = weld(p, F); G = w[F]; X = p[r]; s = (abs(X[:, 0]) - np.minimum(.060 + (1.120 - X[:, 2]) * .43, .146)) * .92; e = np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]); e = np.r_[e, e[:, ::-1]]
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (len(X), len(X))).tocsr(); A = diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
    for _ in range(9): s = .5 * s + .5 * (A @ s)
    return s[w]
def bdist(p, F):
    r, w = weld(p, F); G = w[F]; e = np.sort(np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]), 1); e = e[e[:, 0] != e[:, 1]]; u, c = np.unique(e, axis=0, return_counts=True); X = p[r]
    b = np.unique(u[c == 1]); q = X[b]; ok = (q[:, 2] > 1.08) | (abs(q[:, 0]) > .30) | (q[:, 2] < .70); print('okraj', len(b), ok.sum(), q[ok].min(0), q[ok].max(0))
    e1 = X[u[c == 1]]; t = np.linspace(0, 1, 6)[None, :, None]; pts = (e1[:, :1] * (1 - t) + e1[:, 1:] * t).reshape(-1, 3); k = (pts[:, 2] > 1.08) | (abs(pts[:, 0]) > .30) | (pts[:, 2] < .70); q = pts[k]
    hi = q[:, 2] > 1.08
    if hi.sum() < 10: return cKDTree(q).query(p)[0]
    # hladká krivka goliera: vnútorný okraj podľa uhla, päť harmonických
    c = q[hi]; an = np.arctan2(c[:, 0], -(c[:, 1] - .015)); rr = np.hypot(c[:, 0], c[:, 1] - .015); T = np.linspace(-np.pi, np.pi, 49)[:-1]; S = []
    for t in T:
        d = abs((an - t + np.pi) % (2 * np.pi) - np.pi) < .12
        if d.sum(): i = np.argmin(rr + 9 * (~d)); S.append((an[i], rr[i], c[i, 2]))
    S = np.array(S); B = lambda a: np.stack([np.ones_like(a)] + [f(j * a) for j in range(1, 6) for f in (np.cos, np.sin)], 1); C, *_ = np.linalg.lstsq(B(S[:, 0]), S[:, 1:], rcond=None)
    t = np.linspace(-np.pi, np.pi, 720); v = B(t) @ C; L = np.c_[v[:, 0] * np.sin(t), .015 - v[:, 0] * np.cos(t), v[:, 1]]; print('golier krivka', L.min(0), L.max(0), abs(B(S[:, 0]) @ C - S[:, 1:]).max(0))
    d1 = cKDTree(L).query(p)[0]; d2 = cKDTree(q[~hi]).query(p)[0]; return np.where(p[:, 2] > 1.0, d1, d2)
def prints():
    import cairocffi as cairo, cv2
    from PIL import Image
    w, h = 1024, 1160; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); rng = np.random.default_rng(5)
    def poly(L, col, close=True):
        c.new_path(); c.move_to(*L[0])
        for q in L[1:]: c.curve_to(*q) if len(q) == 6 else c.line_to(*q)
        c.close_path(); c.set_source_rgb(*col); c.fill()
    red, cream, navy, yel, org = (.70, .16, .11), (.96, .90, .78), (.10, .17, .27), (.93, .68, .20), (.86, .39, .12)
    c.set_source_rgb(*navy); c.arc(512, 560, 440, 0, 7); c.fill()                         # nočná obloha
    c.set_source_rgb(*cream); c.set_line_width(14); c.arc(512, 560, 410, 0, 7); c.stroke()
    for _ in range(60):
        a, r = rng.uniform(0, 6.28), 385 * rng.random() ** .5; x, y, q = 512 + r * np.cos(a), 560 + r * np.sin(a), rng.uniform(2.5, 7); c.arc(x, y, q, 0, 7); c.fill()
    c.save(); c.arc(512, 560, 402, 0, 7); c.clip(); c.set_source_rgb(.90, .82, .66); c.arc(512, 1240, 430, 0, 7); c.fill()
    for x, y, r in ((400, 880, 26), (560, 850, 18), (640, 900, 30), (480, 920, 16)): c.set_source_rgb(.78, .69, .53); c.arc(x, y, r, 0, 7); c.fill()
    c.restore(); c.save(); c.translate(530, 520); c.rotate(.42)
    poly([(-62, 210), (-95, 300, -40, 330, -8, 460), (30, 340, 92, 300, 62, 210)], org); poly([(-34, 210), (-50, 270, -20, 300, -4, 372), (16, 300, 50, 270, 34, 210)], yel)
    poly([(-92, 40), (-170, 90, -196, 170, -180, 262), (-140, 214, -110, 196, -78, 190)], red); poly([(92, 40), (170, 90, 196, 170, 180, 262), (140, 214, 110, 196, 78, 190)], red)
    poly([(0, -330), (120, -210, 128, -20, 78, 214), (-78, 214), (-128, -20, -120, -210, 0, -330)], cream)
    poly([(0, -330), (62, -268, 90, -196, 101, -140), (40, -118, -40, -118, -101, -140), (-90, -196, -62, -268, 0, -330)], red)
    c.set_source_rgb(*red); c.rectangle(-79, 176, 158, 36); c.fill(); c.set_source_rgb(*navy); c.arc(0, -20, 50, 0, 7); c.fill(); c.set_source_rgb(.42, .66, .74); c.arc(0, -20, 34, 0, 7); c.fill(); c.set_source_rgb(.85, .94, .96); c.arc(-11, -32, 9, 0, 7); c.fill()
    c.set_source_rgb(*red); poly([(-14, 70), (14, 70), (12, 262), (-12, 262)], red); c.restore()
    a = np.frombuffer(bytes(sf.get_data()), 'u1').reshape(h, w, 4).astype('f4') / 255; al = a[..., 3]
    n = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype('f4'), (0, 0), 3); n /= n.std(); m = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype('f4'), (0, 0), 40); m /= m.std()
    al2 = al * np.clip(1.06 - .9 * np.clip(n + .5 * m - 1.55, 0, 1), 0, 1); rgb = np.where(al[..., None] > 0, a[..., 2::-1] / np.maximum(al[..., None], 1e-3), .5)
    Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al2]) * 255).astype('u1'), 'RGBA').save(OUT + 'ed2_print.webp', quality=90, exact=True)
if __name__ == '__main__':
    q8 = lambda n: np.c_[np.round(n * 127), np.zeros(len(n))].astype('i1'); res = {}
    pins = dict(shirt=lambda X: np.clip(ss(1.075, 1.12, X[:, 2]) + .30 + .35 * ss(1.0, 1.06, X[:, 2]) + .7 * ss(.352, .372, abs(X[:, 0])) + .25 * ss(.70, .68, X[:, 2]), 0, 1), pants=lambda X: np.clip(ss(.655, .70, X[:, 2]) + .34 + .5 * ss(.10, .085, X[:, 2]), 0, 1))
    for n, k, sh, fr in ((4, 'shirt', .045, 36), (5, 'pants', .05, 36)):
        p, F, W, uv = prep(n); Y, YW, G = sim(p, F, pins[k], sh, fr); r, w = weld(p, F); nn = normals(YW, G)[w]
        o = np.argsort(-W, 1)[:, :4]; v = np.take_along_axis(W, o, 1); v /= v.sum(1, keepdims=True); q = np.round(v * 255).astype(int); q[:, 0] += 255 - q.sum(1)
        res[k] = pack(dict(position=Y.astype('f4'), rest=(p * [1, 1, 0] + np.c_[p[:, :2] * 0, np.interp(p[:, 2], [p[:, 2].min(), p[:, 2].max()], [.66745, 1.16568] if k == 'shirt' else [.07612, .78290])]).astype('f4'), normal=q8(nn), uv=uv[:, :2].astype('f4'), arm=(np.clip(rag(p, F) / .04 + .5, 0, 1) * 255).astype('u1'), hem=(np.clip(bdist(p, F) / .05, 0, 1) * 255).astype('u1'), index=F.astype('u2' if len(p) < 65536 else 'u4').ravel(), skinIndex=o.astype('u1'), skinWeight=q.astype('u1'))); print(k, len(p), len(F))
        np.savez(f'/tmp/ed/{CH}_cl_{k}.npz', p=Y, r=p, F=F, n=nn, uv=uv)
    json.dump(res, open(OUT + OUTN + 'cloth.json', 'w'))
    if CH == 'ed2': prints()
