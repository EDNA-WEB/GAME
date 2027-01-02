//CH25A
// ================================================================ kapitola 14 „Run, Edward, Run“: 230…259
const C25 = { sn: 0, tw: 0, on_: 0, rf: 0, buz: 0, pk: -1, nk: -0.5 },
  c25On = () => G.c4 >= 230 && G.c4 <= 259,
  n25 = () => [1, 2, 4].filter((b) => (G.it25 || 0) & b).length,
  sc25 = async (f) => {
    // scéna s prerušením pri odchode do menu
    C4.bz = 1;
    C4.mn = CE.van = 1;
    ceDom();
    let ok = 0;
    await ceS(async () => {
      CE.bx = 0;
      await f();
      ok = 1;
    });
    if (!ok || !c25On()) return 0;
    C4.bz = C4.mn = 0;
    CE.van = 0;
    CE.h = CE.cam = null;
    ga22(null);
    if ($('ceh')) ceUI(null);
    return 1;
  },
  st25 = (n, t) => {
    G.c4 = C25.sn = n;
    if (t) c12Task(t);
    save();
    ui();
  },
  fl25 = (L) => new Promise((r) => film(L, r)),
  cA25 = (a, b, f, s = 0.4) => (xyW(a, b, f, s), null),
  // hrdina v súradniciach sveta, z = posun nad podlahu
  me25 = (x, y, yaw, t, c = 'idle', z = 0) => {
    him6(x, y, yaw, t, c);
    P1.h.z += z;
  },
  // dve ruky na bodoch sveta
  hd25 = (sd, p, F = null, B = null, k = 1, cu = 0.7) => {
    const f = F20(TR.yaw),
      s = sd === 'R' ? 1 : -1,
      r = [-cos(TR.yaw) * s, -sin(TR.yaw) * s];
    grHand(BOY, sd, p, F || [f[0], f[1], 0.3], B || [r[0], r[1], 0.3], k, cu);
  };
// ---- 230: ráno v dome starej panej
const sy25 = (t) => {
    // sedí v posteli a pozerá na paplón vedľa seba
    hG(-1.5, 10.62, PI / 2 - 0.12, t, 'e_sit', 0);
    P1.h.z += 0.08;
  },
  FC25A = [
    {
      d: 6.0,
      on() {
        $('fade').classList.remove('on');
        music('sad');
        title_('Chapter 14', 'Run, Edward, Run');
      },
      run(t) {
        sy25(t);
      },
      cam: (t, u) => wG([0.95, 9.0 + 0.3 * u, UPZ + 1.75 - 0.1 * u], [-1.9, 10.5, UPZ + 0.7], 54 - 4 * u, 0.5),
    },
    {
      d: 9.6,
      say: [
        [0.3, 'kid', 'Good morning. What a night, hm?'],
        [4.0, 'kid', 'I hope you were not too cold.'],
      ],
      run(t) {
        sy25(t + 6);
        TR.yaw += 0.55 * ss(0, 1, t);
      },
      cam: (t, u) => wG([-0.15, 9.35, UPZ + 1.2], [-1.55, 10.62, UPZ + 0.95], 40 - 4 * u, 0.25),
    },
    {
      d: 9.4,
      say: [
        [0.8, 'kid', 'Cold. Because... a cold body. Ha ha ha!'],
        [6.0, 'kid', 'It was better in my head.'],
      ],
      run(t) {
        sy25(t + 15);
        C25.sm = ss(0.6, 1.4, t) * (1 - ss(4.6, 5.6, t));
        P1.h.z += 0.008 * C25.sm * sin(t * 26);
      },
      cam: (t, u) => wG([-0.35, 10.1, UPZ + 1.12], [-1.55, 10.62, UPZ + 1.02], 32 - 3 * u, 0.2),
    },
    {
      // len paplón a ticho
      d: 3.2,
      on: () => (C25.sm = 0),
      run(t) {
        sy25(t + 24);
        BOY.g.visible = false;
      },
      cam: (t, u) => wG([-0.55, 9.0, UPZ + 1.3], [-1.95, 9.95, UPZ + 0.62], 44 - 5 * u, 0.2),
    },
    {
      d: 9.8,
      say: [
        [0.5, 'kid', 'My face is on every television.'],
        [4.4, 'kid', 'So. New face. New clothes. Nobody will know me.'],
      ],
      run(t) {
        hG(-0.35, 10.2, PI / 2 + 0.3, t, 'idle');
      },
      cam: (t, u) => wG([1.1 - 0.15 * u, 10.9, UPZ + 1.35], [-0.35, 10.2, UPZ + 1.15], 40 - 4 * u, 0.25),
    },
  ],
  IT25 = {
    1: [-0.3, 11.75, 1.0], // ďalekohľad pri okne (dz nad podlahou)
    2: [-3.5, -1.35, 1.2], // chladnička v kuchyni
    4: [0.75, 8.75, 0.3], // batoh pri televízore
  },
  p25 = (b) => {
    const q = IT25[b];
    return [GX4 + q[0], q[1], (b === 2 ? 0 : UPZ) + q[2]];
  },
  // zelená škvrna na deke: kópia kúska deky s vlastnou textúrou
  stn25 = (k) => {
    let o = C25.stn;
    if (!o && k > 0 && C1.m.C) {
      const T_ = cTx(256, 256, (x) => {
          x.clearRect(0, 0, 256, 256);
          // nepravidelný fľak: tmavší stred, mokrý okraj
          const d = x.createImageData(256, 256);
          for (let j = 0; j < 256; j++)
            for (let i = 0; i < 256; i++) {
              const X = i - 128,
                Y = j - 128,
                a = Math.atan2(Y, X),
                R = 74 + 13 * sin(a * 3 + 1) + 9 * sin(a * 5 + 2.3) + 5 * sin(a * 9) + 3 * sin(a * 17 + 1),
                q = hypot(X, Y) / R,
                n = 0.5 + 0.25 * sin(i * 0.11 + 2 * sin(j * 0.07)) + 0.25 * sin(j * 0.13 + 2 * sin(i * 0.05 + 1)),
                e = ss(0.8, 0.97, q) * (1 - ss(0.97, 1.05, q)),
                k = (1 - ss(0.94, 1.1, q)) * (0.62 + 0.22 * n + 0.1 * (1 - q)) + 0.14 * e,
                o = (j * 256 + i) * 4,
                m = 1 - 0.45 * e - 0.2 * n * (1 - q);
              d.data[o] = 66 * m;
              d.data[o + 1] = 104 * m;
              d.data[o + 2] = 30 * m;
              d.data[o + 3] = 255 * clamp(k);
            }
          x.putImageData(d, 0, 0);
        }),
        g0 = C1.m.C.geometry,
        p = g0.attributes.position,
        ix = g0.index.array,
        A = [],
        U = [],
        c = [GX4 - 1.95, 9.95],
        R = 0.34;
      for (let i = 0; i < ix.length; i += 3) {
        const v = [ix[i], ix[i + 1], ix[i + 2]];
        if (!v.every((j) => abs(p.getX(j) - c[0]) < 0.62 && abs(p.getY(j) - c[1]) < 0.62 && p.getZ(j) > UPZ + 0.42 && p.getZ(j) < UPZ + 1.1)) continue;
        for (const j of v) {
          A.push(p.getX(j), p.getY(j), p.getZ(j) + 0.004);
          U.push(0.5 + (p.getX(j) - c[0]) / (2 * R), 0.5 + (p.getY(j) - c[1]) / (2 * R));
        }
      }
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(A, 3));
      g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
      g.computeVertexNormals();
      const m = new THREE.MeshStandardMaterial({ map: T_, transparent: true, depthWrite: false, roughness: 0.45, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, envMap: envs[17], envMapIntensity: 0.9 });
      m.envRef = EVN[17];
      m.sunRef = C1.sun;
      o = C25.stn = new THREE.Mesh(g, m);
      o.renderOrder = 3;
      o.n_ = A.length;
      C1.g.add(o);
    }
    if (!o) return;
    o.visible = k > 0.01;
    o.material.opacity = clamp(k);
  },
  // muchy nad paplónom
  fly25 = (on, dt) => {
    let g = C25.fly;
    if (!g) {
      if (!on) return;
      g = C25.fly = new THREE.Group();
      const b = new THREE.SphereGeometry(0.0042, 8, 6).scale(1, 1.7, 0.9),
        w = new THREE.CircleGeometry(0.0042, 10).scale(1, 0.62, 1),
        mb = new THREE.MeshStandardMaterial({ color: 0x0c0d0e, roughness: 0.3, envMap: envs[17] }),
        mw = new THREE.MeshBasicMaterial({ color: 0x9aa2a8, transparent: true, opacity: 0.22, side: 2, depthWrite: false });
      for (let i = 0; i < 16; i++) {
        const q = new THREE.Group();
        q.add(new THREE.Mesh(b, mb));
        for (const s of [1, -1]) {
          const o = new THREE.Mesh(w, mw);
          o.position.set(s * 0.006, 0.001, 0.003);
          q.add(o);
        }
        q.a = [rn(3) + 3, rn(0.5) + 1.3, rn(0.18) + 0.3, rn(3), rn(0.1) + 0.24, rn(0.6) + 1.9];
        g.add(q);
      }
      C1.g.add(g);
    }
    g.visible = !!on;
    if (!on) return;
    const t = (C25.ft = (C25.ft || 0) + dt);
    g.children.forEach((q, i) => {
      const [a, w, r, f, h, v] = q.a,
        u = a + t * w * (i % 2 ? 1 : -1) * 1.9,
        x = r * cos(u) * (1 + 0.35 * sin(t * v + f)),
        y = r * 0.9 * sin(u) * (1 + 0.35 * cos(t * v * 1.3 + a)),
        z = h + 0.09 * sin(t * 2.3 * v + a) + 0.03 * sin(t * 9 + f);
      q.position.set(GX4 - 1.95 + x, 9.95 + y, UPZ + 0.72 + z);
      q.rotation.set(0.3 * sin(t * 7 + i), 0, u + (i % 2 ? 0 : PI));
      const k = sin(t * 190 + i) * 1.1;
      q.children[1].rotation.y = k;
      q.children[2].rotation.y = -k;
    });
    if ((C25.fz = (C25.fz || 0) - dt) < 0) {
      C25.fz = 0.32;
      const d = hypot(TR.x - GX4 + 1.95, TR.y - 9.95),
        k = G.st === 'film' ? 1 : clamp(1.4 - d / 3);
      if (k > 0.05) snd.tone(172 + 26 * Math.random(), 0, 0.36, 0.011 * k, 'sawtooth', 168 + 34 * Math.random());
    }
  },
  FC25B = [
    {
      d: 4.6,
      say: [[2.5, 'kid', 'Flies.']],
      on() {
        $('fade').classList.remove('on');
        C25.fk = 0;
      },
      run(t) {
        hG(0.35, 9.3, -PI / 2 - 0.27, t, 'idle');
        C25.fk = ss(0.4, 2.2, t);
      },
      cam: (t, u) => wG([-0.6, 9.1, UPZ + 1.45 - 0.1 * u], [-1.95, 9.95, UPZ + 0.72], 46 - 8 * u, 0.3),
    },
    {
      d: 6.6,
      say: [[1.2, 'kid', 'And that stain was not green yesterday.']],
      run(t) {
        hG(0.35, 9.3, -PI / 2 - 0.27, t + 4, 'idle');
      },
      cam: (t, u) => wG([-1.4 - 0.1 * u, 10.75, UPZ + 1.25], [-1.95, 9.95, UPZ + 0.62], 34 - 3 * u, 0.2),
    },
    {
      d: 6.4,
      say: [[0.6, 'kid', 'Time to move out. Thank you for the bed, madam.']],
      run(t) {
        hG(0.35, 9.3, -PI / 2 - 0.27, t + 11, 'idle');
      },
      cam: (t, u) => wG([-0.75, 9.6, UPZ + 1.3], [0.35, 9.3, UPZ + 1.15], 40 - 4 * u, 0.2),
    },
  ];
async function c25Hou() {
  if (C25.tw) return;
  C25.tw = C10.q = 1;
  dk21();
  try {
    await loadC1();
    await c4Clp();
    if (!clips.e_sit) await loadPack('cec', 219932, []);
    if (WT.on) townOff();
    $('fade').classList.add('on');
    await kstLd();
  } catch (e) {
    console.warn('c25 dom', e);
  }
  C25.tw = C10.q = 0;
  if (!c25On() || /^(menu|intro|title)$/.test(G.st)) return void (C4.bz = 0);
  XT.win = C1.tdo = C1.td = G.tck = 1;
  if (!G.dressed) dress(true);
  for (let i = 0; i < 5; i++) pe23(i, 1);
  C25.sn = G.c4;
  c4Clk(505);
  if (cam.far > 400) ((cam.far = 110), cam.updateProjectionMatrix());
  C1.stay = 1;
  c1Put(GX4 - 0.4, 10.1, PI / 2);
  await wtl(250);
  if (G.c4 === 230 && !(G.it25 & 8)) {
    C4.bz = 1;
    bed23();
    await fl25(FC25A);
    if (!c25On()) return;
    G.it25 = (G.it25 || 0) | 8;
  }
  C25.sm = 0;
  C4.bz = 0;
  wk20(G.c4 === 231 ? GX4 + 0.9 : GX4 - 0.1, G.c4 === 231 ? 9.3 : 10.0, 0);
  $('fade').classList.remove('on');
  music('sad');
  save();
  G.c4 === 230 ? c12Task(`Take your things. ${n25()} of 3`) : c12Task('Leave the house through the terrace.');
}
function c25Tak(b) {
  if (b === 4 && n25() < 2) return kid('The backpack goes last. First the food and the binoculars.');
  G.it25 |= b;
  b === 2 ? snd.latch() : snd.cloth(0.8);
  kid({ 1: 'The binoculars. I like to watch.', 2: 'Water. Cheese. And her cookies. She does not need them.', 4: 'Packed. Everything I own. It is not heavy.' }[b]);
  if (b === 2) snd.noise(0.25, 1600, 0.3, 1.1);
  if (n25() < 3) {
    c12Task(`Take your things. ${n25()} of 3`);
    return save();
  }
  C4.bz = 1;
  void (async () => {
    await wtl(3200);
    if (!c25On() || G.st !== 'walk') return void (C4.bz = 0);
    dk21();
    await wtl(400);
    await fl25(FC25B);
    if (!c25On()) return;
    C4.bz = 0;
    st25(231, 'Leave the house through the terrace.');
    wk20(GX4 + 0.5, 9.2, 0);
  })();
}
// predklon okolo bokov: trup ide dopredu, stehná ostávajú zvislé (lezenie po štyroch)
const ptA = new THREE.Quaternion(),
  ptB = new THREE.Quaternion(),
  ptC = new THREE.Quaternion(),
  ptc25 = (a) => {
    rdA.set(-cos(TR.yaw), -sin(TR.yaw), 0);
    rdQ.setFromAxisAngle(rdA, a * C25.pk);
    ptA.fromArray(P1.q, 0);
    // stehno' = (R·q)⁻¹ · q · stehno
    ptB.copy(rdQ).multiply(ptA).invert().multiply(ptA);
    const ph = C25.vw && !C25.vw.hd ? (C25.vw.ph || 0) * PI : null;
    for (const k of ['thigh.L', 'thigh.R']) {
      const i = BI[k] * 4;
      qa.fromArray(P1.q, i).premultiply(ptB);
      // kolená sa striedajú
      if (ph !== null) qa.multiply(ptC.setFromAxisAngle(Xh, 0.2 * sin(ph + (k === 'thigh.R' ? 0 : PI))));
      qa.toArray(P1.q, i);
    }
    ptA.premultiply(rdQ).toArray(P1.q, 0);
    for (const k of ['neck02', 'head']) qa.fromArray(P1.q, BI[k] * 4).multiply(ptC.setFromAxisAngle(Xh, C25.nk)).toArray(P1.q, BI[k] * 4);
  };
