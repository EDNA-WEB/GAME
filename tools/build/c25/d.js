// ---- 236: toalety: strojček na vlasy a červená mikina
const buzU25 = { value: 0 }, // 0 = vlasy, 1 = dohola
  buz25 = (k) => {
    C25.buz = k;
    buzU25.value = k;
    if (k > 0) inj25();
  },
  inj25 = () => {
    // vlasy miznú v pásoch sprava doľava, na koži ostáva krátky tieň
    if (C25.inj || !ED2) return;
    C25.inj = 1;
    const wrap = (m, vs, fs, key) => {
      const f = m.onBeforeCompile,
        ck = m.customProgramCacheKey;
      m.onBeforeCompile = function (s, r) {
        f && f.call(this, s, r);
        s.uniforms.uBuz = buzU25;
        s.vertexShader = 'varying vec3 vBz;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvBz = position;');
        s.fragmentShader = 'varying vec3 vBz; uniform float uBuz;\n' + vs + s.fragmentShader.replace(...fs);
      };
      m.customProgramCacheKey = function () {
        return (ck ? ck.call(this) : '') + key;
      };
      m.needsUpdate = true;
    };
    for (const m of [].concat(ED2.hair.material))
      wrap(
        m,
        '',
        ['#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n{ float e_ = mix(.135, -.135, uBuz) + .006 * sin(vBz.y * 160.) ; if (uBuz > .001 && -vBz.x > e_) discard; }'],
        'bzh',
      );
    for (const m of [].concat(ED2.skin.material))
      wrap(
        m,
        'float bzN(vec3 p) { return fract(sin(dot(floor(p * 900.), vec3(12.9, 78.2, 37.7))) * 43758.5); }\n',
        [
          '#include <map_fragment>',
          `#include <map_fragment>
          if (uBuz > .001) {
            // vlasová časť hlavy v pokojnej polohe
            float hy = HAIRLINE;
            float k_ = hy * step(mix(.135, -.135, uBuz), -vBz.x);
            float n_ = bzN(vBz);
            diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.36, .235, .175) * (.55 + .6 * n_), k_ * .86);
          }`.replace('HAIRLINE', HL25),
        ],
        'bzs',
      );
    for (const h of HAIR) for (const m of [].concat(h.material)) m.userData.bz = 1;
  },
  HL25 = 'smoothstep(1.335, 1.365, vBz.z + .55 * (vBz.y + .02))',
  SK25 = [-11.2, 4.6],
  // strojček
  clp25 = () => {
    let g = C25.clp;
    if (!g) {
      g = C25.clp = new THREE.Group();
      const bk = m12({ color: 0x17191b, roughness: 0.4 }),
        rd = m12({ color: 0x8d1f1a, roughness: 0.35 }),
        st = m12({ color: 0xc4c8c9, roughness: 0.2, metalness: 0.8 });
      a12(g, rb17(-0.019, 0.019, -0.016, 0.016, -0.085, 0.05, 0.012), bk);
      a12(g, rb17(-0.0195, 0.0195, -0.0165, 0.0165, -0.03, 0.0, 0.01), rd);
      a12(g, rb17(-0.023, 0.023, -0.012, 0.01, 0.05, 0.066, 0.004), bk);
      for (let i = 0; i < 12; i++) a12(g, bxG(-0.0215 + i * 0.0037, -0.0195 + i * 0.0037, -0.008, -0.004, 0.066, 0.077), st);
      W.add(g);
    }
    return g;
  },
  // odstrihnuté vlasy padajú do umývadla
  tuf25 = (p) => {
    const L = (C25.tuf ||= []),
      m = (C25.tm ||= m12({ color: 0x2a1a10, roughness: 0.8 })),
      g = (C25.tg ||= [0, 1, 2].map((k) => new THREE.TorusGeometry(0.016 + 0.005 * k, 0.0035, 5, 12, 2.2).scale(1, 1, 1.6)));
    const o = a12(W, g[L.length % 3], m, p[0], p[1], p[2]);
    o.v = [-0.25 - 0.25 * Math.random(), rn(0.2), 0.1, rn(8), rn(8)];
    L.push(o);
  },
  hdB25 = () => {
    const v = new THREE.Vector3();
    BOY.g.updateMatrixWorld(true);
    BOY.bones[BI.head].getWorldPosition(v);
    return [v.x, -v.z, v.y];
  };
function c25Shv() {
  C4.bz = 1;
  inj25();
  void sc25(async () => {
    await blk(1, 400);
    buz25(0.0);
    C25.buz = 0;
    const w = (C25.hw = { k: 0, on: 0 }),
      H = [SX + SK25[0] + 0.62, SK25[1], -PI / 2, 'idle'],
      cam1 = () => cA25([SX + SK25[0] - 0.12, SK25[1] + 0.26, 1.34], [H[0], H[1], 1.2], 42, 0.25);
    const P = mini({
      title: 'Shave your head (hold E)',
      btn: [['Shave (hold E)', 'a']],
      h: H,
      cam: cam1,
      tick(dt) {
        w.on = lerp(w.on, CE.k.a ? 1 : 0, 1 - exp(-dt * 9));
        if (CE.k.a) {
          w.k = min(1, w.k + dt * 0.105);
          if ((w.nz = (w.nz || 0) - dt) < 0) {
            w.nz = 0.14;
            snd.tone(118 + 8 * Math.random(), 0, 0.17, 0.05, 'sawtooth', 116);
            snd.noise(0.15, 3200, 0.07, 1.2);
          }
          if ((w.tf = (w.tf || 0) - dt) < 0) {
            w.tf = 0.22;
            if (C25.cp) tuf25(C25.cp);
          }
        }
        buz25(w.k);
        ga22(w.k, 0.97, 1);
        if (!w.a && w.k > 0.3) ((w.a = 1), kid('Goodbye, Edward with the nice hair.'));
        if (w.k >= 1) mEnd('ok');
      },
    });
    $('fade').classList.remove('on');
    await P;
    ga22(null);
    w.on = 0;
    C25.hw = null;
    G.st !== 'cem' && go('cem', 0.1);
    CE.h = H;
    CE.cam = cam1;
    CE.ct = 0;
    await slp(0.8);
    await ln4('kid', 'Hello. Nice to meet you. I am nobody.');
    await blk(1, 500);
    snd.cloth(1);
    await slp(0.5);
    G.c4 = C25.sn = 237; // od tejto chvíle má červenú mikinu
    save();
    C4.fw = 'hood';
    await slp(0.3);
    CE.cam = () => cA25([SX + SK25[0] - 0.1, SK25[1] + 0.95, 1.35], [H[0], H[1], 1.02], 50, 0.4);
    CE.ct = 0;
    await blk(0, 400);
    await ln4('kid', 'Red. Like the girl in the fairy tale.');
    await slp(0.3);
    await ln4('kid', 'But I am the wolf.');
    await slp(0.6);
    await blk(1, 500);
  }).then((ok) => {
    C25.hw = null;
    for (const o of C25.tuf || []) o.removeFromParent();
    C25.tuf = [];
    if (!ok) return;
    Object.assign(TR, { x: SX - 9.9, y: 4.6, yaw: PI / 2, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = TR.yaw + PI;
    G.snap = true;
    $('fade').classList.remove('on');
    title_('Run, Edward, Run', 'End of part one');
    say('To be continued in part two.', 7);
    save();
    ui();
  });
}
function late25d(s, dt) {
  const w = C25.hw;
  if (C25.clp) C25.clp.visible = false;
  for (const o of C25.tuf || []) {
    if (o.rest) continue;
    o.v[2] -= 5 * dt;
    o.position.x += o.v[0] * dt;
    o.position.y += o.v[1] * dt;
    o.position.z += o.v[2] * dt;
    o.rotation.x += o.v[3] * dt;
    o.rotation.y += o.v[4] * dt;
    const z = o.position.x < SX - 10.95 ? 0.86 : 0.012;
    if (o.position.z < z) ((o.position.z = z), (o.rest = 1));
  }
  if (!w || s !== 'cem') return;
  // strojček na hranici ostrihaných vlasov (pozerá na −x, jeho pravá ruka je na strane +y)
  const h = hdB25(),
    g = clp25(),
    k = clamp(w.k),
    a = lerp(0.2, PI - 0.2, k), // oblúk sprava cez temeno doľava
    t = (G.time || 0) * 1.6,
    b = -0.055 + 0.07 * sin(t * 2.2) * w.on, // pohyb spredu dozadu
    p = [h[0] - b, h[1] + 0.088 * cos(a), h[2] + 0.085 + 0.108 * sin(a)],
    q = lerp(0.22, 0, w.on),
    o = [cos(a), sin(a)];
  C25.cp = p;
  g.visible = true;
  g.position.set(p[0] - 0.02, p[1] + o[0] * (0.078 + q), p[2] + o[1] * (0.078 + q) - q * 0.4);
  g.rotation.set(a + PI / 2, 0, 0); // ostrie smeruje k hlave
  const c = g.position;
  hd25('R', [c.x + 0.03, c.y + o[0] * 0.03, c.z + o[1] * 0.03 - 0.01], [-1, -o[0] * 0.35, -o[1] * 0.35 + 0.25], [0.15, o[0], o[1] * 0.8 + 0.2], 1, 0.85);
}
// kapucňa spustená na chrbát
function hdn25() {
  const H_ = C4.hood;
  H_.visible = false;
  let g = C25.hdn;
  if (!g) {
    const ge = new THREE.SphereGeometry(1, 48, 30),
      p = ge.attributes.position;
    for (let i = 0; i < p.count; i++) {
      let x = p.getX(i),
        y = p.getY(i),
        z = p.getZ(i);
      // sploštený vak: hore široký, dole do špičky
      const k = 0.62 + 0.38 * ss(-1, 0.5, z),
        f = 0.05 * sin(x * 9 + z * 4) * (1 - abs(z));
      p.setXYZ(i, x * 0.118 * k, (y > 0 ? y * 0.055 : y * 0.022) * (1 + f) + 0.012 * x * x, z * 0.105 + 0.006 * sin(x * 7));
    }
    ge.computeVertexNormals();
    g = C25.hdn = new THREE.Group();
    const m = C4.hm;
    g.add(new THREE.Mesh(ge, m));
    const n = new THREE.TorusGeometry(0.083, 0.026, 16, 48);
    n.scale(1.12, 1.0, 0.95);
    const q = new THREE.Mesh(n, m);
    g.add(q);
    g.n = q;
    for (const s of [1, -1]) {
      // šnúrky
      const c = new THREE.Mesh(
        new THREE.TubeGeometry(
          new THREE.CatmullRomCurve3([new THREE.Vector3(0.03 * s, -0.098, 0), new THREE.Vector3(0.034 * s, -0.118, -0.05), new THREE.Vector3(0.03 * s, -0.124, -0.13)]),
          16,
          0.0035,
          8,
        ),
        m12({ color: 0xe8e2d6, roughness: 0.8 }),
      );
      g.add(c);
      (g.s ||= []).push(c);
    }
    g.traverse((o) => {
      o.castShadow = true;
      o.frustumCulled = false;
    });
    g.matrixAutoUpdate = false;
    BOY.g.add(g);
  }
  C4.hm.color.set(0x74201a);
  g.visible = BOY.g.visible && G.st !== 'menu';
  if (!g.visible) return;
  const b = BOY.bones[BI.spine05 ?? BI.spine03 ?? BI.neck01];
  BOY.g.updateMatrixWorld(true);
  h4L.makeTranslation(0, 0.03, HZ25);
  g.matrix.copy(BOY.g.matrixWorld).invert().multiply(b.matrixWorld).multiply(BOY.skel.boneInverses[BOY.bones.indexOf(b)]).multiply(h4L);
  g.matrixWorldNeedsUpdate = true;
  g.children[0].position.set(0, 0.048, -0.06);
  g.children[0].rotation.x = 0.16;
  g.n.position.set(0, 0.0, 0.0);
  g.n.rotation.x = 0.28;
}
const HZ25 = 1.075;
