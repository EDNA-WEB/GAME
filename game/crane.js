// Šrotovisko: hydraulická ruka, ktorá láme autá, lis na kocky, fyzika (cannon-es, MIT) a deformácia plechu
import * as THREE from './three.module.min.js';
import * as CN from './cannon.js';
import { carGeo, mkCar } from './car.js';
const { sin, cos, abs, min, max, hypot, PI, sqrt, exp, sign } = Math,
  V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z),
  cl = (x, a = 0, b = 1) => min(b, max(a, x)),
  lp = (a, b, k) => a + (b - a) * k,
  ss = (a, b, x) => {
    x = cl((x - a) / (b - a));
    return x * x * (3 - 2 * x);
  },
  dA = (a, b) => {
    let d = (b - a) % (2 * PI);
    if (d > PI) d -= 2 * PI;
    if (d < -PI) d += 2 * PI;
    return d;
  };
let seed = 11;
const rnd = () => {
  seed = (seed * 16807) % 2147483647;
  return seed / 2147483647;
};
// ---- šum na pokrčenie
const hs = (x, y, z) => {
  let n = (x * 374761393 + y * 668265263 + z * 2147483647) | 0;
  n = Math.imul(n ^ (n >>> 13), 1274126177);
  return ((n ^ (n >>> 16)) >>> 0) / 4294967295;
};
const vn = (x, y, z) => {
  const i = Math.floor(x),
    j = Math.floor(y),
    k = Math.floor(z);
  let a = x - i,
    b = y - j,
    c = z - k;
  a = a * a * (3 - 2 * a);
  b = b * b * (3 - 2 * b);
  c = c * c * (3 - 2 * c);
  const L = (p, q, t) => p + (q - p) * t;
  return L(
    L(L(hs(i, j, k), hs(i + 1, j, k), a), L(hs(i, j + 1, k), hs(i + 1, j + 1, k), a), b),
    L(L(hs(i, j, k + 1), hs(i + 1, j, k + 1), a), L(hs(i, j + 1, k + 1), hs(i + 1, j + 1, k + 1), a), b),
    c,
  );
};
const rg = (x, y, z) => 1 - 2 * abs(vn(x, y, z) - 0.5) * 1.9,
  fold = (x, y, z) => rg(x * 2.6, y * 2.3, z * 2.9) * 0.62 + rg(x * 6.1 + 7, y * 5.3, z * 6.4) * 0.38 - 0.45;
// ---- textúry
function cvs(w, h = w) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return [c, c.getContext('2d')];
}
const ctex = (c, srgb = 1, rep = 1) => {
  const t = new THREE.CanvasTexture(c);
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.anisotropy = 8;
  return t;
};
function paint(base, wear, n = 1024) {
  const [c, x] = cvs(n),
    [r, y] = cvs(n / 2);
  x.fillStyle = base;
  x.fillRect(0, 0, n, n);
  y.fillStyle = '#7c7c7c';
  y.fillRect(0, 0, n / 2, n / 2);
  const W = (px, py, R, f) => {
    for (const a of [0, -n, n])
      for (const b of [0, -n, n]) if (px + a > -R && px + a < n + R && py + b > -R && py + b < n + R) f(px + a, py + b);
  };
  for (let i = 0; i < 130; i++)
    W(
      rnd() * n,
      rnd() * n,
      200,
      ((R, a, d) => (p, q) => {
        const g = x.createRadialGradient(p, q, 0, p, q, R);
        g.addColorStop(0, d ? `rgba(40,28,14,${a})` : `rgba(255,240,205,${a * 0.7})`);
        g.addColorStop(1, 'rgba(0,0,0,0)');
        x.fillStyle = g;
        x.fillRect(p - R, q - R, 2 * R, 2 * R);
      })(40 + rnd() * 160, 0.03 + 0.07 * rnd(), rnd() < 0.62),
    );
  for (let i = 0; i < 150 * wear; i++) {
    const p = rnd() * n,
      q = rnd() * n,
      l = 40 + rnd() * 260,
      g = x.createLinearGradient(0, q, 0, q + l);
    g.addColorStop(0, `rgba(70,36,14,${0.1 + 0.22 * rnd()})`);
    g.addColorStop(1, 'rgba(70,36,14,0)');
    x.fillStyle = g;
    x.fillRect(p, q, 1 + rnd() * 5, l);
  }
  for (let i = 0; i < 260 * wear; i++) {
    x.strokeStyle = rnd() < 0.5 ? 'rgba(235,225,200,.35)' : 'rgba(30,22,16,.35)';
    x.lineWidth = 0.6 + rnd() * 1.2;
    const p = rnd() * n,
      q = rnd() * n,
      a = rnd() * 6.3,
      l = 8 + rnd() * 60;
    x.beginPath();
    x.moveTo(p, q);
    x.lineTo(p + cos(a) * l, q + sin(a) * l);
    x.stroke();
  }
  for (let i = 0; i < 120 * wear; i++) {
    const p = rnd() * n,
      q = rnd() * n,
      s = ((rnd() < 0.07 ? 9 + rnd() * 17 : 1.5 + rnd() * rnd() * 9) * n) / 1024,
      P = [];
    for (let k = 0; k < 11; k++) {
      const a = (k / 11) * 6.283,
        R = s * (0.55 + 0.7 * rnd());
      P.push([cos(a) * R, sin(a) * R]);
    }
    W(p, q, 60, (a, b) => {
      for (const [e, f, k] of [
        [x, 'rgba(226,214,180,.45)', 1.1],
        [x, '#3b2114', 1],
        [x, 'rgba(120,58,24,.75)', 0.7],
        [y, '#efefef', 0.5],
      ]) {
        e.fillStyle = f;
        e.beginPath();
        P.forEach(([u, v], j) => {
          const m = e === y ? 0.5 : k,
            A = e === y ? a / 2 : a,
            B = e === y ? b / 2 : b;
          j ? e.lineTo(A + u * m, B + v * m) : e.moveTo(A + u * m, B + v * m);
        });
        e.fill();
      }
    });
  }
  return [ctex(c), ctex(r, 0)];
}
function hazard() {
  const [c, x] = cvs(256);
  x.fillStyle = '#e0a81c';
  x.fillRect(0, 0, 256, 256);
  x.fillStyle = '#17171a';
  for (let i = -2; i < 5; i++) {
    x.beginPath();
    x.moveTo(i * 128, 256);
    x.lineTo(i * 128 + 64, 256);
    x.lineTo(i * 128 + 320, 0);
    x.lineTo(i * 128 + 256, 0);
    x.fill();
  }
  for (let i = 0; i < 260; i++) {
    x.fillStyle = `rgba(${rnd() < 0.5 ? '60,34,18' : '200,190,170'},${0.15 + 0.4 * rnd()})`;
    x.fillRect(rnd() * 256, rnd() * 256, 1 + rnd() * 9, 1 + rnd() * 5);
  }
  return ctex(c);
}
function label(L, w, h, bg, fg) {
  const [c, x] = cvs(w, h);
  if (bg) {
    x.fillStyle = bg;
    x.fillRect(0, 0, w, h);
  }
  x.fillStyle = fg;
  x.textAlign = 'center';
  x.textBaseline = 'middle';
  L.forEach(([t, s, y]) => {
    x.font = `800 ${s}px "Barlow Condensed",Arial,sans-serif`;
    x.fillText(t, w / 2, y);
  });
  x.globalCompositeOperation = bg ? 'source-over' : 'destination-out';
  for (let i = 0; i < (w * h) / 900; i++) {
    x.fillStyle = `rgba(60,40,20,${rnd() * 0.7})`;
    x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 5, 1 + rnd() * 3);
  }
  return ctex(c, 1, 0);
}
function baleTex() {
  const n = 512,
    [c, x] = cvs(n),
    [b, y] = cvs(n);
  x.fillStyle = '#2a211b';
  x.fillRect(0, 0, n, n);
  y.fillStyle = '#404040';
  y.fillRect(0, 0, n, n);
  const C = [
    '#7a2b20',
    '#c9ccca',
    '#2c5b63',
    '#6b6f74',
    '#8a5a30',
    '#3c4a66',
    '#9b9484',
    '#57321d',
    '#1c1d20',
    '#b9b4a4',
    '#ffffff',
    '#ffffff',
    '#ffffff',
  ];
  for (let i = 0; i < 520; i++) {
    const p = rnd() * n,
      q = rnd() * n,
      w = 20 + rnd() * 120,
      h = 4 + rnd() * 20,
      a = (rnd() - 0.5) * 0.5,
      l = rnd();
    for (const [e, f] of [
      [x, C[(rnd() * C.length) | 0]],
      [y, `rgb(${(90 + l * 165) | 0},${(90 + l * 165) | 0},${(90 + l * 165) | 0})`],
    ]) {
      e.save();
      e.translate(p, q);
      e.rotate(a);
      e.fillStyle = 'rgba(0,0,0,.6)';
      e.fillRect(-w / 2 - 2, -h / 2 - 2, w + 4, h + 5);
      e.fillStyle = f;
      e.beginPath();
      e.moveTo(-w / 2, -h / 2 + 3);
      e.lineTo(-w / 6, -h / 2);
      e.lineTo(w / 5, -h / 2 + 2);
      e.lineTo(w / 2, -h / 2);
      e.lineTo(w / 2 - 3, h / 2);
      e.lineTo(-w / 4, h / 2 - 2);
      e.lineTo(-w / 2 + 3, h / 2);
      e.fill();
      if (e === x) {
        e.fillStyle = `rgba(70,34,14,${rnd() * 0.6})`;
        e.fillRect(-w / 2, -h / 2, w, h);
      }
      e.restore();
    }
  }
  return [ctex(c), ctex(b, 0)];
}
// ---- geometria
const rbox = (w, h, d, r = 0.03) => {
  r = min(r, w / 2.2, h / 2.2, d / 2.2);
  const a = w / 2 - r,
    b = h / 2 - r,
    s = new THREE.Shape();
  s.moveTo(-a, -b);
  s.lineTo(a, -b);
  s.lineTo(a, b);
  s.lineTo(-a, b);
  s.closePath();
  const g = new THREE.ExtrudeGeometry(s, {
    depth: d - 2 * r,
    bevelEnabled: true,
    bevelThickness: r,
    bevelSize: r,
    bevelSegments: 2,
    curveSegments: 1,
  });
  g.translate(0, 0, -(d - 2 * r) / 2);
  return g;
};
const prof = (P, w, b = 0.025, seg = 1) => {
  const s = P instanceof THREE.Shape ? P : new THREE.Shape(P.map((p) => new THREE.Vector2(...p))),
    g = new THREE.ExtrudeGeometry(s, {
      depth: w - 2 * b,
      bevelEnabled: b > 0,
      bevelThickness: b,
      bevelSize: b,
      bevelOffset: -b,
      bevelSegments: 2,
      curveSegments: seg,
    });
  g.translate(0, 0, -(w - 2 * b) / 2);
  g.rotateX(PI / 2);
  return g;
};
const cyl = (r, l, n = 20, r2 = r) => {
  const g = new THREE.CylinderGeometry(r2, r, l, n);
  g.rotateX(PI / 2);
  return g;
};
const M4 = new THREE.Matrix4(),
  Q = new THREE.Quaternion(),
  Z = V(0, 0, 1);
class Part {
  constructor() {
    this.m = new Map();
  }
  add(g, mat, m, uv = 0.5) {
    g = g.index ? g.toNonIndexed() : g;
    if (m) g.applyMatrix4(m);
    const p = g.attributes.position,
      n = g.attributes.normal;
    if (uv) {
      const u = new Float32Array(p.count * 2);
      for (let i = 0; i < p.count; i += 3) {
        const a = abs(n.getX(i) + n.getX(i + 1) + n.getX(i + 2)),
          b = abs(n.getY(i) + n.getY(i + 1) + n.getY(i + 2)),
          c = abs(n.getZ(i) + n.getZ(i + 1) + n.getZ(i + 2)),
          k = a > b && a > c ? 0 : b > c ? 1 : 2;
        for (let j = i; j < i + 3; j++) {
          u[j * 2] = (k === 0 ? p.getY(j) : p.getX(j)) * uv + 0.37 * k;
          u[j * 2 + 1] = (k === 2 ? p.getY(j) : p.getZ(j)) * uv;
        }
      }
      g.setAttribute('uv', new THREE.BufferAttribute(u, 2));
    }
    (this.m.get(mat) || this.m.set(mat, []).get(mat)).push(g);
    return this;
  }
  box(x0, y0, z0, x1, y1, z1, mat, r = 0.03, uv) {
    return this.add(
      rbox(x1 - x0, y1 - y0, z1 - z0, r),
      mat,
      new THREE.Matrix4().makeTranslation((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
      uv,
    );
  }
  tube(a, b, r, mat, n = 12, r2) {
    a = V(...a);
    b = V(...b);
    const d = b.clone().sub(a),
      l = d.length();
    return this.add(
      cyl(r, l, n, r2 ?? r),
      mat,
      new THREE.Matrix4().compose(a.add(b).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(Z, d.normalize()), V(1, 1, 1)),
    );
  }
  hose(P, r, mat) {
    return this.add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map((p) => V(...p))), P.length * 6, r, 7), mat);
  }
  pin(x, z, w, r, mat) {
    return this.tube([x, -w / 2, z], [x, w / 2, z], r, mat, 20);
  }
  build(shadow = 1) {
    const G = new THREE.Group();
    for (const [mat, L] of this.m) {
      let n = 0;
      for (const g of L) n += g.attributes.position.count;
      const o = new THREE.BufferGeometry();
      for (const [k, s] of [
        ['position', 3],
        ['normal', 3],
        ['uv', 2],
      ]) {
        const a = new Float32Array(n * s);
        let i = 0;
        for (const g of L) {
          a.set(g.attributes[k].array, i);
          i += g.attributes[k].array.length;
        }
        o.setAttribute(k, new THREE.BufferAttribute(a, s));
      }
      const q = new THREE.Mesh(o, mat);
      q.castShadow = shadow && !mat.transparent;
      q.receiveShadow = true;
      G.add(q);
    }
    return G;
  }
}
const CUT = { 1: 1, [-1]: 1 };
export function createYard(o) {
  // o: g, C [x,y], env, ce, cs, zAt, snd(name,vol,rate), on(event,data), lite
  const Y = {
      it: [],
      t: 0,
      rot: PI / 2,
      r: 8,
      H: 5.2,
      vr: 0,
      va: 0,
      vh: 0,
      sp: 0,
      grip: 0,
      gv: 0,
      held: null,
      k: 0,
      in: 0,
      view: 0,
      oy: 0,
      op: 0,
      roll: 0,
      st: { br: 0, cu: 0 },
      sh: 0,
    },
    root = (Y.root = new THREE.Group());
  root.position.set(o.C[0], o.C[1], 0);
  o.g.add(root);
  const mats = (Y.mats = []),
    mk = (p) => {
      const m = new THREE.MeshStandardMaterial({ envMap: o.env, envMapIntensity: 0.9, ...p });
      m.onBeforeCompile = (s) => {
        s.uniforms.uEnv = o.ce;
        s.uniforms.uS = o.cs;
        s.fragmentShader =
          'uniform vec3 uEnv;uniform float uS;\n' +
          s.fragmentShader.replace(
            '#include <lights_fragment_end>',
            '#include <lights_fragment_end>\nreflectedLight.directDiffuse*=uS;reflectedLight.directSpecular*=uS;reflectedLight.indirectDiffuse*=uEnv;reflectedLight.indirectSpecular*=uEnv;',
          );
        // v daždi sú povrchy tmavšie a lesklé
        s.uniforms.uWet = window.UWET;
        s.fragmentShader =
          'uniform float uWet;\n' +
          s.fragmentShader.replace(
            '#include <roughnessmap_fragment>',
            '#include <roughnessmap_fragment>\nroughnessFactor*=mix(1.,.42,uWet);diffuseColor.rgb*=mix(1.,.72,uWet);',
          );
      };
      m.customProgramCacheKey = () => 'scr';
      mats.push(m);
      return m;
    };
  const [yt, yr] = paint('#d89a12', 1),
    [gt, gr_] = paint('#4a4d52', 1.3, 512),
    [st, sr_] = paint('#8d9094', 1.6, 512),
    [bt, bb] = baleTex(),
    hz = hazard();
  const yel = mk({ map: yt, roughnessMap: yr, metalness: 0.1 }),
    gry = mk({ map: gt, roughnessMap: gr_, metalness: 0.25 }),
    stl = mk({ map: st, roughnessMap: sr_, roughness: 0.85, metalness: 0.7 }),
    chr = mk({ color: 0xc9cdd2, roughness: 0.16, metalness: 1 }),
    rub = mk({ color: 0x17181a, roughness: 0.88 }),
    blk = mk({ color: 0x0c0d0f, roughness: 0.7 }),
    haz = mk({ map: hz, roughness: 0.6 }),
    tip = mk({ color: 0xa7abb0, map: st, roughness: 0.42, metalness: 0.9 }),
    red = mk({ color: 0xa82418, roughness: 0.5 }),
    grn = mk({ map: gt, color: 0x9fd0a8, roughness: 0.7 }),
    lampM = mk({ color: 0xfff2d0, emissive: 0xffe2a8, emissiveIntensity: 0.5 }),
    bcn = mk({ color: 0xff8a10, emissive: 0xff7a00, emissiveIntensity: 0.3, roughness: 0.3 }),
    glas = mk({ color: 0x9fb4bd, roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.2, side: 2, depthWrite: false }),
    conc = mk({ map: st, color: 0xb8ae9c, roughness: 0.95 });
  Y.lampM = lampM;
  const T = (x, y, z) => new THREE.Matrix4().makeTranslation(x, y, z),
    RT = (x, y, z, e) => new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(...e)), V(1, 1, 1)),
    dec = (P, tx, w, h, m) => P.add(new THREE.PlaneGeometry(w, h), tx, m, 0),
    dm = (L, w, h, bg, fg) =>
      mk({
        map: label(L, w, h, bg, fg),
        transparent: !bg,
        alphaTest: bg ? 0 : 0.3,
        roughness: 0.6,
        polygonOffset: true,
        polygonOffsetFactor: -2,
      });
  // ---- podvozok
  {
    const P = new Part();
    P.box(-4.1, -4.1, -0.3, 4.1, 4.1, 0.06, conc, 0.05, 0.25);
    for (const a of [0, 1, 2, 3]) {
      const c = [
        [-1, -1],
        [1, -1],
        [1, 1],
        [-1, 1],
      ][a];
      P.box(c[0] * 4.02 - 0.12, c[1] * 4.02 - 0.12, 0.06, c[0] * 4.02 + 0.12, c[1] * 4.02 + 0.12, 0.95, haz, 0.03, 1.6);
    }
    for (const s of [-1, 1]) {
      const y = s * 1.28;
      P.add(
        prof(
          [
            [-1.75, 0.28],
            [1.75, 0.28],
            [1.95, 0.52],
            [1.75, 0.74],
            [-1.75, 0.74],
            [-1.95, 0.52],
          ],
          0.34,
        ),
        gry,
        T(0, y, 0),
      );
      for (const x of [-1.78, 1.78]) {
        P.tube([x, y - 0.2, 0.53], [x, y + 0.2, 0.53], 0.36, stl, 26);
        P.tube([x, y - 0.33, 0.53], [x, y + 0.33, 0.53], 0.13, gry, 14);
      }
      for (let i = 0; i < 6; i++) P.tube([-1.2 + i * 0.48, y - 0.21, 0.22], [-1.2 + i * 0.48, y + 0.21, 0.22], 0.13, stl, 16);
      const n = 50,
        Lh = 3.56,
        R = 0.47,
        per = 2 * Lh + 2 * PI * R;
      for (let i = 0; i < n; i++) {
        let u = (i / n) * per,
          x,
          z,
          a;
        if (u < Lh) {
          x = -Lh / 2 + u;
          z = 0.53 - R;
          a = 0;
        } else if (u < Lh + PI * R) {
          a = (u - Lh) / R;
          x = Lh / 2 + sin(a) * R;
          z = 0.53 - cos(a) * R;
        } else if (u < 2 * Lh + PI * R) {
          x = Lh / 2 - (u - Lh - PI * R);
          z = 0.53 + R;
          a = PI;
        } else {
          a = PI + (u - 2 * Lh - PI * R) / R;
          x = -Lh / 2 + sin(a) * R;
          z = 0.53 - cos(a) * R;
        }
        const m = RT(x, y, z, [0, -a, 0]);
        P.add(rbox(0.135, 0.62, 0.045, 0.012), gry, m.clone());
        P.add(rbox(0.03, 0.6, 0.05, 0.008), stl, m.clone().multiply(T(-0.03, 0, -0.04)));
      }
    }
    P.box(-1.15, -1.15, 0.38, 1.15, 1.15, 0.86, yel, 0.08);
    P.box(-0.7, -1.3, 0.42, 0.7, 1.3, 0.72, gry, 0.05);
    P.add(cyl(1.02, 0.3, 44), stl, T(0, 0, 1.0));
    for (let i = 0; i < 28; i++) P.add(cyl(0.035, 0.06, 8), blk, T(cos((i / 28) * 6.283) * 0.94, sin((i / 28) * 6.283) * 0.94, 1.17));
    const g = P.build();
    root.add(g);
    Y.under = g;
  }
  // ---- otočná nadstavba
  const up = (Y.up = new THREE.Group());
  up.position.z = 1.16;
  root.add(up);
  {
    const P = new Part();
    P.box(-2.7, -1.38, 0, 1.55, 1.38, 0.26, gry, 0.05);
    P.box(-2.45, -1.36, 0.26, -0.35, 1.36, 1.62, yel, 0.1);
    const cw = new THREE.Shape();
    cw.moveTo(-2.35, -1.42);
    cw.lineTo(-2.35, 1.42);
    cw.lineTo(-2.75, 1.42);
    cw.quadraticCurveTo(-3.3, 1.1, -3.34, 0);
    cw.quadraticCurveTo(-3.3, -1.1, -2.75, -1.42);
    cw.closePath();
    {
      const g = new THREE.ExtrudeGeometry(cw, {
        depth: 1.18,
        bevelEnabled: true,
        bevelThickness: 0.06,
        bevelSize: 0.06,
        bevelOffset: -0.06,
        bevelSegments: 3,
        curveSegments: 14,
      });
      P.add(g, gry, T(0, 0, 0.14));
    }
    dec(P, haz, 0.34, 1.1, RT(-3.31, 0.0, 0.74, [PI / 2, -PI / 2, 0]));
    P.box(-2.3, -1.2, 1.6, -0.5, 1.2, 1.72, gry, 0.03);
    for (let i = 0; i < 9; i++) P.box(-2.15 + i * 0.18, -0.85, 1.71, -2.05 + i * 0.18, 0.85, 1.75, blk, 0.01);
    for (const s of [-1, 1])
      for (let i = 0; i < 6; i++) P.add(rbox(1.15, 0.02, 0.055, 0.008), blk, RT(-1.35, s * 1.365, 0.42 + i * 0.085, [s * 0.5, 0, 0]));
    P.tube([-0.72, -0.95, 1.6], [-0.72, -0.95, 2.45], 0.075, stl, 16);
    P.hose(
      [
        [-0.72, -0.95, 2.42],
        [-0.72, -0.95, 2.55],
        [-0.86, -0.95, 2.62],
      ],
      0.07,
      blk,
    );
    P.box(-0.2, -1.34, 0.26, 1.45, -0.52, 1.05, yel, 0.07);
    P.box(-0.05, -1.2, 1.04, 1.3, -0.66, 1.08, stl, 0.01, 1.5);
    P.tube([0.2, -0.93, 1.05], [0.2, -0.93, 1.13], 0.09, blk, 16);
    for (const [a, b] of [
      [
        [-2.35, 1.3, 1.65],
        [-0.45, 1.3, 1.65],
      ],
      [
        [-2.35, -1.3, 1.65],
        [-0.45, -1.3, 1.65],
      ],
    ]) {
      const h = 0.62;
      P.tube([a[0], a[1], a[2] + h], [b[0], b[1], b[2] + h], 0.02, yel, 8);
      P.tube([a[0], a[1], a[2] + h / 2], [b[0], b[1], b[2] + h / 2], 0.016, yel, 8);
      for (let i = 0; i < 4; i++) {
        const x = lp(a[0], b[0], i / 3);
        P.tube([x, a[1], a[2] - 0.06], [x, a[1], a[2] + h], 0.02, yel, 8);
      }
    }
    for (const y of [-0.42, 0.34])
      P.add(
        prof(
          [
            [0.15, 0.2],
            [1.45, 0.2],
            [1.35, 0.55],
            [1.02, 1.12],
            [0.74, 1.3],
            [0.48, 1.18],
            [0.2, 0.7],
          ],
          0.08,
        ),
        yel,
        T(0, y - 0.0, 0),
      );
    P.pin(0.75, 1.05, 1.0, 0.1, stl);
    // kabína
    P.box(-0.12, 0.44, 0.26, 1.45, 1.38, 0.62, gry, 0.04);
    const x0 = -0.12,
      x1 = 1.5,
      y0 = 0.46,
      y1 = 1.4,
      z0 = 0.62,
      z1 = 2.3,
      r = 0.045;
    P.box(x0, y0, z0, x1, y1, z0 + 0.08, yel, 0.02);
    P.box(x0 - 0.04, y0 - 0.04, z1 - 0.06, x1 + 0.1, y1 + 0.04, z1 + 0.05, yel, 0.05);
    for (const [x, y] of [
      [x0 + r, y0 + r],
      [x0 + r, y1 - r],
      [x1 - r, y0 + r],
      [x1 - r, y1 - r],
    ])
      P.tube([x, y, z0], [x, y, z1], r, yel, 10);
    for (const y of [y0 + 0.03, y1 - 0.03]) {
      P.box(x0, y - 0.03, z0 + 0.62, x1, y + 0.03, z0 + 0.68, yel, 0.01);
      P.box(x0 + 0.02, y - 0.02, z0 + 0.05, x1 - 0.02, y + 0.02, z0 + 0.63, yel, 0.01);
      P.box(0.55, y - 0.028, z0, 0.61, y + 0.028, z1, yel, 0.01);
    }
    P.box(x1 - 0.06, y0, z0 + 0.3, x1, y1, z0 + 0.35, yel, 0.01);
    P.box(x1 - 0.05, y0, z0, x1 - 0.01, y1, z0 + 0.32, yel, 0.01);
    P.box(x0, y0, z0, x0 + 0.04, y1, z0 + 0.8, yel, 0.01);
    P.box(0.05, 0.7, z0 + 0.06, 0.55, 1.16, z0 + 0.28, blk, 0.05);
    P.box(0.03, 0.68, z0 + 0.26, 0.56, 1.18, z0 + 0.38, rub, 0.05);
    P.add(rbox(0.12, 0.48, 0.72, 0.05), rub, RT(0.03, 0.93, z0 + 0.72, [0, -0.1, 0]));
    for (const y of [0.6, 1.26]) {
      P.box(0.18, y - 0.06, z0 + 0.06, 0.62, y + 0.06, z0 + 0.46, blk, 0.03);
      P.tube([0.54, y, z0 + 0.45], [0.58, y, z0 + 0.62], 0.016, blk, 8);
      P.add(new THREE.SphereGeometry(0.035, 12, 10), rub, T(0.585, y, z0 + 0.64));
    }
    P.box(1.22, 0.62, z0 + 0.3, 1.36, 0.84, z0 + 0.62, blk, 0.02);
    P.add(new THREE.PlaneGeometry(0.18, 0.24), lampM, RT(1.215, 0.73, z0 + 0.47, [PI / 2, -PI / 2, 0]));
    for (const y of [0.62, 1.24]) {
      P.box(x1 + 0.02, y - 0.1, z1 + 0.04, x1 + 0.12, y + 0.1, z1 + 0.2, blk, 0.02);
      P.add(new THREE.PlaneGeometry(0.16, 0.12), lampM, RT(x1 + 0.125, y, z1 + 0.12, [PI / 2, PI / 2, 0]));
    }
    P.tube([0.2, 0.93, z1 + 0.04], [0.2, 0.93, z1 + 0.1], 0.07, blk, 14);
    for (let i = 0; i < 3; i++)
      P.box(-0.9 + 0.28 * i, 1.36, 0.0 - 0.3 + i * 0.26, -0.62 + 0.28 * i, 1.66, 0.05 - 0.3 + i * 0.26, stl, 0.01, 1.5);
    P.tube([-0.2, 1.44, 0.3], [-0.2, 1.44, 1.6], 0.018, yel, 8);
    dec(
      P,
      dm(
        [
          ["RUSTY'S", 150, 95],
          ['SCRAP & SALVAGE', 74, 200],
        ],
        768,
        256,
        0,
        '#1a1a1c',
      ),
      1.38,
      0.46,
      RT(-1.38, 1.372, 1.24, [PI / 2, PI, 0]),
    );
    dec(
      P,
      dm(
        [
          ["RUSTY'S", 150, 95],
          ['SCRAP & SALVAGE', 74, 200],
        ],
        768,
        256,
        0,
        '#1a1a1c',
      ),
      1.38,
      0.46,
      RT(-1.38, -1.372, 1.24, [PI / 2, 0, 0]),
    );
    dec(
      P,
      dm(
        [
          ['DANGER', 90, 60],
          ['KEEP OUT OF REACH', 44, 128],
        ],
        384,
        170,
        '#d8b024',
        '#141414',
      ),
      0.62,
      0.28,
      RT(0.62, -1.352, 0.72, [PI / 2, 0, 0]),
    );
    up.add(P.build());
    const G_ = new Part();
    G_.add(new THREE.PlaneGeometry(x1 - x0 - 0.1, 0.92), glas, RT((x0 + x1) / 2, y1 - 0.03, z0 + 1.16, [PI / 2, 0, 0]));
    G_.add(new THREE.PlaneGeometry(x1 - x0 - 0.1, 0.92), glas, RT((x0 + x1) / 2, y0 + 0.03, z0 + 1.16, [PI / 2, 0, 0]));
    G_.add(new THREE.PlaneGeometry(y1 - y0 - 0.1, 1.24), glas, RT(x1 - 0.03, (y0 + y1) / 2, z0 + 0.99, [PI / 2, PI / 2, 0]));
    const q = G_.build(0);
    up.add(q);
    Y.glass = q;
    const b = (Y.bc = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.065, 0.12, 16).rotateX(PI / 2), bcn));
    b.position.set(0.2, 0.93, z1 + 0.16);
    up.add(b);
  }
  // ---- výložník, násada, valce
  const A = 7.4,
    B = 5.6,
    PV = V(0.75, -0.04, 1.05),
    boom = new THREE.Group(),
    stick = new THREE.Group();
  boom.position.copy(PV);
  up.add(boom);
  boom.add(stick);
  stick.position.set(A, 0, 0);
  {
    const s = new THREE.Shape();
    s.moveTo(-0.22, -0.2);
    s.quadraticCurveTo(-0.32, 0, -0.18, 0.22);
    s.bezierCurveTo(1.2, 0.55, 2.6, 1.28, 3.6, 1.24);
    s.bezierCurveTo(4.8, 1.18, 6.2, 0.55, A + 0.12, 0.22);
    s.quadraticCurveTo(A + 0.32, 0, A + 0.08, -0.2);
    s.bezierCurveTo(6.0, -0.02, 4.9, 0.52, 3.7, 0.56);
    s.bezierCurveTo(2.6, 0.56, 1.5, 0.02, -0.22, -0.2);
    const P = new Part();
    P.add(prof(s, 0.4, 0.03, 16), yel, null, 0.35);
    P.add(
      prof(
        [
          [2.55, 0.98],
          [3.45, 1.18],
          [3.2, 1.62],
          [2.95, 1.62],
        ],
        0.34,
      ),
      yel,
    );
    P.pin(3.07, 1.5, 0.52, 0.08, stl);
    P.pin(3.3, 0.52, 0.86, 0.1, stl);
    P.pin(0, 0, 0.6, 0.13, stl);
    P.pin(A, 0, 0.58, 0.12, stl);
    for (const y of [-0.13, 0.13])
      P.hose(
        [
          [0.2, y, 0.36],
          [1.4, y, 0.72],
          [2.6, y, 1.24],
          [3.6, y, 1.33],
          [5.0, y, 1.13],
          [6.4, y, 0.66],
          [A - 0.1, y, 0.42],
          [A + 0.4, y, 0.3],
        ],
        0.026,
        rub,
      );
    dec(P, dm([['MAX 6 t', 120, 70]], 512, 140, 0, '#1a1a1c'), 1.1, 0.3, RT(4.7, -0.203, 0.8, [PI / 2, 0, -0.2]));
    dec(P, dm([['MAX 6 t', 120, 70]], 512, 140, 0, '#1a1a1c'), 1.1, 0.3, RT(4.7, 0.203, 0.8, [PI / 2, PI, 0.2]));
    boom.add(P.build());
    const S = new Part(),
      k = new THREE.Shape();
    k.moveTo(-0.95, 0.06);
    k.lineTo(-0.75, 0.34);
    k.lineTo(0.1, 0.3);
    k.lineTo(B - 0.05, 0.13);
    k.quadraticCurveTo(B + 0.16, 0, B - 0.05, -0.13);
    k.lineTo(0.4, -0.26);
    k.lineTo(-0.25, -0.24);
    k.closePath();
    S.add(prof(k, 0.3, 0.025, 6), yel, null, 0.4);
    S.pin(-0.76, 0.16, 0.46, 0.08, stl);
    S.pin(0, 0, 0.52, 0.13, stl);
    S.pin(B, 0, 0.44, 0.09, stl);
    for (const y of [-0.09, 0.09])
      S.hose(
        [
          [0.4, y, 0.3],
          [2, y, 0.27],
          [4, y, 0.2],
          [B - 0.15, y, 0.16],
          [B + 0.16, y, -0.05],
          [B + 0.05, y, -0.45],
        ],
        0.022,
        rub,
      );
    S.box(B - 0.9, -0.17, -0.16, B - 0.35, 0.17, 0.19, haz, 0.01, 1.6);
    stick.add(S.build());
  }
  const ram = (r, l) => {
    const a = new Part()
        .tube([0, 0, 0], [0, 0, l], r, gry, 18)
        .tube([0, 0, l - 0.06], [0, 0, l + 0.03], r * 1.16, stl, 18)
        .tube([-0.0, -0.09, 0], [0, 0.09, 0], r * 1.05, stl, 14)
        .build(),
      b = new Part()
        .tube([0, 0, -l * 0.98], [0, 0, 0], r * 0.55, chr, 16)
        .tube([0, -0.09, 0], [0, 0.09, 0], r * 0.95, stl, 14)
        .build(),
      g = new THREE.Group();
    g.add(a, b);
    return {
      g,
      set(p, q) {
        const d = q.clone().sub(p);
        a.position.copy(p);
        b.position.copy(q);
        a.quaternion.setFromUnitVectors(Z, d.normalize());
        b.quaternion.copy(a.quaternion);
      },
    };
  };
  const bR = [ram(0.115, 1.75), ram(0.115, 1.75)],
    sR = ram(0.105, 2.0);
  up.add(bR[0].g, bR[1].g);
  boom.add(sR.g);
  // ---- čeľuste: päť prstov
  const hang = (Y.hang = new THREE.Group()),
    NF = 5,
    FG = [],
    HB = 0.95;
  root.add(hang);
  {
    const P = new Part();
    P.tube([0, 0, 0.05], [0, 0, -0.34], 0.075, stl, 14);
    P.add(new THREE.TorusGeometry(0.13, 0.04, 10, 22), stl, RT(0, 0, -0.06, [PI / 2, 0, 0]));
    P.add(cyl(0.21, 0.16, 28), gry, T(0, 0, -0.4));
    P.add(cyl(0.27, 0.1, 28), stl, T(0, 0, -0.52));
    P.add(cyl(0.24, 0.42, 28, 0.3), yel, T(0, 0, -0.76));
    P.add(cyl(0.42, 0.1, 32), gry, T(0, 0, -HB));
    P.add(cyl(0.16, 0.24, 20), stl, T(0, 0, -HB - 0.12));
    hang.add(P.build());
    Y.rotG = hang;
    const f = new THREE.Shape();
    f.moveTo(-0.09, 0.1);
    f.quadraticCurveTo(0.13, 0.14, 0.3, -0.05);
    f.bezierCurveTo(0.62, -0.42, 0.6, -0.95, 0.2, -1.36);
    f.lineTo(-0.3, -1.7);
    f.quadraticCurveTo(0.05, -1.25, 0.22, -0.98);
    f.bezierCurveTo(0.38, -0.66, 0.26, -0.4, 0.02, -0.18);
    f.quadraticCurveTo(-0.1, -0.08, -0.09, 0.1);
    for (let i = 0; i < NF; i++) {
      const G = new THREE.Group(),
        a = (i / NF) * 6.283 + 0.314,
        H_ = new THREE.Group();
      G.rotation.z = a;
      H_.position.set(0.4, 0, -HB);
      const P = new Part();
      P.add(prof(f, 0.15, 0.02, 10), yel, null, 0.7);
      P.add(
        prof(
          [
            [0.17, -1.33],
            [-0.31, -1.71],
            [-0.02, -1.32],
            [0.13, -1.12],
          ],
          0.2,
          0.025,
        ),
        tip,
        null,
        1.2,
      );
      P.add(
        prof(
          [
            [0.3, -0.22],
            [0.47, -0.52],
            [0.5, -0.8],
            [0.43, -0.8],
            [0.4, -0.52],
            [0.24, -0.26],
          ],
          0.26,
          0.015,
        ),
        gry,
        null,
        0.8,
      );
      P.pin(0, 0, 0.26, 0.065, stl);
      P.pin(0.36, -0.42, 0.28, 0.045, stl);
      H_.add(P.build());
      G.add(H_);
      const c = ram(0.05, 0.42);
      G.add(c.g);
      hang.add(G);
      FG.push({ H: H_, c });
    }
  }
  // ---- značka pod čeľusťami
  const ret = (Y.ret = new THREE.Mesh(
    new THREE.RingGeometry(0.92, 1.06, 48),
    new THREE.MeshBasicMaterial({ color: 0xffe08a, transparent: true, opacity: 0.55, depthWrite: false, depthTest: false }),
  ));
  ret.renderOrder = 5;
  ret.visible = false;
  root.add(ret);
  const pool = new THREE.Mesh(
    new THREE.PlaneGeometry(1, 1),
    new THREE.MeshBasicMaterial({
      color: 0xffc98a,
      transparent: true,
      opacity: 0,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
      polygonOffset: true,
      polygonOffsetFactor: -4,
      polygonOffsetUnits: -4,
    }),
  );
  {
    const [c, x] = cvs(128),
      g = x.createRadialGradient(64, 64, 2, 64, 64, 64);
    g.addColorStop(0, '#fff');
    g.addColorStop(0.45, '#777');
    g.addColorStop(1, '#000');
    x.fillStyle = g;
    x.fillRect(0, 0, 128, 128);
    pool.material.map = ctex(c, 1, 0);
  }
  pool.scale.set(22, 22, 1);
  pool.renderOrder = 1;
  root.add(pool);
  // ---- lis
  const PR = V(-10.2, 0, 0),
    press = (Y.press = { t: -1, L: [], x: PR.x }),
    pg = new THREE.Group();
  pg.position.copy(PR);
  root.add(pg);
  let lidA, lidB, pram, gate, pbc;
  {
    const P = new Part();
    P.box(-2.1, -5.6, -0.25, 2.1, 3.9, 0.05, conc, 0.04, 0.25);
    P.box(-1.5, -2.75, 0.05, 1.5, 3.2, 0.34, gry, 0.03);
    for (const s of [-1, 1]) {
      P.box(s * 1.42 - 0.1, -2.7, 0.3, s * 1.42 + 0.1, 2.7, 2.05, grn, 0.03, 0.4);
      for (let i = 0; i < 7; i++) P.box(s * 1.58 - 0.09, -2.6 + i * 0.84, 0.05, s * 1.58 + 0.09, -2.44 + i * 0.84, 2.02, grn, 0.02);
      P.box(s * 1.46 - 0.2, -2.75, 1.98, s * 1.46 + 0.2, 2.75, 2.16, haz, 0.03, 1.2);
    }
    P.box(-1.5, 2.62, 0.3, 1.5, 2.8, 2.05, grn, 0.03, 0.4);
    P.box(-1.5, -2.8, 1.45, 1.5, -2.62, 2.05, grn, 0.03, 0.4);
    for (const s of [-1, 1]) P.box(s * 1.05 - 0.45, -2.8, 0.3, s * 1.05 + 0.45, -2.62, 1.5, grn, 0.03, 0.4);
    P.box(-0.75, 2.8, 0.5, 0.75, 3.8, 1.55, yel, 0.06);
    P.tube([0, 2.9, 1.0], [0, 3.95, 1.0], 0.24, gry, 22);
    P.box(1.62, 1.0, 0.05, 2.05, 1.7, 1.5, gry, 0.04);
    P.add(new THREE.PlaneGeometry(0.3, 0.4), lampM, RT(2.056, 1.35, 1.1, [PI / 2, PI / 2, 0]));
    for (let i = 0; i < 3; i++) P.tube([2.05, 1.18 + i * 0.17, 0.72], [2.09, 1.18 + i * 0.17, 0.72], 0.045, [red, yel, grn][i], 14);
    P.hose(
      [
        [1.8, 1.35, 0.3],
        [1.75, 2.4, 0.12],
        [1.2, 3.3, 0.2],
        [0.7, 3.4, 0.7],
      ],
      0.045,
      rub,
    );
    P.add(
      prof(
        [
          [-2.75, 0.05],
          [-2.75, 0.36],
          [-3.0, 0.36],
          [-4.6, 0.05],
        ],
        1.5,
        0.01,
      ),
      stl,
      RT(0, 0, 0, [0, 0, PI / 2]).multiply(T(0, 0, 0)),
      0.6,
    );
    dec(
      P,
      dm(
        [
          ['CAR PRESS', 130, 80],
          ['40 TONS. NO REGRETS.', 58, 178],
        ],
        768,
        230,
        '#d8b024',
        '#141414',
      ),
      2.2,
      0.66,
      RT(1.678, -0.7, 1.15, [PI / 2, PI / 2, 0]),
    );
    pg.add(P.build());
    const lid = (s) => {
      const G = new THREE.Group(),
        P = new Part();
      for (const y of [-2.6, 2.6]) P.box(min(0, -s * 1.38), y - 0.08, -0.07, max(0, -s * 1.38), y + 0.08, 0.07, yel, 0.02);
      for (const x of [0, -s * 1.32]) P.box(x - 0.07, -2.68, -0.08, x + 0.07, 2.68, 0.08, x ? haz : yel, 0.02, 1.2);
      for (let i = 1; i < 9; i++) P.tube([0, -2.6 + i * 0.578, 0], [-s * 1.32, -2.6 + i * 0.578, 0], 0.045, stl, 10);
      G.add(P.build());
      G.position.set(s * 1.44, 0, 2.2);
      pg.add(G);
      return G;
    };
    lidA = lid(1);
    lidB = lid(-1);
    const R = new Part();
    R.box(-1.28, -0.09, 0.36, 1.28, 0.09, 1.4, haz, 0.03, 0.7);
    R.tube([0, 0.05, 0.95], [0, 4.0, 0.95], 0.15, chr, 20);
    pram = R.build();
    pg.add(pram);
    const Gt = new Part();
    Gt.box(-0.66, -0.05, 0, 0.66, 0.05, 1.15, haz, 0.02, 0.8);
    gate = Gt.build();
    gate.position.set(0, -2.66, 0.34);
    pg.add(gate);
    pbc = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 0.16, 16).rotateX(PI / 2), bcn);
    pbc.position.set(1.84, 1.35, 1.6);
    pg.add(pbc);
  }
  // ---- fyzika
  const W = (Y.W = new CN.World({ gravity: new CN.Vec3(0, 0, -9.82), allowSleep: true }));
  W.broadphase = new CN.SAPBroadphase(W);
  W.solver.iterations = 14;
  W.defaultContactMaterial.friction = 0.55;
  W.defaultContactMaterial.restitution = 0.06;
  W.defaultContactMaterial.contactEquationStiffness = 4e7;
  W.defaultContactMaterial.contactEquationRelaxation = 4;
  const sbox = (x0, y0, z0, x1, y1, z1) => {
    const b = new CN.Body({ mass: 0 });
    b.addShape(new CN.Box(new CN.Vec3((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2)));
    b.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    W.addBody(b);
    return b;
  };
  sbox(-60, -60, -2, 60, 60, 0);
  const base = sbox(-2.2, -2.2, 0, 2.2, 2.2, 3.4);
  {
    const p = (a, b, c, d, e, f) => sbox(PR.x + a, b, c, PR.x + d, e, f);
    p(-1.5, -2.75, 0, 1.5, 3.2, 0.34);
    p(-1.7, -2.75, 0, -1.32, 2.75, 2.1);
    p(1.32, -2.75, 0, 1.7, 2.75, 2.1);
    p(-1.5, 2.62, 0, 1.5, 3.9, 2.1);
    p(-1.5, -2.85, 0, 1.5, -2.6, 2.1);
  }
  for (const q of o.walls || []) sbox(q[0] - o.C[0], q[1] - o.C[1], 0, q[2] - o.C[0], q[3] - o.C[1], q[4] || 3); // svah na východe
  {
    const b = new CN.Body({ mass: 0 });
    b.addShape(new CN.Box(new CN.Vec3(20, 40, 1)));
    b.quaternion.setFromEuler(0, -0.17, 0);
    b.position.set(15.6 + 20 * cos(0.17) + sin(0.17), 0, 20 * sin(0.17) - cos(0.17));
    W.addBody(b);
  }
  for (let i = 0; i < 24; i++) {
    const a = (i / 24) * 6.2832,
      b = new CN.Body({ mass: 0 });
    b.addShape(new CN.Box(new CN.Vec3(0.5, 1.9, 6)));
    b.position.set(cos(a) * 13.6, sin(a) * 13.6, 6);
    b.quaternion.setFromAxisAngle(new CN.Vec3(0, 0, 1), a);
    W.addBody(b);
  } // neviditeľný okraj: všetko ostane v dosahu ruky
  const claw = new CN.Body({ mass: 0, type: CN.Body.KINEMATIC, collisionFilterGroup: 2, collisionFilterMask: 1 });
  claw.addShape(new CN.Sphere(0.5));
  W.addBody(claw);
  // ---- autá a kusy
  const [gA, gB] = carGeo(...(o.lite ? [70, 48, 48, 16] : [104, 76, 72, 26])),
    COL = [0x8c2c1c, 0x2c6a70, 0xb9bcb8, 0x33373e, 0x34527e, 0x8c7c48, 0x4d6b3c, 0xb0671e],
    cp = (g) => {
      const n = new THREE.BufferGeometry();
      for (const k of ['position', 'normal', 'aO', 'aS'])
        n.setAttribute(k, new THREE.BufferAttribute(g.attributes[k].array.slice(), k === 'aS' ? 1 : 3));
      n.setIndex(g.index);
      return n;
    };
  const v1 = V(),
    v2 = V(),
    v3 = V(),
    q1 = new THREE.Quaternion(),
    OUT = [0, 0, 0, 0];
  const track = (g) =>
    g.traverse((q) => {
      if (q.isMesh) {
        q.receiveShadow = true;
        const m = q.material;
        if (m.envMap && !mats.includes(m)) mats.push(m);
      }
    });
  function inside(g, s) {
    const P = new Part(),
      S = s || 0;
    if (S >= 0) {
      P.box(1.0, -0.42, 0.42, 1.75, 0.42, 0.8, stl, 0.06, 1);
      P.box(1.1, -0.2, 0.78, 1.6, 0.2, 0.88, blk, 0.03);
      P.box(0.62, -0.62, 0.55, 0.86, 0.62, 0.92, blk, 0.05);
      P.add(new THREE.TorusGeometry(0.17, 0.018, 8, 20), blk, RT(0.5, 0.36, 0.92, [0, -1.1, 0]));
    }
    if (S <= 0) {
      P.box(-1.1, -0.6, 0.34, -0.55, 0.6, 0.52, rub, 0.06);
      P.add(rbox(0.14, 1.2, 0.55, 0.05), rub, RT(-1.15, 0, 0.74, [0, -0.2, 0]));
      P.tube([-1.9, 0.3, 0.33], [-1.2, 0.3, 0.33], 0.06, stl, 10);
    }
    if (S >= 0)
      for (const y of [-0.36, 0.36]) {
        P.box(0.05, y - 0.24, 0.34, 0.5, y + 0.24, 0.52, rub, 0.05);
        P.add(rbox(0.13, 0.48, 0.6, 0.05), rub, RT(-0.02, y, 0.76, [0, -0.2, 0]));
      }
    const q = P.build(0);
    for (const m of q.children) {
      const a = m.geometry.attributes.position;
      m.geometry.setAttribute('aO', new THREE.BufferAttribute(a.array.slice(), 3));
      m.geometry.setAttribute('aS', new THREE.BufferAttribute(new Float32Array(a.count), 1));
      m.frustumCulled = false;
    }
    g.add(q);
    return q;
  }
  function body(it) {
    const b = (it.b = new CN.Body({
      mass: it.kind === 'bale' ? 800 : it.kind === 'half' ? 450 : 900,
      linearDamping: 0.05,
      angularDamping: 0.22,
      allowSleep: true,
      sleepSpeedLimit: 0.18,
      sleepTimeLimit: 0.7,
    }));
    b.it = it;
    shapes(it);
    b.addEventListener('collide', (e) => {
      if (it.held || it.lock) return;
      const v = abs(e.contact.getImpactVelocityAlongNormal());
      if (v < 1.3) return;
      const n = e.contact.ni,
        me = e.contact.bi === b;
      Y.hits.push([it, v, V(n.x, n.y, n.z).multiplyScalar(me ? 1 : -1)]);
    });
    W.addBody(b);
    return b;
  }
  Y.hits = [];
  function shapes(it) {
    const b = it.b;
    while (b.shapes.length) b.removeShape(b.shapes[0]);
    if (it.kind === 'bale') {
      b.addShape(new CN.Box(new CN.Vec3(0.52, 0.5, 0.46)));
      it.R = 0.8;
      it.top = 0.46;
      it.hx = 0.52;
      it.hy = 0.5;
      return;
    }
    const S =
        it.kind === 'half'
          ? it.s > 0
            ? [
                [-0.4, 1.0],
                [1.0, 2.3],
              ]
            : [
                [-2.3, -1.0],
                [-1.0, 0.4],
              ]
          : [
              [-2.3, -0.8],
              [-0.8, 0.7],
              [0.7, 2.3],
            ],
      BB = S.map(() => [9, 9, 9, -9, -9, -9]);
    for (const g of it.G.slice(0, 2)) {
      const p = g.attributes.position.array,
        a = g.attributes.aO.array,
        ix = it.s ? g.index.array : null,
        n = ix ? ix.length : p.length / 3,
        sp = ix ? 7 : 2;
      for (let k = 0; k < n; k += sp) {
        const i = (ix ? ix[k] : k) * 3,
          x = a[i];
        for (let j = 0; j < S.length; j++)
          if (x >= S[j][0] && x <= S[j][1]) {
            const q = BB[j];
            for (let c = 0; c < 3; c++) {
              const v = p[i + c];
              if (v < q[c]) q[c] = v;
              if (v > q[c + 3]) q[c + 3] = v;
            }
            break;
          }
      }
    }
    for (const w of it.wh)
      for (let j = 0; j < S.length; j++)
        if (w.home.x >= S[j][0] && w.home.x <= S[j][1]) {
          BB[j][2] = min(BB[j][2], w.o.position.z - 0.325);
        }
    it.top = 0;
    let A = [9, 9, 9, -9, -9, -9];
    BB.forEach((q, i) => {
      if (q[3] < q[0]) return;
      const h = new CN.Vec3(max(0.08, (q[3] - q[0]) / 2), max(0.08, (q[4] - q[1]) / 2 - 0.03), max(0.08, (q[5] - q[2]) / 2 - 0.01));
      b.addShape(new CN.Box(h), new CN.Vec3((q[0] + q[3]) / 2 - it.com.x, (q[1] + q[4]) / 2 - it.com.y, (q[2] + q[5]) / 2 - it.com.z));
      it.top = max(it.top, q[5] - it.com.z);
      for (let c = 0; c < 3; c++) {
        A[c] = min(A[c], q[c]);
        A[c + 3] = max(A[c + 3], q[c + 3]);
      }
    });
    it.A = A;
    b.updateMassProperties();
    b.updateBoundingRadius();
    b.aabbNeedsUpdate = true;
    it.hx = (A[3] - A[0]) / 2;
    it.hy = (A[4] - A[1]) / 2;
  }
  function deform(it, f, base) {
    for (let n = 0; n < it.G.length; n++) {
      const g = it.G[n],
        P = g.attributes.position,
        S = g.attributes.aS,
        p = P.array,
        s = S.array,
        b = base ? base[n][0] : p,
        t = base ? base[n][1] : s;
      for (let i = 0, j = 0; j < s.length; i += 3, j++) {
        OUT[3] = 0;
        f(b[i], b[i + 1], b[i + 2]);
        p[i] = OUT[0];
        p[i + 1] = OUT[1];
        p[i + 2] = OUT[2];
        s[j] = min(1, t[j] + OUT[3]);
      }
      P.needsUpdate = S.needsUpdate = true;
    }
    for (const w of [...it.wh, ...it.ex]) {
      const h = base ? w.b : w.o.position;
      OUT[3] = 0;
      f(h.x, h.y, h.z);
      const dx = OUT[0] - h.x,
        dz = OUT[2] - h.z;
      w.o.position.set(...OUT);
      if (w.o.isWh) w.o.rotation.x = cl((w.o.rotation.x || 0) * 0.0 + (w.home.y > 0 ? 1 : -1) * cl(OUT[3], 0, 0.6) * 0.5, -0.5, 0.5);
    }
    it.nd = 1;
  }
  const snap_ = (it) => {
    it.wh.concat(it.ex).forEach((w) => (w.b = w.o.position.clone()));
    return it.G.map((g) => [g.attributes.position.array.slice(), g.attributes.aS.array.slice()]);
  };
  function sphereOp(it, c, R) {
    let D = 0;
    deform(it, (x, y, z) => {
      const dx = x - c.x,
        dy = y - c.y,
        dz = z - c.z,
        d = sqrt(dx * dx + dy * dy + dz * dz) || 1e-4;
      OUT[0] = x;
      OUT[1] = y;
      OUT[2] = z;
      if (d < R * 1.5) {
        const u = d < R ? R - d : 0,
          w = u + 0.1 * R * (1 - ss(R, R * 1.5, d)) * fold(x * 1.3, y * 1.3, z * 1.3) * (it.sq ? 1 : 0);
        if (u > D) D = u;
        OUT[0] += (dx / d) * u * 0.55;
        OUT[1] += (dy / d) * u * 0.55;
        OUT[2] = max(0.06, z + (dz < 0 ? (dz / d) * u : (dz / d) * u * 0.2 - u * 0.5) - max(0, w - u) * 0.5);
        OUT[3] = u * 1.6;
      }
    });
    return D;
  }
  function flat(it, n, d) {
    // náraz: pritlačí stranu smerom n (lokálne, von z auta) o hĺbku d
    let m = -9;
    for (const g of it.G.slice(0, 2)) {
      const p = g.attributes.position.array;
      for (let i = 0; i < p.length; i += 9) m = max(m, p[i] * n.x + p[i + 1] * n.y + p[i + 2] * n.z);
    }
    const L = m - d,
      sd = it.seed;
    deform(it, (x, y, z) => {
      const s = x * n.x + y * n.y + z * n.z,
        u = max(0, s - L),
        w = ss(L - 0.5, L, s),
        q = u * 0.82 + w * d * 0.55 * fold(x + sd, y, z);
      OUT[0] = x - n.x * q;
      OUT[1] = y - n.y * q;
      OUT[2] = z - n.z * q;
      OUT[3] = w * d * 1.2;
    });
  }
  const crushF = (k, c, sd, A) => (x, y, z) => {
    const d = x - c,
      w = exp(-d * d * 1.9),
      w2 = exp(-d * d * 0.75),
      zm = 0.46,
      f = k * w2 * (0.15 + 0.08 * k) * fold(x * 1.25 + sd, y * 1.25, z * 1.25),
      l = hypot(y, z - zm) || 1;
    let Y_ = y * (1 - 0.6 * k * w) + (y / l) * f * 1.6,
      Z_ = zm + (z - zm) * (1 - 0.5 * k * w) + ((z - zm) / l) * f * 1.6 - 0.1 * k * w;
    const T_ = Math.tanh(d * 2.0),
      a = -A * k * T_,
      r = d + f * 0.8,
      zz = Z_ - 0.95;
    OUT[0] = c + r * cos(a) - zz * sin(a);
    OUT[2] = 0.95 + r * sin(a) + zz * cos(a);
    OUT[1] = Y_;
    OUT[3] = k * w2 * 0.95;
  };
  function mkItem(col, x, y, yaw, z = 0, cln = 0) {
    const sd = rnd() * 40,
      u = cln ? new THREE.Vector4(0.2, 0, 0, 11) : new THREE.Vector4(0.12 + rnd() * 0.62, rnd() < 0.5 ? 0 : rnd() * 0.3, 0, sd),
      geo = [cp(gA), cp(gB)],
      c = mkCar(col, mats.env || o.env, o.ce, o.cs, { u, geo }),
      g = new THREE.Group(),
      it = { kind: 'car', col, u, G: geo, g, c, com: V(0, 0, 0.52), hp: 1, seed: sd, wh: [], ex: [], s: 0, dm: 0 };
    c.remove(c.inn);
    it.inn = inside(c);
    for (const m of it.inn.children) geo.push(m.geometry);
    for (const w of [...c.children]) {
      if (w.isWh) {
        if (!cln && rnd() < 0.16) {
          c.remove(w);
          continue;
        }
        it.wh.push({ o: w, home: w.position.clone() });
      } else if (w.isMir) {
        if (!cln && rnd() < 0.4) c.remove(w);
        else it.ex.push({ o: w, home: w.position.clone() });
      }
    }
    c.position.set(0, 0, -it.com.z);
    g.add(c);
    root.add(g);
    track(g);
    for (const m of [c.bd, c.cb]) m.frustumCulled = false;
    if (!cln && rnd() < 0.8) flat(it, V(rnd() - 0.5, rnd() - 0.5, 0.25 * rnd()).normalize(), 0.05 + rnd() * 0.12);
    body(it);
    it.b.position.set(x, y, z + it.com.z + 0.02);
    it.b.quaternion.setFromAxisAngle(new CN.Vec3(0, 0, 1), yaw);
    it.b.sleep();
    sync(it);
    norm(it);
    Y.it.push(it);
    return it;
  }
  const [sc_, sx_] = cvs(64);
  {
    const g = sx_.createRadialGradient(32, 32, 2, 32, 32, 32);
    g.addColorStop(0, 'rgba(0,0,0,.95)');
    g.addColorStop(0.55, 'rgba(0,0,0,.72)');
    g.addColorStop(1, 'rgba(0,0,0,0)');
    sx_.fillStyle = g;
    sx_.fillRect(0, 0, 64, 64);
  }
  const bT = ctex(sc_, 0, 0),
    bG = new THREE.PlaneGeometry(1, 1),
    blobT = (it) => {
      if (!it.bl) {
        it.bl = new THREE.Mesh(
          bG,
          new THREE.MeshBasicMaterial({
            map: bT,
            color: 0,
            transparent: true,
            depthWrite: false,
            polygonOffset: true,
            polygonOffsetFactor: -3,
            polygonOffsetUnits: -3,
          }),
        );
        it.bl.renderOrder = 2;
        root.add(it.bl);
      }
      const e = it.bl,
        f = it.g.position,
        bl = it.kind === 'bale',
        w = v1.set(1, 0, 0).applyQuaternion(it.g.quaternion),
        m = bl ? v2.copy(f) : toWd(it, v2.set((it.A[0] + it.A[3]) / 2, (it.A[1] + it.A[4]) / 2, it.com.z), v3);
      e.visible = !it.lock;
      e.position.set(m.x, m.y, 0.035 + (abs(m.x) < 4.1 && abs(m.y) < 4.1 ? 0.03 : 0));
      e.rotation.z = Math.atan2(w.y, w.x);
      e.scale.set(it.hx * 2.45, it.hy * 2.7, 1);
      e.material.opacity = 0.85 * (1 - ss(0.45, 2.6, f.z));
    };
  const norm = (it) => {
    for (const g of it.G) {
      g.computeVertexNormals();
    }
    it.nd = 0;
  };
  function sync(it) {
    const b = it.b;
    it.g.position.set(b.position.x, b.position.y, b.position.z);
    it.g.quaternion.set(b.quaternion.x, b.quaternion.y, b.quaternion.z, b.quaternion.w);
  }
  function rm(it) {
    W.removeBody(it.b);
    it.g.removeFromParent();
    it.bl && it.bl.removeFromParent();
    for (const g of it.G || []) g.dispose();
    const i = Y.it.indexOf(it);
    if (i >= 0) Y.it.splice(i, 1);
  }
  const toL = (it, p, v = V()) => v.copy(p).sub(it.g.position).applyQuaternion(q1.copy(it.g.quaternion).invert()).add(it.com),
    toWd = (it, p, v = V()) => v.copy(p).sub(it.com).applyQuaternion(it.g.quaternion).add(it.g.position);
  // ---- odpadnuté koleso
  const wheels = [];
  function dropWheel(it, w, v = 2) {
    const p = toWd(it, w.o.position);
    w.o.removeFromParent();
    it.wh.splice(it.wh.indexOf(w), 1);
    const g = new THREE.Group();
    g.add(w.o);
    w.o.position.set(0, 0, 0);
    w.o.rotation.set(0, 0, 0);
    root.add(g);
    const b = new CN.Body({ mass: 18, linearDamping: 0.1, angularDamping: 0.15, allowSleep: true, sleepSpeedLimit: 0.3 }),
      s = new CN.Cylinder(0.32, 0.32, 0.2, 14);
    b.addShape(s);
    b.position.set(p.x, p.y, p.z);
    b.quaternion.set(it.b.quaternion.x, it.b.quaternion.y, it.b.quaternion.z, it.b.quaternion.w);
    b.velocity.set((rnd() - 0.5) * v * 2, (rnd() - 0.5) * v * 2, 1 + rnd() * v);
    b.angularVelocity.set(rnd() * 6 - 3, rnd() * 14 - 7, rnd() * 4 - 2);
    W.addBody(b);
    wheels.push({ g, b });
    if (wheels.length > 14) {
      const q = wheels.shift();
      W.removeBody(q.b);
      q.g.removeFromParent();
    }
  }
  // ---- zlomenie na dve polovice
  function split(it, keep) {
    const old = it.b,
      res = [];
    for (const s of [1, -1]) {
      const G = it.G.slice(0, 2).map((g) => {
          const n = cp(g),
            a = g.attributes.aO.array,
            ix = g.index.array,
            L = [];
          for (let i = 0; i < ix.length; i += 3) {
            const x = (a[ix[i] * 3] + a[ix[i + 1] * 3] + a[ix[i + 2] * 3]) / 3 + 0.05;
            if (x * s > -0.26) L.push(ix[i], ix[i + 1], ix[i + 2]);
          }
          n.setIndex(L);
          return n;
        }),
        u = new THREE.Vector4(it.u.x, max(0.7, it.u.y), s, it.u.w),
        c = mkCar(it.col, it.c.bd.material.envMap, o.ce, o.cs, { u, geo: G, bare: 1 }),
        g = new THREE.Group(),
        com = V(s * 1.0, 0, 0.5),
        h = { kind: 'half', col: it.col, u, G, g, c, com, hp: 0.6, seed: it.seed + s, wh: [], ex: [], s, dm: 1 };
      for (const w of [...it.wh])
        if (w.home.x * s > 0) {
          c.add(w.o);
          h.wh.push(w);
        }
      for (const w of [...it.ex])
        if (w.home.x * s > 0) {
          c.add(w.o);
          h.ex.push(w);
        }
      h.inn = new THREE.Group();
      for (const m of it.inn.children) {
        const g = m.geometry,
          a = g.attributes.aO.array,
          L = [];
        for (let i = 0; i < a.length / 3; i += 3) if (((a[i * 3] + a[i * 3 + 3] + a[i * 3 + 6]) / 3) * s > -0.1) L.push(i, i + 1, i + 2);
        if (!L.length) continue;
        const n = new THREE.BufferGeometry();
        for (const [k, z] of [
          ['position', 3],
          ['normal', 3],
          ['uv', 2],
          ['aO', 3],
          ['aS', 1],
        ]) {
          const src = g.attributes[k].array,
            b = new Float32Array(L.length * z);
          L.forEach((v, j) => {
            for (let q = 0; q < z; q++) b[j * z + q] = src[v * z + q];
          });
          n.setAttribute(k, new THREE.BufferAttribute(b, z));
        }
        const q = new THREE.Mesh(n, m.material);
        q.frustumCulled = false;
        h.inn.add(q);
        G.push(n);
      }
      c.add(h.inn);
      c.position.set(-com.x, -com.y, -com.z);
      g.add(c);
      root.add(g);
      track(g);
      for (const m of [c.bd, c.cb]) m.frustumCulled = false;
      body(h);
      const p = toWd(it, com);
      h.b.position.set(p.x, p.y, p.z);
      h.b.quaternion.copy(old.quaternion);
      sync(h);
      norm(h);
      Y.it.push(h);
      res.push(h);
      if (h.wh.length && rnd() < 0.7) dropWheel(h, h.wh[0], 3);
    }
    it.wh = [];
    rm(it);
    return keep > 0 ? res : res.reverse();
  }
  // ---- kocka
  const bgeo = [0, 1, 2].map((k) => {
    const g = new THREE.BoxGeometry(1.08, 1.04, 0.96, 18, 18, 16),
      p = g.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i),
        y = p.getY(i),
        z = p.getZ(i),
        f = fold(x * 2.2 + k * 9, y * 2.2, z * 2.2) * 0.075,
        l = hypot(x, y, z),
        e = 1 - 0.05 * ss(0.55, 0.85, hypot(x / 0.54, y / 0.52, z / 0.48) / 1.73);
      p.setXYZ(i, x * e + (x / l) * f, y * e + (y / l) * f, z * e + (z / l) * f);
    }
    g.computeVertexNormals();
    return g;
  });
  function mkBale(col, x, y, z, yaw = 0) {
    const m = mk({
        map: bt,
        bumpMap: bb,
        bumpScale: 6,
        roughness: 0.62,
        metalness: 0.45,
        color: new THREE.Color(col).lerp(new THREE.Color(0xffffff), 0.55),
      }),
      g = new THREE.Group(),
      q = new THREE.Mesh(bgeo[(rnd() * 3) | 0], m);
    q.castShadow = q.receiveShadow = true;
    g.add(q);
    root.add(g);
    if (mats.env) m.envMap = mats.env;
    const it = { kind: 'bale', col, g, G: [], wh: [], ex: [], com: V(), hp: 9, s: 0, dm: 1 };
    body(it);
    it.b.position.set(x, y, z);
    it.b.quaternion.setFromAxisAngle(new CN.Vec3(0, 0, 1), yaw);
    sync(it);
    Y.it.push(it);
    return it;
  }
  // ---- častice: úlomky, sklo, iskry, prach
  const NP = o.lite ? 120 : 260,
    pt = [],
    dum = new THREE.Object3D(),
    shardM = [
      mk({ color: 0x8a8e92, roughness: 0.5, metalness: 0.6, side: 2 }),
      mk({ color: 0xbfd6dc, roughness: 0.08, metalness: 0.1, side: 2 }),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(6, 3.2, 0.9) }),
    ],
    tri = new THREE.BufferGeometry();
  tri.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.4, 0, 0.6, -0.2, 0.06, -0.1, 0.6, 0.03], 3));
  tri.computeVertexNormals();
  const pI = shardM.map((m, i) => {
    const q = new THREE.InstancedMesh(i === 2 ? new THREE.BoxGeometry(1, 0.06, 0.06) : tri, m, NP);
    q.count = 0;
    q.frustumCulled = false;
    root.add(q);
    return q;
  });
  const [dc, dx_] = cvs(128);
  {
    const g = dx_.createRadialGradient(64, 64, 4, 64, 64, 62);
    g.addColorStop(0, 'rgba(255,255,255,.8)');
    g.addColorStop(1, 'rgba(255,255,255,0)');
    dx_.fillStyle = g;
    dx_.fillRect(0, 0, 128, 128);
  }
  const dt_ = ctex(dc, 1, 0),
    dust = Array.from({ length: 22 }, () => {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dt_, color: 0xb89a72, transparent: true, opacity: 0, depthWrite: false }));
      s.visible = false;
      root.add(s);
      return { s, t: 9 };
    });
  function burst(p, n, k, v = 3) {
    for (let i = 0; i < n; i++) {
      const a = rnd() * 6.283,
        u = rnd();
      pt.push({
        k,
        p: V(p.x + (rnd() - 0.5) * 0.8, p.y + (rnd() - 0.5) * 0.8, p.z + (rnd() - 0.5) * 0.4),
        v: V(cos(a) * v * u, sin(a) * v * u, (k === 2 ? 1 : 0.6) * v * rnd()),
        t: k === 2 ? 0.35 + rnd() * 0.5 : 5 + rnd() * 5,
        s: k === 2 ? 0.1 + rnd() * 0.16 : k ? 0.03 + rnd() * 0.06 : 0.05 + rnd() * 0.16,
        a: rnd() * 6,
        w: (rnd() - 0.5) * 20,
        b: rnd() * 3,
      });
    }
    while (pt.length > NP) pt.shift();
  }
  function puff(x, y, n = 4, s = 1.4) {
    for (let i = 0; i < n; i++) {
      const d = dust.reduce((a, b) => (a.t > b.t ? a : b));
      d.t = 0;
      d.p = V(x + (rnd() - 0.5) * 2.4, y + (rnd() - 0.5) * 2.4, 0.25);
      d.v = V((rnd() - 0.5) * 1.6, (rnd() - 0.5) * 1.6, 0.35 + rnd() * 0.3);
      d.z = s * (0.7 + rnd() * 0.6);
    }
  }
  function parts(dt) {
    const n = [0, 0, 0];
    for (let i = pt.length - 1; i >= 0; i--) {
      const q = pt[i];
      if ((q.t -= dt) < 0) {
        pt.splice(i, 1);
        continue;
      }
      if (q.p.z > 0.02 || q.v.z > 0) {
        q.v.z -= 9.8 * dt;
        q.p.addScaledVector(q.v, dt);
        q.a += q.w * dt;
        if (q.p.z < 0.02) {
          q.p.z = 0.02;
          if (q.v.z < -1.2) {
            q.v.z *= -0.3;
            q.v.x *= 0.5;
            q.v.y *= 0.5;
          } else {
            q.v.set(0, 0, 0);
            q.w = 0;
          }
        }
      }
      const I = pI[q.k];
      if (n[q.k] >= NP) continue;
      dum.position.copy(q.p);
      if (q.k === 2) {
        dum.quaternion.setFromUnitVectors(v1.set(1, 0, 0), v2.copy(q.v).normalize());
        dum.scale.set(q.s, q.s * 0.5, q.s * 0.5);
      } else {
        dum.rotation.set(q.a, q.b, q.a * 0.7);
        if (!q.w) dum.rotation.set(0, 0, q.b);
        dum.scale.setScalar(q.s * min(1, q.t));
      }
      dum.updateMatrix();
      I.setMatrixAt(n[q.k]++, dum.matrix);
    }
    pI.forEach((I, k) => {
      I.count = n[k];
      I.instanceMatrix.needsUpdate = true;
    });
    for (const d of dust) {
      if (d.t > 1.8) {
        d.s.visible = false;
        continue;
      }
      d.t += dt;
      d.p.addScaledVector(d.v, dt);
      d.v.multiplyScalar(exp(-dt * 1.4));
      d.s.visible = true;
      d.s.position.copy(d.p);
      const u = d.t / 1.8;
      d.s.scale.setScalar(d.z * (0.6 + 1.6 * u));
      d.s.material.opacity = 0.3 * ss(0, 0.12, u) * (1 - u) * (Y.night ? 0.25 : 1);
    }
  }
  // ---- ukladanie vrakov po obvode (inštancie)
  {
    const L = o.piles || [],
      N = L.reduce((a, q) => a + q[2], 0),
      col = new THREE.Color();
    const V_ = [0, 1, 2].map((k) => {
      const G = carGeo(o.lite ? 26 : 40, o.lite ? 22 : 32, o.lite ? 24 : 36, 12),
        u = new THREE.Vector4(0.45 + k * 0.12, 1.05, 0, 5 + k * 7),
        it = { G, wh: [], ex: [], seed: k * 5 + 2 };
      flat(it, V(0, 0, 1), 0.62 + k * 0.06);
      flat(it, V(k === 1 ? 0.9 : -0.9, 0.3, 0.3).normalize(), 0.22);
      deform(it, (x, y, z) => {
        const f = fold(x * 1.2 + k * 4, y * 1.2, z * 1.4) * 0.1;
        OUT[0] = x;
        OUT[1] = y * (1 + 0.05 * sin(x * 2 + k));
        OUT[2] = max(0.05, z * 0.92 + f - 0.15);
        OUT[3] = 0.45;
      });
      norm(it);
      const c = mkCar(0xffffff, o.env, o.ce, o.cs, { u, geo: G, bare: 1 });
      for (const m of [c.bd, c.cb]) mats.push(m.material);
      return [c.bd, c.cb].map((m) => {
        const I = new THREE.InstancedMesh(m.geometry, m.material, N);
        I.count = 0;
        I.castShadow = I.receiveShadow = true;
        I.frustumCulled = false;
        root.add(I);
        return I;
      });
    });
    let j = 0;
    for (const [x, y, n] of L) {
      let z = min(o.zAt(x - 1.7, y - 1.7), o.zAt(x - 1.7, y + 1.7), o.zAt(x, y)) - 0.14;
      for (let i = 0; i < n; i++, j++) {
        const v = V_[j % 3];
        dum.position.set(x - o.C[0] + (rnd() - 0.5) * 0.5, y - o.C[1] + (rnd() - 0.5) * 0.5, z);
        dum.rotation.set((rnd() - 0.5) * 0.07, (rnd() - 0.5) * 0.07, (o.yaw?.(x, y) ?? 0) + (rnd() - 0.5) * 0.5 + (rnd() < 0.3 ? PI : 0));
        dum.scale.set(1, 1, 1);
        dum.updateMatrix();
        for (const I of v) {
          I.setMatrixAt(I.count, dum.matrix);
          I.setColorAt(I.count++, col.set(COL[(rnd() * COL.length) | 0]).multiplyScalar(0.9));
        }
        z += 0.66 + 0.05 * rnd();
      }
    }
  }
  {
    const P = new Part();
    for (let i = 0; i < 46; i++) {
      const a = rnd() * 6.283,
        r = 13.5 + rnd() * 9,
        x = cos(a) * r,
        y = sin(a) * r,
        X = x + o.C[0],
        Y_ = y + o.C[1];
      if (X < 404.5 || X > 457 || Y_ < -88.5 || Y_ > -24 || (X > 424 && X < 438 && Y_ > -40) || (X > 437 && Y_ > -38)) continue;
      const z = o.zAt(X, Y_),
        n = 1 + ((rnd() * 3) | 0);
      for (let k = 0; k < n; k++)
        P.add(
          new THREE.TorusGeometry(0.25, 0.1, 9, 22),
          rub,
          RT(x + (rnd() - 0.5) * 0.08, y + (rnd() - 0.5) * 0.08, z + 0.09 + k * 0.19, [(rnd() - 0.5) * 0.12, (rnd() - 0.5) * 0.12, 0]),
        );
      if (rnd() < 0.5)
        P.add(
          prof(
            [
              [0, 0],
              [0.9 * rnd() + 0.3, 0.05],
              [0.7, 0.5 * rnd() + 0.1],
              [0.1, 0.3],
            ],
            0.03,
            0,
          ),
          rnd() < 0.5 ? stl : gry,
          RT(x + 1, y + 0.5, z + 0.03, [PI / 2 + 0.1, 0, rnd() * 6]),
        );
    }
    root.add(P.build());
  }
  // ---- pre filmy: vlastné auto na dvore, upratanie, kocka pod kontrolou scény, červená farba
  Y.put = (col, x, y, yaw) => mkItem(col, x, y, yaw, 0, 1);
  Y.wipe = (f) => {
    for (const it of [...Y.it]) if (it !== Y.held && f(it)) rm(it);
  };
  Y.bale = () => press.bale || Y.it.filter((q) => q.kind === 'bale').at(-1);
  Y.hold = (it) => {
    // kocku ďalej vedie scéna, nie fyzika
    it.lock = 1;
    W.removeBody(it.b);
  };
  Y.free = (it) => {
    it.b.position.copy(it.g.position);
    it.b.quaternion.copy(it.g.quaternion);
    it.b.velocity.set(0, 0, 0);
    it.b.angularVelocity.set(0, 0, 0);
    W.addBody(it.b);
    it.lock = 0;
    it.b.sleep();
  };
  Y.shade = blobT;
  Y.mkb = mkBale;
  const PNT = `float ph(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float pn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ph(i),ph(i+vec2(1,0)),f.x),mix(ph(i+vec2(0,1)),ph(i+vec2(1,1)),f.x),f.y);}`;
  const paintM = (fn, uni) => {
    const m = mk({
        color: 0x9c0509,
        emissive: 0x240002,
        roughness: 0.12,
        metalness: 0,
        envMapIntensity: 0.32,
        polygonOffset: true,
        polygonOffsetFactor: -5,
        polygonOffsetUnits: -5,
      }),
      f = m.onBeforeCompile;
    if (mats.env) m.envMap = mats.env;
    m.onBeforeCompile = (s) => {
      f(s);
      s.uniforms.uT = uni;
      s.vertexShader =
        'varying vec3 vO;varying vec3 vNo;\n' +
        s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;vNo=normal;');
      s.fragmentShader =
        'varying vec3 vO;varying vec3 vNo;uniform float uT;\n' +
        PNT +
        fn +
        s.fragmentShader
          .replace(
            '#include <map_fragment>',
            '#include <map_fragment>\nfloat pH=pf(vO,vNo);if(pH<=.02)discard;diffuseColor.rgb*=mix(.62,1.,smoothstep(0.,.5,pH));',
          )
          .replace(
            '#include <normal_fragment_maps>',
            `#include <normal_fragment_maps>
          {float hh=sqrt(clamp(pH,0.,1.))*PHS;vec3 px=dFdx(vViewPosition),py=dFdy(vViewPosition);vec2 dh=vec2(dFdx(hh),dFdy(hh));vec3 r1=cross(py,normal),r2=cross(normal,px);float dt_=dot(px,r1);
          vec3 g_=sign(dt_)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt_)*normal+clamp(g_,-abs(dt_)*2.5,abs(dt_)*2.5));}`,
          );
    };
    m.customProgramCacheKey = () => 'pnt' + fn.length;
    return m;
  };
  // farba z kocky: steká po stenách a na zemi robí mláku; t = sekundy od začiatku
  Y.paint = (it) => {
    const uT = { value: 0 },
      a = new THREE.Mesh(
        it.g.children[0].geometry,
        paintM(
          `float pf(vec3 p,vec3 n){vec3 a=abs(n);float h=0.;
          if(a.z>.75){ if(n.z<0.)return 0.; float q=pn(p.xy*7.+3.)*.7+pn(p.xy*17.)*.3; return smoothstep(0.,.10,q-1.05+min(.30,uT*.035)); }
          bool X=a.x>a.y;float s=X?p.y:p.x,F=X?(n.x>0.?1.:2.):(n.y>0.?3.:4.);
          for(int i=0;i<4;i++){float fi=float(i),N=5.+fi*3.7,u=s*N+fi*.37+F*7.13,c=floor(u);
            float r1=ph(vec2(c,F+fi*3.1)),r2=ph(vec2(c+3.,F*2.+fi)),r3=ph(vec2(c+9.,F+fi*1.7)),r4=ph(vec2(c+5.,F*3.+fi*5.));
            if(r4<.34)continue;float z0=mix(-.22,.40,r1),t=max(0.,uT-r2*4.2-fi*.35),L=t*mix(.05,.21,r3)*(1.-.35*smoothstep(2.,7.,t)),tip=z0-L;
            float w=mix(.010,.030,r3)*smoothstep(0.,.8,t),z=p.z,dx=(fract(u)-.5-.22*(r2-.5))/N+.006*sin(z*31.+r1*9.)+.010*(pn(vec2(z*9.,c))-.5);
            float bl=1.+.75*exp(-pow((z-tip-w)/(w*1.4+.001),2.))+.9*exp(-pow((z-z0)/(.03),2.));w*=bl;
            float e=z>z0?length(vec2(dx,(z-z0)*1.6)):(z<tip+w?length(vec2(dx,z-tip-w)):abs(dx));
            h=max(h,1.-e*e/(w*w+1e-6));}
          return h;}
          #define PHS .012
          `,
          uT,
        ),
      ),
      b = new THREE.Mesh(
        new THREE.PlaneGeometry(4.4, 4.4),
        paintM(
          `float pf(vec3 p,vec3 n){vec2 q=p.xy;float g=-.06+.62*(1.-exp(-max(0.,uT-2.6)*.17));vec2 d=abs(q)-vec2(.44,.42);
          float s=length(max(d,0.))+min(max(d.x,d.y),0.);float an=atan(q.y,q.x);
          float k=g*(1.+.55*sin(an*2.+.6)*.5+.5*(pn(vec2(an*1.9+8.,2.))-.5))+.10*(pn(q*4.+2.)-.5)*smoothstep(0.,.25,g)+.03*(pn(q*13.)-.5);
          return clamp((k-s)*16.,0.,1.);}
          #define PHS .010
          `,
          uT,
        ),
      );
    a.scale.setScalar(1.006);
    a.castShadow = false;
    a.receiveShadow = b.receiveShadow = true;
    it.g.add(a);
    b.renderOrder = 3;
    b.material.envMapIntensity = 0.12;
    b.material.roughness = 0.22;
    b.position.set(it.g.position.x, it.g.position.y, 0.05);
    b.rotation.z = it.g.rotation.z;
    root.add(b);
    return { u: uT, a, b, off: () => (a.removeFromParent(), b.removeFromParent()) };
  };
  const R0 = [
    [0, 9.3, 0.3],
    [6.6, 6.8, 1.0],
    [9.6, 1.6, 1.75],
    [8.4, -5.0, -0.6],
    [2.6, -9.6, 0.1],
    [-4.6, -8.8, -0.35],
    [-5.6, 8.0, 0.7],
  ];
  Y.cars = () => Y.it.filter((q) => q.kind !== 'bale').length;
  Y.fill = () => {
    for (const it of [...Y.it]) if (it.kind !== 'bale' && it !== Y.held) rm(it);
    const B_ = Y.it.filter((q) => q.kind === 'bale');
    while (B_.length > 6) rm(B_.shift());
    for (const q of wheels.splice(0)) {
      W.removeBody(q.b);
      q.g.removeFromParent();
    }
    pt.length = 0;
    const c = COL.slice().sort(() => rnd() - 0.5);
    R0.forEach(([x, y, a], i) => {
      const X = V(x, y, 0);
      if (Y.it.some((q) => q !== Y.held && hypot(q.b.position.x - x, q.b.position.y - y) < 3)) return;
      mkItem(c[i % c.length], x, y, a + (rnd() - 0.5) * 0.3);
    });
  };
  Y.fill();
  // ---- kinematika
  const hub = V(),
    tipW = V(),
    hold = { p: V(), q: new THREE.Quaternion() },
    sw = { x: 0, y: 0, vx: 0, vy: 0, px: 0, py: 0, ax: 0, ay: 0 };
  function pose(dt) {
    up.rotation.z = Y.rot;
    const R = Y.r - PV.x,
      zt = Y.H + HB - 1.16 - PV.z,
      d = min(hypot(R, zt), A + B - 0.02),
      a0 = Math.atan2(zt, R),
      a1 = Math.acos(cl((A * A + d * d - B * B) / (2 * A * d), -1, 1)),
      a2 = Math.acos(cl((A * A + B * B - d * d) / (2 * A * B), -1, 1)),
      be = a0 + a1;
    boom.rotation.y = -be;
    stick.rotation.y = PI - a2;
    const c = cos(be),
      s = sin(be);
    for (let i = 0; i < 2; i++) {
      const y = PV.y + (i ? 0.33 : -0.33);
      bR[i].set(V(1.4, y, 0.34), V(PV.x + 3.3 * c - 0.52 * s, y, PV.z + 3.3 * s + 0.52 * c));
    }
    {
      const g = PI - a2,
        u = cos(g),
        w = sin(g),
        x = -0.76,
        z = 0.16;
      sR.set(V(3.07, 0, 1.5), V(A + x * u + z * w, 0, -x * w + z * u));
    }
    const cr = cos(Y.rot),
      sr = sin(Y.rot);
    tipW.set(cr * Y.r - sr * PV.y, sr * Y.r + cr * PV.y, Y.H + HB);
    const e = max(dt, 0.001);
    {
      const vx = (tipW.x - sw.px) / e,
        vy = (tipW.y - sw.py) / e;
      if (dt > 0) {
        const ax = cl((vx - sw.ax) / e, -14, 14),
          ay = cl((vy - sw.ay) / e, -14, 14);
        sw.ax = vx;
        sw.ay = vy;
        const L = 2.1;
        for (const [k, a] of [
          ['x', ax],
          ['y', ay],
        ]) {
          sw['v' + k] += ((-9.8 / L) * sw[k] - (a / L) * 0.55 - 1.5 * sw['v' + k]) * dt;
          sw[k] = cl(sw[k] + sw['v' + k] * dt, -0.35, 0.35);
        }
      }
      sw.px = tipW.x;
      sw.py = tipW.y;
    }
    hang.position.copy(tipW);
    hang.quaternion.setFromEuler(new THREE.Euler(-sw.y, sw.x, 0)).multiply(Q.setFromAxisAngle(Z, Y.rot + Y.roll));
    const th = lp(-0.04, 0.86, 1 - Y.grip);
    for (const f of FG) {
      f.H.rotation.y = -th;
      f.c.set(V(0.27, 0, -0.6), V(0.4 + 0.36 * cos(th) + 0.42 * sin(th), 0, -HB - 0.42 * cos(th) + 0.36 * sin(th)));
    }
    hang.updateMatrixWorld(true);
    hub.set(0, 0, -HB).applyQuaternion(hang.quaternion).add(tipW);
  }
  // ---- uchopenie
  function near() {
    let b = null,
      bd = 9;
    for (const it of Y.it) {
      if (it.lock) continue;
      if (it.b.aabbNeedsUpdate) it.b.updateAABB();
      const A_ = it.b.aabb.lowerBound,
        B_ = it.b.aabb.upperBound,
        dx = max(0, abs(hub.x - (A_.x + B_.x) / 2) - (B_.x - A_.x) * 0.42),
        dy = max(0, abs(hub.y - (A_.y + B_.y) / 2) - (B_.y - A_.y) * 0.42),
        w = hypot(hub.x - it.b.position.x, hub.y - it.b.position.y),
        dz = hub.z - B_.z;
      if (dx + dy < 0.75 && dz < 0.95 && dz > -0.9 && w < bd) {
        bd = w;
        b = it;
      }
    }
    return b;
  }
  Y.near = near;
  Y.hubp = hub;
  function grab() {
    if (Y.held) return drop();
    if (Y.want) {
      Y.want = 0;
      return;
    }
    const it = near();
    Y.want = 1;
    Y.air = 0;
    o.snd('clk', 0.5);
    if (!it) {
      Y.air = 1;
      return;
    }
    const l = toL(it, hub),
      cx = it.kind === 'bale' ? 0 : cl(l.x, it.com.x - it.hx * 0.3, it.com.x + it.hx * 0.3);
    Y.held = it;
    it.held = 1;
    it.b.type = CN.Body.KINEMATIC;
    it.b.collisionFilterGroup = 4;
    it.b.wakeUp();
    for (const q of Y.it) q.b.wakeUp();
    hold.q0 = hang.quaternion.clone().invert().multiply(it.g.quaternion);
    hold.p0 = it.g.position.clone().sub(tipW).applyQuaternion(hang.quaternion.clone().invert());
    const e = new THREE.Euler().setFromQuaternion(hold.q0, 'ZYX');
    const up_ = v1.set(0, 0, 1).applyQuaternion(it.g.quaternion).z;
    hold.q1 = abs(up_) > 0.5 ? new THREE.Quaternion().setFromEuler(new THREE.Euler(up_ > 0 ? 0 : PI, 0, e.z, 'ZYX')) : hold.q0.clone();
    const tl = v2.set(cx - it.com.x, 0, 0).applyQuaternion(hold.q1);
    hold.p1 = V(-tl.x, -tl.y, -HB - 0.5 - (up_ > 0.5 ? it.top : it.kind === 'bale' ? 0.46 : 0.55));
    hold.t = 0;
    it.cx = cx;
    it.ba = null;
    it.k = 0;
    o.snd('clg', 0.55, 0.9 + rnd() * 0.2);
    o.on('grab', it);
    if (it.kind !== 'bale') {
      it.k0 = 0;
    }
  }
  function drop() {
    const it = Y.held;
    Y.held = null;
    Y.want = 0;
    if (!it) return;
    it.held = 0;
    if (it.nd) norm(it);
    if (it.kind !== 'bale') shapes(it);
    const b = it.b;
    b.type = CN.Body.DYNAMIC;
    b.collisionFilterGroup = 1;
    b.updateMassProperties();
    const over = abs(it.g.position.x - PR.x) < 1.3 && abs(it.g.position.y) < 2.2;
    if (over) {
      b.position.x = PR.x;
      b.position.y = cl(b.position.y, -0.4, 0.4);
      b.velocity.set(0, 0, -1);
      b.angularVelocity.set(0, 0, 0);
    } else {
      b.velocity.set(cl(sw.ax, -5, 5), cl(sw.ay, -5, 5), min(0, Y.vh * 2));
    }
    b.wakeUp();
    o.snd('clk', 0.6, 0.8);
    o.on('drop', it);
  }
  Y.grab = grab;
  function crush(dt) {
    const it = Y.held;
    if (!it || !Y.sq || hold.t < 0.3) {
      Y.sh = max(0, Y.sh - dt * 3);
      return;
    }
    if (it.kind === 'bale') {
      if (!Y.bs) {
        Y.bs = 1;
        o.snd('clg', 0.4, 0.7);
        o.on('hard');
      }
      return;
    }
    if (it.kind === 'half' && it.hp <= 0.001) return;
    if (!it.ba) {
      it.ba = snap_(it);
      it.k = 0;
      it.sg = 0;
      o.snd('gro', 0.55, 0.9 + rnd() * 0.15);
    }
    const v = dt * (it.kind === 'half' ? 0.3 : 0.34),
      k0 = it.k;
    it.k += v;
    it.hp = max(0, it.hp - v);
    Y.sh = 1;
    it.u.y = max(it.u.y, cl(it.k * 1.3));
    deform(it, crushF(it.k, it.cx, it.seed, it.kind === 'half' ? 0.12 : 0.62), it.ba);
    for (const g of it.G) g.computeVertexNormals();
    it.nd = 0;
    const p = hub.clone();
    p.z -= 0.9;
    if ((Y.sc = (Y.sc || 0) - dt) < 0) {
      Y.sc = 0.3 + rnd() * 0.25;
      o.snd(['cr1', 'cr2', 'cr3'][(rnd() * 3) | 0], 0.5 + 0.3 * it.k, 0.85 + rnd() * 0.35);
      burst(p, 5, 2, 4.5);
      burst(p, 3, 0, 2);
      Y.jolt = 0.35;
    }
    if (k0 < 0.22 && it.k >= 0.22 && it.kind === 'car') {
      o.snd('gls', 0.8);
      burst(p, 46, 1, 3.6);
    }
    if (k0 < 0.5 && it.k >= 0.5 && it.wh.length) {
      dropWheel(it, it.wh[(rnd() * it.wh.length) | 0]);
      o.snd('snap', 0.5, 1.2);
    }
    if (k0 < 0.72 && it.k >= 0.72) {
      o.snd('gro', 0.6, 0.75);
      if (it.wh.length) dropWheel(it, it.wh[(rnd() * it.wh.length) | 0]);
    }
    if (it.kind === 'car' && it.hp <= 0) {
      const s = it.cx - it.com.x > 0 ? 1 : -1,
        [a, b] = split(it, s);
      o.snd('snap', 1);
      o.snd('cr1', 0.8, 0.8);
      burst(p, 26, 2, 7);
      burst(p, 26, 0, 4);
      burst(p, 20, 1, 4);
      Y.jolt = 1;
      Y.st.br++;
      Y.held = a;
      a.held = 1;
      a.b.type = CN.Body.KINEMATIC;
      a.b.collisionFilterGroup = 4;
      a.b.collisionResponse = false;
      b.b.collisionResponse = true;
      Y.nc = Y.t + 0.7;
      a.hp = 0.45;
      const iq = hang.quaternion.clone().invert();
      hold.q0 = hold.q1 = iq.clone().multiply(a.g.quaternion);
      hold.p0 = hold.p1 = a.g.position.clone().sub(tipW).applyQuaternion(iq);
      a.cx = s * 0.35;
      b.b.velocity.set(rnd() - 0.5, rnd() - 0.5, -0.5);
      b.b.angularVelocity.set((rnd() - 0.5) * 2, (rnd() - 0.5) * 2, (rnd() - 0.5) * 2);
      b.b.wakeUp();
      o.on('break', it);
    } else if (it.kind === 'half' && it.hp <= 0.001) {
      o.snd('snap', 0.7, 1.1);
      Y.jolt = 0.6;
    }
  }
  // ---- lis: cyklus
  function pressT(dt) {
    const p = press;
    if (p.t < 0) {
      const L = Y.it.filter(
          (q) =>
            !q.held &&
            q.kind !== 'bale' &&
            abs(q.b.position.x - PR.x) < 1.25 &&
            abs(q.b.position.y) < 2.5 &&
            q.b.position.z < 2.6 &&
            q.b.position.z > 0.3,
        ),
        clr = Y.H > 3.1 || hypot(hub.x - PR.x, hub.y) > 3.4;
      p.w = L.length && clr ? (p.w || 0) + dt : 0;
      if (p.w > 1.1) {
        p.t = 0;
        p.L = L;
        p.sn = 0;
        for (const q of L) {
          q.lock = 1;
          W.removeBody(q.b);
          q.g0 = [q.g.position.clone(), q.g.quaternion.clone()];
        }
        o.on('press');
      }
      return anim(0);
    }
    p.t += dt;
    const t = p.t;
    anim(t);
    const e = [
      [0.05, () => o.snd('clg', 0.7, 0.6)],
      [
        1.2,
        () => {
          o.snd('cr1', 0.9, 0.8);
          o.snd('thd', 0.8);
          Y.jolt = 0.5;
        },
      ],
      [1.8, () => o.snd('gro', 0.8, 0.7)],
      [
        2.3,
        () => {
          o.snd('cr3', 1, 0.8);
          o.snd('gls', 0.5);
        },
      ],
      [
        3.1,
        () => {
          o.snd('cr1', 1, 0.7);
          o.snd('gro', 0.7, 0.6);
        },
      ],
      [
        3.9,
        () => {
          o.snd('snap', 1, 0.7);
          o.snd('thd', 0.9, 0.7);
          Y.jolt = 0.7;
          const v = p.L.reduce((a, q) => a + (q.kind === 'half' ? 0.5 : 1), 0),
            col = p.L[0].col;
          p.col = col;
          p.val = v;
          for (const q of p.L) {
            q.g.removeFromParent();
            q.bl && q.bl.removeFromParent();
            for (const g of q.G) g.dispose();
            const i = Y.it.indexOf(q);
            if (i >= 0) Y.it.splice(i, 1);
          }
          p.L = [];
          p.bale = mkBale(col, PR.x, -1.75, 0.84);
          p.bale.lock = 1;
          W.removeBody(p.bale.b);
        },
      ],
      [
        5.9,
        () => {
          const b = p.bale;
          W.addBody(b.b);
          b.lock = 0;
          b.b.position.set(PR.x, -3.55, 0.86);
          b.b.velocity.set((rnd() - 0.5) * 0.3, -1.3, 0);
          b.b.wakeUp();
          sync(b);
          p.bale = null;
          Y.st.cu++;
          o.snd('thd', 0.7);
          o.on('bale', p.val);
        },
      ],
      [
        7.4,
        () => {
          p.t = -1;
          p.w = 0;
        },
      ],
    ];
    while (p.sn < e.length && t > e[p.sn][0]) e[p.sn++][1]();
    if (t > 1 && t < 3.8 && rnd() < dt * 7) burst(v1.set(PR.x + (rnd() - 0.5) * 2, lp(2, -1.5, ss(1.6, 3.8, t)), 1.9), 4, 2, 4);
  }
  function anim(t) {
    const c = t ? ss(0.1, 1.3, t) * (1 - ss(5.6, 7.2, t)) : 0,
      r = t ? ss(1.6, 3.8, t) : 0,
      out = t ? ss(4.5, 5.9, t) : 0,
      back = t ? ss(6.0, 7.2, t) : 0;
    lidA.rotation.y = lp(1.9, 0, c);
    lidB.rotation.y = -lp(1.9, 0, c);
    const y = lp(lp(2.5, -1.18, r), -3.0, out);
    pram.position.y = lp(y, 2.5, back);
    gate.position.z = 0.34 + 1.12 * ss(4.0, 4.5, t || 0) * (1 - back);
    if (press.L.length) {
      const h = lp(1, 0.62, ss(0.9, 1.4, t)),
        yy = (lp(2.5, -1.18, r) + 2.55) / 5.05;
      for (const q of press.L) {
        const g = q.g,
          a = q.g0[0],
          zf = 0.36;
        g.position.set(PR.x + (a.x - PR.x) * lp(1, 0.4, r), -2.55 + (a.y + 2.55) * yy, zf + (a.z - zf) * h);
        const m = new THREE.Matrix4()
          .makeScale(lp(1, 0.62, r), max(0.22, yy), h)
          .multiply(new THREE.Matrix4().makeRotationFromQuaternion(q.g0[1]));
        m.setPosition(g.position);
        g.matrixAutoUpdate = false;
        g.matrix.copy(m);
        g.matrixWorldNeedsUpdate = true;
      }
    }
    if (press.bale) {
      const g = press.bale.g;
      g.position.set(PR.x, lp(-1.75, -3.55, out), 0.84);
      g.quaternion.identity();
      if (out > 0)
        for (const q of Y.it)
          if (
            q !== press.bale &&
            !q.held &&
            !q.lock &&
            abs(q.b.position.x - PR.x) < 1.1 &&
            q.b.position.y > -7 &&
            q.b.position.y < -2.6 &&
            q.b.position.y > g.position.y - 1.1
          ) {
            q.b.position.y = g.position.y - 1.1;
            q.b.wakeUp();
          }
    }
  }
  const pz = V();
  // ---- hlavný krok; I = {x: otáčanie, y: dosah, z: zdvih, sq: stlačenie}
  Y.tick = (dt, I = {}) => {
    dt = min(dt, 0.05);
    Y.t += dt;
    const on = Y.in;
    if (on) {
      const h = Y.held && Y.held.kind !== 'bale' ? 0.85 : 1;
      Y.va = lp(Y.va, -(I.x || 0) * 0.62 * h, 1 - exp(-dt * 3.2));
      Y.vr = lp(Y.vr, (I.y || 0) * 2.7, 1 - exp(-dt * 4.5));
      Y.vh = lp(Y.vh, (I.z || 0) * 2.5, 1 - exp(-dt * 5));
    } else {
      Y.va *= exp(-dt * 4);
      Y.vr *= exp(-dt * 5);
      Y.vh *= exp(-dt * 5);
    }
    Y.sq = on && I.sq;
    if (!Y.sq) Y.bs = 0;
    Y.rot += Y.va * dt;
    Y.r = cl(Y.r + Y.vr * dt, 4.9, 12.4);
    let H = Y.H + Y.vh * dt;
    const it = Y.held;
    let lo = 1.68;
    const over = (x, y, f) => {
      for (const q of Y.it) {
        if (q === it || q.lock) continue;
        const a = q.b.aabb;
        if (q.b.aabbNeedsUpdate) q.b.updateAABB();
        if (x > a.lowerBound.x + 0.1 && x < a.upperBound.x - 0.1 && y > a.lowerBound.y + 0.1 && y < a.upperBound.y - 0.1)
          f(a.upperBound.z, q);
      }
    };
    const inP = abs(hub.x - PR.x) < 2.1 && abs(hub.y) < 3.2;
    if (it) {
      lo = (it.kind === 'bale' ? 0.96 : it.top + it.com.z) + 0.54;
      over(hub.x, hub.y, (z) => (lo = max(lo, z + (it.kind === 'bale' ? 0.96 : it.top + it.com.z) + 0.5)));
      if (inP) lo = max(lo, abs(hub.x - PR.x) < 0.55 && press.t < 0 && abs(sin(Y.rot + Y.roll)) < 9 ? 2.45 : 2.2 + it.top + it.com.z + 0.6);
    } else {
      if (Y.grip < 0.6) over(hub.x, hub.y, (z) => (lo = max(lo, z + 0.4)));
      else over(hub.x, hub.y, (z, q) => (lo = max(lo, q.kind === 'bale' ? z + 1.5 : 2.02)));
      if (inP) lo = max(lo, press.t >= 0 ? 4 : 2.9);
    }
    if (hypot(hub.x, hub.y) < 5.2) lo = max(lo, 2.2);
    if (H < lo) {
      if (Y.vh < -0.6 && H < lo - 0.01 && Y.H > lo) {
        o.snd('thd', 0.35, 1.3);
        Y.jolt = 0.2;
      }
      H = H < lo - 0.02 ? max(H, min(lo, Y.H + 3.2 * dt)) : lo;
      if (Y.vh < 0) Y.vh = 0;
    }
    const mx = PV.z + 1.16 + sqrt(max(0, (A + B - 0.15) ** 2 - (Y.r - PV.x) ** 2)) - HB;
    Y.H = min(H, 7.6, mx);
    {
      const nP = hypot(Y.r * cos(Y.rot) - PR.x, Y.r * sin(Y.rot) - PR.y) < 4.2;
      if (it && it.kind !== 'bale' && nP) {
        const w = v1.set(1, 0, 0).applyQuaternion(it.g.quaternion),
          a = Math.atan2(w.y, w.x),
          d = dA(a, PI / 2),
          e = dA(a, -PI / 2);
        Y.roll += (abs(d) < abs(e) ? d : e) * (1 - exp(-dt * 2.6));
      } else if (!it) Y.roll *= exp(-dt * 0.8);
    }
    const gt = it
      ? it.kind === 'bale'
        ? 0.6
        : lp(0.5, 0.86, cl(1 - it.hp / (it.kind === 'half' ? 0.45 : 1)) * (it.k ? 1 : 0.0) + (it.kind === 'half' ? 0.3 : 0))
      : Y.want
        ? 1
        : 0;
    const g0 = Y.grip;
    Y.grip += cl(gt - Y.grip, -dt * 1.7, dt * 1.9);
    if (Y.want && Y.air && g0 < 0.97 && Y.grip >= 0.97) {
      o.snd('clg', 0.6, 1.2);
      Y.air = 0;
      o.on('air');
    }
    pose(dt);
    if (it) {
      hold.t += dt;
      const k = ss(0, 0.4, hold.t);
      v1.copy(hold.p0).lerp(hold.p1, k);
      q1.copy(hold.q0).slerp(hold.q1, k);
      if (Y.sh) {
        v1.x += (rnd() - 0.5) * 0.02;
        v1.z += (rnd() - 0.5) * 0.02;
      }
      v1.applyQuaternion(hang.quaternion).add(tipW);
      const b = it.b,
        e = max(dt, 0.005);
      b.velocity.set(cl((v1.x - b.position.x) / e, -8, 8), cl((v1.y - b.position.y) / e, -8, 8), cl((v1.z - b.position.z) / e, -8, 8));
      it.g.position.copy(v1);
      it.g.quaternion.copy(hang.quaternion).multiply(q1);
      hold.n = it;
    }
    crush(dt);
    Y.cw = Y.sq && Y.held && Y.held.kind !== 'bale' ? 0.9 : max(0, (Y.cw || 0) - dt);
    Y.cz = cl((Y.cz || 0) + (Y.cw > 0 ? dt * 1.5 : -dt * 1.2));
    const c = Y.held;
    pz.set(hub.x, hub.y, hub.z - 1.0);
    claw.velocity.set(
      cl((pz.x - claw.position.x) / max(dt, 0.005), -6, 6),
      cl((pz.y - claw.position.y) / max(dt, 0.005), -6, 6),
      cl((pz.z - claw.position.z) / max(dt, 0.005), -6, 6),
    );
    claw.collisionResponse = !Y.held && Y.grip > 0.6;
    if (!Y.held && Y.grip > 0.85)
      for (const q of Y.it)
        if (q.kind !== 'bale' && !q.lock) {
          const l = toL(q, pz, v3);
          if (abs(l.x - (q.A[0] + q.A[3]) / 2) < q.hx + 0.7 && abs(l.y) < q.hy + 0.7 && l.z < q.A[5] + 0.66) {
            q.sq = 1;
            const d = sphereOp(q, l, 0.66);
            if (d > 0.012) {
              q.ht = (q.ht || 0) + d;
              q.u.y = max(q.u.y, cl(q.ht * 0.8));
              q.hp = max(0.15, q.hp - d * 0.25);
              q.nn = 0.1;
              if ((Y.sc = (Y.sc || 0) - dt) < 0) {
                Y.sc = 0.28;
                o.snd(rnd() < 0.5 ? 'cr2' : 'cr1', cl(0.3 + d * 6, 0, 0.9), 0.9 + rnd() * 0.3);
                burst(pz, 5, 2, 4);
                if (q.ht > 0.15 && !q.gl) {
                  q.gl = 1;
                  o.snd('gls', 0.7);
                  burst(pz, 30, 1, 3);
                }
                o.on('smash', q);
              }
            }
          }
        }
    if (c && c.b.collisionResponse === false && Y.t > Y.nc) c.b.collisionResponse = true;
    for (const q of Y.it) {
      const v = q.b.velocity,
        l = v.length(),
        w = q.b.angularVelocity,
        m = w.length();
      if (l > 9) v.scale(9 / l, v);
      if (m > 5) w.scale(5 / m, w);
      if (!q.held && !q.lock) {
        if (!q.b.collisionResponse) q.b.collisionResponse = true;
        const r = hypot(q.b.position.x, q.b.position.y);
        if (r > 13.2) {
          q.b.position.x *= 11.2 / r;
          q.b.position.y *= 11.2 / r;
          q.b.wakeUp();
        }
      }
    }
    if (dt > 0) W.step(1 / 60, dt, 3);
    if (c) {
      c.b.position.set(c.g.position.x, c.g.position.y, c.g.position.z);
      c.b.quaternion.set(c.g.quaternion.x, c.g.quaternion.y, c.g.quaternion.z, c.g.quaternion.w);
    }
    claw.position.set(pz.x, pz.y, pz.z);
    for (const [q, v, n] of Y.hits.splice(0)) {
      if (q.held || q.lock || Y.it.indexOf(q) < 0 || (q.hc || 0) > Y.t) continue;
      q.hc = Y.t + 0.16;
      const k = cl((v - 1.3) / 7);
      o.snd(q.kind === 'bale' ? 'thd' : v > 3 ? 'cr2' : 'thd', 0.25 + 0.7 * k, 0.85 + rnd() * 0.25);
      if (v > 2) {
        puff(q.b.position.x, q.b.position.y, (2 + k * 5) | 0);
        if (v > 3) Y.jolt = max(Y.jolt || 0, k);
      }
      if (q.kind !== 'bale' && v > 2.2) {
        const l = n.applyQuaternion(q1.copy(q.g.quaternion).invert());
        flat(q, l, 0.04 + 0.22 * k);
        q.u.y = max(q.u.y, cl(q.u.y + k * 0.5));
        norm(q);
        q.rs = 1;
        if (v > 3.4) {
          burst(q.g.position, 14, 0, 2.6);
          if (!q.gl) {
            q.gl = 1;
            o.snd('gls', 0.6);
            burst(q.g.position, 26, 1, 3);
          }
          if (q.wh.length && rnd() < 0.5) dropWheel(q, q.wh[0]);
        }
        o.on('fall', q);
      }
    }
    for (const q of Y.it) {
      if (q.held || q.lock) continue;
      if (q.rs && q.b.velocity.length() < 0.6) {
        q.rs = 0;
        shapes(q);
        q.b.wakeUp();
      }
      if (q.nd && (q.nn = (q.nn || 0) - dt) < 0) {
        norm(q);
        q.nn = 0.08;
        q.rs = 1;
      }
      sync(q);
      if (q.b.position.z < -3 || hypot(q.b.position.x, q.b.position.y) > 45) {
        q.b.position.set(0, 9, 2);
        q.b.velocity.set(0, 0, 0);
      }
    }
    for (const w of wheels) {
      w.g.position.copy(w.b.position);
      w.g.quaternion.copy(w.b.quaternion);
    }
    pressT(dt);
    parts(dt);
    for (const q of Y.it) blobT(q);
    const bl = on || press.t >= 0 ? 0.5 + 0.5 * sin(Y.t * 9) : 0;
    bcn.emissiveIntensity = 0.3 + 5 * bl * bl;
    lampM.emissiveIntensity = Y.night ? 5 : on ? 1.6 : 0.4;
    pool.visible = !!Y.night;
    if (Y.night) {
      pool.material.opacity = on ? 0.34 : 0.16;
      pool.position.set(hub.x * 0.85, hub.y * 0.85, 0.05);
    }
    ret.visible = !!on && !Y.held && !Y.cut;
    if (ret.visible) {
      const n = near();
      let z = 0.04;
      over(hub.x, hub.y, (q) => (z = max(z, q + 0.03)));
      ret.position.set(hub.x, hub.y, z);
      ret.material.color.setHex(n ? 0x7dff8a : 0xffe08a);
      Y.nr = n;
    } else Y.nr = null;
    Y.jolt = max(0, (Y.jolt || 0) - dt * 3);
  };
  Y.setEnv = (e, n) => {
    mats.env = e;
    for (const m of mats) m.envMap = e;
    Y.night = n;
  };
  Y.busy = () => Y.in || press.t >= 0 || press.w > 0 || Y.it.some((q) => q.b.sleepState !== 2 && !q.lock) || pt.length > 0;
  Y.col = (p, r) => {
    const x = p.x - o.C[0],
      y = p.y - o.C[1];
    if (hypot(x, y) > 26) return;
    const bx = (cx, cy, a, hx, hy) => {
      const c = cos(a),
        s = sin(a),
        dx = p.x - o.C[0] - cx,
        dy = p.y - o.C[1] - cy,
        u = dx * c + dy * s,
        v = -dx * s + dy * c,
        ex = hx + r - abs(u),
        ey = hy + r - abs(v);
      if (ex <= 0 || ey <= 0) return;
      let U = 0,
        V_ = 0;
      if (ex < ey) U = ex * (sign(u) || 1);
      else V_ = ey * (sign(v) || 1);
      p.x += U * c - V_ * s;
      p.y += U * s + V_ * c;
    };
    bx(0, 0, 0, 2.3, 1.75);
    for (const a of [-4.02, 4.02]) for (const b of [-4.02, 4.02]) bx(a, b, 0, 0.12, 0.12);
    bx(PR.x, 0.2, 0, 1.75, 3.7);
    for (const it of Y.it) {
      if (it.held || it.lock || it.b.position.z > 2.2) continue;
      v1.set(1, 0, 0).applyQuaternion(it.g.quaternion);
      if (it.kind === 'bale') {
        bx(it.b.position.x, it.b.position.y, Math.atan2(v1.y, v1.x), 0.54, 0.52);
        continue;
      }
      const m = toWd(it, v2.set((it.A[0] + it.A[3]) / 2, (it.A[1] + it.A[4]) / 2, 0.5), v3);
      bx(m.x, m.y, Math.atan2(v1.y, v1.x), it.hx, it.hy);
    }
  };
  Y.block = (x, y) => {
    x -= o.C[0];
    y -= o.C[1];
    if (hypot(x, y) > 26) return false;
    const c = cos(Y.rot),
      s = sin(Y.rot),
      u = x * c + y * s,
      v = -x * s + y * c;
    if ((abs(x) < 2.4 && abs(y) < 1.9) || (u > -3.5 && u < 1.8 && abs(v) < 1.6)) return true;
    if (abs(x - PR.x) < 1.95 && abs(y) < 3.9) return true;
    for (const it of Y.it)
      if (!it.held && !it.lock && it.b.position.z < 2) {
        const a = it.b.aabb;
        if (x > a.lowerBound.x && x < a.upperBound.x && y > a.lowerBound.y && y < a.upperBound.y && a.upperBound.z > 0.7) return true;
      }
    return false;
  };
  Y.seat = () => {
    const c = cos(Y.rot),
      s = sin(Y.rot),
      x = 0.4,
      y = 0.93;
    return [o.C[0] + c * x - s * y, o.C[1] + s * x + c * y, 1.16 + 0.62, Y.rot];
  };
  Y.cam = (asp = 1.7) => {
    const a = Y.rot + Y.oy,
      c = cos(a),
      s = sin(a),
      X = o.C[0],
      Y0 = o.C[1],
      j = (Y.jolt || 0) * 0.06,
      jx = (rnd() - 0.5) * j,
      jz = (rnd() - 0.5) * j;
    if (Y.view) {
      const [x, y, z] = Y.seat(),
        k = 6;
      return [
        [x + cos(Y.rot) * 0.16 + jx, y + sin(Y.rot) * 0.16, z + 1.18 + jz],
        [lp(x + c * k, X + hub.x, 0.5), lp(y + s * k, Y0 + hub.y, 0.5), lp(hub.z, z, 0.4) + Y.op * -4 - 0.3],
        72,
      ];
    }
    const D = asp < 1 ? 11 : 8.2,
      w = 3.7,
      e = [X - c * D + s * w + jx, Y0 - s * D - c * w, 7.4 + Y.op * 6 + jz],
      l = [X + hub.x * 0.8, Y0 + hub.y * 0.8, max(0.6, hub.z * 0.62)],
      k = ss(0, 1, Y.cz || 0),
      R_ = asp < 1 ? 8 : 6.2;
    if (k > 0) {
      const a2 = Y.rot - 1.12 + Y.oy,
        f = [X + hub.x + cos(a2) * R_ + jx * 2, Y0 + hub.y + sin(a2) * R_, max(1.2, hub.z - 0.2) + jz * 2],
        g = [X + hub.x, Y0 + hub.y, hub.z - 0.95];
      for (let i = 0; i < 3; i++) {
        e[i] = lp(e[i], f[i], k);
        l[i] = lp(l[i], g[i], k);
      }
    }
    return [e, l, lp(asp < 1 ? 70 : 56, 48, k)];
  };
  pose(0);
  return Y;
}
