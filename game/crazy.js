// Crazy Hill: noc, búrka, dodávka. Vlastná scéna (Y hore), postavy sa sem dočasne presunú.
import * as THREE from './three.module.min.js';
const { sin, cos, PI, min, max, abs, floor } = Math,
  lerp = (a, b, t) => a + (b - a) * t,
  cl = (x, a = 0, b = 1) => min(b, max(a, x)),
  ss = (a, b, x) => {
    x = cl((x - a) / (b - a));
    return x * x * (3 - 2 * x);
  };
let seed = 11;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647,
  rr = (a, b) => a + (b - a) * rnd();
const canvas = (w, h, f, rep) => {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  f(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
};
const H2 = (x, y) => {
    const s = sin(x * 127.1 + y * 311.7) * 43758.5453;
    return s - floor(s);
  },
  n2 = (x, y, w) => {
    const i = floor(x),
      j = floor(y),
      u = x - i,
      v = y - j,
      a = u * u * (3 - 2 * u),
      b = v * v * (3 - 2 * v),
      q = (k) => (w ? ((k % w) + w) % w : k);
    return lerp(lerp(H2(q(i), j), H2(q(i + 1), j), a), lerp(H2(q(i), j + 1), H2(q(i + 1), j + 1), a), b);
  };
export function createCrazy({ low, pm }) {
  const S = new THREE.Scene(),
    cam = new THREE.PerspectiveCamera(50, 1, 0.1, 400),
    W = new THREE.Group();
  W.rotation.x = -PI / 2;
  S.add(W);
  const fogC = new THREE.Color(0.02, 0.027, 0.045);
  S.fog = new THREE.FogExp2(fogC, 0.0085);
  S.background = fogC;
  const hemi = new THREE.HemisphereLight(new THREE.Color(0.42, 0.55, 0.95), new THREE.Color(0.05, 0.06, 0.09), 1.5),
    moon = new THREE.DirectionalLight(new THREE.Color(0.55, 0.68, 1), 2.1),
    fl = new THREE.DirectionalLight(new THREE.Color(0.8, 0.88, 1), 0);
  moon.position.set(-30, 40, 20);
  fl.position.set(45, 60, -20);
  S.add(hemi, moon, fl);
  const std = (p) => new THREE.MeshStandardMaterial({ roughness: 0.8, ...p }),
    add = (g, m, x = 0, y = 0, z = 0, par = S) => {
      const o = new THREE.Mesh(g, m);
      o.position.set(x, y, z);
      par.add(o);
      return o;
    },
    box = (w, h, d, m, x, y, z, par) => add(new THREE.BoxGeometry(w, h, d), m, x, y, z, par);
  // obloha s mrakmi
  const skyT = canvas(
      1024,
      384,
      (x, w, h) => {
        const im = x.createImageData(w, h);
        for (let j = 0; j < h; j++)
          for (let i = 0; i < w; i++) {
            let s = 0,
              a = 0.5,
              f = 8;
            for (let k = 0; k < 5; k++) {
              s += a * n2((i / w) * f, (j / h) * f * 0.55 + 3 * k, f);
              a *= 0.5;
              f *= 2;
            }
            const c = ss(0.3, 0.72, s),
              v = j / h;
            im.data.set(
              [lerp(14, 120, c) * lerp(0.8, 1.1, v), lerp(18, 132, c) * lerp(0.8, 1.1, v), lerp(30, 160, c) * lerp(0.85, 1.1, v), 255],
              (j * w + i) * 4,
            );
          }
        x.putImageData(im, 0, 0);
      },
      true,
    ),
    skyM = new THREE.MeshBasicMaterial({ map: skyT, side: 2, fog: false, color: 0x222222 }),
    sky = add(new THREE.CylinderGeometry(260, 260, 560, 40, 1, true), skyM, 0, 240, 0);
  // terén: kopec s cestou
  const gy = (x, z) => ss(-6, -46, z) * 9 + 0.35 * n2(x / 5, z / 5) * ss(3, 9, abs(x - rx(z))) + ss(40, 120, abs(x)) * 6,
    rx = (z) => 3.2 * sin(cl(-z / 46) * PI) * ss(-2, -14, z);
  const mudT = canvas(
    512,
    512,
    (x, w, h) => {
      x.fillStyle = '#6b6f60';
      x.fillRect(0, 0, w, h);
      for (let i = 0; i < 16000; i++) {
        const g = (60 + rnd() * 110) | 0;
        x.fillStyle = `rgba(${g},${g + 8},${g - 14},.35)`;
        x.fillRect(rnd() * w, rnd() * h, rr(1, 3), rr(3, 12));
      }
    },
    true,
  );
  mudT.repeat.set(1, 1);
  {
    const nx = 110,
      nz = 110,
      P = [],
      U = [],
      C = [],
      I = [];
    for (let j = 0; j <= nz; j++)
      for (let i = 0; i <= nx; i++) {
        const u = (i / nx) * 2 - 1,
          x = Math.sign(u) * abs(u) ** 1.8 * 150,
          z = 40 - 190 * (j / nz),
          d = abs(x - rx(z)),
          r = z > -48 ? 1 - ss(2.0, 2.7, d + 0.4 * (n2(x, z) - 0.5)) : 0;
        P.push(x, gy(x, z) - r * 0.05, z);
        U.push(x / 4, z / 4);
        const g = lerp(0.13, 0.1, r),
          k = lerp(1, 0.9, r);
        C.push(g * lerp(1, 1.5, r), g * lerp(1.18, 1.45, r), g * lerp(0.85, 1.5, r));
      }
    for (let j = 0; j < nz; j++)
      for (let i = 0; i < nx; i++) {
        const a = j * (nx + 1) + i,
          b = a + 1,
          c = a + nx + 1;
        I.push(a, b, c, b, c + 1, c);
      }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
    g.setIndex(I);
    g.computeVertexNormals();
    add(g, std({ map: mudT, vertexColors: true, roughness: 0.85 }));
  }
  // budova
  const lit = [],
    brick = (w, h, cols, rows, arch) => {
      const px = min(2048, cols * 128),
        py = rows * 150,
        em = document.createElement('canvas');
      em.width = px;
      em.height = py;
      const e = em.getContext('2d');
      e.fillStyle = '#000';
      e.fillRect(0, 0, px, py);
      const map = canvas(px, py, (x) => {
        x.fillStyle = '#6a6560';
        x.fillRect(0, 0, px, py);
        for (let j = 0; j < py / 9; j++)
          for (let i = 0; i < px / 22 + 1; i++) {
            const g = rr(0.72, 1.12);
            x.fillStyle = `rgb(${(104 * g) | 0},${(94 * g) | 0},${(88 * g) | 0})`;
            x.fillRect(i * 22 - (j % 2) * 11, j * 9, 21, 8);
          }
        for (let i = 0; i < 60; i++) {
          const X = rnd() * px,
            g = x.createLinearGradient(0, 0, 0, py);
          g.addColorStop(0, 'rgba(10,12,14,.35)');
          g.addColorStop(1, 'rgba(10,12,14,0)');
          x.fillStyle = g;
          x.fillRect(X, 0, rr(6, 40), py * rr(0.3, 1));
        }
        for (let r = 0; r < rows; r++)
          for (let c = 0; c < cols; c++) {
            const X = ((c + 0.5) * px) / cols,
              Y = (r + 0.5) * 150,
              ww = 24,
              hh = 46;
            const path = (q, g) => {
              q.beginPath();
              q.moveTo(X - ww - g, Y + hh + g);
              q.lineTo(X - ww - g, Y - hh + ww);
              q.arc(X, Y - hh + ww, ww + g, PI, 0);
              q.lineTo(X + ww + g, Y + hh + g);
              q.closePath();
            };
            x.fillStyle = '#8d8478';
            path(x, 7);
            x.fill();
            x.fillStyle = '#0c0f16';
            path(x, 0);
            x.fill();
            const on = rnd() < 0.13;
            if (on) {
              e.fillStyle = rnd() < 0.75 ? '#e8a13c' : '#9fc0a0';
              path(e, 0);
              e.fill();
            }
            x.strokeStyle = e.strokeStyle = '#17181b';
            for (const q of [x, e]) {
              q.lineWidth = 3;
              q.beginPath();
              for (const k of [-0.5, 0, 0.5]) {
                q.moveTo(X + k * ww * 1.3, Y - hh);
                q.lineTo(X + k * ww * 1.3, Y + hh);
              }
              q.moveTo(X - ww, Y);
              q.lineTo(X + ww, Y);
              q.moveTo(X - ww, Y + 24);
              q.lineTo(X + ww, Y + 24);
              q.stroke();
            }
          }
      });
      const et = new THREE.CanvasTexture(em);
      et.colorSpace = THREE.SRGBColorSpace;
      const m = std({ map, emissiveMap: et, emissive: 0xffffff, emissiveIntensity: 1.7, roughness: 0.75 });
      lit.push(m);
      return m;
    };
  const B = new THREE.Group();
  B.position.set(0, 8.7, -74);
  S.add(B);
  const dk = std({ color: 0x24272d, roughness: 0.55 }),
    st = std({ color: 0x5e5a55 });
  const block = (w, h, d, x, z, cols, rows, roof) => {
    const f = brick(w, h, cols, rows),
      s = brick(d, h, max(2, (cols / 3) | 0), rows);
    const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [s, s, dk, dk, f, f]);
    o.position.set(x, h / 2 - 0.6, z);
    B.add(o);
    box(w + 0.8, 0.5, d + 0.8, st, x, h - 0.6, z, B);
    const sh = new THREE.Shape();
    sh.moveTo(-d / 2 - 0.6, 0);
    sh.lineTo(d / 2 + 0.6, 0);
    sh.lineTo(0, roof);
    const g = new THREE.ExtrudeGeometry(sh, { depth: w + 0.6, bevelEnabled: false });
    g.rotateY(PI / 2);
    add(g, dk, x - w / 2 - 0.3, h - 0.4, z, B);
  };
  const spire = (r, h, x, y, z) => {
    const o = add(new THREE.ConeGeometry(r, h, 4), dk, x, y + h / 2, z, B);
    o.rotation.y = PI / 4;
    add(new THREE.CylinderGeometry(0.05, 0.08, 2.6, 6), dk, x, y + h + 1, z, B);
    return o;
  };
  block(30, 14, 12, -20, 0, 11, 4, 6);
  block(30, 14, 12, 20, 0, 11, 4, 6);
  block(13, 12, 22, -38, 5, 5, 3, 6);
  block(13, 12, 22, 38, 5, 5, 3, 6);
  {
    const f = brick(11, 25, 3, 7),
      o = new THREE.Mesh(new THREE.BoxGeometry(11, 25, 11), [f, f, dk, dk, f, f]);
    o.position.set(0, 12, 3);
    B.add(o);
    box(12.4, 0.8, 12.4, st, 0, 24.6, 3, B);
    spire(9.2, 14, 0, 25, 3);
    for (const x of [-5.6, 5.6]) for (const z of [-2.6, 8.6]) spire(1.5, 5, x, 25, z);
  }
  for (const x of [-32, 32]) {
    const f = brick(6, 19, 2, 5),
      o = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.4, 19, 16), [f, dk, dk]);
    o.position.set(x, 9, 7);
    B.add(o);
    add(new THREE.ConeGeometry(4.4, 8, 16), dk, x, 22.5, 7, B);
  }
  for (const x of [-26, -13, 13, 27]) box(1.4, 5, 1.4, st, x, 18, 0, B);
  box(4.2, 5.4, 0.8, dk, 0, 2.2, 8.7, B);
  {
    const m = std({ color: 0x120d0a, emissive: 0xe89a3a, emissiveIntensity: 0.9 });
    box(0.5, 0.8, 0.3, m, -2.9, 4, 8.9, B);
    box(0.5, 0.8, 0.3, m, 2.9, 4, 8.9, B);
  }
  {
    const c = canvas(256, 256, (x) => {
      x.fillStyle = '#e9dfc0';
      x.beginPath();
      x.arc(128, 128, 122, 0, 7);
      x.fill();
      x.strokeStyle = '#1a1a1a';
      x.lineWidth = 10;
      x.stroke();
      x.lineWidth = 8;
      for (let i = 0; i < 12; i++) {
        const a = (i * PI) / 6;
        x.beginPath();
        x.moveTo(128 + 96 * cos(a), 128 + 96 * sin(a));
        x.lineTo(128 + 112 * cos(a), 128 + 112 * sin(a));
        x.stroke();
      }
      x.lineWidth = 12;
      x.beginPath();
      x.moveTo(128, 128);
      x.lineTo(128, 44);
      x.moveTo(128, 128);
      x.lineTo(90, 78);
      x.stroke();
    });
    add(
      new THREE.CircleGeometry(2, 32),
      new THREE.MeshBasicMaterial({ map: c, color: new THREE.Color(0.75, 0.62, 0.38) }),
      0,
      21.4,
      8.56,
      B,
    );
  }
  // brána, plot, tabuľa
  const iron = std({ color: 0x15171b, metalness: 0.7, roughness: 0.4 }),
    gz = -13,
    D = new THREE.Object3D(),
    inst = (g, m, L) => {
      const o = new THREE.InstancedMesh(g, m, L.length);
      L.forEach(([x, y, z, s = 1], i) => {
        D.position.set(x, y, z);
        D.rotation.set(0, 0, 0);
        D.scale.set(1, s, 1);
        D.updateMatrix();
        o.setMatrixAt(i, D.matrix);
      });
      o.frustumCulled = false;
      S.add(o);
    };
  {
    const L = [],
      T = [];
    const gx = rx(gz);
    for (let x = -46; x < 46; x += 0.34) {
      if (abs(x - gx) < 3.1) continue;
      const y = gy(x, gz);
      L.push([x, y + 1.25, gz]);
      T.push([x, y + 2.62, gz]);
    }
    inst(new THREE.CylinderGeometry(0.022, 0.022, 2.5, 6), iron, L);
    inst(new THREE.ConeGeometry(0.05, 0.2, 5), iron, T);
    for (const s of [-1, 1])
      for (const h of [0.35, 2.2])
        for (let k = 0; k < 14; k++) {
          const x0 = gx + s * (3.1 + k * 3.1),
            x1 = x0 + s * 3.1,
            y0 = gy(x0, gz) + h,
            y1 = gy(x1, gz) + h,
            o = box(3.15, 0.05, 0.04, iron, (x0 + x1) / 2, (y0 + y1) / 2, gz);
          o.rotation.z = Math.atan2((y1 - y0) * s, 3.1);
        }
    for (const s of [-1, 1]) {
      const x = gx + s * 3.1,
        y = gy(x, gz);
      box(0.9, 4.4, 0.9, st, x, y + 2, gz);
      box(1.15, 0.25, 1.15, st, x, y + 4.3, gz);
      add(new THREE.SphereGeometry(0.32, 16, 12), st, x, y + 4.7, gz);
      const g = new THREE.Group();
      g.position.set(x - s * 0.45, y, gz);
      g.rotation.y = s * 1.15;
      S.add(g);
      for (let k = 0; k < 8; k++)
        add(new THREE.CylinderGeometry(0.024, 0.024, 3 + 0.5 * sin(((k / 7) * PI) / 2), 6), iron, -s * (0.1 + k * 0.33), 1.6, 0, g);
      for (const h of [0.3, 1.5, 2.9]) box(2.45, 0.06, 0.05, iron, -s * 1.25, h, 0, g);
    }
    const sg = canvas(1536, 384, (x, w, h) => {
        x.fillStyle = '#1b1d22';
        x.fillRect(0, 0, w, h);
        x.strokeStyle = '#8c7a4e';
        x.lineWidth = 14;
        x.strokeRect(16, 16, w - 32, h - 32);
        x.fillStyle = '#d9c68c';
        x.textAlign = 'center';
        x.textBaseline = 'middle';
        x.font = '700 190px Georgia,"Times New Roman",serif';
        x.fillText('CRAZY HILL', w / 2, 158, w - 120);
        x.font = '600 74px Georgia,"Times New Roman",serif';
        x.fillText('CORRECTIONAL CENTRE', w / 2, 300, w - 160);
      }),
      y = gy(gx, gz) + 4.75;
    const p = add(
      new THREE.PlaneGeometry(6.6, 1.65),
      std({ map: sg, roughness: 0.5, emissiveMap: sg, emissive: 0xffffff, emissiveIntensity: 0.3 }),
      gx,
      y + 0.35,
      gz + 0.1,
    );
    box(6.7, 1.75, 0.12, iron, gx, y + 0.35, gz);
    S.sign = p;
  }
  // svetlo lámp pri bráne
  const gl0 = new THREE.PointLight(new THREE.Color(1, 0.74, 0.42), 26, 16, 1.6);
  gl0.position.set(rx(gz) + 1.4, gy(rx(gz), gz) + 3.6, gz + 4.2);
  S.add(gl0);
  for (const s of [-1, 1]) {
    const m = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 2.1, 1) });
    box(0.24, 0.4, 0.24, m, rx(gz) + s * 3.1, gy(rx(gz) + s * 3.1, gz) + 3.2, gz + 0.62);
    box(0.32, 0.07, 0.32, iron, rx(gz) + s * 3.1, gy(rx(gz) + s * 3.1, gz) + 3.45, gz + 0.62);
  }
  // suché stromy
  {
    const tm = std({ color: 0x1a1714 }),
      limb = (a, b, r1, r2) => {
        const o = new THREE.Mesh(new THREE.CylinderGeometry(r2, r1, a.distanceTo(b), 6), tm);
        o.position.copy(a).lerp(b, 0.5);
        o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
        S.add(o);
      },
      grow = (p, d, L, r, n) => {
        const q = p.clone().addScaledVector(d, L);
        limb(p, q, r, r * 0.7);
        if (n)
          for (let k = 0; k < (n > 2 ? 3 : 2); k++)
            grow(
              q,
              d
                .clone()
                .add(new THREE.Vector3(rr(-0.8, 0.8), rr(-0.1, 0.5), rr(-0.8, 0.8)))
                .normalize(),
              L * rr(0.6, 0.85),
              r * 0.62,
              n - 1,
            );
      };
    for (const [x, z, s] of [
      [-8.5, -7, 1],
      [9.5, -9.5, 1.15],
      [-15, -22, 1.4],
      [17, -26, 1.5],
      [-6.8, 3, 0.8],
    ])
      grow(new THREE.Vector3(x, gy(x, z) - 0.1, z), new THREE.Vector3(rr(-0.1, 0.1), 1, rr(-0.1, 0.1)).normalize(), 1.9 * s, 0.2 * s, 4);
  }
  // dodávka
  const van = new THREE.Group();
  S.add(van);
  {
    const wh = std({ color: 0xc9cdd2, roughness: 0.28, metalness: 0.1 }),
      gl = std({ color: 0x07090c, roughness: 0.08, metalness: 0.3 }),
      bk = std({ color: 0x101114, roughness: 0.7 }),
      re = std({ color: 0x9c2a1e, roughness: 0.4 });
    const sh = new THREE.Shape(),
      Q = [
        [-2.6, 0.42],
        [2.35, 0.42],
        [2.62, 0.55],
        [2.62, 1.05],
        [2.3, 1.22],
        [1.55, 2.18],
        [1.25, 2.34],
        [-2.45, 2.4],
        [-2.6, 2.25],
      ];
    sh.moveTo(...Q[0]);
    for (const q of Q.slice(1)) sh.lineTo(...q);
    sh.closePath();
    const g = new THREE.ExtrudeGeometry(sh, { depth: 1.84, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.08, bevelSegments: 5 });
    g.translate(0, 0, -0.92);
    add(g, wh, 0, 0, 0, van);
    const pl = (pts, z) => {
      const s = new THREE.Shape();
      s.moveTo(...pts[0]);
      for (const q of pts.slice(1)) s.lineTo(...q);
      for (const k of [1, -1]) {
        const m = add(new THREE.ShapeGeometry(s), gl.clone(), 0, 0, k * z, van);
        m.material.side = 2;
      }
    };
    pl(
      [
        [0.55, 1.32],
        [2.06, 1.32],
        [1.48, 2.08],
        [0.55, 2.12],
      ],
      1.004,
    );
    const ws = add(new THREE.PlaneGeometry(1.66, 1.16), gl, 1.985, 1.735, 0, van);
    ws.rotation.set(0, PI / 2, 0);
    ws.rotateX(-0.655);
    ws.position.x += 0.075;
    ws.position.y += 0.05;
    for (const k of [1, -1]) {
      box(3.0, 0.16, 0.02, re, -0.95, 1.02, k * 1.004, van);
      for (let i = 0; i < 2; i++) {
        box(0.9, 0.5, 0.015, gl, -0.35 - i * 1.15, 1.72, k * 1.003, van);
        for (let j = 0; j < 6; j++)
          add(new THREE.CylinderGeometry(0.012, 0.012, 0.52, 6), iron, -0.72 - i * 1.15 + j * 0.148, 1.72, k * 1.03, van);
      }
      for (const x of [-1.65, 1.62]) {
        const w = new THREE.Group();
        w.position.set(x, 0.37, k * 0.86);
        van.add(w);
        const t = add(new THREE.CylinderGeometry(0.37, 0.37, 0.24, 28), bk, 0, 0, 0, w);
        t.rotation.x = PI / 2;
        const r = add(
          new THREE.CylinderGeometry(0.21, 0.21, 0.25, 16),
          std({ color: 0x9a9da2, metalness: 0.8, roughness: 0.35 }),
          0,
          0,
          0,
          w,
        );
        r.rotation.x = PI / 2;
        (van.w ||= []).push(w);
      }
    }
    const hl = new THREE.MeshBasicMaterial({ color: new THREE.Color(6, 5.4, 4) }),
      tl = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 0.06, 0.04) });
    for (const k of [1, -1]) {
      box(0.04, 0.17, 0.32, hl, 2.7, 0.86, k * 0.7, van);
      box(0.04, 0.3, 0.14, tl, -2.69, 1.1, k * 0.82, van);
    }
    box(0.05, 0.22, 1.0, bk, 2.7, 0.6, 0, van);
    const nt = canvas(512, 128, (x, w, h) => {
      x.fillStyle = '#9c2a1e';
      x.font = '800 78px "Avenir Next","Segoe UI",Roboto,sans-serif';
      x.textAlign = 'center';
      x.textBaseline = 'middle';
      x.fillText('CRAZY HILL', w / 2, h / 2);
    });
    for (const k of [1, -1]) {
      const p = add(
        new THREE.PlaneGeometry(1.7, 0.42),
        new THREE.MeshStandardMaterial({ map: nt, transparent: true, roughness: 0.4 }),
        -1.0,
        1.32,
        k * 1.012,
        van,
      );
      if (k < 0) p.rotation.y = PI;
    }
    const sp = new THREE.SpotLight(new THREE.Color(1, 0.92, 0.74), 260, 46, 0.46, 0.55, 1.7);
    sp.position.set(2.75, 0.9, 0);
    sp.target.position.set(16, 0.3, 0);
    van.add(sp, sp.target);
    const gT = canvas(128, 128, (x) => {
      const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
      g.addColorStop(0, 'rgba(255,240,205,1)');
      g.addColorStop(0.25, 'rgba(255,235,195,.35)');
      g.addColorStop(1, 'rgba(255,235,195,0)');
      x.fillStyle = g;
      x.fillRect(0, 0, 128, 128);
    });
    for (const k of [1, -1]) {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: gT, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.8 }));
      s.scale.setScalar(1.5);
      s.position.set(2.82, 0.86, k * 0.7);
      van.add(s);
    }
  }
  // dážď
  const NR = low ? 1100 : 2200,
    rp = new Float32Array(NR * 6),
    rs = Array.from({ length: NR }, () => [rr(-11, 11), rnd() * 13, rr(-13, 11), rr(0.75, 1.2)]),
    rg = new THREE.BufferGeometry();
  rg.setAttribute('position', new THREE.BufferAttribute(rp, 3));
  const rainM = new THREE.LineBasicMaterial({ color: 0x9fb4d8, transparent: true, opacity: 0.34, depthWrite: false }),
    rain = new THREE.LineSegments(rg, rainM);
  rain.frustumCulled = false;
  S.add(rain);
  // blesky
  const boltM = new THREE.MeshBasicMaterial({
      color: new THREE.Color(5, 5.6, 7),
      fog: false,
      side: 2,
      transparent: true,
      blending: THREE.AdditiveBlending,
    }),
    bolts = Array.from({ length: 5 }, (_, b) => {
      const P = [],
        I = [];
      const rib = (x, y, z, L, w, d, n) => {
        let k0 = P.length / 3;
        for (let k = 0; k <= n; k++) {
          const q = w * (1 - (0.75 * k) / n);
          P.push(x - q, y, z, x + q, y, z);
          if (k < n) {
            const a = k0 + k * 2;
            I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
          }
          if (d && rnd() < 0.22) rib(x, y, z, L * 0.35, w * 0.45, 0, 7);
          x += rr(-1, 1) * L * 0.055 + (d ? 0 : L * 0.05 * (b % 2 ? 1 : -1));
          y -= L / n;
        }
      };
      const x = [-46, 34, -14, 60, 16][b];
      rib(x, 92, -120, 78, 0.55, 1, 22);
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
      g.setIndex(I);
      const o = add(g, boltM);
      o.visible = false;
      return o;
    });
  const strikes = [0.5, 2.9, 5.2, 7.1, 9.5, 11.7, 13.4, 16.5, 19.2, 22.4];
  let hitN = 0;
  // prostredie pre odrazy
  const es = new THREE.Scene();
  es.background = new THREE.Color(0.035, 0.048, 0.085);
  {
    const a = new THREE.Mesh(
      new THREE.SphereGeometry(4, 16, 12),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 0.62, 1), side: 2 }),
    );
    a.position.set(-10, 16, 8);
    es.add(a);
    const b = new THREE.Mesh(
      new THREE.SphereGeometry(2, 12, 8),
      new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 2.6, 1.8), side: 2 }),
    );
    b.position.set(10, 0, 10);
    es.add(b);
  }
  const env = pm.fromScene(es, 0, 0.1, 60).texture;
  for (const o of [iron, dk, st]) {
    o.envMap = env;
  }
  van.traverse((o) => {
    if (o.material && o.material.isMeshStandardMaterial) {
      o.material.envMap = env;
      o.material.envMapIntensity = 1.6;
    }
  });
  const V = new THREE.Vector3(),
    L = new THREE.Vector3();
  let zz = [];
  return {
    scene: S,
    cam,
    W,
    env,
    gy,
    rx,
    van,
    stop: [rx(-6) - 2.6, -5.2],
    reset() {
      hitN = 0;
      for (const b of bolts) b.visible = false;
    },
    update(t, dt, asp, kid) {
      let thunder = 0,
        f = 0,
        lk = -1;
      strikes.forEach((s, i) => {
        const u = t - s;
        if (u > 0 && u < 0.55) {
          const k = u < 0.09 ? 1 : u < 0.16 ? 0.15 : u < 0.3 ? 0.9 : (1 - (u - 0.3) / 0.25) * 0.5;
          if (k > f) {
            f = k;
            lk = i;
          }
        }
        if (u > 0 && hitN <= i) {
          hitN = i + 1;
          thunder = 1;
        }
      });
      bolts.forEach((b, i) => (b.visible = lk >= 0 && lk % 5 === i && f > 0.3));
      fl.intensity = 10 * f;
      hemi.intensity = 1.5 + 2.4 * f;
      skyM.color.setScalar(0.24 + 1.0 * f);
      S.fog.color.setRGB(0.02 + 0.1 * f, 0.027 + 0.12 * f, 0.045 + 0.17 * f);
      sky.rotation.y = t * 0.006;
      const vt = ss(0, 1, cl(t / 4.6)),
        z = lerp(30, -5.6, 1 - (1 - cl(t / 4.8)) ** 2),
        x = rx(z) + lerp(0, -1.9, ss(6, -5, z)),
        z2 = z - 0.4,
        x2 = rx(z2) + lerp(0, -1.9, ss(6, -5, z2));
      const mv = V.set(x, gy(x, z), z).distanceTo(van.position);
      van.position.copy(V);
      van.position.y += 0.015 * sin(t * 23) * (1 - vt);
      van.rotation.set(0, Math.atan2(z - z2, x2 - x), 0);
      van.rotation.z = Math.atan2(gy(x2, z2) - gy(x, z), 0.4) * 0.9;
      for (const w of van.w) w.rotation.z -= min(0.5, mv / 0.37);
      let s;
      if (t < 4.7) {
        s = 0;
        V.set(lerp(5.6, 4.6, t / 4.7), lerp(1.5, 2.3, t / 4.7), lerp(15.5, 11, t / 4.7));
        L.set(lerp(0.2, -0.3, t / 4.7), asp < 1 ? 6.2 : 5.2, -22);
        cam.fov = asp < 1 ? 66 : 50;
      } else if (t < 9.3) {
        s = 1;
        const u = (t - 4.7) / 4.6;
        V.set(kid[0] + lerp(0.5, 0.2, u), kid[1] + lerp(0.72, 0.55, u), kid[2] + lerp(3.6, 2.9, u));
        L.set(kid[0] - 0.1, kid[1] + lerp(2.8, 4.2, u), kid[2] - 9);
        cam.fov = asp < 1 ? 66 : 52;
      } else if (t < 13.6) {
        s = 2;
        const u = (t - 9.3) / 4.3;
        V.set(kid[0] + 0.5, kid[1] + 1.06, kid[2] - lerp(1.85, 1.6, u));
        L.set(kid[0], kid[1] + 0.92, kid[2]);
        cam.fov = asp < 1 ? 56 : 42;
      } else {
        s = 3;
        const u = cl((t - 13.6) / 6);
        V.set(lerp(1.5, 3.5, u), lerp(3, 7.5, u), lerp(9, 17, u));
        L.set(0, lerp(9, 13, u), -50);
        cam.fov = asp < 1 ? 68 : 48;
      }
      cam.aspect = asp;
      cam.position.copy(V);
      cam.lookAt(L);
      cam.updateProjectionMatrix();
      cam.updateMatrixWorld();
      for (let i = 0; i < NR; i++) {
        const r = rs[i],
          y = ((((r[1] - t * 15 * r[3]) % 13) + 13) % 13) - 4,
          k = i * 6;
        rp[k] = cam.position.x + r[0];
        rp[k + 1] = cam.position.y + y;
        rp[k + 2] = cam.position.z + r[2];
        rp[k + 3] = rp[k] + 0.05;
        rp[k + 4] = rp[k + 1] + 0.42 * r[3];
        rp[k + 5] = rp[k + 2];
      }
      rg.attributes.position.needsUpdate = true;
      rainM.opacity = 0.26 + 0.4 * f;
      return thunder;
    },
  };
}
