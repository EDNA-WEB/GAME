// Laboratórium: skúmavky s výluhom z červenej kapusty (mení farbu podľa kyslosti) a raketa zo sódy a octu.
import * as THREE from './three.module.min.js';
const { sin, cos, PI, min, max, exp } = Math,
  clamp = (x, a = 0, b = 1) => min(b, max(a, x)),
  lerp = (a, b, t) => a + (b - a) * t;
const ING = [
  ['ocot', 'Vinegar', 2.6, '#e8e2c8'],
  ['citron', 'Lemon juice', 2.2, '#f0d94a'],
  ['voda', 'Water', 7, '#cfe3ee'],
  ['mydlo', 'Soapy water', 9.2, '#d8e4d2'],
  ['soda', 'Baking soda', 8.4, '#f4f4f2'],
  ['prasok', 'Washing powder', 11.4, '#dfe8f4'],
];
const PH = [
  [2, 0xd6233f],
  [3.5, 0xd84a86],
  [6, 0x9a4fa8],
  [7, 0x6a47b0],
  [8, 0x3f62c4],
  [9, 0x2f8fb8],
  [10, 0x2fa07a],
  [11, 0x7fb03a],
  [12, 0xd9c22f],
].map(([p, c]) => [p, new THREE.Color(c)]);
const phc = (p, o) => {
  for (let i = 1; i < PH.length; i++)
    if (p <= PH[i][0]) return o.copy(PH[i - 1][1]).lerp(PH[i][1], clamp((p - PH[i - 1][0]) / (PH[i][0] - PH[i - 1][0])));
  return o.copy(PH[PH.length - 1][1]);
};
export function createLab({ env, tile, noise, tone, say, low }) {
  const S = new THREE.Scene(),
    cam = new THREE.PerspectiveCamera(32, 1, 0.02, 12);
  S.background = new THREE.Color(0x14181a);
  S.environment = env;
  S.environmentIntensity = 1.5;
  const L = new THREE.DirectionalLight(new THREE.Color(1, 0.96, 0.88), 3.4);
  L.position.set(-0.5, 1.3, 0.8);
  L.castShadow = true;
  L.shadow.mapSize.set(1024, 1024);
  Object.assign(L.shadow.camera, { left: -0.7, right: 0.7, top: 0.7, bottom: -0.7, near: 0.2, far: 3 });
  L.shadow.radius = 5;
  L.shadow.bias = -0.0006;
  S.add(L);
  const M = (c, r = 0.5, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, ...o }),
    add = (g, m, x = 0, y = 0, z = 0, p = S) => {
      const o = new THREE.Mesh(g, m);
      o.position.set(x, y, z);
      o.castShadow = o.receiveShadow = true;
      p.add(o);
      return o;
    };
  const wt = tile && tile.clone();
  if (wt) {
    wt.repeat.set(4, 2);
    wt.needsUpdate = true;
  }
  add(
    new THREE.PlaneGeometry(2.6, 1.2),
    new THREE.MeshStandardMaterial({ map: wt || null, roughness: 0.22, color: 0xdfe4e2 }),
    0,
    0.5,
    -0.34,
  );
  const top = add(new THREE.BoxGeometry(2.6, 0.05, 0.9), M(0x43474a, 0.28), 0, -0.025, 0.08);
  top.castShadow = false;
  const glass = low
    ? new THREE.MeshStandardMaterial({
        color: 0xffffff,
        transparent: true,
        opacity: 0.22,
        roughness: 0.03,
        side: 2,
        depthWrite: false,
        envMapIntensity: 2,
      })
    : new THREE.MeshPhysicalMaterial({
        color: 0xffffff,
        transmission: 1,
        thickness: 0.004,
        ior: 1.47,
        roughness: 0.02,
        envMapIntensity: 1.6,
        specularIntensity: 1,
        side: 2,
      });
  const lathe = (p, n = 40) =>
    new THREE.LatheGeometry(
      p.map((q) => new THREE.Vector2(...q)),
      n,
    );
  // drevený stojan
  const wood = M(0xb98a55, 0.6),
    rk = new THREE.Group();
  S.add(rk);
  const X = (i) => (i - 2.5) * 0.072,
    RT = 0.0125,
    HT = 0.165;
  add(new THREE.BoxGeometry(0.5, 0.014, 0.075), wood, 0, 0.007, 0, rk);
  {
    const sh = new THREE.Shape();
    sh.moveTo(-0.25, -0.0375);
    sh.lineTo(0.25, -0.0375);
    sh.lineTo(0.25, 0.0375);
    sh.lineTo(-0.25, 0.0375);
    for (let i = 0; i < 6; i++) {
      const h = new THREE.Path();
      h.absarc(X(i), 0, 0.0142, 0, 2 * PI, true);
      sh.holes.push(h);
    }
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.012, bevelEnabled: false, curveSegments: 24 });
    g.rotateX(-PI / 2);
    add(g, wood, 0, 0.098, 0, rk);
  }
  for (const s of [-1, 1]) add(new THREE.BoxGeometry(0.014, 0.125, 0.075), wood, s * 0.243, 0.0625, 0, rk);
  const prof = [],
    N = 12;
  for (let i = 0; i <= N; i++) {
    const a = ((i / N) * PI) / 2;
    prof.push([RT * sin(a), RT - RT * cos(a)]);
  }
  prof.push([RT, HT], [RT + 0.003, HT], [RT + 0.0032, HT + 0.002], [RT - 0.001, HT + 0.002]);
  const tg = lathe(prof);
  const tubes = [0, 1, 2, 3, 4, 5].map((i) => {
    const g = new THREE.Group();
    g.position.set(X(i), 0.016, 0);
    S.add(g);
    const o = new THREE.Mesh(tg, glass);
    o.castShadow = false;
    o.renderOrder = 3;
    g.add(o);
    const q = new THREE.Mesh(
      new THREE.BufferGeometry(),
      new THREE.MeshPhysicalMaterial({ color: 0x6a47b0, roughness: 0.05, emissive: 0x6a47b0, emissiveIntensity: 0.22, clearcoat: 1 }),
    );
    q.castShadow = true;
    g.add(q);
    const f = new THREE.Mesh(new THREE.CylinderGeometry(RT * 0.9, RT * 0.9, 1, 24), M(0xf4eff4, 0.95));
    f.visible = false;
    g.add(f);
    const hit = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.22, 0.09), new THREE.MeshBasicMaterial({ visible: false }));
    hit.position.y = 0.09;
    hit.userData.i = i;
    g.add(hit);
    return { g, q, f, hit, v: 1, tv: 1, ph: 7, tp: 7, k: 0, foam: 0, L: -1, has: {} };
  });
  const liquid = (t, h) => {
    if (Math.abs(t.L - h) < 4e-4) return;
    t.L = h;
    const r = RT * 0.87,
      p = [];
    for (let i = 0; i <= 10; i++) {
      const a = ((i / 10) * PI) / 2;
      p.push([r * sin(a), 0.0016 + r - r * cos(a)]);
    }
    p.push([r, h], [r * 0.97, h - 0.0006], [r * 0.75, h - 0.0016], [0, h - 0.002]);
    t.q.geometry.dispose();
    t.q.geometry = lathe(p, 28);
  };
  // fľaštičky s prísadami
  const lab = (t, c) => {
    const k = document.createElement('canvas');
    k.width = 256;
    k.height = 160;
    const x = k.getContext('2d');
    x.fillStyle = '#f3ecda';
    x.fillRect(0, 0, 256, 160);
    x.fillStyle = c;
    x.fillRect(0, 0, 256, 30);
    x.fillRect(0, 138, 256, 22);
    x.fillStyle = '#23282b';
    x.textAlign = 'center';
    x.font = '800 40px sans-serif';
    const w = t.split(' ');
    w.forEach((s, i) => x.fillText(s, 128, (w.length > 1 ? 74 : 98) + i * 46, 236));
    const q = new THREE.CanvasTexture(k);
    q.colorSpace = THREE.SRGBColorSpace;
    q.anisotropy = 8;
    return q;
  };
  const bot = ING.map(([id, n, ph, c], i) => {
    const x = (i - 2.5) * 0.125,
      z = -0.19,
      g = new THREE.Group();
    g.position.set(x, 0, z);
    S.add(g);
    add(
      lathe([
        [0, 0],
        [0.034, 0],
        [0.037, 0.004],
        [0.037, 0.095],
        [0.03, 0.112],
        [0.014, 0.122],
        [0.014, 0.14],
        [0, 0.14],
      ]),
      new THREE.MeshStandardMaterial({ color: c, roughness: 0.18, transparent: true, opacity: 0.93 }),
      0,
      0,
      0,
      g,
    );
    add(
      new THREE.CylinderGeometry(0.0165, 0.0165, 0.022, 28),
      M(['#b33a2a', '#d9a62a', '#3a6fa8', '#4f8f6a', '#e6e6e2', '#6a4f9a'][i], 0.5),
      0,
      0.15,
      0,
      g,
    );
    const l = new THREE.Mesh(
      new THREE.CylinderGeometry(0.0376, 0.0376, 0.055, 32, 1, true, -1.05, 2.1),
      new THREE.MeshStandardMaterial({
        map: lab(n, ['#c3462f', '#e0b23a', '#2f6d98', '#4f8f6a', '#8b8f92', '#6a4f9a'][i]),
        roughness: 0.7,
      }),
    );
    l.position.y = 0.052;
    g.add(l);
    const h = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.18, 0.09), new THREE.MeshBasicMaterial({ visible: false }));
    h.position.y = 0.08;
    h.userData.b = i;
    g.add(h);
    return { g, h, id, n, ph, c };
  });
  // kvapkadlo
  const dr = new THREE.Group();
  S.add(dr);
  const dg = new THREE.Mesh(
    lathe(
      [
        [0.0012, 0],
        [0.0022, 0.02],
        [0.0045, 0.035],
        [0.0045, 0.1],
      ],
      20,
    ),
    glass,
  );
  dr.add(dg);
  add(
    lathe(
      [
        [0.0055, 0.098],
        [0.0075, 0.108],
        [0.0078, 0.13],
        [0.005, 0.142],
        [0, 0.144],
      ],
      20,
    ),
    M(0xb33a2a, 0.6),
    0,
    0,
    0,
    dr,
  );
  const dl = add(new THREE.CylinderGeometry(0.0036, 0.0036, 0.05, 14), M(0xffffff, 0.1), 0, 0.06, 0, dr);
  dr.visible = false;
  const drop = add(new THREE.SphereGeometry(0.0042, 14, 10), M(0xffffff, 0.05));
  drop.visible = false;
  // malá raketa na sódu a ocot
  const ro = new THREE.Group();
  ro.position.set(0.4, 0, 0.06);
  S.add(ro);
  add(
    lathe([
      [0, 0.01],
      [0.024, 0.01],
      [0.025, 0.014],
      [0.025, 0.125],
      [0, 0.125],
    ]),
    M(0xf0ede4, 0.35),
    0,
    0,
    0,
    ro,
  );
  add(
    lathe([
      [0.0255, 0.125],
      [0.021, 0.15],
      [0.01, 0.176],
      [0, 0.186],
    ]),
    M(0xc3462f, 0.35),
    0,
    0,
    0,
    ro,
  );
  add(new THREE.CylinderGeometry(0.0256, 0.0256, 0.018, 36), M(0x2f6d78, 0.4), 0, 0.09, 0, ro);
  for (let i = 0; i < 3; i++) {
    const s = new THREE.Shape();
    s.moveTo(0.024, 0.065);
    s.lineTo(0.06, 0.012);
    s.lineTo(0.058, 0.0);
    s.lineTo(0.024, 0.018);
    const f = add(new THREE.ExtrudeGeometry(s, { depth: 0.003, bevelEnabled: false }), M(0xc3462f, 0.4), 0, 0, 0, ro);
    f.rotation.y = (i * 2 * PI) / 3 + 0.5;
  }
  const pad = add(new THREE.CylinderGeometry(0.085, 0.088, 0.006, 48), M(0x8d9296, 0.3, { metalness: 0.7 }), 0.4, 0.003, 0.06);
  const NB = 220,
    bp = new Float32Array(NB * 3),
    bs = [],
    bg = new THREE.BufferGeometry();
  bg.setAttribute('position', new THREE.BufferAttribute(bp, 3));
  const pc = document.createElement('canvas');
  pc.width = pc.height = 64;
  {
    const x = pc.getContext('2d'),
      g = x.createRadialGradient(26, 24, 2, 32, 32, 30);
    g.addColorStop(0, 'rgba(255,255,255,1)');
    g.addColorStop(0.55, 'rgba(240,244,248,.65)');
    g.addColorStop(1, 'rgba(240,244,248,0)');
    x.fillStyle = g;
    x.fillRect(0, 0, 64, 64);
  }
  const bub = new THREE.Points(
    bg,
    new THREE.PointsMaterial({ map: new THREE.CanvasTexture(pc), size: 0.0075, transparent: true, depthWrite: false }),
  );
  bub.frustumCulled = false;
  S.add(bub);
  for (let i = 0; i < NB; i++) {
    bs.push(null);
    bp[i * 3 + 1] = -9;
  }
  const emit = (x, y, z, vx, vy, vz, l) => {
    const i = (emit.i = ((emit.i || 0) + 1) % NB);
    bs[i] = [x, y, z, vx, vy, vz, l];
  };
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.0225, 0.0016, 8, 40), new THREE.MeshBasicMaterial({ color: 0xffd9a0 }));
  ring.rotation.x = PI / 2;
  S.add(ring);
  let sel = 0,
    act = null,
    rk_ = null,
    T = 0,
    rain = false,
    flew = false,
    lock = false,
    U = null;
  const ray = new THREE.Raycaster(),
    c0 = new THREE.Color(),
    looks = [0, 0];
  const reset = (d) => {
    d = d || {};
    rain = !!d.rain;
    flew = !!d.flew;
    tubes.forEach((t) => {
      t.v = t.tv = 1;
      t.ph = t.tp = 7;
      t.n = 1;
      t.has = {};
      t.foam = 0;
      t.L = -1;
    });
    sel = 0;
    act = null;
    rk_ = null;
    ro.position.set(0.4, 0, 0.06);
    ro.rotation.set(0, 0, 0);
    ro.visible = true;
  };
  const pour = (i) => {
    if (act || rk_) return;
    const b = bot[i],
      t = tubes[sel];
    if (t.tv > 2.4) {
      say("This test tube is full. I'll pick another one.");
      sel = (sel + 1) % 6;
      upd();
      return;
    }
    act = { b, i, t, k: 0, d: 0 };
    dr.visible = true;
    dl.material.color.set(b.c);
    drop.material.color.set(b.c);
  };
  const goal = () => {
    const s = new Set(
      tubes.map((t) =>
        t.tp < 3.6
          ? 'r'
          : t.tp < 7.4 && t.tp > 6
            ? 'v'
            : t.tp < 9 && t.tp > 7.6
              ? 'b'
              : t.tp >= 9 && t.tp < 10.4
                ? 'g'
                : t.tp >= 10.4
                  ? 'y'
                  : '',
      ),
    );
    s.delete('');
    return s.size;
  };
  function upd() {
    if (!U) return;
    U.g.textContent = rain ? 'The rainbow is ready!' : 'Make a rainbow: ' + goal() + ' of 5 colours';
    U.f.disabled = lock;
    U.f.textContent = lock ? 'Rocket: needs vinegar and baking soda' : 'Launch the rocket';
  }
  function start() {
    if (rk_ || lock) return;
    rk_ = { t: 0 };
    noise(2.4, 3200, 0.12, 0.8, 0, 0.5);
  }
  reset();
  return {
    scene: S,
    cam,
    reset,
    lockFizz() {
      lock = true;
      upd();
    },
    done: () => ({ rain, flew }),
    get rain() {
      return rain;
    },
    state: () => tubes.map((t) => +t.tp.toFixed(1)),
    pour,
    select: (i) => {
      sel = i;
    },
    start,
    ui(el, close) {
      lock = false;
      el.innerHTML =
        '<div class="lt"><b></b><span>Pick a test tube, then an ingredient. Red cabbage juice changes colour.</span></div><div class="lb"></div><div class="lc"><button class="r"></button><button class="v">Empty the tube</button><button class="x">Done</button></div>';
      const lb = el.querySelector('.lb');
      ING.forEach(([id, n, , c], i) => {
        const b = document.createElement('button');
        b.innerHTML = `<i style="background:${c}"></i>${n}`;
        b.onclick = () => pour(i);
        lb.append(b);
      });
      U = { g: el.querySelector('b'), f: el.querySelector('.r') };
      U.f.onclick = start;
      el.querySelector('.v').onclick = () => {
        const t = tubes[sel];
        if (act) return;
        t.tv = 1;
        t.tp = 7;
        t.n = 1;
        t.has = {};
        noise(0.5, 1200, 0.1, 0.8, 0, 0.2);
        upd();
      };
      el.querySelector('.x').onclick = close;
      upd();
    },
    tap(nx, ny) {
      ray.setFromCamera(new THREE.Vector2(nx, ny), cam);
      const h = ray.intersectObjects([...tubes.map((t) => t.hit), ...bot.map((b) => b.h)], false)[0];
      if (!h) return;
      const u = h.object.userData;
      if (u.i !== undefined) {
        sel = u.i;
        noise(0.04, 3800, 0.1, 3, 0, 0.1);
      } else pour(u.b);
    },
    look(dx, dy) {
      looks[0] = clamp(looks[0] + dx * 0.0006, -0.12, 0.12);
      looks[1] = clamp(looks[1] + dy * 0.0004, -0.05, 0.1);
    },
    update(dt, asp) {
      T += dt;
      const w = asp < 1,
        f = w ? (1.35 / Math.pow(asp, 0.55)) * 0.82 : 1.05,
        a = looks[0] * 3 + 0.03 * sin(T * 0.3);
      cam.aspect = asp;
      cam.fov = w ? 38 : 27;
      cam.position.set(sin(a) * f + (rk_ && rk_.t > 2.2 ? 0.05 : 0), 0.36 + looks[1] * 2 + (rk_ && rk_.t > 2.4 ? 0.1 : 0), cos(a) * f);
      cam.lookAt(w ? 0 : 0.06, (w ? 0.05 : 0.045) + (rk_ && rk_.t > 2.5 ? min(0.25, (rk_.t - 2.5) * 0.4) : 0), -0.02);
      cam.updateProjectionMatrix();
      cam.updateMatrixWorld();
      ring.position.set(X(sel), 0.1118, 0);
      if (act) {
        act.k += dt;
        const k = act.k,
          t = act.t,
          x = t.g.position.x,
          bx = act.b.g.position.x,
          e = clamp(k / 0.55),
          s = e * e * (3 - 2 * e);
        dr.position.set(lerp(bx, x, s), lerp(0.2, 0.205, s) + 0.06 * sin(PI * s), lerp(-0.19, 0, s));
        dl.scale.y = clamp(1.35 - k * 0.55, 0.02, 1);
        if (k > 0.6 && k < 1.7) {
          const u = (k - 0.6) / 0.28,
            q = u % 1;
          drop.visible = true;
          drop.position.set(x, 0.205 - 0.13 * q * q, 0);
          if ((u | 0) !== act.d) {
            act.d = u | 0;
            tone(900 + 200 * Math.random(), 0, 0.05, 0.035, 'sine', 500);
            for (let i = 0; i < 4; i++)
              emit(
                x + (Math.random() - 0.5) * 0.012,
                0.02 + 0.05 * Math.random(),
                (Math.random() - 0.5) * 0.012,
                0,
                0.03 + 0.03 * Math.random(),
                0,
                0.7,
              );
          }
        } else drop.visible = false;
        if (k > 0.75 && !act.done) {
          act.done = 1;
          const id = act.b.id,
            V = t.n;
          t.n += 0.5;
          t.tp = V === 1 ? act.b.ph : (t.tp * V + act.b.ph * 0.8) / (V + 0.8);
          t.tv = min(2.6, t.tv + 0.38);
          t.has[id] = 1;
          if (t.has.soda && (t.has.ocot || t.has.citron)) {
            t.foam = 1;
            t.has.soda = 0;
            noise(1.6, 4200, 0.14, 0.7, 0, 0.1);
            if (!act.fz) say('It fizzes! Baking soda and acid make carbon dioxide.');
          }
        }
        if (k > 1.9) {
          act = null;
          dr.visible = false;
          if (goal() >= 5 && !rain) {
            rain = true;
            [784, 988, 1175, 1568].forEach((f, i) => tone(f, i * 0.11, 0.22, 0.06));
            say('The whole rainbow! Every colour is a different acidity.');
          }
          upd();
        }
      }
      for (const t of tubes) {
        t.v = lerp(t.v, t.tv, 1 - exp(-dt * 2.6));
        t.ph = lerp(t.ph, t.tp, 1 - exp(-dt * 1.7));
        liquid(t, 0.04 * t.v);
        phc(t.ph, c0);
        t.q.material.color.copy(c0);
        t.q.material.emissive.copy(c0);
        if (t.foam > 0) {
          t.foam -= dt * 0.28;
          const h = 0.055 * sin(PI * clamp(1 - t.foam) ** 0.5) + 0.001;
          t.f.visible = true;
          t.f.scale.y = h;
          t.f.position.y = 0.04 * t.v + h / 2 - 0.002;
          t.f.material.color.copy(c0).lerp(new THREE.Color(1, 1, 1), 0.72);
          for (let i = 0; i < 2; i++)
            emit(
              t.g.position.x + (Math.random() - 0.5) * 0.018,
              0.02 + Math.random() * 0.04 * t.v,
              (Math.random() - 0.5) * 0.018,
              0,
              0.05 + 0.06 * Math.random(),
              0,
              0.5,
            );
        } else t.f.visible = false;
      }
      if (rk_) {
        rk_.t += dt;
        const t = rk_.t;
        if (t < 2.5) {
          ro.position.x = 0.4 + 0.0012 * sin(t * 70) * clamp(t - 0.8);
          if (Math.random() < t * 0.5)
            emit(
              0.4 + (Math.random() - 0.5) * 0.05,
              0.012,
              0.06 + (Math.random() - 0.5) * 0.05,
              (Math.random() - 0.5) * 0.08,
              0.02,
              (Math.random() - 0.5) * 0.08,
              0.8,
            );
        } else {
          if (!rk_.b) {
            rk_.b = 1;
            noise(0.35, 260, 0.9, 0.7, 0, 0.02);
            noise(0.5, 1800, 0.4, 0.6, 0, 0.04);
            for (let i = 0; i < 110; i++) {
              const a = Math.random() * 6.28,
                v = 0.15 + 0.5 * Math.random();
              emit(0.4, 0.012, 0.06, cos(a) * v, 0.05 + 0.35 * Math.random(), sin(a) * v, 1.1);
            }
          }
          const u = t - 2.5;
          ro.position.y = max(0, 2.6 * u - 1.1 * u * u);
          ro.rotation.z = -0.1 * u;
          if (u > 0.15 && !rk_.s) {
            rk_.s = 1;
            say('It flies! The gas pushed it up!');
            flew = true;
          }
          if (u > 2.6) {
            rk_ = null;
            ro.position.set(0.4, 0, 0.06);
            ro.rotation.set(0, 0, 0);
          }
        }
      }
      for (let i = 0; i < NB; i++) {
        const b = bs[i];
        if (!b) continue;
        b[6] -= dt;
        b[4] -= dt * (Math.abs(b[3]) + Math.abs(b[5]) > 0.01 ? 0.9 : 0);
        b[0] += b[3] * dt;
        b[1] = max(0.004, b[1] + b[4] * dt);
        b[2] += b[5] * dt;
        bp[i * 3] = b[0];
        bp[i * 3 + 1] = b[6] > 0 ? b[1] : -9;
        bp[i * 3 + 2] = b[2];
        if (b[6] <= 0) bs[i] = null;
      }
      bg.attributes.position.needsUpdate = true;
    },
  };
}
