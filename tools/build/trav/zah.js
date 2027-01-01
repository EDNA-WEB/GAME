//ZAH-A
// ================================================================ nová záhrada (návrh: ?nzah), všetko vlastné modely
// pergola so svetielkami, hriadky, šnúra s bielizňou, hojdačka z pneumatiky, záhon, gril, kôlňa, tehlový sokel, okenice
const ZH = { on: 0, w: [], fl: [] },
  ZHS = [
    [6.5, -24.62, 7.75, -22.95],
    [6.5, -22.55, 7.75, -20.9],
    [-7.35, -18.62, -7.05, -18.38],
    [-7.35, -22.72, -7.05, -22.48],
    [1.62, -19.12, 1.78, -18.95],
    [4.82, -19.12, 4.98, -18.95],
    [4.25, -18.75, 4.85, -18.2],
    [1.7, -17.95, 2.1, -17.5],
    [4.75, -24.75, 5.3, -23.75],
  ],
  zhOn = () => Q.has('nzah');
function zhK(x, y) {
  // kde kvôli novým veciam nerastie tráva
  if (!zhOn()) return 1;
  if (x > -4.55 && x < 1.5 && y > -18.02) return 0;
  for (const b of ZHS.slice(0, 2)) if (x > b[0] - 0.06 && x < b[2] + 0.06 && y > b[1] - 0.06 && y < b[3] + 0.06) return 0;
  return 1;
}
async function zhBuild() {
  ZH.on = 1;
  const g = (ZH.g = new THREE.Group()),
    Z0 = -2.67,
    SU = { value: 1 },
    rn = (a, b) => a + (b - a) * zhR(),
    M = (o) => {
      const m = cloneM(mat('zhb'));
      m.envMap = envs[9];
      m.envRef = EVN[9] || m.envRef;
      m.sunRef = SU;
      for (const k in o) k === 'color' ? m.color.set(o.color) : (m[k] = o[k]);
      return m;
    },
    TX = (m, k = 1) => {
      // textúra podľa svetových osí, aby mal každý kus správnu mierku
      const f0 = m.onBeforeCompile,
        k0 = m.customProgramCacheKey;
      m.onBeforeCompile = function (s) {
        f0.call(this, s);
        s.vertexShader = s.vertexShader.replace(
          '#include <uv_vertex>',
          `#include <uv_vertex>\n{ vec3 a_ = abs(normal); vec2 u_ = a_.z > .7 ? position.xy : a_.x > .7 ? position.zy : position.zx; if (a_.z > .7 && aLx > .5 && aLx < .8) u_ = position.yx; if (a_.z <= .7 && aLx > .5) u_ = a_.x > .7 ? position.yz : position.xz; vMapUv = u_ * ${k.toFixed(2)} + aOf; vNormalMapUv = vMapUv; }`,
        );
        s.vertexShader = 'attribute float aLx; attribute vec2 aOf;\n' + s.vertexShader;
      };
      m.customProgramCacheKey = () => k0() + 'zx' + k;
      return m;
    };
  defs.zhb = { color: 0xffffff, roughness: 0.85 };
  for (const k of ['plank', 'plank_n', 'brick', 'brick_n', 'slab', 'slab_n']) if (T[k]) T[k].wrapS = T[k].wrapT = THREE.RepeatWrapping;
  const wd = TX(M({ map: T.plank, normalMap: T.plank_n, color: 0xc9a67c }), 0.9),
    wg = TX(M({ map: T.plank, normalMap: T.plank_n, color: 0x8fb0a2 }), 0.9),
    wr = TX(M({ map: T.plank, normalMap: T.plank_n, color: 0xb0614a }), 0.9),
    br = TX(M({ map: T.brick, normalMap: T.brick_n, color: 0xe2d2c4 }), 0.75),
    st = TX(M({ map: T.slab, normalMap: T.slab_n, color: 0xd9d4c8 }), 1.3),
    ir = M({ color: 0x1d2023, roughness: 0.45, metalness: 0.5 }),
    sl = M({ color: 0xa7acb0, roughness: 0.35, metalness: 0.8 }),
    so = M({ color: 0x3a2618, roughness: 1 }),
    gr = M({ color: 0x3d6b2e, roughness: 0.8 }),
    rd = M({ color: 0xc0321f, roughness: 0.35 }),
    rb = M({ color: 0x17181a, roughness: 0.9 }),
    ro = M({ color: 0xb59a6a, roughness: 1 }),
    tc = M({ color: 0xb5623c, roughness: 0.85 }),
    B = new Map(),
    V3_ = THREE.Vector3;
  // hranoly sa zbierajú do jednej siete na materiál; ax = smer dreva
  const bx = (m, x0, y0, z0, x1, y1, z1, o = {}) => {
      const e = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0);
      const L = [x1 - x0, y1 - y0, z1 - z0],
        ax = o.ax ?? L.indexOf(max(...L));
      put(m, e, [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2], o.r, ax);
    },
    put = (m, e, p, r, ax = 2) => {
      e = e.index ? e.toNonIndexed() : e;
      const n = e.attributes.position.count,
        lx = new Float32Array(n).fill(ax === 2 ? 0 : ax === 0 ? 1 : 0.6),
        of = new Float32Array(n * 2),
        a = zhR(),
        b = zhR();
      for (let i = 0; i < n; i++) ((of[i * 2] = a), (of[i * 2 + 1] = b));
      e.setAttribute('aLx', new THREE.BufferAttribute(lx, 1));
      e.setAttribute('aOf', new THREE.BufferAttribute(of, 2));
      if (r) e.rotateX(r[0] || 0), e.rotateY(r[1] || 0), e.rotateZ(r[2] || 0);
      e.translate(p[0], p[1], p[2] + Z0);
      if (!B.has(m)) B.set(m, []);
      B.get(m).push(e);
    },
    cy = (m, x, y, z0, z1, r, r2 = r, n = 16) => put(m, new THREE.CylinderGeometry(r2, r, z1 - z0, n).rotateX(PI / 2), [x, y, (z0 + z1) / 2]),
    tb = (m, P, r, n = 8, k = 24) => put(m, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map((q) => new V3_(...q))), k, r, n), [0, 0, 0]),
    sp = (m, x, y, z, r, s = [1, 1, 1]) => put(m, new THREE.SphereGeometry(r, 18, 12).scale(...s), [x, y, z]),
    leaf = [],
    lf = (x, y, z, s, n = [0, 0, 1], c = 0) => leaf.push([x, y, z + Z0, s, n, c]);
  // ---- pergola
  for (const [x, y] of [
    [1.7, -19.04],
    [4.9, -19.04],
  ]) {
    bx(wd, x - 0.055, y - 0.055, 0.02, x + 0.055, y + 0.055, 2.5);
    bx(st, x - 0.1, y - 0.1, 0, x + 0.1, y + 0.1, 0.09);
    for (const s of [-1, 1]) if (x + s * 0.5 > 1.6 && x + s * 0.5 < 5) put(wd, new THREE.BoxGeometry(0.06, 0.05, 0.75), [x + s * 0.24, y, 2.24], [0, s * 0.785, 0], 2);
  }
  bx(wd, 1.35, -19.1, 2.5, 5.25, -18.98, 2.64);
  bx(wd, 1.55, -17.2, 2.5, 5.05, -17.14, 2.64);
  for (let i = 0; i < 9; i++) {
    const x = 1.62 + i * 0.42;
    bx(wd, x - 0.025, -19.45, 2.64, x + 0.025, -17.14, 2.76);
  }
  for (let i = 0; i < 6; i++) bx(wd, 1.4, -19.3 + i * 0.4, 2.76, 5.2, -19.26 + i * 0.4, 2.79);
  for (let i = 0; i < 620; i++) {
    const k = zhR(),
      x = k < 0.72 ? rn(1.4, 5.2) : rn(0, 1) < 0.5 ? 1.7 + rn(-0.14, 0.14) : 4.9 + rn(-0.14, 0.14),
      d = k < 0.72;
    lf(x, d ? rn(-19.5, -17.3) - (zhR() < 0.25 ? 0.12 : 0) : -19.04 + rn(-0.14, 0.14), d ? 2.74 + rn(-0.14, 0.2) : rn(0.3, 2.7), rn(0.07, 0.13), [rn(-0.3, 0.3), -0.3, 1], 1);
  }
  // svetielka na šnúre
  ZH.lm = M({ color: 0xffe2b0, emissive: 0xffb65a, emissiveIntensity: 1 });
  for (const [a, b] of [
    [
      [1.7, -19.1, 2.46],
      [4.9, -19.1, 2.46],
    ],
    [
      [4.9, -19.1, 2.46],
      [5.35, -25.2, 2.1],
    ],
    [
      [1.7, -19.1, 2.46],
      [-3.1, -22.9, 2.5],
    ],
  ]) {
    const P = [],
      n = Math.round(hypot(b[0] - a[0], b[1] - a[1]) / 0.42);
    for (let i = 0; i <= 12; i++) {
      const u = i / 12;
      P.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) - 0.55 * 4 * u * (1 - u) * (n / 16)]);
    }
    tb(ir, P, 0.006, 5, 40);
    for (let i = 1; i < n; i++) {
      const u = i / n,
        z = lerp(a[2], b[2], u) - 0.55 * 4 * u * (1 - u) * (n / 16);
      cy(ir, lerp(a[0], b[0], u), lerp(a[1], b[1], u), z - 0.05, z, 0.012, 0.012, 8);
      sp(ZH.lm, lerp(a[0], b[0], u), lerp(a[1], b[1], u), z - 0.082, 0.032, [1, 1, 1.25]);
    }
  }
  // ---- stolík, stolička, gril, kvetináče
  cy(ir, 4.55, -18.45, 0.02, 0.05, 0.2);
  cy(ir, 4.55, -18.45, 0.05, 0.7, 0.022);
  cy(wg, 4.55, -18.45, 0.7, 0.73, 0.32, 0.32, 32);
  cy(tc, 4.55, -18.45, 0.73, 0.83, 0.05, 0.065);
  for (let i = 0; i < 26; i++) lf(4.55 + rn(-0.07, 0.07), -18.45 + rn(-0.07, 0.07), 0.9 + rn(-0.05, 0.09), rn(0.035, 0.06), [rn(-1, 1), rn(-1, 1), 0.8]);
  const gx = 1.9,
    gy = -17.72;
  put(rd, new THREE.SphereGeometry(0.27, 28, 12, 0, PI * 2, 0, PI / 2).rotateX(-PI / 2), [gx, gy, 0.78]);
  put(rd, new THREE.SphereGeometry(0.275, 28, 12, 0, PI * 2, 0, PI / 2).scale(1, 0.72, 1).rotateX(PI / 2), [gx, gy, 0.795]);
  put(sl, new THREE.TorusGeometry(0.274, 0.008, 8, 40), [gx, gy, 0.787]);
  for (let i = 0; i < 3; i++) {
    const a = i * 2.094 + 0.4;
    tb(ir, [[gx + 0.14 * cos(a), gy + 0.14 * sin(a), 0.58], [gx + 0.27 * cos(a), gy + 0.27 * sin(a), 0.03]], 0.012, 8, 2);
  }
  bx(wd, gx - 0.07, gy - 0.02, 1.02, gx + 0.07, gy + 0.02, 1.045);
  for (const s of [-1, 1]) bx(ir, gx + s * 0.055 - 0.008, gy - 0.008, 0.97, gx + s * 0.055 + 0.008, gy + 0.008, 1.02);
  for (const [x, y, r] of [
    [3.55, -17.42, 0.15],
    [5.1, -17.45, 0.19],
    [1.62, -17.4, 0.1],
  ]) {
    cy(tc, x, y, 0.15, 0.15 + r * 1.7, r * 0.72, r);
    cy(so, x, y, 0.13 + r * 1.68, 0.15 + r * 1.68, r * 0.9);
    for (let i = 0; i < 46; i++) lf(x + rn(-r, r), y + rn(-r, r), 0.2 + r * 1.9 + rn(0, r * 2), rn(0.06, 0.1), [rn(-1, 1), rn(-1, 1), 1]);
    for (let i = 0; i < 9; i++) ZH.fl.push([x + rn(-r, r), y + rn(-r, r) - 0.04, 0.2 + r * 2.4 + rn(0, r * 1.4), 0.5, i % 3]);
  }
  // ---- tehlový sokel, okenice, lampa, hadica
  for (const [a, b] of [
    [-4.74, 2.2],
    [3.56, 5.54],
  ])
    bx(br, a, -17.2, 0, b, -17.1, 0.44, { ax: 0 });
  for (const [a, b] of [
    [-4.76, 2.2],
    [3.56, 5.56],
  ])
    bx(st, a, -17.23, 0.44, b, -17.1, 0.49);
  for (const [x, z0, z1, w] of [
    [-4.18, 0.5, 2.3, 0.4],
    [-0.02, 0.5, 2.3, 0.4],
    [5.2, 1.15, 2.22, 0.36],
  ]) {
    for (const s of [0, 1]) bx(wg, x - w / 2 + s * (w - 0.055), -17.19, z0, x - w / 2 + 0.055 + s * (w - 0.055), -17.13, z1);
    bx(wg, x - w / 2 + 0.03, -17.145, z0 + 0.03, x + w / 2 - 0.03, -17.13, z1 - 0.03);
    for (const z of [z0, (z0 + z1) / 2 - 0.03, z1 - 0.06]) bx(wg, x - w / 2, -17.185, z, x + w / 2, -17.13, z + 0.06);
    for (let z = z0 + 0.09; z < z1 - 0.07; z += 0.055) put(wg, new THREE.BoxGeometry(w - 0.1, 0.012, 0.05), [x, -17.155, z], [0.6, 0, 0], 0);
  }
  bx(ir, 3.5, -17.2, 1.95, 3.58, -17.12, 2.2);
  cy(ZH.lm, 3.54, -17.27, 1.98, 2.14, 0.045, 0.05, 12);
  cy(ir, 3.54, -17.27, 2.14, 2.2, 0.075, 0.01, 12);
  for (let i = 0; i < 4; i++) put(gr, new THREE.TorusGeometry(0.15 + 0.012 * (i % 2), 0.014, 8, 36).rotateX(PI / 2), [5.35, -17.22 - i * 0.028, 0.85]);
  tb(gr, [[5.35, -17.3, 0.7], [5.5, -17.6, 0.06], [5.9, -18.0, 0.03], [5.8, -18.7, 0.03], [6.15, -19.0, 0.03]], 0.014, 8, 40);
  // brečtan na rohu domu
  for (let i = 0; i < 520; i++) {
    const h = zhR() ** 0.8 * 2.7,
      s = 0.55 * (1 - h / 3.4) + 0.12;
    lf(-4.72 + rn(0, 1) * s * 1.5 - 0.05, -17.16 - rn(0, 0.09), h, rn(0.05, 0.1), [0, -1, 0.35], 1);
  }
  // ---- záhon pod oknom
  for (let i = 0; i < 27; i++) {
    const x = -4.45 + i * 0.222;
    put(st, new THREE.DodecahedronGeometry(0.1, 1).scale(1.15, 0.8, 0.62), [x + rn(-0.02, 0.02), -18.0 + rn(-0.03, 0.03), 0.03], [0, 0, rn(0, 3)]);
  }
  bx(so, -4.5, -17.96, -0.02, 1.45, -17.2, 0.045);
  for (let i = 0; i < 190; i++) {
    const x = rn(-4.4, 1.38),
      y = rn(-17.9, -17.3),
      h = lerp(0.16, 0.5, (y + 17.9) / 0.6) * rn(0.8, 1.2);
    ZH.fl.push([x, y, h, 1, Math.floor((x + 4.4) * 1.3 + rn(0, 1.4)) % 5]);
    if (i % 2) for (let k = 0; k < 3; k++) lf(x + rn(-0.07, 0.07), y + rn(-0.07, 0.07), rn(0.07, h * 0.8), rn(0.04, 0.075), [rn(-1, 1), rn(-1, 0.3), 1]);
  }
  // trpaslík
  {
    const x = 0.95,
      y = -18.0;
    cy(M({ color: 0x3e6aa0, roughness: 0.5 }), x, y, 0.05, 0.25, 0.09, 0.055);
    sp(M({ color: 0xe0ab86, roughness: 0.5 }), x, y, 0.29, 0.056);
    put(M({ color: 0xf0ece2, roughness: 0.7 }), new THREE.ConeGeometry(0.052, 0.13, 14).rotateX(-PI / 2), [x, y - 0.035, 0.22]);
    put(M({ color: 0xd08a1e, roughness: 0.5 }), new THREE.ConeGeometry(0.062, 0.18, 18).rotateX(PI / 2), [x, y, 0.41], [0.12, 0, 0]);
    sp(M({ color: 0xd98d6a, roughness: 0.5 }), x, y - 0.058, 0.287, 0.015);
  }
  // ---- vyvýšené hriadky so zeleninou
  for (const [b, k] of [
    [ZHS[0], 0],
    [ZHS[1], 1],
  ]) {
    for (let i = 0; i < 3; i++) {
      const z = 0.02 + i * 0.125;
      bx(wd, b[0], b[1], z, b[2], b[1] + 0.035, z + 0.118);
      bx(wd, b[0], b[3] - 0.035, z, b[2], b[3], z + 0.118);
      bx(wd, b[0], b[1], z, b[0] + 0.035, b[3], z + 0.118);
      bx(wd, b[2] - 0.035, b[1], z, b[2], b[3], z + 0.118);
    }
    for (const x of [b[0], b[2]]) for (const y of [b[1], b[3]]) bx(wd, x - 0.04, y - 0.04, 0, x + 0.04, y + 0.04, 0.44);
    bx(so, b[0] + 0.03, b[1] + 0.03, 0.3, b[2] - 0.03, b[3] - 0.03, 0.345);
    for (let a = 0; a < 3; a++)
      for (let c = 0; c < 4; c++) {
        const x = lerp(b[0] + 0.22, b[2] - 0.22, a / 2),
          y = lerp(b[1] + 0.22, b[3] - 0.22, c / 3);
        if (k) {
          // šalát a kapusta
          for (let i = 0; i < 22; i++) {
            const q = i * 2.4,
              r = 0.02 + 0.0055 * i;
            lf(x + cos(q) * r, y + sin(q) * r, 0.36 + 0.1 * (1 - r / 0.15), 0.06, [cos(q) * 0.7, sin(q) * 0.7, 1], a % 2 ? 2 : 0);
          }
        } else {
          // paradajky na tyčiach
          cy(wd, x, y, 0.3, 1.32, 0.011, 0.011, 7);
          for (let i = 0; i < 34; i++) lf(x + rn(-0.13, 0.13), y + rn(-0.13, 0.13), rn(0.42, 1.25), rn(0.05, 0.085), [rn(-1, 1), rn(-1, 1), 0.7]);
          for (let i = 0; i < 5; i++) sp(i % 4 ? rd : gr, x + rn(-0.13, 0.13), y + rn(-0.13, 0.13), rn(0.48, 1.05), rn(0.026, 0.036));
        }
      }
  }
  // ---- šnúra na bielizeň
  for (const y of [-18.5, -22.6]) {
    cy(ir, -7.2, y, 0, 1.95, 0.03, 0.026);
    bx(ir, -7.62, y - 0.02, 1.9, -6.78, y + 0.02, 1.94);
  }
  for (const x of [-7.55, -7.2, -6.85]) tb(ro, [[x, -18.5, 1.94], [x, -20.55, 1.87], [x, -22.6, 1.94]], 0.004, 5, 14);
  for (const [x, a, b, h, c] of [
    [-6.85, -19.0, -20.55, 1.15, 0xa9a79e],
    [-6.85, -20.8, -21.45, 0.62, 0x2c5577],
    [-6.85, -21.65, -22.25, 0.7, 0x8c3022],
    [-7.55, -19.3, -20.6, 1.05, 0xa08845],
    [-7.2, -21.0, -22.1, 0.9, 0x98a0a5],
  ]) {
    const e = new THREE.PlaneGeometry(a - b, h, 22, 14).rotateX(PI / 2).rotateZ(PI / 2);
    e.translate(x, (a + b) / 2, 1.89 - h / 2 + Z0);
    const o = new THREE.Mesh(e, M({ color: c, side: 2, roughness: 0.95, normalMap: T.linen_n }));
    o.castShadow = o.receiveShadow = true;
    o.userData = { p: e.attributes.position.array.slice(), h, z: 1.89 + Z0 };
    ZH.w.push(o);
    g.add(o);
    for (const y of [a - 0.06, (a + b) / 2, b + 0.06]) bx(wd, x - 0.008, y - 0.008, 1.86, x + 0.008, y + 0.008, 1.94);
  }
  // ---- hojdačka z pneumatiky
  {
    const s = (ZH.sw = new THREE.Group()),
      a = (m, e, x = 0, y = 0, z = 0) => {
        const o = new THREE.Mesh(e, m);
        o.position.set(x, y, z);
        o.castShadow = o.receiveShadow = true;
        s.add(o);
      };
    s.position.set(-2.95, -25.0, 3.95 + Z0);
    a(rb, new THREE.TorusGeometry(0.27, 0.095, 18, 40).scale(1, 1, 0.95).rotateX(PI / 2), 0, 0, -3.1);
    for (let i = 0; i < 44; i++) {
      const q = (i / 44) * PI * 2;
      a(rb, new THREE.BoxGeometry(0.022, 0.13, 0.016).rotateY(-q), cos(q) * 0.363, 0, -3.1 + sin(q) * 0.363);
    }
    a(ro, new THREE.CylinderGeometry(0.013, 0.013, 2.78, 10).rotateX(PI / 2), 0, 0, -1.39);
    a(ro, new THREE.TorusGeometry(0.105, 0.014, 8, 24).rotateY(PI / 2), 0, 0, -2.83);
    g.add(s);
    tb(M({ map: T.bark, normalMap: T.bark_n }), [[-4.4, -23.9, 3.55], [-3.6, -24.5, 3.85], [-2.95, -25.0, 3.98], [-2.3, -25.5, 4.05]], 0.075, 10, 20);
  }
  // ---- fúrik s hlinou, krhla
  {
    const x = 5.02,
      y = -24.2;
    put(M({ color: 0x2f6a4a, roughness: 0.45, metalness: 0.2 }), new THREE.CylinderGeometry(0.36, 0.22, 0.26, 4, 1).rotateX(PI / 2).rotateZ(PI / 4).scale(0.95, 1.25, 1), [x, y, 0.45]);
    put(so, new THREE.SphereGeometry(0.24, 16, 8).scale(1, 1.3, 0.4), [x, y, 0.56]);
    put(rb, new THREE.TorusGeometry(0.13, 0.038, 12, 28).rotateY(PI / 2), [x, y - 0.55, 0.17]);
    cy(sl, x, y - 0.55, 0.15, 0.19, 0.03);
    for (const s of [-1, 1]) {
      tb(wd, [[x + s * 0.05, y - 0.55, 0.17], [x + s * 0.2, y - 0.1, 0.32], [x + s * 0.27, y + 0.75, 0.56]], 0.018, 8, 12);
      tb(ir, [[x + s * 0.22, y + 0.25, 0.36], [x + s * 0.24, y + 0.35, 0.02]], 0.014, 8, 3);
    }
    const k = [6.25, -20.7];
    cy(sl, k[0], k[1], 0.02, 0.24, 0.1, 0.095);
    tb(sl, [[k[0] - 0.08, k[1], 0.07], [k[0] - 0.2, k[1], 0.2], [k[0] - 0.28, k[1], 0.3]], 0.014, 8, 8);
    put(sl, new THREE.ConeGeometry(0.045, 0.05, 14).rotateY(0).rotateZ(PI / 2), [k[0] - 0.3, k[1], 0.32]);
    tb(sl, [[k[0] + 0.09, k[1], 0.06], [k[0] + 0.19, k[1], 0.17], [k[0] + 0.05, k[1], 0.31], [k[0] - 0.06, k[1], 0.25]], 0.009, 8, 16);
  }
  // ---- kôlňa: dosková brána, okenica s kvetmi, búdka na plote
  {
    const o = new THREE.Group();
    for (let i = 0; i < 6; i++) {
      const e = new THREE.BoxGeometry(0.132, 0.02, 1.74);
      zhTag(e, 0);
      const q = new THREE.Mesh(e, wr);
      q.position.set(0.075 + i * 0.14, 0.062, 0.905);
      o.add(q);
    }
    for (const z of [0.3, 1.5]) {
      const e = new THREE.BoxGeometry(0.8, 0.022, 0.11);
      zhTag(e, 1);
      const q = new THREE.Mesh(e, wr);
      q.position.set(0.425, 0.082, z);
      o.add(q);
    }
    const e = new THREE.BoxGeometry(1.32, 0.02, 0.1);
    zhTag(e, 1);
    const q = new THREE.Mesh(e, wr);
    q.position.set(0.425, 0.08, 0.9);
    q.rotation.y = -0.98;
    o.add(q);
    const h = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.008, 8, 20).rotateX(PI / 2), ir);
    h.position.set(0.76, 0.1, 0.92);
    o.add(h);
    LF.sleaf.add(o);
    for (const q of o.children) q.castShadow = q.receiveShadow = true;
    ZH.dr = o;
  }
  bx(wd, 5.14, -26.85, 0.78, 5.34, -25.95, 0.93);
  for (let i = 0; i < 40; i++) lf(rn(5.14, 5.32), rn(-26.8, -26), rn(0.95, 1.08), rn(0.05, 0.08), [-0.6, rn(-1, 1), 1]);
  for (let i = 0; i < 22; i++) ZH.fl.push([rn(5.12, 5.3), rn(-26.82, -25.98), rn(1.0, 1.12), 0.5, i % 2 ? 0 : 3]);
  {
    const x = 7.94,
      y = -20.1;
    bx(wd, x - 0.05, y - 0.05, 0, x + 0.05, y + 0.05, 1.95);
    bx(wr, x - 0.12, y - 0.1, 1.95, x + 0.1, y + 0.1, 2.2, { ax: 2 });
    for (const s of [-1, 1]) put(wg, new THREE.BoxGeometry(0.3, 0.19, 0.018), [x - 0.01, y + s * 0.07, 2.25], [-s * 0.72, 0, 0], 0);
    cy(rb, x, y, 2.05, 2.06, 0.001);
    put(rb, new THREE.CylinderGeometry(0.026, 0.026, 0.01, 18).rotateZ(PI / 2), [x - 0.122, y, 2.1]);
  }
  // zloženie sietí
  for (const [m, L] of B) {
    let n = 0;
    for (const e of L) n += e.attributes.position.count;
    const o = new THREE.BufferGeometry();
    for (const [k, s] of [
      ['position', 3],
      ['normal', 3],
      ['uv', 2],
      ['aLx', 1],
      ['aOf', 2],
    ]) {
      const a = new Float32Array(n * s);
      let i = 0;
      for (const e of L) (a.set(e.attributes[k].array, i), (i += e.attributes[k].array.length));
      o.setAttribute(k, new THREE.BufferAttribute(a, s));
    }
    const q = new THREE.Mesh(o, m);
    q.castShadow = m !== ZH.lm;
    q.receiveShadow = true;
    g.add(q);
    await breath();
  }
  // listy: karty ako na kríkoch
  for (const c of [0, 1, 2]) {
    const L = leaf.filter((q) => q[5] === c),
      e = new THREE.PlaneGeometry(2, 2),
      m = cloneM([].concat(HM.foliage.material)[0]);
    m.sunRef = { value: 0.5 };
    m.color.set([0xd6dcc4, 0xaec29a, 0xb6a6c0][c]);
    const o = new THREE.InstancedMesh(e, m, L.length),
      X = new THREE.Matrix4(),
      qt = new THREE.Quaternion(),
      e_ = new THREE.Euler();
    L.forEach((q, i) => {
      qt.setFromUnitVectors(new V3_(0, 0, 1), new V3_(...q[4]).normalize()).multiply(new THREE.Quaternion().setFromEuler(e_.set(rn(-0.6, 0.6), rn(-0.6, 0.6), rn(0, 6))));
      X.compose(new V3_(q[0], q[1], q[2]), qt, new V3_(q[3], q[3], q[3]));
      o.setMatrixAt(i, X);
    });
    o.castShadow = o.receiveShadow = true;
    g.add(o);
  }
  // kvety: stonka, lupene, stred
  {
    const n = ZH.fl.length,
      pe = [],
      pn = [];
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * PI * 2,
        b = 0.33;
      for (const [r, d, z] of [
        [0.1, 0, 0],
        [0.72, -b, 0.16],
        [1, 0, 0.1],
        [0.1, 0, 0],
        [1, 0, 0.1],
        [0.72, b, 0.16],
      ]) {
        pe.push(cos(a + d) * r, sin(a + d) * r, z);
        pn.push(cos(a) * -0.2, sin(a) * -0.2, 1);
      }
    }
    const ge = new THREE.BufferGeometry();
    ge.setAttribute('position', new THREE.Float32BufferAttribute(pe, 3));
    ge.setAttribute('normal', new THREE.Float32BufferAttribute(pn, 3));
    const a = new THREE.InstancedMesh(ge, M({ side: 2, roughness: 0.8 }), n),
      b = new THREE.InstancedMesh(new THREE.SphereGeometry(0.24, 10, 8).scale(1, 1, 0.5), M({ color: 0xe0a92a, roughness: 0.9 }), n),
      c = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.003, 0.004, 1, 5).rotateX(PI / 2).translate(0, 0, -0.5), gr, n),
      X = new THREE.Matrix4(),
      qt = new THREE.Quaternion(),
      cc = [0xe8503a, 0xf3f0e6, 0xf2b632, 0xd76bb0, 0x6f7fe0].map((k) => new THREE.Color(k));
    ZH.fl.forEach((f, i) => {
      const s = rn(0.032, 0.05) * (f[3] < 1 ? 0.8 : 1);
      qt.setFromEuler(new THREE.Euler(rn(0.1, 0.9), rn(-0.4, 0.4), rn(0, 6)));
      X.compose(new V3_(f[0], f[1], f[2] + Z0), qt, new V3_(s, s, s));
      a.setMatrixAt(i, X);
      a.setColorAt(i, cc[f[4]]);
      b.setMatrixAt(i, X);
      X.compose(new V3_(f[0], f[1], f[2] + Z0), new THREE.Quaternion(), new V3_(1, 1, f[3] < 1 ? 0.12 : f[2]));
      c.setMatrixAt(i, X);
    });
    for (const o of [a, b, c]) {
      o.castShadow = o.receiveShadow = true;
      g.add(o);
    }
  }
  // motýle
  ZH.bf = [0xf2b632, 0xf3f0e6, 0x5b8fe0].map((k, i) => {
    const o = new THREE.Group(),
      e = new THREE.CircleGeometry(0.035, 14).scale(0.8, 1, 1).translate(0.03, 0, 0);
    o.userData = [new THREE.Mesh(e, M({ color: k, side: 2 })), new THREE.Mesh(e.clone().scale(-1, 1, 1), M({ color: k, side: 2 })), i];
    o.add(o.userData[0], o.userData[1]);
    g.add(o);
    return o;
  });
  g.traverse((o) => (o.frustumCulled = o.isInstancedMesh ? false : o.frustumCulled));
  W.add(g);
  for (const b of ZHS) homeSolids.push([...b, 0, 1]);
  WS = null;
}
let zhS = 7;
const zhR = () => ((zhS = (zhS * 16807) % 2147483647), zhS / 2147483647);
function zhTag(e, ax) {
  const n = e.attributes.position.count;
  e.setAttribute('aLx', new THREE.BufferAttribute(new Float32Array(n).fill(ax), 1));
  e.setAttribute('aOf', new THREE.BufferAttribute(new Float32Array(n * 2).fill(zhR()), 2));
}
function zhTick(v) {
  if (!zhOn()) return;
  if (!ZH.on && v) zhBuild().catch((e) => console.warn('záhrada', e));
  if (!ZH.g) return;
  ZH.g.visible = v;
  if (!v) return;
  const t = (G.time || 0) % 1000;
  for (const o of ZH.w) {
    const p = o.geometry.attributes.position,
      q = o.userData;
    for (let i = 0; i < p.count; i++) {
      const y = q.p[i * 3 + 1],
        z = q.p[i * 3 + 2],
        k = clamp((q.z - z) / q.h);
      p.setX(i, q.p[i * 3] + k * (0.1 * sin(t * 1.4 + y * 2.2) + 0.05 * sin(t * 2.9 + y * 5 + z * 3) + 0.06) + 0.012 * sin(y * 19) * (1 - 0.5 * k));
    }
    p.needsUpdate = true;
    o.geometry.computeVertexNormals();
  }
  if (ZH.sw) ZH.sw.rotation.set(0.07 * sin(t * 1.75), 0.03 * sin(t * 1.3 + 1), 0.25 * sin(t * 0.4));
  const nt = DRK14();
  if (ZH.lm) ZH.lm.emissiveIntensity = nt ? 16 : 0.35;
  for (const o of ZH.bf || []) {
    const [a, b, i] = o.userData,
      u = t * 0.35 + i * 7;
    o.visible = !nt;
    o.position.set(-1.5 + 2.9 * sin(u * 0.9 + i), -18.6 - 1.2 * (1 + sin(u * 1.3)), -2.67 + 0.7 + 0.25 * sin(u * 3.7) + 0.1 * sin(t * 6 + i));
    o.rotation.set(0.5, 0, u * 1.2);
    a.rotation.y = -1.1 * abs(sin(t * 13 + i));
    b.rotation.y = -a.rotation.y;
  }
}
//ZAH-E
