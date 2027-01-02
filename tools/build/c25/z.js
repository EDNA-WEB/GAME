// ---- riadenie kapitoly
function c25Off() {
  G.rf = 0;
  C25.sm = C25.fk = 0;
  for (const k of ['stn', 'fly', 'bk', 'vs', 'sv', 'rfg', 'clp', 'hdn', 'dor', 'grl', 'box']) if (C25[k]) C25[k].visible = false;
  if (C25.gi) C25.gi.g.visible = false;
  C25.sn = C25.tw = C25.on_ = C25.lad = 0;
  C4.fw = undefined;
  c4Wear(0);
  if (C25.hdn) C25.hdn.visible = false;
  if (C4.hm) C4.hm.color.set(0x20252e);
  buz25(0);
  ga22(null);
  if (!WT.on && cam.far > 400) ((cam.far = 110), cam.updateProjectionMatrix());
}
function c25Tick(dt) {
  const s = G.st,
    n = G.c4,
    mn = /^(menu|intro|title)$/.test(s);
  // kapitola 13 sa skončila: ráno v posteli
  if (n === 212 && s === 'walk' && !C4.bz && !restoring && HM.ready && !WT.on && !SH.in) {
    C25.nx = (C25.nx || 0) + dt;
    if (C25.nx > (TEST ? 3 : 8)) {
      C25.nx = 0;
      G.c4 = 230;
      G.day = 20;
      G.it25 = 0;
    }
    return;
  }
  if (mn || !c25On()) {
    if (C25.on_) {
      c25Off();
      if (mn) {
        CE.id++;
        if (C4.mn) CE.wt = CE.mg = CE.mr = CE.h = CE.cam = null;
        C4.bz = C4.mn = CE.van = C10.q = 0;
        if ($('ceh')) ceUI(null);
      }
    }
    return;
  }
  C25.on_ = 1;
  if (n <= 237) G.day = 20; // sobota
  BU.trip = G.day;
  if (C4.mn && !FW.on) {
    CE.t += dt;
    CE.ct = (CE.ct || 0) + dt;
    if (CE.wt && (CE.wt[0] -= dt) <= 0) {
      const w = CE.wt;
      CE.wt = null;
      w[1]();
    }
    if (s === 'cem' && CE.mg && !PCM.pau) {
      CE.mg.t += dt;
      CE.mg.tick(dt);
      CE.kp = {};
    }
  }
  C4.fw = n >= 237 ? 'hood' : undefined;
  if (n >= 237) c4Wear(dt);
  if (n >= 237 && C25.buz < 1 && s !== 'cem') buz25(1);
  if (s !== 'walk' || C4.bz || C25.tw || CE.busy || restoring) return;
  if (n <= 231) {
    if (C25.sn !== n || !/^g[gh]$/.test(zoneOf(TR.x, TR.y))) void c25Hou();
  } else if (n <= 234) {
    if (!WT.on || C25.sn !== n) return void c25Str(n);
    st25W(dt);
  } else if (n <= 237) {
    if (!SH.in || C25.sn !== n) return void c25Sch(n);
    SH.lim = null;
    SH.g = 'off';
    SH.cool = 1e9;
    G.clk = clamp(G.clk, 485, 520);
  }
}
function c25Late(dt) {
  if (!c25On() || !C25.on_) return;
  const s = G.st,
    z = zoneOf(TR.x, TR.y),
    gh = z === 'gh' || z === 'gg';
  if (gh && !WT.on) {
    day23();
    const t = tap23();
    t.visible = t.fo.visible = false;
    if (C1.m.C.visible) {
      bed23();
      plw23(-2.72, 9.72, UPZ + 0.56, 0.1, PI / 2);
    }
    const k = G.c4 > 230 ? 1 : C25.fk || 0;
    stn25(k);
    fly25(k > 0.02 && TR.y > 4, dt);
    itm25();
  } else {
    if (C23.bd) C23.bd.visible = false;
    if (C25.fly) C25.fly.visible = false;
    if (C25.bk) C25.bk.visible = false;
  }
  if (C25.sm)
    for (const o of BOY.faces || []) o.morphTargetInfluences[7] = max(o.morphTargetInfluences[7] || 0, 0.95 * C25.sm);
  late25s(s, dt);
  // mikina bez nasadenej kapucne: kapucňa leží na chrbte
  if (G.c4 >= 237 && C4.hood) hdn25();
}
// veci na zbalenie
function itm25() {
  let g = C25.bk;
  if (!g) {
    g = C25.bk = new THREE.Group();
    const M_ = (o) => {
        const m = new THREE.MeshStandardMaterial({ envMap: envs[17], roughness: 0.85, ...o });
        m.envRef = EVN[17];
        m.sunRef = C1.sun;
        return m;
      },
      b = (g.b = new THREE.Group()),
      d = (g.d = new THREE.Group()),
      c = M_({ color: 0x2c4a5e }),
      e = M_({ color: 0x1b2026 }),
      k = M_({ color: 0x15171a, roughness: 0.45 }),
      gl = M_({ color: 0x1c2c4a, roughness: 0.05 });
    // batoh
    a12(b, rb17(-0.16, 0.16, -0.09, 0.09, 0, 0.42, 0.06), c);
    a12(b, rb17(-0.12, 0.12, -0.145, -0.08, 0.04, 0.24, 0.03), c);
    a12(b, rb17(-0.165, 0.165, -0.1, 0.095, 0.3, 0.36, 0.03), e);
    a12(b, new THREE.TorusGeometry(0.04, 0.009, 10, 24, PI).rotateX(PI / 2), e, 0, 0, 0.415);
    for (const s of [1, -1]) a12(b, new THREE.TorusGeometry(0.13, 0.016, 10, 30, PI).rotateZ(PI / 2).rotateY(PI / 2).rotateX(PI / 2), e, s * 0.09, 0.08, 0.2);
    // ďalekohľad
    for (const s of [1, -1]) {
      a12(d, new THREE.CylinderGeometry(0.021, 0.029, 0.13, 26), k, s * 0.036, 0, 0.03);
      a12(d, new THREE.CylinderGeometry(0.018, 0.018, 0.03, 22), e, s * 0.036, 0.078, 0.03);
      a12(d, new THREE.CylinderGeometry(0.025, 0.025, 0.004, 26), gl, s * 0.036, -0.065, 0.03);
    }
    a12(d, rb17(-0.03, 0.03, -0.03, 0.045, 0.018, 0.045, 0.008), e);
    g.add(b, d);
    C1.g.add(g);
  }
  const up = TR.y > 4 && G.c4 === 230;
  g.visible = up;
  if (!up) return;
  g.b.visible = !(G.it25 & 4);
  g.b.position.set(GX4 + 0.75, 8.75, UPZ);
  g.b.rotation.z = 0.5;
  g.d.visible = !(G.it25 & 1);
  g.d.position.set(GX4 - 0.3, 11.93, UPZ + 1.02);
  g.d.rotation.z = 0.5;
}
function mk25() {
  const n = G.c4,
    up = floorZ(TR.x, TR.y) > 1.5,
    st = up || TR.y > 4;
  if (FW.on || SH.in) return null;
  if (WT.on) return mk25w(n);
  if (n === 230) {
    const b = [1, 2, 4].filter((b) => !(G.it25 & b));
    if (!b.length) return null;
    const q = st ? b.find((b) => b === 1 || (b === 4 && n25() > 1)) || 2 : b.includes(2) ? 2 : 1;
    if (q === 2) return st ? [GX4 + 2.1, 4.2, 1.5] : TR.x > GX4 - 3 ? [GX4 - 3.05, 0.8, 1.5] : p25(2);
    const p = p25(q);
    return st ? [p[0], p[1], p[2] + 0.4] : [GX4 + 2.1, 3.9, 1.4];
  }
  if (n === 231) return st ? [GX4 + 2.1, 4.2, 1.5] : [GX4, -2.9, 1.6];
  return null;
}
const MK25 = () => ({ 235: C25.srv ? [-18.9, 6.2, 0, 1.5] : [-13.1, 2.3, 0, 1.75], 236: [-5.7, 2.3, 0, 1.75] })[G.c4] || null,
  TX25 = () =>
    ({
      230: `Take your things. ${n25()} of 3`,
      231: 'Leave the house through the terrace.',
      232: 'Ride the bicycle to the school.',
      233: 'The school is closed. Climb the fire ladder at the corner.',
      234: 'Find the ventilation on the roof.',
      235: C25.srv ? 'Open the door to the camera room.' : 'Go to the principal’s office.',
      236: 'Go to the toilets. Change your face.',
      237: 'To be continued.',
    })[G.c4] || null;
{
  const z = {
      get() {
        return zoneOf(TR.x, TR.y);
      },
    },
    A = (o) => acts.push(mkAct(Object.defineProperty({ toy: 1, ...o }, 'z', z))),
    ok = (n) => c25On() && G.c4 === n && !C4.bz && G.st === 'walk' && !C25.tw,
    nr = (x, y, d) => hypot(TR.x - x, TR.y - y) < d,
    hs = (n) => ok(n) && !WT.on && !SH.in;
  for (const [b, t] of [
    [1, 'Take the binoculars'],
    [2, 'Take food and water'],
    [4, 'Take the backpack'],
  ])
    A({
      id: 'e25i' + b,
      text: () => t,
      ok: () => hs(230) && !(G.it25 & b) && floorZ(TR.x, TR.y) > 1.5 === (b !== 2) && nr(p25(b)[0], p25(b)[1], b === 2 ? 1.35 : 1.5),
      pos: () => p25(b),
      run: () => c25Tak(b),
    });
  A({ id: 'e25out', text: () => 'Leave the house', ok: () => hs(231) && floorZ(TR.x, TR.y) < 1 && nr(GX4, -2.4, 1.9), pos: () => [GX4, -2.7, 1.3], run: () => ((G.c4 = 232), (C25.fm = 1), void c25Str(232)) });
  A({ id: 'e25lad', text: () => 'Climb the fire ladder', ok: () => ok(233) && WT.on && !G.rf && nr(LD25[0], LD25[1] - 0.6, 2.2), pos: () => [LD25[0], LD25[1] - 0.3, 1.3], run: () => c25Lad() });
  A({ id: 'e25ven', text: () => 'Climb into the ventilation', ok: () => ok(234) && WT.on && !!G.rf && nr(VT25[0], VT25[1] - 0.8, 1.8), pos: () => [VT25[0], VT25[1] - 0.7, RZ25 + 0.7], run: () => c25Ven() });
  A({ id: 'e25chr', text: () => 'Sit in the principal’s chair', ok: () => ok(235) && SH.in && !C25.srv && nr(SX + PC25[0], PC25[1], 2.1), pos: () => [SX + PC25[0], PC25[1], 0.9], run: () => c25Chr() });
  A({ id: 'e25srv', text: () => 'Open the camera room', ok: () => ok(235) && SH.in && !!C25.srv && nr(SX + SD25[0], SD25[1], 1.7), pos: () => [SX + SD25[0], SD25[1], 1.1], run: () => c25Srv() });
  A({ id: 'e25shv', text: () => 'Shave your head', ok: () => ok(236) && SH.in && nr(SX + TW25[0], TW25[1], 1.8), pos: () => [SX + TW25[0], TW25[1], 1.2], run: () => c25Shv() });
}
if (TEST) {
  Object.assign(window, { C25, c25Hou, c25Str, c25Sch, c25Lad, c25Ven, c25Chr, c25Srv, c25Shv, FC25A, FC25B, buz25, itm25, KST, kstLd, envs, EVN, EBv: () => EB.value.toArray() });
  Object.defineProperty(window, 'ED2', { get: () => ED2 });
}
//CH25E
