//MOW-A
// ---- kosenie: motor má otáčky a záťaž podľa výšky trávy, kôš sa plní objemom, v tráve sú mince a ježko
const MWC = [
  [-6.2, -21.4],
  [-1.9, -26.2],
  [5.9, -21.6],
  [0.4, -18.3],
  [3.9, -26.6],
  [-6.4, -18.6],
  [-2.2, -21.1],
];
function mwSol() {
  // prekážky v záhrade: kmeň s domčekom, rebrík, jablone, kríky, kôlňa, kôš
  return [
    [-5.0, -24.0, -4.2, -23.2],
    [-4.02, -22.2, -3.54, -21.78],
    [-7.16, -27.16, -6.84, -26.84],
    [2.44, -27.36, 2.76, -27.04],
    [-4.62, -17.95, -3.78, -17.3],
    [-0.52, -17.95, 1.12, -17.3],
    [5.3, -27.65, 7.8, -25.15],
    [BN14[0] - 0.3, BN14[1] - 0.3, BN14[0] + 0.3, BN14[1] + 0.3],
    ...(zhOn() ? ZHS : []),
  ];
}
// vytlačí kruh z prekážok a plota, vráti posun
function mwPush(S, x, y, r) {
  const x0 = x,
    y0 = y;
  for (let k = 0; k < 2; k++) {
    for (const b of S) {
      const cx = clamp(x, b[0], b[2]),
        cy = clamp(y, b[1], b[3]),
        dx = x - cx,
        dy = y - cy,
        d = hypot(dx, dy);
      if (d >= r) continue;
      if (d > 1e-4) ((x = cx + (dx / d) * r), (y = cy + (dy / d) * r));
      else {
        const q = [x - b[0], b[2] - x, y - b[1], b[3] - y],
          i = q.indexOf(min(...q));
        if (i === 0) x = b[0] - r;
        else if (i === 1) x = b[2] + r;
        else if (i === 2) y = b[1] - r;
        else y = b[3] + r;
      }
    }
    x = clamp(x, -7.92 + r, 7.92 - r);
    y = clamp(y, -27.95 + r, -17.45 - r);
  }
  return [x - x0, y - y0];
}
function mwHog() {
  // ježko: telo z bodlín, ňufák, labky
  const g = new THREE.Group(),
    br = m12({ color: 0x4a3626, roughness: 1 }, 11),
    sk = m12({ color: 0xb08a62, roughness: 0.9 }, 11),
    bk = m12({ color: 0x0e0b0a, roughness: 0.3 }, 11),
    sp = new THREE.InstancedMesh(new THREE.ConeGeometry(0.0045, 0.05, 4).translate(0, 0.02, 0), m12({ color: 0x8d7452, roughness: 0.9 }, 11), 260),
    M = new THREE.Matrix4(),
    U = new THREE.Vector3(0, 1, 0);
  a12(g, new THREE.SphereGeometry(0.1, 20, 14).scale(0.82, 1.15, 0.78), br, 0, 0.01, 0.085);
  a12(g, new THREE.SphereGeometry(0.06, 16, 12).scale(0.8, 1.1, 0.75), sk, 0, -0.1, 0.066);
  a12(g, new THREE.ConeGeometry(0.03, 0.07, 12).rotateX(PI), sk, 0, -0.165, 0.058);
  a12(g, new THREE.SphereGeometry(0.0105, 10, 8), bk, 0, -0.2, 0.06);
  for (const s of [-1, 1]) {
    a12(g, new THREE.SphereGeometry(0.0085, 10, 8), bk, s * 0.027, -0.145, 0.083);
    a12(g, new THREE.SphereGeometry(0.017, 10, 8).scale(1, 0.5, 1), sk, s * 0.042, -0.085, 0.108);
    for (const y of [-0.06, 0.07]) a12(g, new THREE.SphereGeometry(0.02, 8, 6).scale(1, 1.4, 0.6), sk, s * 0.05, y, 0.012);
  }
  for (let i = 0; i < 260; i++) {
    const a = i * 2.39996,
      c = 1 - (i / 260) * 1.02,
      r = Math.sqrt(max(0, 1 - c * c)),
      n = new THREE.Vector3(cos(a) * r, sin(a) * r, c),
      p = new THREE.Vector3(n.x * 0.082, n.y * 0.115 + 0.018, n.z * 0.078 + 0.085);
    if (n.y < -0.72) n.set(0, 0.5, 1);
    n.y += 0.55;
    M.compose(p, new THREE.Quaternion().setFromUnitVectors(U, n.normalize()), new THREE.Vector3(1, 1, 1));
    sp.setMatrixAt(i, M);
  }
  sp.castShadow = true;
  g.add(sp);
  W.add(g);
  return g;
}
function mwHud(on) {
  let e = $('mwh');
  if (!e) {
    e = document.createElement('div');
    e.id = 'mwh';
    e.style.cssText =
      'position:absolute;left:20px;bottom:20px;width:190px;color:#f2f1ec;font:600 15px "Barlow Condensed",sans-serif;background:rgba(13,15,19,.78);border-radius:6px;padding:10px 12px;pointer-events:none';
    e.innerHTML =
      '<div style="display:flex;justify-content:space-between"><span>Engine</span><span id="mwr"></span></div><div style="height:6px;background:#3a3f47;border-radius:3px;margin:5px 0 9px;overflow:hidden"><i id="mwb" style="display:block;height:100%"></i></div><div style="display:flex;justify-content:space-between"><span>Straight lines</span><b id="mwl">0</b></div><div style="display:flex;justify-content:space-between"><span>Coins found</span><b id="mwc">0 / 7</b></div>';
    $('hud').appendChild(e);
  }
  e.hidden = !on;
  $('say').style.bottom = on ? '190px' : '';
}
async function c14Mow(fr) {
  const free_ = fr === 1;
  if (C4.bz) return;
  C4.bz = 1;
  await loadC1();
  await c4Clp();
  ceDom();
  c12Dom();
  if (!free_ && G.c4 !== 117) return void (C4.bz = 0);
  lawn14();
  if (!LWN.on) lwBuild();
  if (!free_ && !C14.tl) {
    C14.tl = 1;
    lwTall();
  }
  const S = mwSol(),
    gl = [],
    zc = (x, y) => floorZ(x, y),
    w = { t: 0, v: 0, bag: 0, em: 0, on: 0, om: 0, s: 0, pl: 0, st: 0, ln: 0, lt: 0, yw: 0, co: 0, tm: 0, ch: 0 },
    T_ = { x: MOW.x - sin(MOW.yaw) * 1.32, y: MOW.y + cos(MOW.yaw) * 1.32, yaw: MOW.yaw },
    H = [T_.x, T_.y, T_.yaw, 'idle'],
    CO = [],
    HG = { st: 0, x: -2.6, y: -25.2, yaw: 2, t: 0 };
  for (let i = 0; i < LWN.h.length; i++) {
    if (LWN.K[i] < 0.05) continue;
    const x = LWN.x0 + ((i % LWN.nx) + 0.5) * LWN.s,
      y = LWN.y0 + (((i / LWN.nx) | 0) + 0.5) * LWN.s,
      q = mwPush(S, x, y, 0.36);
    if (abs(q[0]) + abs(q[1]) < 0.001) gl.push(i);
  }
  const todo = () => gl.reduce((a, i) => a + (LWN.h[i] > 0.075 ? 1 : 0), 0),
    n0 = max(1, todo());
  C14.bn.visible = C14.mb.visible = true;
  C14.bg.visible = false;
  C14.hg ||= mwHog();
  C14.hg.visible = !free_ || Math.random() < 0.5;
  C14.cg ||= MWC.map(() => {
    const o = a12(W, new THREE.CylinderGeometry(0.045, 0.045, 0.009, 24).rotateX(PI / 2), m12({ color: 0xe2b23c, roughness: 0.28, metalness: 1 }, 11));
    o.visible = false;
    return o;
  });
  for (let i = 0; i < 7; i++) CO.push({ x: MWC[i][0], y: MWC[i][1], st: free_ && i > 2 ? 3 : 0, t: 0 });
  C14.w = w;
  C14.T = T_;
  C14.mo = 1;
  mn13(1);
  mwHud(1);
  let cy = T_.yaw;
  const cm = () => {
    const f = [sin(cy), -cos(cy)],
      z = zc(T_.x, T_.y);
    xyW(
      [clamp(T_.x - f[0] * 2.5, -7.6, 7.7), clamp(T_.y - f[1] * 2.5, -27.7, -17.4), z + 2.25],
      [T_.x + f[0] * 1.9, T_.y + f[1] * 1.9, z + 0.1],
      64,
      0.4,
    );
    return null;
  };
  const note = (t) => {
    w.nt = t;
    w.ntt = 2.2;
  };
  await ceS(async () => {
    $('fade').classList.remove('on');
    await mini({
      title: 'Mow the whole lawn',
      btn: mobile
        ? [
            ['◀', 'l'],
            ['Push', 'a'],
            ['▶', 'r'],
          ]
        : [['W push · A and D turn · S back · E pull the cord', 'e']],
      noise: 1,
      h: H,
      cam: cm,
      tick(dt) {
        w.t += dt;
        const key = K13.KeyE || K13.Space || CE.k.e || (mobile && !w.on && CE.k.a) ? 1 : 0,
          pull = key && !w.ek;
        w.ek = key;
        const fw = K13.KeyW || K13.ArrowUp || (mobile && w.on && CE.k.a) ? 1 : K13.KeyS || K13.ArrowDown ? -0.6 : 0,
          tn = (K13.KeyD || K13.ArrowRight || CE.k.r ? 1 : 0) - (K13.KeyA || K13.ArrowLeft || CE.k.l ? 1 : 0),
          full = w.bag >= 1;
        // štartovanie šnúrou
        if (!w.on && pull && w.t - (w.lp || -1) > 0.35) {
          w.lp = w.t;
          w.pl++;
          w.om = 0.25 + 0.12 * w.pl;
          G.jolt = 0.25;
          snd.noise(0.28, 520 + 90 * w.pl, 0.34, 1, 0, 0.1);
          snd.tone(46 + 9 * w.pl, 0.06, 0.3, 0.1, 'sawtooth', 40);
          if (w.pl >= 3) {
            w.on = 1;
            w.pl = 0;
            w.om = 0.7;
            snd.noise(0.6, 190, 0.35, 0.7, 0, 0.1);
          }
        }
        if (!w.on) w.om = max(0, w.om - dt * 0.9);
        // ježko v ceste: kosačka pred ním sama zastane
        const mx = () => T_.x + sin(T_.yaw) * 1.32,
          my = () => T_.y - cos(T_.yaw) * 1.32,
          hd = C14.hg.visible && HG.st < 2 ? hypot(mx() - HG.x, my() - HG.y) : 9,
          stop = hd < 1.25;
        if (stop && !HG.st) {
          HG.st = 1;
          HG.t = 0;
          kid('Hey, little guy. Off you go, before my stepfather sees you.');
          if (!free_) resp(2, 'hedgehog saved');
        }
        // rýchlosť: otáčky, váha koša; bez motora ide kosačka ťažko
        const top = (w.on ? 0.6 + 1.35 * w.om : 0.75) * (1 - 0.22 * w.bag);
        w.v = lerp(w.v, stop && fw > 0 ? 0 : fw * top, 1 - exp(-dt * (4.5 - 1.6 * w.bag)));
        if (stop && w.v > 0) w.v = 0;
        w.yw = lerp(w.yw, tn * (1.9 - 0.5 * w.bag), 1 - exp(-dt * 9));
        T_.yaw -= w.yw * dt;
        cy += angD(cy, T_.yaw) * (1 - exp(-dt * 4.5));
        T_.x += sin(T_.yaw) * w.v * dt;
        T_.y -= cos(T_.yaw) * w.v * dt;
        for (const [a, b, r] of [
          [mx(), my(), 0.4],
          [T_.x, T_.y, 0.2],
        ]) {
          const q = mwPush(S, a, b, r);
          T_.x += q[0];
          T_.y += q[1];
          if (abs(q[0]) + abs(q[1]) > 0.01) w.lt = 0;
        }
        MOW.x = mx();
        MOW.y = my();
        MOW.yaw = T_.yaw;
        H[0] = T_.x;
        H[1] = T_.y;
        H[2] = T_.yaw;
        H[3] = abs(w.v) > 0.12 ? 'c_push' : 'idle';
        if (abs(w.v) > 0.05) lwPress(T_.x, T_.y, 0.2, sin(T_.yaw) * sign14(w.v), -cos(T_.yaw) * sign14(w.v), 0.5);
        // nôž
        let vol = 0;
        if (w.on && !full && w.om > 0.3) vol = lwCut(MOW.x, MOW.y, T_.yaw, 0.43, 0.05);
        else if (abs(w.v) > 0.05) lwPress(MOW.x, MOW.y, 0.42, sin(T_.yaw) * sign14(w.v), -cos(T_.yaw) * sign14(w.v), 0.7);
        w.ld = lerp(w.ld || 0, vol / max(dt, 0.008), 1 - exp(-dt * 5)); // litre za sekundu
        if (w.on) {
          w.om = clamp(w.om + dt * (2.3 * (1 - w.om) - (w.ld / 430) * 1.15), 0, 1);
          w.lo = w.om < 0.42 ? (w.lo || 0) + dt : 0;
          if (w.lo > 0.8) {
            w.on = w.lo = 0;
            w.pl = 0;
            w.v *= 0.3;
            snd.thud(0.8);
            snd.tone(70, 0, 0.7, 0.16, 'sawtooth', 24);
            if (!w.ch++) kid('It choked. Smaller bites, you iron cow.');
          }
        }
        if (vol > 0) {
          w.bag = min(1, w.bag + vol / 11500);
          w.bf = (w.bf || 0) + vol * 0.16;
          const k = min(14, w.bf | 0);
          w.bf -= k;
          if (k) lwBits(MOW.x, MOW.y, zc(MOW.x, MOW.y), k, T_.yaw);
          if ((w.cs = (w.cs || 0) - dt) < 0) {
            w.cs = 0.07;
            snd.noise(0.1, 2100 + 900 * Math.random(), 0.05 + 0.1 * min(1, w.ld / 400), 0.8);
          }
          if (w.bag >= 1) {
            snd.tone(300, 0, 0.3, 0.12, 'square', 180);
            kid(w.em ? 'Full again. This grass eats more than Trevor.' : 'The bag is full. Off to the bin.');
          }
        }
        lwBitT(dt);
        // motor: tón klesá so záťažou
        if (w.om > 0.05 && (w.s -= dt) < 0) {
          w.s = 0.11;
          const f = 34 + 62 * w.om + 4 * Math.random();
          snd.tone(f, 0, 0.16, 0.05, 'sawtooth', f * 0.96);
          snd.tone(f * 2.02, 0, 0.15, 0.018, 'square', f * 1.98);
          snd.noise(0.15, 150 + 190 * w.om, 0.2, 0.8, 0, 0.12);
        }
        // rovný pás: aspoň 3,5 m bez zatáčania
        if (abs(w.yw) > 0.3 || w.v < 0.25 || !w.on) w.lt = 0;
        else {
          w.lt += w.v * dt * (w.ld > 15 ? 1 : 0);
          if (w.lt > 3.5) {
            w.lt = -3;
            w.ln++;
            note('Straight line!');
            [660, 880].forEach((f, i) => snd.tone(f, i * 0.09, 0.16, 0.07));
          }
        }
        // mince vyskočia spod noža
        CO.forEach((c, i) => {
          const o = C14.cg[i];
          if (c.st === 0 && lwH(c.x, c.y) < 0.075 && hypot(c.x - MOW.x, c.y - MOW.y) < 0.7) {
            c.st = 1;
            w.co++;
            G.euro = Math.round((G.euro + 1) * 100) / 100;
            [1318, 1760, 2093].forEach((f, k) => snd.tone(f, k * 0.07, 0.2, 0.08));
            note('+1 €');
            if (w.co === 1) kid('A coin! This lawn finally pays.');
          }
          o.visible = c.st === 1;
          if (c.st === 1) {
            c.t += dt;
            const u = c.t / 0.9;
            o.position.set(lerp(c.x, T_.x, u * u), lerp(c.y, T_.y, u * u), zc(c.x, c.y) + 0.1 + 3.4 * u * (1 - 0.72 * u));
            o.rotation.set(c.t * 11, c.t * 7, 0);
            if (u >= 1) c.st = 2;
          }
        });
        // ježko odíde k plotu a rozhŕňa trávu
        const hg = C14.hg;
        if (hg.visible) {
          HG.t += dt;
          if (HG.st === 1 && HG.t > 0.9) {
            const a = Math.atan2(-27.8 - HG.y, -3.4 - HG.x),
              q = mwPush(S.concat([[MOW.x - 0.4, MOW.y - 0.4, MOW.x + 0.4, MOW.y + 0.4]]), (HG.x += cos(a) * dt * 0.85), (HG.y += sin(a) * dt * 0.85), 0.12);
            HG.x += q[0];
            HG.y += q[1];
            HG.yaw += angD(HG.yaw, a + PI / 2) * min(1, dt * 5);
            lwPress(HG.x, HG.y, 0.16, cos(a), sin(a), 0.5);
            if (HG.y < -27.7 || HG.t > 14) HG.st = 2;
          }
          if (HG.st === 2) hg.visible = false;
          else if (HG.t < 0.1 || HG.st) lwPress(HG.x, HG.y, 0.17, 0, 0, 0.4);
          hg.position.set(HG.x, HG.y, LWN.z + 0.008 * abs(sin(HG.t * 16)) * (HG.st === 1 && HG.t > 0.9));
          hg.rotation.z = HG.yaw + 0.05 * sin(HG.t * 16) * (HG.st === 1);
          hg.scale.setScalar(1.25);
        }
        // koľko ostáva
        if ((w.tm -= dt) < 0) {
          w.tm = 0.25;
          w.p = 1 - todo() / n0;
        }
        const db = hypot(MOW.x - BN14[0], MOW.y - BN14[1]),
          dn = w.p >= 0.88;
        if (db < 1.35 && w.bag > (dn ? 0.02 : 0.45)) {
          w.bag = 0;
          w.em++;
          C14.bg.visible = true;
          C14.bg.position.z = 0.74 + 0.035 * min(4, w.em);
          snd.noise(0.7, 900, 0.6, 0.6, 0, 0.1);
          snd.thud(0.7);
          lwBits(BN14[0], BN14[1], zc(...BN14) + 0.8, 40, T_.yaw);
        }
        if (dn && w.bag <= 0.02) return mEnd('ok');
        C14.mb.position.set(T_.x + sin(T_.yaw) * 0.78, T_.y - cos(T_.yaw) * 0.78, zc(T_.x, T_.y));
        C14.mb.rotation.z = T_.yaw;
        C14.mb.scale.z = 0.75 + 0.35 * w.bag;
        w.ntt = (w.ntt || 0) - dt;
        $('cet').textContent =
          w.ntt > 0
            ? w.nt
            : !w.on
              ? 'Pull the cord: ' + w.pl + ' / 3'
              : full || dn
                ? 'Empty the bag into the green bin'
                : stop
                  ? 'Wait for the hedgehog'
                  : w.om < 0.52
                    ? 'Too much grass! Slow down'
                    : 'Mow the whole lawn · ' + Math.round(min(1, w.p / 0.88) * 100) + ' %';
        if ($('cen').firstChild.nodeType === 3) $('cen').firstChild.data = 'Bag ';
        ($('cen').querySelector('i,b,u') || $('cen').firstElementChild).style.width = w.bag * 100 + '%';
        $('cep').style.width = min(1, w.p / 0.88) * 100 + '%';
        $('mwr').textContent = w.on ? Math.round(900 + 2100 * w.om) + ' rpm' : 'off';
        $('mwb').style.width = w.om * 100 + '%';
        $('mwb').style.background = w.om > 0.62 ? '#7fbf4d' : w.om > 0.48 ? '#e0a92c' : '#d0482e';
        $('mwl').textContent = w.ln;
        $('mwc').textContent = w.co + (free_ ? '' : ' / 7');
        C14.mk = full || dn;
        if (dn && !w.dn) {
          w.dn = 1;
          // posledné steblá dorovná hra sama
          for (const i of gl) if (LWN.h[i] > 0.075) ((LWN.h[i] = 0.055), (LWN.c[i] = 1));
          LWN.up = 1;
        }
      },
    });
    C14.mk = 0;
    lwSave();
    const sc = (w.ln >= 8) + (w.ln >= 4) + (w.co >= 5) + (w.ch === 0) + (w.t < 420),
      gr = ['D', 'C', 'B', 'B+', 'A', 'A+'][sc],
      mm = (w.t / 60) | 0;
    title_('Lines ' + w.ln + ' · coins ' + w.co + ' · ' + mm + ':' + String((w.t | 0) % 60).padStart(2, '0'), 'Lawn: ' + gr);
    await ln4('kid', free_ ? 'I like the smell. Don’t tell Gordon.'.replace('’', "'") : 'Done. Not one word of thanks, not one glass of water.');
    await blk(1, 500);
    c14MoO();
    mn13(0);
    C4.bz = 0;
    if (!free_) c4Clk(1105);
    Object.assign(TR, { x: 1.0, y: -19.2, yaw: PI, sp: 0 });
    Object.assign(MOW, { x: 1.0, y: -21.9, yaw: 0 });
    LWN.t = lwNow();
    G.camY = 0;
    G.snap = true;
    free();
    if (!free_) {
      c4Step(118);
      c12Task('Go to the living room and turn on the TV.');
    }
    blk(0, 500);
  });
}
const sign14 = (v) => (v < 0 ? -1 : 1);
function c14MoO() {
  C14.mo = C14.mk = 0;
  mwHud(0);
  if (C14.mb) C14.mb.visible = false;
  if (C14.hg) C14.hg.visible = false;
  for (const o of C14.cg || []) o.visible = false;
  if (LWN.bt) LWN.bt.count = LWN.bt.L.length = LWN.bt.i = 0;
}
//MOW-E
