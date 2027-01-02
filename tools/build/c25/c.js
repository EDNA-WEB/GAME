// ---- 234: vetracia šachta, skrutky, zoskok; 235: riaditeľňa a server
const DZ25 = 60, // šachta a miestnosť s kamerami stoja vysoko nad školou, nikde inde ich nevidno
  PC25 = [-16.84, 7.8],
  SD25 = [-12.42, 5.6],
  TW25 = [-10.5, 4.6],
  CL25 = [-7.1, -3.6], // kam zoskočí v triede
  sh25 = (p) => [SX + p[0], p[1], DZ25 + p[2]],
  mt25 = (o) => {
    const m = new THREE.MeshStandardMaterial({ envMap: envs[17], envMapIntensity: 0.35, ...o });
    m.envRef = EVN[17];
    m.sunRef = C25.dim ||= { value: 0 };
    return m;
  },
  // šachta: ide na východ 9 m a potom na sever 6 m; mriežky svietia zospodu
  GR25 = [3.2, 6.9, 13.4],
  pt25 = (s) => (s < 9 ? [s, 0, 0] : [9, s - 9, 1]),
  vs25 = () => {
    let g = C25.vs;
    if (!g) {
      g = C25.vs = new THREE.Group();
      const Z = cTx(512, 512, (x) => {
          x.fillStyle = '#8d9394';
          x.fillRect(0, 0, 512, 512);
          for (let i = 0; i < 900; i++) {
            x.fillStyle = `rgba(${Math.random() < 0.5 ? '255,255,255' : '30,34,36'},${0.02 + 0.05 * Math.random()})`;
            x.fillRect(512 * Math.random(), 512 * Math.random(), 20 + 90 * Math.random(), 1 + 2 * Math.random());
          }
          for (let i = 0; i < 26; i++) {
            const a = 512 * Math.random(),
              b = 512 * Math.random(),
              r = 20 + 60 * Math.random(),
              q = x.createRadialGradient(a, b, 2, a, b, r);
            q.addColorStop(0, 'rgba(40,36,30,.3)');
            q.addColorStop(1, 'rgba(40,36,30,0)');
            x.fillStyle = q;
            x.fillRect(a - r, b - r, 2 * r, 2 * r);
          }
          x.fillStyle = '#3c4142';
          x.fillRect(0, 0, 5, 512);
          x.fillStyle = '#c0c6c6';
          x.fillRect(5, 0, 6, 512);
          for (let i = 0; i < 8; i++) {
            x.beginPath();
            x.arc(24, 32 + i * 64, 5, 0, 7);
            x.fillStyle = '#4c5253';
            x.fill();
            x.beginPath();
            x.arc(23, 31 + i * 64, 3, 0, 7);
            x.fillStyle = '#b8bebe';
            x.fill();
          }
        }),
        M_ = new THREE.MeshStandardMaterial({ map: Z, roughness: 0.42, metalness: 0.35, vertexColors: true, side: 2, envMap: envs[17], envMapIntensity: 0.55 });
      M_.envRef = EVN[17];
      M_.sunRef = C25.dim ||= { value: 0 };
      Z.wrapS = Z.wrapT = THREE.RepeatWrapping;
      const W_ = 0.46,
        H_ = 0.92,
        A = [],
        U = [],
        C = [],
        lit = (x, y, z) => {
          // svetlo z mriežok zapečené vo farbách vrcholov
          let l = 0.03;
          for (const s of GR25) {
            const p = pt25(s);
            l += 0.95 / (1 + 9 * ((x - p[0]) ** 2 + (y - p[1]) ** 2 + 0.25 * (z - 0.02) ** 2));
          }
          return min(1.1, l);
        },
        qd = (a, b, c, d, u0, u1, v0, v1) => {
          const n = 12;
          const P = (i, j) => a.map((_, k) => lerp(lerp(a[k], b[k], i), lerp(d[k], c[k], i), j));
          for (let i = 0; i < n; i++)
            for (let j = 0; j < 4; j++)
              for (const [p, q] of [
                [0, 0],
                [1, 0],
                [1, 1],
                [0, 0],
                [1, 1],
                [0, 1],
              ]) {
                const s = (i + p) / n,
                  t = (j + q) / 4,
                  v = P(s, t),
                  l = lit(...v);
                A.push(...v);
                U.push(lerp(u0, u1, s), lerp(v0, v1, t));
                C.push(l, l * 0.97, l * 0.88);
              }
        },
        seg = (x0, x1, y0, y1, o) => {
          // štyri steny úseku, o = ktoré vynechať; dno má otvory pri mriežkach
          for (let x = x0; x < x1 - 0.01; x += 0.92) {
            const a = min(x1, x + 0.92);
            if (o === 'x') {
              for (const s of [-1, 1]) if (!(s > 0 && x > 8.0)) qd([x, s * W_, 0], [a, s * W_, 0], [a, s * W_, H_], [x, s * W_, H_], 0, 1, 0, 1);
              for (const z of [0, H_]) {
                const hl = z === 0 && GR25.slice(0, 2).find((q) => q > x && q < a);
                if (hl) {
                  qd([x, -W_, 0], [hl - 0.26, -W_, 0], [hl - 0.26, W_, 0], [x, W_, 0], 0, 0.4, 0, 1);
                  qd([hl + 0.26, -W_, 0], [a, -W_, 0], [a, W_, 0], [hl + 0.26, W_, 0], 0.6, 1, 0, 1);
                  for (const s of [-1, 1]) qd([hl - 0.26, s * W_, 0], [hl + 0.26, s * W_, 0], [hl + 0.26, s * 0.26, 0], [hl - 0.26, s * 0.26, 0], 0.4, 0.6, 0, 0.2);
                } else qd([x, -W_, z], [a, -W_, z], [a, W_, z], [x, W_, z], 0, 1, 0, 1);
              }
            }
          }
          for (let y = y0; y < y1 - 0.01 && o === 'y'; y += 0.92) {
            const a = min(y1, y + 0.92);
            for (const s of [-1, 1]) qd([9 + s * W_, y, 0], [9 + s * W_, a, 0], [9 + s * W_, a, H_], [9 + s * W_, y, H_], 0, 1, 0, 1);
            const gy = GR25[2] - 9;
            for (const z of [0, H_]) {
              if (z === 0 && gy > y && gy < a) {
                qd([9 - W_, y, 0], [9 - W_, gy - 0.26, 0], [9 + W_, gy - 0.26, 0], [9 + W_, y, 0], 0, 0.4, 0, 1);
                qd([9 - W_, gy + 0.26, 0], [9 - W_, a, 0], [9 + W_, a, 0], [9 + W_, gy + 0.26, 0], 0.6, 1, 0, 1);
                for (const s of [-1, 1]) qd([9 + s * W_, gy - 0.26, 0], [9 + s * W_, gy + 0.26, 0], [9 + s * 0.26, gy + 0.26, 0], [9 + s * 0.26, gy - 0.26, 0], 0.4, 0.6, 0, 0.2);
              } else qd([9 - W_, y, z], [9 - W_, a, z], [9 + W_, a, z], [9 + W_, y, z], 0, 1, 0, 1);
            }
          }
        };
      seg(-1.5, 9.46, 0, 0, 'x');
      seg(0, 0, 0.46, 6.4, 'y');
      qd([9.46, -W_, 0], [9.46, W_, 0], [9.46, W_, H_], [9.46, -W_, H_], 0, 1, 0, 1);
      qd([9 - W_, 6.4, 0], [9 + W_, 6.4, 0], [9 + W_, 6.4, H_], [9 - W_, 6.4, H_], 0, 1, 0, 1);
      qd([-1.5, -W_, 0], [-1.5, W_, 0], [-1.5, W_, H_], [-1.5, -W_, H_], 0, 1, 0, 1);
      const G_ = new THREE.BufferGeometry();
      G_.setAttribute('position', new THREE.Float32BufferAttribute(A, 3));
      G_.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
      G_.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
      G_.computeVertexNormals();
      const D = new THREE.Mesh(G_, M_);
      M_.emissive.set(0xffffff);
      M_.emissiveMap = Z;
      M_.onBeforeCompile = ((f) =>
        function (s) {
          f && f.call(this, s);
          // zapečené svetlo svieti samo, aby v šachte nebolo treba ďalšiu lampu
          s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance *= vColor * .62;');
        })(M_.onBeforeCompile);
      g.add(D);
      // mriežky a miestnosti pod nimi
      const gm = mt25({ color: 0xb9bdbb, roughness: 0.45, emissive: 0x2a2822, emissiveIntensity: 1 }),
        dm = mt25({ color: 0x2c2f30, roughness: 0.5 }),
        flo = (k) =>
          cTx(512, 512, (x) => {
            x.fillStyle = k === 0 ? '#5f6f72' : '#9b7a4e';
            x.fillRect(0, 0, 512, 512);
            x.strokeStyle = 'rgba(0,0,0,.25)';
            x.lineWidth = 3;
            for (let i = 0; i < 17; i++) {
              x.beginPath();
              x.moveTo(i * 32, 0);
              x.lineTo(i * 32, 512);
              if (k === 0) (x.moveTo(0, i * 32), x.lineTo(512, i * 32));
              x.stroke();
            }
            const bx = (c, a, b, w, h) => {
              x.fillStyle = 'rgba(0,0,0,.35)';
              x.fillRect(a + 9, b + 9, w, h);
              x.fillStyle = c;
              x.fillRect(a, b, w, h);
            };
            if (k === 0) (bx('#e8e6df', 60, 90, 150, 70), bx('#cfd6d6', 330, 90, 90, 150), bx('#3b5a6a', 120, 330, 250, 90));
            else if (k === 1) (bx('#7a3a2a', 60, 60, 390, 170), bx('#3a3f44', 90, 300, 90, 90), bx('#3a3f44', 320, 300, 90, 90), bx('#efeada', 190, 110, 70, 50));
            else for (let i = 0; i < 9; i++) (bx('#c79a5c', 50 + (i % 3) * 155, 40 + ((i / 3) | 0) * 160, 105, 62), bx('#2f5a6e', 78 + (i % 3) * 155, 116 + ((i / 3) | 0) * 160, 50, 46));
          });
      g.gr = GR25.map((s, k) => {
        const p = pt25(s),
          q = new THREE.Group(),
          f = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 5.2), new THREE.MeshBasicMaterial({ map: flo(k), fog: false }));
        f.material.color.setScalar(0.85);
        f.position.set(p[0], p[1], -2.9);
        g.add(f);
        for (const c of [
          [-1, 0],
          [1, 0],
          [0, -1],
          [0, 1],
        ])
          a12(q, c[0] ? bxG(c[0] * 0.29 - 0.03, c[0] * 0.29 + 0.03, -0.32, 0.32, 0, 0.012) : bxG(-0.32, 0.32, c[1] * 0.29 - 0.03, c[1] * 0.29 + 0.03, 0, 0.012), gm);
        for (let i = 0; i < 9; i++) a12(q, new THREE.BoxGeometry(0.52, 0.034, 0.005).rotateX(0.6), gm, 0, -0.22 + i * 0.055, 0.0);
        q.position.set(p[0], p[1], 0.004);
        g.add(q);
        return q;
      });
      // štyri skrutky na poslednej mriežke
      g.sc = [
        [-1, 1],
        [1, 1],
        [1, -1],
        [-1, -1],
      ].map(([a, b]) => {
        const q = new THREE.Group();
        a12(q, new THREE.CylinderGeometry(0.02, 0.022, 0.01, 30).rotateX(PI / 2), mt25({ color: 0xd8cfae, roughness: 0.3, metalness: 0.6, emissive: 0x3a3420 }), 0, 0, 0.018);
        a12(q, new THREE.BoxGeometry(0.032, 0.005, 0.004), dm, 0, 0, 0.0225);
        a12(q, new THREE.BoxGeometry(0.005, 0.032, 0.004), dm, 0, 0, 0.0225);
        a12(q, new THREE.CylinderGeometry(0.007, 0.006, 0.05, 14).rotateX(PI / 2), gm, 0, 0, -0.012);
        q.hm = [a * 0.29, b * 0.29];
        g.gr[2].add(q);
        q.position.set(...q.hm, 0);
        return q;
      });
      W.add(g);
    }
    if (g.parent !== W) W.add(g);
    g.position.set(SX, 0, DZ25);
    return g;
  },
  // kľačí a lezie: trup sklonený dopredu, ruky striedavo po plechu
  cr25 = (s) => {
    const [x, y, k] = pt25(s);
    CE.h = [SX + x, y, k ? PI : PI / 2, 'e_kn', 0.04, 0.95];
  };
function c25Ven() {
  C4.bz = 1;
  snd.thud(0.5);
  void sc25(async () => {
    await blk(1, 450);
    G.rf = DZ25;
    const g = vs25(),
      w = (C25.vw = { s: 0.2, v: 0, n: 0 });
    g.visible = true;
    for (const q of g.sc) ((q.position.z = 0), (q.visible = true), (q.rotation.z = 0.4));
    g.gr[2].visible = true;
    cr25(0.2);
    snd.latch();
    void (async () => {})();
    let said = 0;
    const P = mini({
      title: 'Crawl (hold E)',
      btn: [['Crawl (hold E)', 'a']],
      h: CE.h,
      cam: () => {
        const a = pt25(min(15.0, w.s + (w.s > 6.9 && w.s < 9.6 ? 1.35 : 1.5))),
          b = pt25(w.s + 0.25);
        return cA25(sh25([a[0], a[1], 0.56]), sh25([b[0], b[1], 0.44]), 66, 0.3);
      },
      tick(dt) {
        const on = CE.k.a;
        w.v = lerp(w.v, on ? 0.95 : 0, 1 - exp(-dt * 6));
        w.s += w.v * dt;
        w.ph = (w.ph || 0) + w.v * dt * 2.4;
        cr25(w.s);
        if (w.v > 0.3 && (w.nz = (w.nz || 0) - dt) < 0) {
          w.nz = 0.42;
          snd.thud(0.22);
          snd.tone(96 + 30 * Math.random(), 0, 0.22, 0.03, 'triangle', 70);
        }
        const hs = [
          [3.0, 'The school kitchen. Even empty it smells.'],
          [6.6, 'The staff room. So this is where they drink coffee and hate us.'],
          [12.4, 'A classroom. Empty. This one.'],
        ][said];
        if (hs && w.s > hs[0]) (said++, kid(hs[1]));
        if (w.s >= GR25[2] - 0.62) mEnd('ok');
      },
    });
    $('fade').classList.remove('on');
    await P;
    // skrutky
    w.v = 0;
    w.i = 0;
    w.t = 0;
    w.k = 0;
    w.up = [0, 0, 0, 0];
    w.hd = 1;
    const gp = pt25(GR25[2]);
    await mini({
      title: 'Turn the screw: left, right',
      btn: [
        ['Left (A)', 'l'],
        ['Right (D)', 'r'],
      ],
      h: [SX + gp[0], gp[1] - 0.72, PI, 'e_kn', 0.04, 0.75],
      cam: () => cA25(sh25([gp[0] + 0.04, gp[1] + 0.5, 0.8]), sh25([gp[0], gp[1] - 0.17, 0.06]), 64, 0.25),
      tick(dt) {
        const a = CE.kp.l ? 1 : CE.kp.r ? -1 : 0,
          q = g.sc[w.i];
        if (q) {
          if (a && a !== w.k) {
            w.k = a;
            w.t++;
            snd.noise(0.09, 2600, 0.16, 3);
          }
          const k = w.t / 7;
          w.up[w.i] = lerp(w.up[w.i], k, 1 - exp(-dt * 10));
          q.position.z = 0.035 * w.up[w.i];
          q.rotation.z = 0.4 + 9 * w.up[w.i] + 0.25 * (w.k || 0);
          if (w.t >= 7 && w.up[w.i] > 0.93) {
            w.t = w.k = 0;
            w.i++;
            snd.latch();
            snd.tone(2100, 0.05, 0.12, 0.03, 'triangle');
          }
        }
        // hotové skrutky ležia vedľa mriežky
        g.sc.forEach((o, i) => {
          if (i < w.i) {
            o.position.set(0.36 + 0.03 * (i % 2), -0.1 + 0.07 * i, 0.012);
            o.rotation.set(PI / 2 - 0.3, 0, i);
          } else if (i > w.i) o.rotation.set(0, 0, 0.4);
        });
        $('cet').textContent = 'Turn the screw: left, right. ' + w.i + ' of 4';
        if (w.i > 3) mEnd('ok');
      },
    });
    w.hd = 2;
    w.pu = 0;
    await mini({
      title: 'Pull the grille off (hold E)',
      btn: [['Pull (hold E)', 'a']],
      h: [SX + gp[0], gp[1] - 0.72, PI, 'e_kn', 0.04, 0.75],
      cam: () => cA25(sh25([gp[0] + 0.04, gp[1] + 0.5, 0.8]), sh25([gp[0], gp[1] - 0.17, 0.06]), 64, 0.25),
      tick(dt) {
        w.pu = clamp(w.pu + (CE.k.a ? dt * 0.8 : -dt));
        const q = g.gr[2],
          k = ss(0.35, 1, w.pu);
        q.position.set(gp[0] + 0.012 * sin(CE.mg.t * 40) * (CE.k.a ? 1 - k : 0), gp[1] + 0.3 * k, 0.004 + 0.24 * k);
        q.rotation.x = 1.15 * k;
        ga22(w.pu, 0.92, 1);
        if (w.pu >= 1) mEnd('ok');
      },
    });
    ga22(null);
    snd.noise(0.4, 900, 0.4, 1.4);
    snd.latch();
    await slp(0.5);
    await blk(1, 400);
  }).then((ok) => {
    C25.vw = null;
    if (!ok) return;
    G.rf = 0;
    if (C25.vs) {
      C25.vs.visible = false;
      const q = C25.vs.gr[2];
      q.rotation.x = 0;
      q.position.set(9, GR25[2] - 9, 0.004);
    }
    C25.drp = 1;
    G.c4 = 235;
    void c25Sch(235);
  });
}
// ---- škola v sobotu: nikto v nej nie je
const emp25 = () => {
    for (const n of SH.N || []) {
      n.T.x = SX - 260;
      n.T.y = 240;
      n.P = n.go = null;
      if (n.C) n.C.g.visible = false;
      if (n.bl) n.bl.visible = false;
    }
    for (const g of GN.m || []) ((g.gone = 1), g.C && (g.C.g.visible = false), g.bl && (g.bl.visible = false));
    if (C21.me) C21.me.visible = false;
  },
  FC25D = [
    {
      d: 3.4,
      on() {
        $('fade').classList.remove('on');
        music('tension');
        snd.noise(0.3, 900, 0.3, 1.4);
      },
      run(t) {
        const h = max(0, 2.35 - 4.6 * max(0, t - 0.7) ** 2);
        h > 0 ? me25(SX + CL25[0], CL25[1], -0.5, 0.3, 'c_hang', h) : me25(SX + CL25[0], CL25[1], -0.5, min(1.05, 0.25 + 0.5 * (t - 1.4)), 'f_up');
        if (h <= 0 && !C25.ld) {
          C25.ld = 1;
          snd.thud(0.9);
          G.jolt = 0.35;
        }
      },
      cam: (t, u) => cA25([SX + CL25[0] - 1.5, CL25[1] - 2.3, 1.6], [SX + CL25[0], CL25[1], 1.7 - 0.8 * ss(0.5, 1.5, t)], 62, 0.35),
    },
    {
      d: 7.0,
      say: [[0.8, 'kid', 'An empty school. The best school there is.']],
      run(t) {
        me25(SX + CL25[0], CL25[1], -0.5 + 0.2 * sin(t * 0.8), t, 'idle');
      },
      cam: (t, u) => cA25([SX + CL25[0] - 0.75, CL25[1] - 1.2, 1.4], [SX + CL25[0], CL25[1], 1.14], 42 - 4 * u, 0.25),
    },
  ],
  // sedí v kresle riaditeľa
  st25c = (t) => {
    me25(SX + PC25[0], PC25[1] + 0.06, 0, t, 'e_sit', 0.16);
  },
  FC25C = [
    {
      d: 6.4,
      say: [[2.6, 'kid', 'So this is how it feels.']],
      on() {
        $('fade').classList.remove('on');
        snd.thud(0.3);
        snd.noise(0.5, 300, 0.25, 1.4);
      },
      run: st25c,
      cam: (t, u) => cA25([SX - 15.0 - 0.2 * u, 3.9, 1.75], [SX + PC25[0], PC25[1], 0.95], 52 - 5 * u, 0.4),
    },
    {
      d: 9.6,
      say: [
        [0.6, 'kid', 'You sent me to the basement. You called my father.'],
        [5.4, 'kid', 'How will I get my revenge?'],
      ],
      run: (t) => st25c(t + 6),
      cam: (t, u) => cA25([SX - 17.0, 5.9, 1.45], [SX + PC25[0], PC25[1], 1.1], 42 - 6 * u, 0.25),
    },
    {
      d: 4.6,
      say: [[2.0, 'kid', "I've got it."]],
      run(t) {
        st25c(t + 16);
        C25.sm = ss(1.6, 2.4, t);
      },
      cam: (t, u) => cA25([SX - 16.75, 6.5, 1.3], [SX + PC25[0], PC25[1], 1.14], 36 - 5 * u, 0.15),
    },
    {
      d: 7.2,
      on: () => (C25.sm = 0),
      say: [[0.5, 'kid', 'The cameras. They saw everything. Time to make them forget.']],
      run: (t) => st25c(t + 21),
      cam: (t, u) => cA25([SX - 16.9, 6.9, 1.35], [SX + SD25[0], SD25[1], 1.25], 50 - 8 * u, 0.3),
    },
  ],
  // dvere do miestnosti s kamerami na východnej stene riaditeľne
  dor25 = () => {
    let g = C25.dor;
    if (!g) {
      g = C25.dor = new THREE.Group();
      const M_ = (o) => {
          const m = new THREE.MeshStandardMaterial({ envMap: envs[1], roughness: 0.55, ...o });
          m.sunRef = { value: 0 };
          m.envRef = EVN[17];
          return m;
        },
        gy = M_({ color: 0x596468 }),
        fr = M_({ color: 0x2b3032 }),
        br = M_({ color: 0xb0a070, roughness: 0.3, metalness: 0.6 }),
        T_ = cTx(384, 128, (x) => {
          x.fillStyle = '#e9e4d2';
          x.fillRect(0, 0, 384, 128);
          x.strokeStyle = '#22282a';
          x.lineWidth = 8;
          x.strokeRect(8, 8, 368, 112);
          x.fillStyle = '#22282a';
          x.font = '56px Anton,Impact,sans-serif';
          x.textAlign = 'center';
          x.fillText('CAMERA ROOM', 192, 84, 340);
        });
      a12(g, bxG(-0.02, 0.06, -0.5, 0.5, 0, 2.12), fr);
      a12(g, rb17(-0.045, 0.0, -0.43, 0.43, 0.01, 2.05, 0.008), gy);
      for (const [a, b] of [
        [0.18, 0.95],
        [1.1, 1.9],
      ])
        a12(g, rb17(-0.052, -0.04, -0.33, 0.33, a, b, 0.006), gy);
      a12(g, new THREE.CylinderGeometry(0.026, 0.026, 0.012, 24).rotateZ(PI / 2), br, -0.055, 0.34, 1.02);
      a12(g, new THREE.CylinderGeometry(0.009, 0.009, 0.05, 14).rotateZ(PI / 2), br, -0.075, 0.34, 1.02);
      a12(g, rb17(-0.105, -0.087, 0.22, 0.355, 1.01, 1.03, 0.004), br);
      const s = a12(g, new THREE.PlaneGeometry(0.42, 0.14), M_({ map: T_, roughness: 0.7 }), -0.056, 0, 1.56);
      s.rotation.set(PI / 2, -PI / 2, 0, 'ZXY');
      s.rotation.set(0, 0, 0);
      s.geometry.rotateX(PI / 2).rotateZ(-PI / 2);
      W.add(g);
    }
    g.position.set(SX + SD25[0], SD25[1], 0);
    return g;
  };
async function c25Sch(n) {
  if (C25.tw) return;
  C25.tw = C10.q = 1;
  dk21();
  try {
    await loadC1();
    G.rf = 0;
    if (WT.on) townOff();
    $('fade').classList.add('on');
    if (!SH.ready) await loadSchool();
    await loadC2();
    await loadCrew();
    if (!GN.m) await loadGang();
    if (!BU.ready) await loadBus();
    await c4Clp();
    if (!clips.e_sit) await loadPack('cec', 219932, []);
  } catch (e) {
    console.warn('c25 škola', e);
  }
  C25.tw = C10.q = 0;
  if (!c25On() || /^(menu|intro|title)$/.test(G.st)) return void (C4.bz = 0);
  G.sq = max(10, G.sq || 0);
  mkFx();
  BU.trip = G.day;
  if (!G.dressed) dress(true);
  await schoolArrive(1);
  G.clk = 495;
  say('', 0.1);
  C1.stay = 0;
  emp25();
  busPark(0);
  dor25();
  C25.sn = G.c4 = n;
  C25.srv = 0;
  const f = (x, y, yaw) => {
    Object.assign(TR, { x: SX + x, y, yaw, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = yaw + PI;
    G.snap = true;
    C4.bz = 0;
    $('fade').classList.remove('on');
  };
  if (n === 235 && C25.drp) {
    C25.drp = C25.ld = 0;
    C4.bz = 1;
    await wtl(300);
    await fl25(FC25D);
    if (!c25On()) return;
  }
  if (n === 235) f(CL25[0], CL25[1] - 0.5, PI);
  else if (n === 236) f(-14, 3.2, -PI / 2);
  else {
    buz25(1);
    f(-9.9, 4.6, PI / 2);
  }
  music('tension');
  c12Task(TX25());
  save();
  ui();
}
function c25Chr() {
  C4.bz = 1;
  dk21();
  void (async () => {
    await wtl(350);
    await fl25(FC25C);
    if (!c25On()) return;
    C25.sm = 0;
    C25.srv = 1;
    Object.assign(TR, { x: SX - 14.6, y: 6.4, yaw: PI / 2, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = TR.yaw + PI;
    G.snap = true;
    C4.bz = 0;
    c12Task('Open the door to the camera room.');
    ui();
  })();
}
// ---- miestnosť s kamerami
const CCT25 = (k) =>
    cTx(256, 192, (x) => {
      const r = (c, a, b, w, h) => ((x.fillStyle = c), x.fillRect(a, b, w, h));
      r('#3a4442', 0, 0, 256, 192);
      if (k < 2) {
        // chodba v perspektíve
        x.fillStyle = '#5a6662';
        x.beginPath();
        x.moveTo(0, 192);
        x.lineTo(104, 92);
        x.lineTo(152, 92);
        x.lineTo(256, 192);
        x.fill();
        x.fillStyle = '#2c3533';
        x.fillRect(104, 52, 48, 40);
        for (let i = 0; i < 4; i++) {
          const u = 1 - 0.72 * (i / 4) ** 0.6;
          r('#1e2624', 128 - 118 * u, 96 - 50 * u, 20 * u, 120 * u);
          r('#1e2624', 128 + 98 * u, 96 - 50 * u, 20 * u, 120 * u);
        }
      } else if (k === 2) {
        r('#66736f', 0, 110, 256, 82);
        r('#8d9a95', 0, 40, 256, 30);
        for (let i = 0; i < 5; i++) r('#232b29', 14 + i * 50, 44, 34, 60);
      } else {
        r('#55605c', 0, 90, 256, 102);
        for (let i = 0; i < 9; i++) r('#8a7a52', 24 + (i % 3) * 78, 84 + ((i / 3) | 0) * 34, 48, 14);
      }
      x.fillStyle = 'rgba(0,0,0,.18)';
      for (let i = 0; i < 192; i += 4) x.fillRect(0, i, 256, 2);
      x.fillStyle = '#e8f0ea';
      x.font = '17px monospace';
      x.fillText('CAM ' + (k + 1) + '   SAT 08:41', 10, 20);
    }),
  sv25 = () => {
    let g = C25.sv;
    if (!g) {
      g = C25.sv = new THREE.Group();
      const E = (c, k) => ({ emissive: c, emissiveIntensity: k }),
        wl = mt25({ color: 0x4a524f, envMapIntensity: 0.12, roughness: 0.95, ...E(0x3a4441, 0.9) }),
        fl = mt25({ color: 0x3a3e40, roughness: 0.7, ...E(0x101213, 1) }),
        bk = mt25({ color: 0x1c1f21, roughness: 0.55, ...E(0x0a0c0d, 1) }),
        gy = mt25({ color: 0x575d60, roughness: 0.45, metalness: 0.4, ...E(0x16191a, 1) }),
        wd = mt25({ color: 0x6a4a2c, roughness: 0.7, ...E(0x1a120a, 1) });
      // steny 2,6 × 2,6 m
      a12(g, bxG(-1.3, 1.3, -1.5, 1.3, -0.05, 0), fl);
      a12(g, bxG(-1.3, 1.3, -1.5, 1.3, 2.5, 2.55), wl);
      a12(g, bxG(-1.35, -1.3, -1.5, 1.3, 0, 2.5), wl);
      a12(g, bxG(1.3, 1.35, -1.5, 1.3, 0, 2.5), wl);
      a12(g, bxG(-1.3, 1.3, 1.3, 1.35, 0, 2.5), wl);
      a12(g, bxG(-1.3, 1.3, -1.55, -1.5, 0, 2.5), wl);
      const la_ = a12(g, bxG(-0.5, 0.5, -0.25, -0.15, 2.45, 2.49), new THREE.MeshBasicMaterial({ color: 0xdfeee6 }));
      la_.castShadow = false;
      // rozvádzač, lišta a hasiaci prístroj na pravej stene
      a12(g, rb17(1.16, 1.3, -0.35, 0.3, 1.05, 1.95, 0.01), mt25({ color: 0x9aa39c, roughness: 0.5, ...E(0x2c302d, 1) }));
      a12(g, bxG(1.15, 1.161, -0.31, 0.26, 1.09, 1.91), mt25({ color: 0x8b948d, roughness: 0.5, ...E(0x272b28, 1) }));
      a12(g, bxG(1.143, 1.151, 0.19, 0.21, 1.42, 1.56), bk);
      const wr_ = a12(
        g,
        new THREE.PlaneGeometry(0.16, 0.16).rotateX(PI / 2).rotateZ(-PI / 2),
        new THREE.MeshBasicMaterial({
          map: cTx(128, 128, (x) => {
            x.fillStyle = '#8b948d';
            x.fillRect(0, 0, 128, 128);
            x.fillStyle = '#e8b81e';
            x.beginPath();
            x.moveTo(64, 8);
            x.lineTo(124, 118);
            x.lineTo(4, 118);
            x.fill();
            x.fillStyle = '#16181a';
            x.beginPath();
            x.moveTo(72, 36);
            x.lineTo(44, 80);
            x.lineTo(62, 80);
            x.lineTo(54, 110);
            x.lineTo(86, 66);
            x.lineTo(68, 66);
            x.fill();
          }),
        }),
        1.147,
        -0.03,
        1.7,
      );
      wr_.material.color.setScalar(0.8);
      wr_.castShadow = false;
      a12(g, bxG(1.24, 1.3, -1.5, 1.3, 2.12, 2.2), gy);
      a12(g, bxG(1.25, 1.3, -0.05, 0.01, 1.95, 2.12), gy);
      a12(g, new THREE.CylinderGeometry(0.075, 0.075, 0.42, 28).rotateX(PI / 2), mt25({ color: 0xa81c16, roughness: 0.3, ...E(0x3a0806, 1) }), 1.2, 0.62, 0.62);
      a12(g, new THREE.CylinderGeometry(0.02, 0.05, 0.08, 20).rotateX(PI / 2), bk, 1.2, 0.62, 0.87);
      // stojan
      for (const s of [-1, 1]) a12(g, bxG(s * 0.34 - 0.025, s * 0.34 + 0.025, 0.72, 1.24, 0, 2.05), gy);
      for (const z of [0.05, 0.6, 1.5, 2.03]) a12(g, bxG(-0.34, 0.34, 0.72, 1.24, z - 0.015, z + 0.015), gy);
      const un = (z, h) => {
        a12(g, rb17(-0.31, 0.31, 0.74, 1.2, z, z + h, 0.012), bk);
        for (let i = 0; i < 16; i++) a12(g, bxG(-0.27 + i * 0.02, -0.262 + i * 0.02, 0.735, 0.742, z + 0.03, z + h - 0.03), gy);
      };
      un(0.09, 0.3);
      un(1.54, 0.2);
      un(1.77, 0.2);
      // server kamier
      const s = (g.s = new THREE.Group());
      a12(s, rb17(-0.3, 0.3, -0.02, 0.42, 0, 0.26, 0.012), mt25({ color: 0x30363a, roughness: 0.4, metalness: 0.3, ...E(0x0e1113, 1) }));
      a12(s, bxG(-0.28, 0.28, -0.03, -0.018, 0.02, 0.24), bk);
      g.ld = [];
      for (let i = 0; i < 8; i++) {
        const q = a12(s, bxG(-0.25 + i * 0.03, -0.235 + i * 0.03, -0.036, -0.03, 0.2, 0.212), new THREE.MeshBasicMaterial({ color: 0x39ff6a }));
        g.ld.push(q);
      }
      const tl = a12(
        s,
        new THREE.PlaneGeometry(0.2, 0.05).rotateX(PI / 2),
        new THREE.MeshBasicMaterial({
          map: cTx(256, 64, (x) => {
            x.fillStyle = '#d9d4c0';
            x.fillRect(0, 0, 256, 64);
            x.fillStyle = '#1d2224';
            x.font = '34px Anton,Impact,sans-serif';
            x.textAlign = 'center';
            x.fillText('CAMERAS  1–16', 128, 45);
          }),
        }),
        0.13,
        -0.034,
        0.2,
      );
      tl.material.color.setScalar(0.7);
      tl.castShadow = false;
      g.add(s);
      // zásuvky a káble
      g.cb = [0xc22a20, 0xd9b020, 0x2f62c0, 0x2f9a48, 0xe6e2d6].map((c, i) => {
        const q = new THREE.Group();
        q.m = mt25({ color: c, roughness: 0.45, emissive: c, emissiveIntensity: 0.12 });
        q.p = new THREE.Vector3(-0.22 + i * 0.11, 0.79, 0.83 + 0.09);
        q.e = new THREE.Vector3(-0.28 + i * 0.13, 1.0, 1.55);
        q.pl = new THREE.Group();
        a12(q.pl, rb17(-0.017, 0.017, -0.05, 0, -0.014, 0.014, 0.004), q.m);
        q.add(q.pl);
        g.add(q);
        return q;
      });
      // stôl s obrazovkami vľavo
      a12(g, bxG(-1.28, -0.7, -0.9, 1.0, 0.72, 0.76), wd);
      for (const y of [-0.85, 0.95]) a12(g, bxG(-1.25, -0.74, y - 0.02, y + 0.02, 0, 0.72), gy);
      g.mo = [];
      for (let i = 0; i < 4; i++) {
        const y = -0.55 + (i % 2) * 0.72,
          z = 0.98 + ((i / 2) | 0) * 0.52;
        a12(g, rb17(-1.28, -0.98, y - 0.3, y + 0.3, z - 0.22, z + 0.24, 0.02), bk);
        const o = a12(g, new THREE.PlaneGeometry(0.5, 0.38).rotateX(PI / 2).rotateZ(PI / 2), new THREE.MeshBasicMaterial({ map: CCT25(i) }), -0.974, y, z + 0.01);
        o.castShadow = false;
        g.mo.push(o);
      }
      W.add(g);
    }
    if (g.parent !== W) W.add(g);
    g.position.set(SX + 30, 0, DZ25);
    return g;
  },
  cb25 = (i, k) => {
    // kábel i vytiahnutý na k (0 zapojený … 1 vonku a visí)
    const g = C25.sv,
      q = g.cb[i],
      o = k >= 1 ? 1 : 0,
      e = o ? new THREE.Vector3(q.e.x + 0.03, 0.66, 0.95 + 0.05 * i) : q.p.clone().add(new THREE.Vector3(0, -0.07 * k, 0));
    q.pl.position.copy(e);
    q.pl.rotation.x = o ? -1.3 : 0;
    if (q.w) (g.remove(q.w), q.w.geometry.dispose());
    const a = e.clone().add(new THREE.Vector3(0, o ? -0.01 : -0.05, o ? 0.05 : 0)),
      c = new THREE.CatmullRomCurve3([a, a.clone().add(new THREE.Vector3(0, o ? -0.02 : -0.09, o ? 0.15 : 0.02)), new THREE.Vector3(q.e.x, 0.66 + 0.02 * k, 1.28), q.e]);
    q.w = a12(g, new THREE.TubeGeometry(c, 26, 0.0085, 10), q.m);
    return e;
  };
function c25Srv() {
  snd.latch();
  void sc25(async () => {
    await blk(1, 400);
    const g = sv25(),
      w = (C25.sw = { i: 0, k: 0 }),
      S = (p) => [SX + 30 + p[0], p[1], DZ25 + p[2]];
    g.visible = true;
    g.s.visible = true;
    g.s.position.set(0, 0.79, 0.72);
    g.mo.forEach((o) => o.material.color.setScalar(0.95));
    for (let i = 0; i < 5; i++) cb25(i, 0);
    G.rf = DZ25;
    const P = mini({
      title: 'Rip out the cables',
      btn: [['Pull (hold E)', 'a']],
      h: [SX + 30.02, 0.28, PI, 'idle'],
      cam: () => cA25(S([0.98, -0.3, 1.62]), S([-0.04, 0.8, 0.95]), 56, 0.3),
      tick(dt) {
        if (w.i < 5) {
          w.k = clamp(w.k + (CE.k.a ? dt * 1.15 : -dt * 1.5));
          w.p = cb25(w.i, w.k * 0.95);
          g.cb[w.i].pl.position.x += 0.004 * sin(CE.mg.t * 60) * (CE.k.a ? 1 : 0);
          if (w.k >= 1) {
            cb25(w.i, 1);
            snd.latch();
            snd.noise(0.2, 5200, 0.5, 2, 0);
            G.jolt = 0.18;
            g.ld[w.i].visible = false;
            if (w.i < 4) g.mo[w.i].material.color.setScalar(0.03);
            w.i++;
            w.k = 0;
            CE.k.a = 0;
            if (w.i > 4) for (const q of g.ld) q.visible = false;
          }
          $('cet').textContent = `Rip out the cables. ${w.i} of 5`;
          ga22(w.k, 0.94, 1);
        } else if ((w.e = (w.e || 0) + dt) > 0.8) mEnd('ok');
      },
    });
    $('fade').classList.remove('on');
    await P;
    ga22(null);
    w.i = 9;
    await mini({
      title: 'Take the server (E)',
      btn: [['Take it (E)', 'a']],
      h: [SX + 30.02, 0.28, PI, 'idle'],
      cam: () => cA25(S([0.98, -0.3, 1.62]), S([-0.04, 0.8, 0.95]), 56, 0.3),
      tick(dt) {
        if (CE.kp.a && !w.tk) ((w.tk = 0.001), snd.thud(0.4), snd.noise(0.5, 500, 0.3, 1.3));
        if (w.tk) {
          w.tk += dt;
          const k = ss(0, 0.9, w.tk);
          g.s.position.set(0, 0.79 - 0.33 * k, 0.72 + 0.22 * k);
          if (w.tk > 1.1) mEnd('ok');
        }
      },
    });
    await blk(1, 400);
  }).then(async (ok) => {
    C25.sw = null;
    if (!ok) return;
    G.rf = 0;
    if (C25.sv) C25.sv.visible = false;
    C4.bz = 1;
    await fl25(FC25T);
    if (!c25On()) return;
    if (C25.box) C25.box.visible = false;
    C4.bz = 0;
    C25.srv = 0;
    Object.assign(TR, { x: SX - 15.4, y: 5.2, yaw: -0.4, sp: 0 });
    cutK = null;
    go('walk', 0);
    G.camY = TR.yaw + PI;
    G.snap = true;
    st25(236, 'Go to the toilets. Change your face.');
  });
}
// server letí z okna na betón
const BO25 = [-17.4, 11.6],
  box25 = () => {
    let g = C25.box;
    if (!g) {
      g = C25.box = new THREE.Group();
      const M = (o) => m18(o),
        bk = M({ color: 0x2c3236, roughness: 0.45, metalness: 0.3 }),
        gn = M({ color: 0x1f6a3a, roughness: 0.5 }),
        st = M({ color: 0xa9afb0, roughness: 0.3, metalness: 0.7 });
      const a = (g.a = new THREE.Group());
      a12(a, rb17(-0.3, 0.3, -0.22, 0.22, -0.13, 0.13, 0.012), bk);
      a12(a, bxG(-0.27, 0.27, -0.226, -0.218, -0.1, 0.1), M({ color: 0x0e1012, roughness: 0.6 }));
      g.add(a);
      g.q = [];
      for (let i = 0; i < 26; i++) {
        const t = i % 4,
          o = a12(
            g,
            t === 0
              ? new THREE.BoxGeometry(0.3 - 0.008 * i, 0.22, 0.008)
              : t === 1
                ? new THREE.BoxGeometry(0.13, 0.1, 0.006)
                : t === 2
                  ? new THREE.BoxGeometry(0.1, 0.07, 0.022)
                  : new THREE.BoxGeometry(0.035, 0.02, 0.01),
            [bk, gn, st, bk][t],
          );
        const u = (i * 2.399) % (2 * PI),
          v = 0.5 + 1.5 * ((i * 0.618) % 1);
        o.v = [v * cos(u), v * sin(u) + 0.35, 1.2 + 2.0 * ((i * 0.37) % 1), 4 - 8 * ((i * 0.73) % 1), 6 * ((i * 0.41) % 1)];
        g.q.push(o);
      }
      W.add(g);
    }
    return g;
  },
  FC25T = [
    {
      d: 5.4,
      on() {
        $('fade').classList.remove('on');
        box25().visible = true;
        C25.bo = 0;
        snd.latch();
        snd.noise(0.3, 600, 0.3, 1.2);
      },
      run(t) {
        hidB();
        const g = box25(),
          zf = floorZ(SX + BO25[0], BO25[1]),
          T0 = 0.5,
          T1 = 1.15,
          k = clamp((t - T0) / (T1 - T0));
        g.position.set(SX + BO25[0], BO25[1], zf);
        g.a.visible = t < T1 && t > T0;
        g.a.position.set(0, -2.4 * (1 - k), 1.75 + 0.9 * k - 2.5 * k * k);
        g.a.rotation.set(2.6 * k, 0.9 * k, 0.5);
        const e = t - T1;
        for (const o of g.q) {
          o.visible = e > 0;
          if (e <= 0) continue;
          // jeden odraz a doklzanie
          const [vx, vy, vz, wx, wy] = o.v,
            T = (2 * vz) / 9.81,
            d = e < T ? e : T + 0.28 * (1 - exp(-3.5 * (e - T))),
            z = e < T ? vz * e - 4.9 * e * e : 0;
          o.position.set(vx * d * 0.62, vy * d * 0.62, 0.02 + z);
          const q = min(e, T);
          o.rotation.set(e < T ? wx * q : 0, e < T ? wy * q : 0, wx);
        }
        if (e > 0 && !C25.bo) {
          C25.bo = 1;
          snd.thud(1);
          snd.noise(0.5, 2400, 0.9, 0.9);
          for (let i = 0; i < 12; i++) snd.tone(900 + 2600 * Math.random(), 0.04 + 0.05 * i, 0.12, 0.04, 'triangle');
          G.jolt = 0.6;
        }
      },
      cam: (t, u) => cA25([SX + BO25[0] + 1.9, BO25[1] + 1.9 - 0.2 * u, 0.55], [SX + BO25[0], BO25[1] - 0.6 * (1 - ss(0.6, 1.3, t)), 0.35 + 0.5 * (1 - ss(0.6, 1.3, t))], 52, 0.2),
    },
    {
      d: 7.0,
      say: [[0.6, 'kid', 'Oops. Now it has a very bad memory.']],
      on() {
        BOY.g.visible = true;
      },
      run(t) {
        BOY.g.visible = true;
        me25(SX - 16.4, 8.55, PI, t, 'idle');
      },
      cam: (t, u) => cA25([SX - 17.9, 7.2, 1.45], [SX - 16.4, 8.55, 1.15], 44 - 4 * u, 0.3),
    },
  ];
function late25v(s, dt) {
  const w = C25.vw;
  if (C25.vs) C25.vs.visible = !!w && G.rf > 20;
  if (C25.sv) C25.sv.visible = !!C25.sw && G.rf > 20;
  if (C25.box && !(s === 'film' && FM_.S === FC25T)) C25.box.visible = false;
  if (w && s === 'cem' && G.rf > 20) {
    // ruky: pri lezení po plechu, pri skrutkách na skrutke, potom na mriežke
    const f = F20(TR.yaw),
      r = [-cos(TR.yaw), -sin(TR.yaw)],
      L = (a, b, z) => [TR.x + f[0] * a + r[0] * b, TR.y + f[1] * a + r[1] * b, DZ25 + z];
    if (!w.hd) {
      for (const q of [1, -1]) {
        const p = sin((w.ph || 0) * PI + (q > 0 ? 0 : PI));
        hd25(q > 0 ? 'R' : 'L', L(0.44 + 0.13 * p, 0.15 * q, 0.03 + 0.06 * max(0, cos((w.ph || 0) * PI + (q > 0 ? 0 : PI))) * min(1, w.v * 2)), [f[0], f[1], 0], [0, 0, 1], 1, 0);
      }
    } else if (w.hd === 1) {
      const q = C25.vs.sc[min(3, w.i)],
        v = new THREE.Vector3();
      const gq = C25.vs.gr[2].position;
      v.set(SX + gq.x + q.position.x, gq.y + q.position.y, DZ25 + 0.045 + q.position.z);
      const sd = q.hm[0] > 0 ? 'R' : 'L';
      const a = 0.5 * (w.k || 0);
      hd25(sd, [v.x, v.y, v.z + 0.012], [f[0] * 0.5 + r[0] * 0.3 * a, f[1] * 0.5 + r[1] * 0.3 * a, -1], [r[0] * (sd === 'R' ? 1 : -1), r[1] * (sd === 'R' ? 1 : -1), 0.3], 1, 0.75);
      hd25(sd === 'R' ? 'L' : 'R', L(0.34, sd === 'R' ? -0.36 : 0.36, 0.03), [f[0], f[1], 0], [0, 0, 1], 1, 0);
    } else
      for (const q of [1, -1]) {
        const g = C25.vs.gr[2].position;
        hd25(q > 0 ? 'R' : 'L', [SX + g.x + r[0] * 0.2 * q, g.y - 0.27 * cos(C25.vs.gr[2].rotation.x), DZ25 + 0.03 + g.z - 0.02], [f[0], f[1], -0.4], [0, 0, 1], 1, 0.8);
      }
  }
  const v = C25.sw;
  if (v && s === 'cem' && C25.sv) {
    const o = C25.sv.position;
    if (v.i < 5 && v.p) {
      hd25('R', [o.x + v.p.x, o.y + v.p.y - 0.05, o.z + v.p.z], [0, 1, 0.1], [1, 0, 0.3], 1, 0.9);
    } else if (v.i === 9) {
      const p = C25.sv.s.position;
      for (const q of [1, -1]) hd25(q > 0 ? 'R' : 'L', [o.x + 0.31 * q, o.y + p.y + 0.08, o.z + p.z + 0.06], [0, 1, 0.1], [q, 0, 0.1], v.tk ? 1 : 0.0, 0.5);
    }
  }
  if (C25.dor) {
    if (C25.dor.parent !== W) W.add(C25.dor);
    C25.dor.visible = SH.in && G.c4 >= 235 && !WT.on;
  }
  if (s === 'film' && FM_.S === FC25T && FM_.i === 0) ext25();
  if (SH.in && G.c4 >= 235) {
    for (const n of SH.N || []) if (n.C && n.C.g.visible) ((n.C.g.visible = false), n.bl && (n.bl.visible = false));
  }
  late25d(s, dt);
}
