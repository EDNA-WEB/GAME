//LAWN-A
// ================================================================ živý trávnik (?oldlawn = starý)
// mriežka 10 cm: výška, ohnutie, smer kosenia; tráva rastie podľa času v hre, polihne pod nohami a zase vstane
const LWN = {
    x0: -8,
    y0: -28,
    s: 0.1,
    nx: 160,
    ny: 109,
    z: -2.67,
    HM: 0.6,
    on: 0,
    t: null,
    tk: 0,
    sv: 0,
    hole: [],
  },
  lwN = (x, y) =>
    0.5 + 0.22 * sin(x * 1.13 + 1.7 * sin(y * 0.61)) + 0.18 * sin(y * 1.47 + 1.3 * sin(x * 0.83 + 2)) + 0.1 * sin(x * 3.1 + y * 2.3 + 1),
  // najväčšia výška na mieste, 0 = tu tráva nerastie
  lwK = (x, y) => {
    const tc = hypot(x + 4.6, y + 23.6);
    if (y > -17.3 || y < -28 || abs(x) > 7.98 || tc < 0.58) return 0;
    if (x > 1.55 && x < 4.95 && y > -19.18) return 0;
    if (x > 5.28 && x < 7.82 && y > -27.68 && y < -25.13) return 0;
    for (let i = 0; i < 11; i++) if (abs(x - 3.0 - 0.35 * sin(i * 0.55) - i * 0.3) < 0.27 && abs(y + 19.55 + i * 0.55) < 0.235) return 0;
    if (!zhK(x, y)) return 0;
  for (const [a, b, c, d] of LWN.hole) if (hypot((x - a) / c, (y - b) / d) < 1) return 0;
    const e = min(7.98 - abs(x), y + 28);
    return 0.3 + 0.13 * lwN(x, y) + 0.1 * clamp(1 - e / 0.4) + 0.08 * clamp(1 - (tc - 0.58) / 0.5);
  },
  lwI = (x, y) => {
    const a = Math.floor((x - LWN.x0) / LWN.s),
      b = Math.floor((y - LWN.y0) / LWN.s);
    return a < 0 || b < 0 || a >= LWN.nx || b >= LWN.ny ? -1 : b * LWN.nx + a;
  },
  lwH = (x, y) => {
    const i = lwI(x, y);
    return i < 0 || !LWN.h ? 0 : LWN.h[i];
  },
  lwNow = () => (G.day || 1) * 1440 + (G.clk || 0);
function lwData() {
  if (LWN.h) return;
  const n = LWN.nx * LWN.ny;
  for (const k of ['h', 'K', 'r', 'bx', 'by', 'lx', 'ly', 'c']) LWN[k] = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const x = LWN.x0 + ((i % LWN.nx) + 0.5) * LWN.s,
      y = LWN.y0 + (((i / LWN.nx) | 0) + 0.5) * LWN.s,
      K = (LWN.K[i] = lwK(x, y));
    // v tieni stromu a pri plote rastie pomalšie
    LWN.r[i] = (0.5 + 0.35 * lwN(y * 0.7, x * 0.9)) * (hypot(x + 4.6, y + 23.6) < 2.4 ? 0.65 : 1);
    LWN.h[i] = K ? min(K, 0.085 + 0.05 * lwN(x * 1.7, y * 1.3) + (K > 0.42 ? 0.1 : 0)) : 0;
  }
  lwLoad();
}
// uložená výška: 80 × 55 znakov v G.lwn
function lwLoad() {
  const q = typeof G.lwn === 'string' && G.lwn.split('|');
  if (!q || q[1]?.length !== 4400) return void (LWN.t = lwNow());
  for (let i = 0; i < LWN.h.length; i++)
    if (LWN.K[i])
      LWN.h[i] = clamp(
        (q[1].charCodeAt(min(54, ((i / LWN.nx) | 0) >> 1) * 80 + ((i % LWN.nx) >> 1)) - 48) * 0.0075 * (0.95 + 0.1 * Math.random()),
        0.03,
        LWN.K[i],
      );
  LWN.t = +q[0] || lwNow();
}
function lwSave() {
  if (!LWN.h) return;
  let s = '';
  for (let b = 0; b < 55; b++)
    for (let a = 0; a < 80; a++) s += String.fromCharCode(48 + clamp(Math.round(LWN.h[min(108, b * 2) * LWN.nx + a * 2] / 0.0075), 0, 74));
  G.lwn = Math.round(LWN.t) + '|' + s;
}
// rast: logistická krivka, za deň z 5 cm asi na 8, za týždeň po kolená
function lwGrow() {
  const now = lwNow();
  if (LWN.t === null || now < LWN.t - 5) LWN.t = now;
  const d = min(12, (now - LWN.t) / 1440);
  if (d < 0.004) return;
  LWN.t = now;
  for (let i = 0; i < LWN.h.length; i++) {
    const K = LWN.K[i];
    if (!K) continue;
    const h = max(LWN.h[i], 0.02);
    LWN.h[i] = K / (1 + (K / h - 1) * Math.exp(-LWN.r[i] * d));
    LWN.c[i] *= Math.exp(-d * 0.9);
    LWN.lx[i] *= Math.exp(-d * 1.2);
    LWN.ly[i] *= Math.exp(-d * 1.2);
  }
  LWN.up = 1;
}
function lwTall() {
  lwData();
  for (let i = 0; i < LWN.h.length; i++) {
    LWN.h[i] = LWN.K[i] * (0.86 + 0.14 * lwN(i * 0.13, i * 0.07));
    LWN.c[i] = LWN.bx[i] = LWN.by[i] = LWN.lx[i] = LWN.ly[i] = 0;
  }
  LWN.t = lwNow();
  LWN.up = 1;
}
const lwEach = (x, y, r, f) => {
  const a0 = max(0, Math.floor((x - r - LWN.x0) / LWN.s)),
    a1 = min(LWN.nx - 1, Math.floor((x + r - LWN.x0) / LWN.s)),
    b0 = max(0, Math.floor((y - r - LWN.y0) / LWN.s)),
    b1 = min(LWN.ny - 1, Math.floor((y + r - LWN.y0) / LWN.s));
  for (let b = b0; b <= b1; b++)
    for (let a = a0; a <= a1; a++) {
      const i = b * LWN.nx + a,
        dx = LWN.x0 + (a + 0.5) * LWN.s - x,
        dy = LWN.y0 + (b + 0.5) * LWN.s - y,
        d = hypot(dx, dy);
      if (LWN.K[i] && d < r) f(i, d, dx, dy);
    }
};
// pokosí kruh, vráti objem trávy v litroch voľnej trávy
function lwCut(x, y, yaw, r = 0.43, hc = 0.05) {
  if (!LWN.h) return 0;
  let v = 0;
  const fx = sin(yaw),
    fy = -cos(yaw);
  lwEach(x, y, r, (i) => {
    const d = LWN.h[i] - hc;
    if (d > 0.012) {
      v += d;
      LWN.h[i] = hc + 0.008 * Math.random();
      LWN.c[i] = 1;
    }
    // steblá ostanú naklonené v smere kosenia, preto vidno pásy
    LWN.lx[i] = fx * 0.55;
    LWN.ly[i] = fy * 0.55;
    LWN.bx[i] = LWN.lx[i];
    LWN.by[i] = LWN.ly[i];
    LWN.c[i] = max(LWN.c[i], 0.6);
  });
  if (v) LWN.up = 1;
  return v * LWN.s * LWN.s * 1000;
}
// telo odtlačí steblá od seba a v smere chôdze
function lwPress(x, y, r, vx, vy, k = 1) {
  if (!LWN.h) return;
  lwEach(x, y, r, (i, d, dx, dy) => {
    const q = k * (1 - (d / r) ** 2),
      n = max(d, 0.03),
      tx = (dx / n) * 0.6 + vx * 0.7,
      ty = (dy / n) * 0.6 + vy * 0.7;
    LWN.bx[i] = lerp(LWN.bx[i], clamp(tx, -1, 1), q);
    LWN.by[i] = lerp(LWN.by[i], clamp(ty, -1, 1), q);
  });
  LWN.mv = 4;
}
function lwBuild() {
  lwData();
  const few = LITE || +store('mr_ql') >= 2,
    n = LWN.nx * LWN.ny,
    D = (LWN.d = new Uint8Array(n * 4)),
    X = (LWN.tx = new THREE.DataTexture(D, LWN.nx, LWN.ny, THREE.RGBAFormat));
  X.magFilter = X.minFilter = THREE.LinearFilter;
  X.needsUpdate = true;
  // trs: steblo má 5 bodov (dva pri zemi, dva v strede, špička)
  const B = few ? 6 : 7,
    P = [],
    A = [],
    I = [];
  for (let i = 0; i < B; i++) {
    const a = i * 2.39996,
      r = 0.075 * Math.sqrt((i + 0.3) / B),
      o = i * 5,
      y = a * 1.7;
    for (const [s, t] of [
      [-1, 0],
      [1, 0],
      [-1, 0.55],
      [1, 0.55],
      [0, 1],
    ]) {
      P.push(cos(a) * r, sin(a) * r, t);
      A.push(s, y, 0.66 + 0.34 * ((i * 5) % 7) / 6, (i * 3) % 7);
    }
    I.push(o, o + 1, o + 3, o, o + 3, o + 2, o + 2, o + 3, o + 4);
  }
  defs.lwn = { color: 0xffffff, roughness: 0.95, side: 2, wrap: [0.45, 0.5, 0.3], cards: 1 };
  const m = cloneM(mat('lwn'));
  m.envMap = envs[9];
  m.envRef = EVN[9] || m.envRef;
  m.sunRef = { value: 0.62 };
  m.envMapIntensity = 0.8;
  const f0 = m.onBeforeCompile,
    k0 = m.customProgramCacheKey;
  LWN.U = { uL: { value: X }, uT: { value: 0 }, uC: { value: new THREE.Vector3() }, uW: { value: few ? 1.5 : 1 }, uG: { value: 1 } };
  m.onBeforeCompile = function (s) {
    f0.call(this, s);
    Object.assign(s.uniforms, LWN.U);
    s.vertexShader =
      `uniform sampler2D uL; uniform float uT; uniform float uW; uniform float uG; uniform vec3 uC; attribute vec4 aB; attribute vec4 iP; varying vec4 vGr;\n` +
      s.vertexShader
        .replace(
          '#include <beginnormal_vertex>',
          `float gc = cos(iP.w * 6.28), gs = sin(iP.w * 6.28);
  vec2 gw = iP.xy + mat2(gc, gs, -gs, gc) * position.xy * uW;
  vec4 gL = texture2D(uL, (gw - vec2(${LWN.x0}., ${LWN.y0}.)) / vec2(${(LWN.nx * LWN.s).toFixed(1)}, ${(LWN.ny * LWN.s).toFixed(1)}));
  float gh = gL.r * ${LWN.HM}, gt = position.z, gq = fract(iP.w * 7.3 + aB.w * .137);
  gh *= mix(.93 + .07 * gq, aB.z * (.82 + .36 * iP.z), smoothstep(.055, .16, gh));
  gh *= step(.012, gL.r);
  vec2 gb = (gL.gb - .50196) * 2.;
  float ga = aB.y + iP.w * 6.28;
  vec2 gd = vec2(cos(ga), sin(ga)), gp = vec2(-gd.y, gd.x);
  float gv = sin(uT * 1.5 + dot(gw, vec2(.9, .55))) * .55 + sin(uT * 2.7 + gw.x * 2.1 - gw.y * 1.3 + gq * 2.) * .3 + .25;
  vec2 gB = gb * (1.15 - .3 * gq) + (gd * (.22 + .3 * gq) + vec2(.24, .17) * gv) * smoothstep(.03, .30, gh) * (1. - .6 * min(1., length(gb)));
  float gk = min(1.25, length(gB));
  vec2 gx = gB * gh * gt * (.35 + .65 * gt);
  float gz = gh * gt * sqrt(max(.05, 1. - .62 * gk * gk * gt));
  float gD = length(uC.xy - gw);
  float gWd = (.0042 + .0026 * gq + .0009 * min(gD, 9.)) * uW * mix(1., .72, step(.5, gt)) * mix(2.1, 1., smoothstep(.05, .14, gh));
  vec3 objectNormal = normalize(vec3(gB * -.35 + gp * aB.x * .45, 1.));
  vec2 gvw = normalize(gw - uC.xy);
  vGr = vec4(gt, gq * .6 + iP.z * .4, gL.a, dot(gb, gvw));
  vGr.w *= smoothstep(.16, .07, gh);`,
        )
        .replace(
          '#include <begin_vertex>',
          `vec3 transformed = vec3(gw + gx + gp * aB.x * gWd, ${LWN.z.toFixed(2)} + gz);`,
        );
    s.fragmentShader =
      'varying vec4 vGr;\n' +
      s.fragmentShader.replace(
        '#include <map_fragment>',
        `#include <map_fragment>
  { vec3 r_ = vec3(.016, .034, .008), t_ = mix(vec3(.120, .215, .034), vec3(.235, .300, .070), vGr.y * vGr.y);
    t_ = mix(t_, vec3(.215, .330, .070), vGr.z * .7);
    float q_ = mix(vGr.x, .62 + .38 * vGr.x, vGr.z);
    diffuseColor.rgb = mix(r_, t_, pow(q_, .85)) * (1. + .55 * clamp(vGr.w * 1.9, -1., 1.)); }`,
      );
  };
  m.customProgramCacheKey = () => k0() + 'lwn';
  // kusy 4 × 3 kvôli orezaniu mimo záberu
  const bins = Array.from({ length: 12 }, () => []),
    sk = few ? 2.6 : 1.16;
  for (let b = 0; b < LWN.ny / sk; b++)
    for (let a = 0; a < LWN.nx / sk; a++) {
      const x = LWN.x0 + (a + 0.5 + 0.9 * (Math.random() - 0.5)) * LWN.s * sk,
        y = LWN.y0 + (b + 0.5 + 0.9 * (Math.random() - 0.5)) * LWN.s * sk,
        i = lwI(x, y);
      if (i < 0 || !LWN.K[i]) continue;
      bins[min(2, Math.floor((y - LWN.y0) / 3.64)) * 4 + min(3, Math.floor((x - LWN.x0) / 4))].push(x, y, Math.random(), Math.random());
    }
  const g = (LWN.g = new THREE.Group());
  for (const q of bins) {
    if (!q.length) continue;
    const e = new THREE.InstancedBufferGeometry();
    e.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    e.setAttribute('normal', new THREE.Float32BufferAttribute(new Float32Array(P.length).map((_, i) => +(i % 3 === 2)), 3));
    e.setAttribute('aB', new THREE.Float32BufferAttribute(A, 4));
    e.setAttribute('iP', new THREE.InstancedBufferAttribute(new Float32Array(q), 4));
    e.setIndex(I);
    e.instanceCount = q.length / 4;
    let x = 0,
      y = 0;
    for (let i = 0; i < q.length; i += 4) ((x += q[i]), (y += q[i + 1]));
    e.boundingSphere = new THREE.Sphere(new THREE.Vector3((x * 4) / q.length, (y * 4) / q.length, LWN.z + 0.2), 3.3);
    const o = new THREE.Mesh(e, m);
    o.receiveShadow = true;
    o.onBeforeRender = (r, s_, cam) => o.worldToLocal(LWN.U.uC.value.setFromMatrixPosition(cam.matrixWorld));
    g.add(o);
  }
  W.add(g);
  // staré trsy už netreba
  HM.tufts.geometry.setDrawRange(0, 0);
  LWN.up = 1;
  LWN.on = 1;
}
// drží sa viditeľnosti záhrady; volá sa každú snímku
function lwTick() {
  if (Q.has('oldlawn') || !HM.gard || !HM.tufts) return;
  const v = HM.gard.visible && (HM.tufts.visible || C14.mo);
  if (LWN.g) LWN.g.visible = v;
  zhTick(v);
  if (!v) return;
  if (!LWN.on) lwBuild();
  const now = performance.now() / 1000,
    dt = min(0.1, now - (LWN.now || now));
  LWN.now = now;
  LWN.U.uT.value = (G.time || 0) % 1000;
  if ((LWN.gt = (LWN.gt || 0) - dt) < 0) {
    LWN.gt = 2;
    if (!C14.mo) lwGrow();
    if (--LWN.sv < 0) {
      LWN.sv = 6;
      lwSave();
    }
  }
  // kto chodí po tráve
  LWN.P ||= {};
  for (const [k, T, on] of [
    ['b', TR, 1],
    ['d', DAD.T, !!DAD.job],
    ['m', MUM.T, !!MUM.job],
  ]) {
    if (!T || !on || T.y > -17 || T.y < -28.2 || abs(T.x) > 8.1) continue;
    const q = (LWN.P[k] ||= [T.x, T.y]),
      d = hypot(T.x - q[0], T.y - q[1]);
    if (d > 0.02 || !LWN.P[k + 1]) {
      const c = d > 0.02 && d < 1 ? [(T.x - q[0]) / d, (T.y - q[1]) / d] : [0, 0];
      lwPress(T.x, T.y, k === 'b' ? 0.2 : 0.25, c[0], c[1], 0.8);
      LWN.P[k] = [T.x, T.y];
      LWN.P[k + 1] = 1;
    }
  }
  if (LWN.mv > 0 && (LWN.tk += dt) > 0.05) {
    // steblá sa pružne vracajú, vysoké pomalšie
    const t = LWN.tk;
    LWN.tk = 0;
    LWN.mv -= t;
    for (let i = 0; i < LWN.h.length; i++) {
      const dx = LWN.lx[i] - LWN.bx[i],
        dy = LWN.ly[i] - LWN.by[i];
      if (dx * dx + dy * dy < 1e-4) continue;
      const k = 1 - Math.exp(-t / (1.1 + 7 * LWN.h[i]));
      LWN.bx[i] += dx * k;
      LWN.by[i] += dy * k;
    }
    LWN.up = 1;
  }
  if (LWN.up) {
    LWN.up = 0;
    const D = LWN.d;
    for (let i = 0, j = 0; i < LWN.h.length; i++, j += 4) {
      D[j] = min(255, (LWN.h[i] / LWN.HM) * 255);
      D[j + 1] = 128 + 127 * clamp(LWN.bx[i], -1, 1);
      D[j + 2] = 128 + 127 * clamp(LWN.by[i], -1, 1);
      D[j + 3] = 255 * LWN.c[i];
    }
    LWN.tx.needsUpdate = true;
  }
}
// jama alebo iná diera v tráve
function lwHole(x, y, a, b) {
  LWN.hole.push([x, y, a, b]);
  if (!LWN.h) return;
  lwEach(x, y, max(a, b), (i, d, dx, dy) => {
    if (hypot(dx / a, dy / b) < 1) LWN.h[i] = LWN.K[i] = 0;
  });
  LWN.up = 1;
}
// odrezky trávy vo vzduchu
function lwBits(x, y, z, n, yaw) {
  let o = LWN.bt;
  if (!o) {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([-0.004, 0, 0, 0.004, 0, 0, 0, 0.055, 0.008], 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute([0, 0, 1, 0, 0, 1, 0, 0, 1], 3));
    o = LWN.bt = new THREE.InstancedMesh(g, m12({ color: 0x7fa83a, roughness: 1, side: 2 }, 11), 420);
    o.frustumCulled = false;
    o.L = [];
    o.i = 0;
    o.count = 0;
    W.add(o);
  }
  for (let k = 0; k < n; k++) {
    const a = yaw + PI / 2 + 1.5 * (Math.random() - 0.5) + (Math.random() < 0.35 ? PI : 0),
      v = 0.8 + 1.9 * Math.random();
    o.L[o.i] = {
      p: [x + 0.3 * sin(a), y - 0.3 * cos(a), z + 0.06],
      v: [sin(a) * v, -cos(a) * v, 0.9 + 1.7 * Math.random()],
      r: Math.random() * 9,
      w: 6 + 12 * Math.random(),
      t: 0,
    };
    o.i = (o.i + 1) % 420;
  }
  o.count = o.L.length;
}
const lwM = new THREE.Matrix4(),
  lwE = new THREE.Euler(),
  lwQ = new THREE.Quaternion(),
  lwV = new THREE.Vector3(),
  lwS = new THREE.Vector3();
function lwBitT(dt) {
  const o = LWN.bt;
  if (!o) return;
  for (let i = 0; i < o.L.length; i++) {
    const b = o.L[i];
    b.t += dt;
    if (b.p[2] > LWN.z + 0.05 || b.v[2] > 0) {
      b.v[2] -= 5.5 * dt;
      for (let k = 0; k < 3; k++) {
        b.v[k] *= 1 - 1.6 * dt;
        b.p[k] += b.v[k] * dt;
      }
      b.r += b.w * dt;
    }
    lwM.compose(
      lwV.set(...b.p),
      lwQ.setFromEuler(lwE.set(b.r, b.r * 0.7, b.w)),
      lwS.setScalar(clamp((6 - b.t) / 1.5)),
    );
    o.setMatrixAt(i, lwM);
  }
  o.instanceMatrix.needsUpdate = true;
}
let lwAv = [-99, 0];
const DRK14 = () => G.clk > 1200 || G.clk < 420,
  lwAvg = () => {
    const t = performance.now() / 1000;
    if (t - lwAv[0] > 2) {
      let a = 0,
        n = 0;
      for (let i = 0; i < LWN.h.length; i += 7) if (LWN.K[i]) ((a += LWN.h[i]), n++);
      lwAv = [t, a / n];
    }
    return lwAv[1];
  };
//LAWN-E
