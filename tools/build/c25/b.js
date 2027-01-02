// ---- 232: ulica, dievča na bicykli; 233: rebrík; 234: strecha
const BK25 = [-66.9, -172], // chodník, kde stretne dievča
  GT25 = [177, -199.5], // brána školy
  LD25 = [SX + 27.8, -9.9], // rebrík na juhovýchodnom rohu
  RZ25 = 7.25,
  VT25 = [SX + 11, 1.6],
  RF25 = [
    // prekážky na streche
    [SX + 10.1, 1.0, SX + 11.9, 2.9, 1.3],
    [SX + 18.6, -3.1, SX + 21.0, -1.3, 1.2],
    [SX + 1.6, 3.6, SX + 4.0, 5.4, 1.2],
    [SX - 6.4, -4.4, SX - 3.6, -1.6, 0.6],
    [SX - 20, 1.2, SX - 17.2, 4, 0.6],
  ],
  rf25 = (p, r) => {
    // okraj strechy a prekážky
    p.x = clamp(p.x, SX - 29.2 + r, SX + 29.2 - r);
    p.y = clamp(p.y, -9.05 + r, 8.6 - r);
    if (G.rf > 20) return;
    for (const [a, b, c, d] of RF25) {
      if (p.x < a - r || p.x > c + r || p.y < b - r || p.y > d + r) continue;
      const E = [p.x - a + r, c + r - p.x, p.y - b + r, d + r - p.y],
        m = min(...E),
        k = E.indexOf(m);
      k === 0 ? (p.x = a - r) : k === 1 ? (p.x = c + r) : k === 2 ? (p.y = b - r) : (p.y = d + r);
    }
  },
  // dievča
  gi25 = () => {
    if (C25.gi) return C25.gi;
    const C = BU.mkP('g1', 0xd6a13a, 0x8a5a2c);
    for (const m of BU.km.splice(-8)) ((m.envMap = envs[WT.n ? 31 : 30]), (m.envRef = WT.e), (m.sunRef = SUN1));
    C.g.removeFromParent();
    W.add(C.g);
    C.g.scale.setScalar(1.0);
    C.g.visible = false;
    return (C25.gi = C);
  },
  gp25 = (c, t, x, y, yaw, dz = 0, talk) => {
    const C = gi25(),
      h = h18(x, y, dz);
    pose1(C, c, t, h[0], h[1], yaw, h[2], talk);
  },
  // bicykel v súradniciach mesta
  bp25 = (x, y, yaw, v, dt) => {
    RD.pos.bike = [x, y, yaw];
    if (v && RD.m.bike) for (const w of RD.m.bike.w) w.rotation.x += (v * dt) / RD.m.bike.r;
  },
  c25t = (a, b, f, s = 0.4) => Y18(a, b, f, s),
  BX25 = BK25[0],
  BY25 = BK25[1],
  FC25S = [
    {
      // dievča ide oproti
      d: 5.4,
      on() {
        $('fade').classList.remove('on');
        music('theme');
        title_('Saturday', 'Two blocks from home');
        gi25();
      },
      run(t, u, dt) {
        const y = BY25 - 21 + 3.4 * t;
        me18(BX25 + 0.35, BY25 + 4.6 - 0.85 * t, 0, t, 'walk');
        bp25(BX25 - 0.15, y, PI, 3.4, dt);
        gp25('r_bike', (t * 1.1) % 1, BX25 - 0.15, y, PI);
      },
      cam: (t, u) => c25t([BX25 + 2.6, BY25 + 5.4, 1.5], [BX25, BY25 - 4, 1.0], 46, 0.5),
    },
    {
      d: 7.4,
      say: [
        [0.5, 'kid', 'Hey! Nice bicycle.'],
        [3.0, 'gbk', 'Thank you! I got it for my birthday.'],
      ],
      run(t, u, dt) {
        me18(BX25 + 0.35, BY25 + 0.6, 0, t, 'idle');
        const k = ss(0, 1.1, t);
        bp25(BX25 - 0.15, BY25 - 2.4 + 1.3 * k, PI, t < 1.1 ? 2 : 0, dt);
        gp25('r_bike', 0.05, BX25 - 0.15, BY25 - 2.4 + 1.3 * k, PI, 0, t > 3 && t < 5.6 ? 'gbk' : 0);
      },
      cam: (t, u) => c25t([BX25 + 2.3 - 0.15 * u, BY25 + 0.9, 1.45], [BX25 + 0.05, BY25 - 0.7, 1.05], 44 - 3 * u, 0.3),
    },
    {
      d: 8.6,
      say: [
        [0.3, 'kid', 'Can I try it?'],
        [2.0, 'gbk', 'No. I do not know you.'],
        [5.0, 'kid', 'Perfect. Nobody does.'],
      ],
      run(t) {
        me18(BX25 + 0.35, BY25 + 0.6, 0, t + 7, 'idle');
        bp25(BX25 - 0.15, BY25 - 1.1, PI, 0, 0);
        gp25('r_bike', 0.05, BX25 - 0.15, BY25 - 1.1, PI, 0, t > 2 && t < 4.4 ? 'gbk' : 0);
      },
      cam: (t, u) =>
        t < 4.7
          ? c25t([BX25 + 0.75, BY25 + 1.5, 1.5], [BX25 - 0.15, BY25 - 1.1, 1.18], 38, 0.25)
          : c25t([BX25 - 0.9, BY25 - 1.6, 1.3], [BX25 + 0.35, BY25 + 0.6, 1.2], 34, 0.25),
    },
    {
      // sotenie mimo záber: vidno len koleso
      d: 2.6,
      on() {
        snd.cloth(1);
        snd.noise(0.25, 420, 0.5, 1.1, 0.25);
        setTimeout(() => G.st === 'film' && snd.latch(), TEST ? 1 : 420);
      },
      run(t, u, dt) {
        me18(BX25 + 0.2, BY25 + 0.25, 0, min(t * 1.2, 0.48), 'f_shove');
        if (C25.gi) C25.gi.g.visible = false;
        bp25(BX25 - 0.15, BY25 - 1.1, PI, 5 * (1 - u), dt);
      },
      cam: (t, u) => c25t([BX25 - 1.15, BY25 - 1.2, 0.42], [BX25 - 0.12, BY25 - 0.65, 0.36], 44, 0.15),
    },
    {
      d: 7.6,
      say: [
        [0.3, 'gbk', 'Hey! My bicycle! Mum!'],
        [3.4, 'kid', 'I will bring it back. Probably not.'],
      ],
      run(t, u, dt) {
        // sedí na tráve, nič jej nie je
        gp25('c_flsit', t, BX25 - 1.55, BY25 - 1.5, PI / 2 + 0.2, 0, t < 2.6 ? 'gbk' : 0);
        const k = max(0, t - 0.6),
          y = BY25 - 1.1 + 0.55 * k * k;
        bp25(BX25 - 0.15, y, PI, 1.1 * k, dt);
        const h = h18(BX25 - 0.15, y);
        him6(h[0], h[1], PI, (k * 0.9) % 1, 'r_bike');
      },
      cam: (t, u) => c25t([BX25 + 1.5 + 0.4 * u, BY25 - 4.2 + 0.4 * u, 1.35], [BX25 - 0.55, BY25 - 0.6 + 2.2 * u * u, 0.8], 50, 0.3),
    },
  ],
  FC25G = [
    {
      d: 7.4,
      say: [
        [0.8, 'kid', 'Saturday. Closed.'],
        [3.2, 'kid', 'Good. No teachers. No Kevin. Only me.'],
      ],
      on() {
        $('fade').classList.remove('on');
      },
      run(t) {
        me25(SX + 0.5, -29.6, PI, t, 'idle');
      },
      cam: (t, u) => cA25([SX + 1.35, -32.9 - 0.3 * u, 1.55], [SX + 0.2, -22, 1.75 + 0.5 * u], 52, 0.5),
    },
    {
      d: 5.2,
      say: [[0.9, 'kid', 'A fire ladder. At the corner.']],
      run(t) {
        me25(SX + 0.5, -29.6, PI - 0.6, t + 7, 'idle');
      },
      cam: (t, u) => cA25([SX + 24.5, -17.5, 2.0], [LD25[0], LD25[1], 2.6 + 2.6 * u], 50 - 12 * u, 0.4),
    },
  ],
  // rebrík s košom
  lad25 = () => {
    let g = C25.lad_;
    if (!g) {
      g = C25.lad_ = new THREE.Group();
      const m = m18({ color: 0x5d6264, roughness: 0.55, metalness: 0.5 }),
        r = new THREE.CylinderGeometry(0.014, 0.014, 0.46, 12).rotateZ(PI / 2);
      for (const s of [1, -1]) a12(g, new THREE.CylinderGeometry(0.022, 0.022, 8.5, 14).rotateX(PI / 2), m, s * 0.23, 0, 4.25);
      for (let i = 0; i < 27; i++) a12(g, r, m, 0, 0, 0.3 + i * 0.3);
      for (let i = 0; i < 6; i++) {
        const t = new THREE.TorusGeometry(0.4, 0.011, 8, 34, PI * 1.42).rotateZ(PI - 0.21 * PI);
        a12(g, t, m, 0, -0.27, 2.9 + i * 1.05);
      }
      for (const a of [-0.9, -0.3, 0.3, 0.9]) a12(g, new THREE.BoxGeometry(0.03, 0.006, 5.3), m, 0.4 * sin(a), -0.27 - 0.4 * cos(a), 5.5);
      for (let i = 0; i < 5; i++) for (const s of [1, -1]) a12(g, new THREE.BoxGeometry(0.03, 0.17, 0.03), m, s * 0.23, 0.08, 0.9 + i * 1.5);
      W.add(g);
    }
    return g;
  },
  // technika na streche
  rfg25 = () => {
    let g = C25.rfg;
    if (!g) {
      g = C25.rfg = new THREE.Group();
      const zn = m18({ color: 0x9aa0a2, roughness: 0.5, metalness: 0.45 }),
        dk = m18({ color: 0x1b1e20, roughness: 0.8 }),
        wh = m18({ color: 0xc9ccc8, roughness: 0.6 }),
        gr = m18({ color: 0x3a3e42, roughness: 0.95 }),
        gl = m18({ color: 0x20303a, roughness: 0.08 });
      // vetracia hlavica s lamelami; otvor je na južnej strane
      const [vx, vy] = [VT25[0], VT25[1]];
      a12(g, bxG(vx - 0.9, vx + 0.9, vy + 0.1, vy + 1.3, 0, 0.1), zn);
      a12(g, bxG(vx - 0.85, vx + 0.85, vy + 1.18, vy + 1.25, 0.1, 1.15), zn);
      for (const s of [-1, 1]) a12(g, bxG(vx + s * 0.82 - 0.035, vx + s * 0.82 + 0.035, vy + 0.15, vy + 1.25, 0.1, 1.15), zn);
      a12(g, rb17(vx - 1.0, vx + 1.0, vy - 0.02, vy + 1.38, 1.15, 1.22, 0.02), zn);
      a12(g, bxG(vx - 0.8, vx + 0.8, vy + 1.1, vy + 1.17, 0.1, 1.15), dk);
      a12(g, bxG(vx - 0.8, vx + 0.8, vy + 0.15, vy + 1.17, 0.1, 0.12), dk);
      for (let i = 0; i < 6; i++) a12(g, new THREE.BoxGeometry(1.6, 0.13, 0.012).rotateX(0.7), zn, vx, vy + 0.2, 0.2 + i * 0.16).lv = 1;
      // klimatizácie s ventilátormi
      for (const [x, y] of [
        [19.8, -2.2],
        [2.8, 4.5],
      ]) {
        const X = SX + x;
        a12(g, rb17(X - 1.1, X + 1.1, y - 0.8, y + 0.8, 0.14, 1.1, 0.04), wh);
        for (const s of [-1, 1]) {
          a12(g, bxG(X + s * 0.85 - 0.08, X + s * 0.85 + 0.08, y - 0.8, y + 0.8, 0, 0.14), gr);
          a12(g, new THREE.CylinderGeometry(0.44, 0.44, 0.05, 40).rotateX(PI / 2), dk, X + s * 0.52, y, 1.11);
          const f = new THREE.Group();
          for (let i = 0; i < 5; i++) a12(f, new THREE.BoxGeometry(0.36, 0.1, 0.012).rotateX(0.45).translate(0.2, 0, 0).rotateZ((i / 5) * 2 * PI), zn);
          f.position.set(X + s * 0.52, y, 1.145);
          g.add(f);
          (g.fan ||= []).push(f);
          for (let i = 1; i < 6; i++) a12(g, new THREE.TorusGeometry(0.075 * i, 0.005, 6, 40), zn, X + s * 0.52, y, 1.17);
        }
        for (let i = 0; i < 12; i++) a12(g, bxG(X - 1.0 + i * 0.17, X - 0.9 + i * 0.17, y - 0.815, y - 0.8, 0.3, 0.95), dk);
      }
      // svetlíky
      for (const [x, y] of [
        [-5, -3],
        [-18.6, 2.6],
      ]) {
        a12(g, bxG(SX + x - 1.4, SX + x + 1.4, y - 1.4, y + 1.4, 0, 0.34), wh);
        a12(g, new THREE.SphereGeometry(1, 40, 18, 0, 2 * PI, 0, PI / 2).rotateX(PI / 2).scale(1.28, 1.28, 0.3), gl, SX + x, y, 0.34);
      }
      // potrubie, odvetrania, rozvody
      a12(g, new THREE.CylinderGeometry(0.06, 0.06, 15.4, 18).rotateZ(PI / 2), zn, SX + 11.2, 4.9, 0.2);
      for (let i = 0; i < 8; i++) a12(g, bxG(SX + 4.2 + i * 2, SX + 4.35 + i * 2, 4.8, 5.0, 0, 0.15), gr);
      for (const [x, y] of [
        [24, 4],
        [15.5, -6],
        [-1, -6.4],
        [-12, 5.6],
        [-25, -4],
      ]) {
        a12(g, new THREE.CylinderGeometry(0.07, 0.07, 0.55, 22).rotateX(PI / 2), zn, SX + x, y, 0.27);
        a12(g, new THREE.ConeGeometry(0.14, 0.1, 22).rotateX(PI / 2), zn, SX + x, y, 0.61);
      }
      // škáry strešnej lepenky a kaluže
      for (let i = 0; i < 14; i++) a12(g, bxG(SX - 28 + i * 4.1, SX - 27.9 + i * 4.1, -9.2, 8.8, 0.001, 0.007), gr);
      W.add(g);
    }
    return g;
  },
  ext25 = () => {
    SH.gr.visible = true;
    const m = SH.m;
    m.X.visible = m.L.visible = m.W.visible = true;
    m.A.visible = m.B.visible = m.G.visible = m.K.visible = false;
    for (const o of m.C) o.visible = false;
    for (const n of SH.N) n.C.g.visible = n.bl.visible = false;
  },
  st25W = () => {
    // 232: príchod ku škole
    const p = wtP();
    if (G.c4 === 232 && hypot(p[0] - GT25[0], p[1] - GT25[1]) < 11) {
      if (RD.on) rdOff();
      void c25Gat();
    }
  };
async function c25Str(n) {
  if (C25.tw) return;
  C25.tw = C10.q = 1;
  dk21();
  try {
    await loadC1();
    await c4Clp();
    if (!clips.e_sit) await loadPack('cec', 219932, []);
    await rdLoad().catch(() => 0);
    if (!BU.ready) await loadBus();
    if (!G.dressed) dress(true);
    if (SH.in) ((SH.in = 0), document.body.classList.remove('insch'), schMove(0));
    if (!WT.on) await townGo();
    $('fade').classList.add('on');
    go('dett', 0);
    if (WT.n) await wtNight(0);
    n === 232 ? await c5At(BK25[0], BK25[1], PI) : await c5At(GT25[0], GT25[1] + 2, PI);
    for (let i = 0; i < 60 && n > 232 && WT.fr !== 'sch'; i++) {
      C25.hold = 1;
      await wtl(150);
      if (i === 20) wtFrame('sch', GT25[0], GT25[1] + 2);
    }
  } catch (e) {
    console.warn('c25 mesto', e);
  }
  C25.tw = C10.q = 0;
  C4.bz = 0;
  if (!WT.on || !c25On() || /^(menu|intro|title)$/.test(G.st)) return;
  G.c4 = C25.sn = n;
  C1.stay = 0;
  c4Clk(520);
  RD.own.bike = 1;
  const wk = (x, y, yaw) => {
    // riadenie späť hráčovi; súradnice mesta
    const o = WOF[WT.fr];
    Object.assign(TR, { x: x - o[0], y: y - o[1], yaw, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = yaw + PI;
    G.snap = true;
    WT.wp = WT.rt = null;
    $('fade').classList.remove('on');
  };
  if (n === 232) {
    if (C25.fm || !(G.it25 & 16)) {
      C25.fm = 0;
      C4.bz = 1;
      await fl25(FC25S);
      if (!c25On()) return;
      G.it25 |= 16;
      C4.bz = 0;
    }
    if (C25.gi) C25.gi.g.visible = false;
    wk(BK25[0] + 0.7, BK25[1] + 3, 0);
    RD.pos.bike = [BK25[0] - 0.2, BK25[1] + 3, 0];
    music('chase');
    c12Task('Ride the bicycle to the school.');
  } else {
    G.rf = n === 234 ? RZ25 : 0;
    if (n === 234) {
      wk(LD25[0] + 75, -8.4 - 170, PI);
      TR.x = LD25[0];
      TR.y = -8.4;
    } else wk(GT25[0], GT25[1] + 4, PI);
    music('tension');
    c12Task(TX25());
  }
  save();
  ui();
}
async function c25Gat() {
  if (C4.bz) return;
  C4.bz = 1;
  dk21();
  try {
    for (let i = 0; i < 80 && WT.fr !== 'sch'; i++) {
      if (i === 12) wtFrame('sch', GT25[0], GT25[1]);
      await wtl(120);
    }
  } catch (e) {
    console.warn(e);
  }
  RD.pos.bike = [GT25[0] + 1.6, GT25[1] - 0.6, PI / 2];
  await fl25(FC25G);
  if (!c25On()) return;
  C4.bz = 0;
  Object.assign(TR, { x: SX + 0.5, y: -29.4, yaw: PI, sp: 0 });
  cutK = null;
  go('walk', 0);
  G.camY = 2 * PI;
  G.snap = true;
  st25(233, 'Climb the fire ladder at the corner of the school.');
}
function c25Lad() {
  void sc25(async () => {
    const w = (C25.lw = { z: 0, v: 0, s: 1 });
    await mini({
      title: 'Climb. Left hand, right hand',
      btn: [
        ['Left (A)', 'l'],
        ['Right (D)', 'r'],
      ],
      h: [LD25[0], LD25[1] - 0.36, PI, 'idle', 0],
      cam: () =>
        cA25(
          [LD25[0] - 2.5 - 0.1 * w.v, LD25[1] - 3.0, 1.3 + w.v * 0.95],
          [LD25[0] + 0.1, LD25[1], 0.9 + w.v * 0.98],
          52,
          0.35,
        ),
      tick(dt) {
        const k = CE.kp.l || CE.kp.a ? 1 : CE.kp.r || CE.kp.d ? -1 : 0;
        if (k) {
          if (k === w.s) {
            w.z = min(7.5, w.z + 0.5);
            w.s = -k;
            snd.thud(0.16);
            snd.tone(520 + 60 * Math.random(), 0, 0.12, 0.02, 'triangle');
          } else {
            w.z = max(0, w.z - 0.3);
            bad22(w, 'The other hand!');
          }
        }
        w.v = lerp(w.v, w.z, 1 - exp(-dt * 7));
        CE.h[4] = w.v;
        $('cet').textContent = w.s > 0 ? 'Left hand (A)' : 'Right hand (D)';
        ga22(w.v / 7.4, 0, 1);
        if (w.v > 7.3) mEnd('ok');
      },
    });
    ga22(null);
    await blk(1, 350);
  }).then((ok) => {
    C25.lw = null;
    if (!ok) return;
    G.rf = RZ25;
    Object.assign(TR, { x: LD25[0], y: -8.3, yaw: PI, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = 2 * PI;
    G.snap = true;
    $('fade').classList.remove('on');
    st25(234, 'Find the ventilation on the roof.');
    kid('Do not look down. Alright. I looked down.');
  });
}
function mk25w(n) {
  if (n === 232) return h18(GT25[0], GT25[1], 1.6);
  if (n === 233) return WT.fr === 'sch' ? [LD25[0], LD25[1] - 0.4, 1.9] : h18(GT25[0], GT25[1], 1.6);
  if (n === 234) return [VT25[0], VT25[1], RZ25 + 1.5];
  return null;
}
// držanie rebríka a technika na streche
function late25s(s, dt) {
  const on = WT.on && G.c4 >= 232 && G.c4 <= 234,
    o = on ? WOF[WT.fr] : null;
  if (on) {
    const a = lad25(),
      r = rfg25();
    for (const g of [a, r]) if (g.parent !== W) W.add(g);
    a.visible = r.visible = !(G.rf > 20);
    a.position.set(LD25[0] + 75 - o[0], LD25[1] - 170 - o[1], -0.44 + 0.44 - o[2] + 0.44);
    r.position.set(75 - o[0], -170 - o[1], RZ25 + 0.44 - o[2]);
    for (const f of r.fan || []) f.rotation.z += dt * 5;
  } else {
    if (C25.lad_) C25.lad_.visible = false;
    if (C25.rfg) C25.rfg.visible = false;
  }
  if (on && G.rf && SH.gr) {
    // na streche: celá škola zvonka, nie izby bez stropu
    ext25();
  }
  const w = C25.lw;
  if (w && s === 'cem') {
    const z0 = floorZ(TR.x, TR.y) + w.v,
      st = (k) => Math.floor((z0 + 1.28 + k) / 0.3) * 0.3 + C25.lad_.position.z;
    for (const q of [1, -1]) {
      const hi = w.s * q < 0 ? 0.16 : -0.12;
      hd25(q > 0 ? 'R' : 'L', [LD25[0] - 0.11 * q * -1 * -1, LD25[1] + 0.005, st(hi)], [0, 1, 0.35], [0, -0.4, 1], 1, 0.9);
    }
  }
  late25v(s, dt);
}
