// Krajina za oknom, ako ju vidno ďalekohľadom. Vlastná scéna (Y hore), oko je v bode (0, EYE, 0) a pozerá sa k -Z.
import * as THREE from './three.module.min.js';
const { sin, cos, PI, min, max, abs, hypot, atan2 } = Math,
  TAU = PI * 2;
const clamp = (x, a = 0, b = 1) => min(b, max(a, x)),
  lerp = (a, b, t) => a + (b - a) * t,
  ss = (a, b, x) => {
    x = clamp((x - a) / (b - a));
    return x * x * (3 - 2 * x);
  };
let seed = 7;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647,
  rr = (a, b) => a + (b - a) * rnd();
const H2 = (x, y) => {
  const s = sin(x * 127.1 + y * 311.7) * 43758.5453;
  return s - Math.floor(s);
};
const n2 = (x, y) => {
  const i = Math.floor(x),
    j = Math.floor(y),
    u = x - i,
    v = y - j,
    a = u * u * (3 - 2 * u),
    b = v * v * (3 - 2 * v);
  return lerp(lerp(H2(i, j), H2(i + 1, j), a), lerp(H2(i, j + 1), H2(i + 1, j + 1), a), b);
};
const fbm = (x, y, o = 4) => {
  let s = 0,
    a = 0.5;
  for (let k = 0; k < o; k++) {
    s += a * n2(x, y);
    x = x * 2.03 + 11;
    y = y * 2.03 + 7;
    a *= 0.5;
  }
  return s;
};
export const EYE = 5.2;
export const ground = (x, z) => {
  const d = -z;
  return (
    0.5 * (fbm(x / 26, z / 26, 2) - 0.37) * ss(10, 30, d) +
    ss(125, 620, d) * (34 + 95 * (fbm(x / 210 + 3, z / 210, 3) - 0.2)) +
    ss(90, 190, d) * 5 * fbm(x / 60, z / 60, 2)
  );
};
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
const road = [
  [-60, -30],
  [-34, -37],
  [-12, -42.5],
  [10, -47],
  [34, -56],
  [60, -72],
  [92, -96],
];
const roadZ = (x) => {
  for (let i = 0; i < road.length - 1; i++)
    if (x <= road[i + 1][0]) {
      const a = road[max(0, i - 1)],
        b = road[i],
        c = road[i + 1],
        d = road[min(road.length - 1, i + 2)],
        t = clamp((x - b[0]) / (c[0] - b[0])),
        m1 = ((c[1] - a[1]) / (c[0] - a[0])) * (c[0] - b[0]),
        m2 = ((d[1] - b[1]) / (d[0] - b[0])) * (c[0] - b[0]),
        t2 = t * t,
        t3 = t2 * t;
      return (2 * t3 - 3 * t2 + 1) * b[1] + (t3 - 2 * t2 + t) * m1 + (3 * t2 - 2 * t3) * c[1] + (t3 - t2) * m2;
    }
  return road.at(-1)[1];
};

export function createOutside({ gang, clips, makeRig, pose, sample, applyPose, lowEnd }) {
  const S = new THREE.Scene(),
    cam = new THREE.PerspectiveCamera(20, 1, 0.5, 1600);
  cam.position.set(0, EYE, 0);
  cam.rotation.order = 'YXZ';
  const haze = new THREE.Color(0.66, 0.74, 0.82);
  S.fog = new THREE.Fog(haze, 60, 980);
  S.background = haze;
  const sun = new THREE.DirectionalLight(new THREE.Color(1, 0.9, 0.74), 4.6),
    sd = new THREE.Vector3(0.72, 0.52, 0.34).normalize();
  sun.target.position.set(6, 0, -52);
  sun.position.copy(sun.target.position).addScaledVector(sd, 70);
  S.add(sun, sun.target);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -26, right: 26, top: 22, bottom: -22, near: 5, far: 140 });
  sun.shadow.bias = -0.0006;
  sun.shadow.normalBias = 0.03;
  S.add(new THREE.HemisphereLight(new THREE.Color(0.62, 0.76, 1), new THREE.Color(0.36, 0.36, 0.24), 2.1));
  const std = (p) => new THREE.MeshStandardMaterial({ roughness: 0.9, ...p }),
    add = (g, m, x = 0, y = 0, z = 0, ry = 0) => {
      const o = new THREE.Mesh(g, m);
      o.position.set(x, y, z);
      o.rotation.y = ry;
      o.castShadow = o.receiveShadow = true;
      S.add(o);
      return o;
    };
  // obloha
  {
    const t = canvas(1024, 512, (x, w, h) => {
        const im = x.createImageData(w, h);
        for (let j = 0; j < h; j++)
          for (let i = 0; i < w; i++) {
            const v = 1 - j / h,
              c = clamp((fbm((i / w) * 9, v * 11 + 2, 5) - 0.47 + 0.05 * v) * 4.2) * ss(0.02, 0.2, v) * 0.95,
              b = [lerp(214, 92, v ** 0.7), lerp(222, 146, v ** 0.7), lerp(226, 208, v ** 0.7)];
            im.data.set([lerp(b[0], 250, c), lerp(b[1], 247, c), lerp(b[2], 242, c), 255], (j * w + i) * 4);
          }
        x.putImageData(im, 0, 0);
      }),
      g = new THREE.CylinderGeometry(1300, 1300, 620, 40, 1, true, PI * 0.55, PI * 0.9);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: t, side: 2, fog: false, color: new THREE.Color(1.25, 1.25, 1.25) }));
    m.position.y = 285;
    m.rotation.y = 0;
    S.add(m);
  }
  // terén
  const grassT = canvas(
    512,
    512,
    (x, w, h) => {
      x.fillStyle = '#b9b9b0';
      x.fillRect(0, 0, w, h);
      for (let i = 0; i < 15000; i++) {
        const a = rr(-0.6, 0.6) - PI / 2,
          l = rr(4, 15),
          px = rnd() * w,
          py = rnd() * h,
          c = (120 + rnd() * 135) | 0;
        x.strokeStyle = `rgba(${c},${c},${(c * 0.86) | 0},.5)`;
        x.lineWidth = rr(0.6, 1.7);
        for (const dx of [0, w, -w]) {
          x.beginPath();
          x.moveTo(px + dx, py);
          x.lineTo(px + dx + cos(a) * l, py + sin(a) * l);
          x.stroke();
        }
      }
    },
    true,
  );
  {
    const nx = 150,
      nz = 190,
      P = [],
      C = [],
      U = [],
      I = [],
      c = new THREE.Color();
    for (let j = 0; j <= nz; j++) {
      const d = 4 + 900 * (j / nz) ** 2.5;
      for (let i = 0; i <= nx; i++) {
        const x = ((i / nx) * 2 - 1) * (30 + d * 0.85),
          z = -d,
          y = ground(x, z);
        P.push(x, y, z);
        U.push(x / 2.6, z / 2.6);
        const a = fbm(x / 14, z / 14, 3),
          f = fbm(x / 90 + 40, z / 70, 2),
          fo = ss(0.4, 0.52, fbm(x / 130 + 9, z / 130 + 4, 3)) * ss(230, 330, d);
        c.setRGB(0.2 + 0.13 * a, 0.3 + 0.13 * a, 0.075 + 0.05 * a);
        if (d > 95) {
          const k = ss(95, 130, d),
            t = Math.floor(f * 9) % 3;
          c.lerp(
            t === 0 ? new THREE.Color(0.46, 0.4, 0.17) : t === 1 ? new THREE.Color(0.24, 0.36, 0.09) : new THREE.Color(0.33, 0.39, 0.13),
            k * 0.75,
          );
        }
        c.lerp(new THREE.Color(0.055, 0.1, 0.04), fo);
        C.push(c.r, c.g, c.b);
      }
    }
    for (let j = 0; j < nz; j++)
      for (let i = 0; i < nx; i++) {
        const a = j * (nx + 1) + i,
          b = a + 1,
          e = a + nx + 1;
        I.push(a, b, e, b, e + 1, e);
      }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    g.setIndex(I);
    g.computeVertexNormals();
    const m = add(g, std({ map: grassT, vertexColors: true, roughness: 1 }));
    m.castShadow = false;
  }
  // cesta
  {
    const t = canvas(
        256,
        512,
        (x, w, h) => {
          const im = x.createImageData(w, h);
          for (let j = 0; j < h; j++)
            for (let i = 0; i < w; i++) {
              const u = i / w,
                g = H2(i * 0.73, j * 0.91),
                tr = ss(0.1, 0.0, abs(u - 0.28)) + ss(0.1, 0, abs(u - 0.72)),
                b = 118 + 52 * g + 20 * n2(i / 20, j / 26) + tr * 16,
                e = ss(0, 0.1, u + 0.06 * (n2(j / 14, 3) - 0.5)) * ss(1, 0.9, u + 0.06 * (n2(j / 14, 9) - 0.5));
              im.data.set([b, b * 0.95, b * 0.86, 255 * e], (j * w + i) * 4);
            }
          x.putImageData(im, 0, 0);
        },
        true,
      ),
      P = [],
      U = [],
      I = [];
    const N = 90;
    for (let k = 0; k <= N; k++) {
      const x = -60 + (152 * k) / N,
        z = roadZ(x),
        s = roadZ(x + 0.5) - roadZ(x - 0.5),
        L = hypot(1, s),
        nx = -s / L,
        nz = 1 / L;
      for (const e of [-1.9, 1.9]) {
        const X = x + nx * e,
          Z = z + nz * e;
        P.push(X, ground(X, Z) + 0.035, Z);
        U.push(e < 0 ? 0 : 1, (x * L) / 5);
      }
      if (k < N) {
        const a = k * 2;
        I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    g.setIndex(I);
    g.computeVertexNormals();
    const m = add(g, std({ map: t, transparent: true, polygonOffset: true, polygonOffsetFactor: -2, side: 2 }));
    m.castShadow = false;
  }
  const D = new THREE.Object3D(),
    inst = (g, m, L, sh = true) => {
      const o = new THREE.InstancedMesh(g, m, L.length);
      L.forEach(([x, y, z, s = 1, r = 0, sx = 1], i) => {
        D.position.set(x, y, z);
        D.rotation.set(0, r, 0);
        D.scale.set(s * sx, s, s * sx);
        D.updateMatrix();
        o.setMatrixAt(i, D.matrix);
      });
      o.castShadow = sh;
      o.receiveShadow = true;
      o.frustumCulled = false;
      S.add(o);
      return o;
    };
  // tráva pri ceste
  {
    const t = canvas(256, 128, (x, w, h) => {
        for (let i = 0; i < 150; i++) {
          const px = rr(8, w - 8),
            l = rr(40, 118),
            b = rr(-26, 26);
          x.strokeStyle = `rgb(${rr(70, 140) | 0},${rr(100, 160) | 0},${rr(30, 62) | 0})`;
          x.lineWidth = rr(1, 3);
          x.beginPath();
          x.moveTo(px, h);
          x.quadraticCurveTo(px, h - l * 0.6, px + b, h - l);
          x.stroke();
        }
      }),
      g = new THREE.PlaneGeometry(0.55, 0.26);
    g.translate(0, 0.12, 0);
    const n = g.attributes.normal;
    for (let i = 0; i < n.count; i++) n.setXYZ(i, 0, 1, 0.2);
    const L = [];
    for (let k = 0; k < (lowEnd ? 2600 : 5200); k++) {
      const x = rr(-26, 40),
        z = roadZ(x) + (rnd() < 0.5 ? -1 : 1) * rr(1.75, 9) ** 1;
      L.push([x, ground(x, z), z, rr(0.6, 1.5), rr(-0.7, 0.7)]);
    }
    inst(g, std({ map: t, alphaTest: 0.35, side: 2, roughness: 1 }), L, false);
  }
  // stromy
  const leafT = (sp) =>
    canvas(256, 256, (x, w, h) => {
      for (let i = 0; i < (sp ? 420 : 330); i++) {
        const a = rnd() * TAU,
          r = Math.sqrt(rnd()) * 112,
          px = 128 + cos(a) * r,
          py = 128 + sin(a) * r * (sp ? 0.55 : 1),
          g = rr(0.65, 1.15);
        x.save();
        x.translate(px, py);
        x.rotate(sp ? rr(-0.5, 0.5) + PI / 2 : rnd() * TAU);
        x.fillStyle = sp ? `rgb(${(46 * g) | 0},${(74 * g) | 0},${(42 * g) | 0})` : `rgb(${(88 * g) | 0},${(116 * g) | 0},${(44 * g) | 0})`;
        x.beginPath();
        sp ? x.ellipse(0, 0, 2.2, rr(12, 24), 0, 0, TAU) : x.ellipse(0, 0, rr(4, 7), rr(8, 13), 0, 0, TAU);
        x.fill();
        x.restore();
      }
    });
  const crown = (n, f, size) => {
    const P = [],
      Nn = [],
      U = [],
      I = [],
      q = new THREE.Quaternion(),
      v = new THREE.Vector3(),
      e = new THREE.Euler();
    for (let k = 0; k < n; k++) {
      const [c, no, s] = f(k);
      e.set(rr(-1, 1), rnd() * TAU, rr(-0.6, 0.6));
      q.setFromEuler(e);
      const b = P.length / 3;
      for (const [a, d] of [
        [-1, -1],
        [1, -1],
        [1, 1],
        [-1, 1],
      ]) {
        v.set(a * size * s, d * size * s, 0).applyQuaternion(q);
        P.push(c[0] + v.x, c[1] + v.y, c[2] + v.z);
        Nn.push(...no);
        U.push(a * 0.5 + 0.5, d * 0.5 + 0.5);
      }
      I.push(b, b + 1, b + 2, b, b + 2, b + 3);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(Nn, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    g.setIndex(I);
    return g;
  };
  const lobes = Array.from({ length: 7 }, (_, i) => [rr(-1.5, 1.5), 4.6 + rr(-1.2, 1.7), rr(-1.5, 1.5), rr(1.3, 2.1)]),
    dec = crown(
      230,
      () => {
        const l = lobes[(rnd() * 7) | 0],
          u = rnd() * TAU,
          w = rr(-0.8, 1),
          r = Math.sqrt(1 - w * w),
          n = [cos(u) * r, w, sin(u) * r];
        return [
          [l[0] + n[0] * l[3] * 0.9, l[1] + n[1] * l[3] * 0.9, l[2] + n[2] * l[3] * 0.9],
          [n[0] * 0.8, 0.35 + n[1] * 0.8, n[2] * 0.8],
          rr(0.8, 1.25),
        ];
      },
      0.62,
    ),
    spr = crown(
      150,
      () => {
        const h = rnd() ** 1.25,
          a = rnd() * TAU,
          r = (1 - h) * 1.9 + 0.12;
        return [[cos(a) * r * 0.8, 1 + h * 8.6, sin(a) * r * 0.8], [cos(a) * 0.85, 0.45, sin(a) * 0.85], 0.55 + (1 - h) * 0.75];
      },
      0.85,
    );
  const bark = std({ color: 0x5a4a3a }),
    trunk = new THREE.CylinderGeometry(0.1, 0.24, 4.2, 8);
  trunk.translate(0, 2.1, 0);
  const A1 = [],
    A2 = [],
    free = (x, z) => {
      const a = atan2(x, -z);
      return (
        !(abs(a - atan2(9, 46)) < 0.05 && -z < 60) &&
        !(abs(a - atan2(-10, 56)) < 0.035 && -z < 62) &&
        !(abs(a - atan2(21, 94)) < 0.05 && -z < 135) &&
        !(abs(a - atan2(-52, 210)) < 0.06 && -z < 215)
      );
    };
  for (let k = 0; k < 900 && A1.length < 95; k++) {
    const d = rr(58, 260),
      x = rr(-0.75, 0.75) * d,
      z = -d;
    if (!free(x, z) || abs(z - roadZ(x)) < 6) continue;
    A1.push([x, ground(x, z) - 0.1, z, rr(0.8, 1.5), rnd() * TAU]);
  }
  for (const [x, z] of [
    [-15, -51],
    [24, -61],
    [-27, -47],
    [17, -58],
  ])
    A1.push([x, ground(x, z) - 0.1, z, rr(0.9, 1.25), rnd() * TAU]);
  for (let k = 0; k < 6000 && A2.length < (lowEnd ? 320 : 620); k++) {
    const d = rr(235, 640),
      x = rr(-0.75, 0.75) * d,
      z = -d;
    if (fbm(x / 130 + 9, z / 130 + 4, 3) < 0.455) continue;
    A2.push([x, ground(x, z) - 0.3, z, rr(1.3, 2.3), rnd() * TAU, rr(0.9, 1.4)]);
  }
  const lm = (t) => std({ map: t, alphaTest: 0.4, side: 2, roughness: 1 });
  inst(dec, lm(leafT(false)), A1);
  inst(trunk, bark, A1);
  inst(spr, lm(leafT(true)), A2, false);
  // domy
  const roofT = canvas(
    256,
    256,
    (x, w, h) => {
      x.fillStyle = '#7d4433';
      x.fillRect(0, 0, w, h);
      for (let j = 0; j < 16; j++)
        for (let i = 0; i < 17; i++) {
          const g = rr(0.78, 1.2);
          x.fillStyle = `rgb(${(142 * g) | 0},${(78 * g) | 0},${(58 * g) | 0})`;
          x.beginPath();
          x.roundRect(i * 16 - (j % 2) * 8, j * 16 - 3, 15, 17, [0, 0, 7, 7]);
          x.fill();
        }
    },
    true,
  );
  const wall = (c, win, dr) =>
    canvas(512, 256, (x, w, h) => {
      x.fillStyle = c;
      x.fillRect(0, 0, w, h);
      for (let i = 0; i < 9000; i++) {
        x.fillStyle = `rgba(${rnd() < 0.5 ? '0,0,0' : '255,255,255'},.035)`;
        x.fillRect(rnd() * w, rnd() * h, 3, 3);
      }
      x.fillStyle = 'rgba(70,60,50,.5)';
      x.fillRect(0, h - 24, w, 24);
      for (let i = 0; i < win; i++) {
        const px = ((i + 0.5) / win) * w - 27,
          d = i === dr;
        x.fillStyle = '#efece4';
        x.fillRect(px - 6, 70, 66, d ? 186 : 92);
        x.fillStyle = d ? '#6b4a32' : '#27323c';
        x.fillRect(px, 76, 54, d ? 180 : 80);
        if (!d) {
          x.fillStyle = 'rgba(190,215,235,.35)';
          x.fillRect(px, 76, 54, 30);
          x.fillStyle = '#efece4';
          x.fillRect(px + 25, 76, 4, 80);
          x.fillRect(px - 9, 160, 72, 6);
        }
      }
    });
  const house = (x, z, w, d, h, ry, c, win = 4, dr = 1) => {
    const y = ground(x, z) - 0.3,
      g = new THREE.Group();
    g.position.set(x, y, z);
    g.rotation.y = ry;
    S.add(g);
    const f = std({ map: wall(c, win, dr) }),
      sd2 = std({ map: wall(c, 2, -1) }),
      b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [sd2, sd2, f, f, f, f]);
    b.position.y = h / 2;
    const o = 0.55,
      rh = d * 0.46,
      P = [
        [-w / 2 - o, h - 0.25, d / 2 + o],
        [w / 2 + o, h - 0.25, d / 2 + o],
        [w / 2 + o, h + rh, 0],
        [-w / 2 - o, h + rh, 0],
        [w / 2 + o, h - 0.25, -d / 2 - o],
        [-w / 2 - o, h - 0.25, -d / 2 - o],
      ];
    const rg = new THREE.BufferGeometry(),
      q = (a, b, c, e) => [P[a], P[b], P[c], P[a], P[c], P[e]].flat(),
      L = hypot(rh, d / 2) / 3;
    rg.setAttribute('position', new THREE.Float32BufferAttribute([...q(0, 1, 2, 3), ...q(4, 5, 3, 2)], 3));
    rg.setAttribute(
      'uv',
      new THREE.Float32BufferAttribute(
        [...Array(2)].flatMap(() => [0, 0, w / 3, 0, w / 3, L, 0, 0, w / 3, L, 0, L]),
        2,
      ),
    );
    rg.computeVertexNormals();
    const r = new THREE.Mesh(rg, std({ map: roofT, side: 2 }));
    const gg = new THREE.BufferGeometry();
    gg.setAttribute(
      'position',
      new THREE.Float32BufferAttribute(
        [-w / 2, h, d / 2, -w / 2, h + rh * 0.97, 0, -w / 2, h, -d / 2, w / 2, h, -d / 2, w / 2, h + rh * 0.97, 0, w / 2, h, d / 2],
        3,
      ),
    );
    gg.computeVertexNormals();
    const ga = new THREE.Mesh(gg, std({ color: c, side: 2 })),
      ch = new THREE.Mesh(new THREE.BoxGeometry(0.7, 1.7, 0.7), std({ color: 0x8a5a48 }));
    ch.position.set(w * 0.22, h + rh * 0.95, -d * 0.12);
    for (const m of [b, r, ga, ch]) {
      m.castShadow = m.receiveShadow = true;
      g.add(m);
    }
    return g;
  };
  house(-31, -72, 12, 8, 3.6, 0.35, '#e8dcc0');
  house(-52, -96, 11, 8, 3.4, -0.2, '#d9c3a0', 3, 2);
  house(33, -84, 13, 8.5, 3.8, -0.45, '#e6e2d6', 5, 2);
  house(62, -118, 11, 8, 3.4, 0.2, '#c9d2cf');
  house(4, -104, 12, 8, 3.5, 0.1, '#efe3cf');
  house(-24, -132, 12, 8, 3.5, 0.5, '#dcc9b4', 4, 3);
  house(-84, -150, 13, 9, 3.8, 0, '#e9e1cd');
  house(27, -150, 12, 8, 3.5, -0.2, '#e3d1a8');
  // kostol
  {
    const x = -52,
      z = -210,
      g = house(x, z, 20, 10, 8, PI / 2 + 0.25, '#f1ead9', 5, -1),
      w = std({ color: 0xf1ead9 }),
      dk = std({ color: 0x38524c, metalness: 0.3, roughness: 0.55 }),
      m = (ge, ma, y) => {
        const o = new THREE.Mesh(ge, ma);
        o.position.set(-11.5, y, 0);
        g.add(o);
        return o;
      };
    m(new THREE.BoxGeometry(5.4, 19, 5.4), w, 9.5);
    m(new THREE.BoxGeometry(6, 0.5, 6), w, 18.8);
    const cr = [
      [0, 0],
      [3.6, 0],
      [3.5, 0.9],
      [2.3, 2.2],
      [2.7, 3.3],
      [2.2, 4.8],
      [0.8, 5.9],
      [0.5, 7],
      [0.12, 9.8],
    ].map((p) => new THREE.Vector2(p[0], p[1]));
    m(new THREE.LatheGeometry(cr.slice(1), 24), dk, 19);
    const gd = std({ color: 0xd9b45a, metalness: 0.9, roughness: 0.3 });
    m(new THREE.BoxGeometry(0.16, 2, 0.16), gd, 29.6);
    m(new THREE.BoxGeometry(0.16, 0.16, 1.1), gd, 30);
    for (const a of [0, 1]) {
      const c = m(
        new THREE.CircleGeometry(1.25, 28),
        new THREE.MeshStandardMaterial({
          map: canvas(128, 128, (q, W) => {
            q.fillStyle = '#f7f3e6';
            q.fillRect(0, 0, W, W);
            q.strokeStyle = '#22262a';
            q.lineWidth = 5;
            q.beginPath();
            q.arc(64, 64, 58, 0, TAU);
            q.stroke();
            for (let i = 0; i < 12; i++) {
              q.beginPath();
              q.moveTo(64 + 46 * sin((i * PI) / 6), 64 + 46 * cos((i * PI) / 6));
              q.lineTo(64 + 54 * sin((i * PI) / 6), 64 + 54 * cos((i * PI) / 6));
              q.stroke();
            }
            q.lineWidth = 7;
            q.beginPath();
            q.moveTo(64, 64);
            q.lineTo(64 - 18, 64 + 22);
            q.moveTo(64, 64);
            q.lineTo(64 + 38, 64 + 8);
            q.stroke();
          }),
        }),
        16,
      );
      if (a) {
        c.position.z = 2.72;
      } else {
        c.rotation.y = -PI / 2;
        c.position.x -= 2.72;
      }
    }
    for (const s of [-1, 1])
      for (const a of [0, 1]) {
        const v = m(new THREE.PlaneGeometry(1, 2.2), std({ color: 0x23282c }), 12.4);
        if (a) {
          v.position.z = 2.72;
          v.position.x += s;
        } else {
          v.rotation.y = -PI / 2;
          v.position.x -= 2.72;
          v.position.z = s;
        }
      }
  }
  // plot
  {
    const wd = std({ color: 0x8b7355 }),
      L = [],
      z = (x) => roadZ(x) - 2.9;
    for (let x = -24; x < 40; x += 2) {
      L.push([x, ground(x, z(x)) + 0.5, z(x), 1, rr(-0.1, 0.1)]);
      for (const h of [0.42, 0.86]) {
        const a = [x, ground(x, z(x)) + h, z(x)],
          b = [x + 2, ground(x + 2, z(x + 2)) + h + rr(-0.03, 0.03), z(x + 2)],
          r = add(
            new THREE.BoxGeometry(hypot(b[0] - a[0], b[2] - a[2]) + 0.1, 0.11, 0.035),
            wd,
            (a[0] + b[0]) / 2,
            (a[1] + b[1]) / 2,
            (a[2] + b[2]) / 2 + 0.06,
            atan2(-(b[2] - a[2]), b[0] - a[0]),
          );
        r.rotation.z = atan2(b[1] - a[1], 2);
      }
    }
    inst(new THREE.BoxGeometry(0.1, 1.15, 0.09), wd, L);
  }
  // ovál ako stavebný kus zvierat
  const lump = (g, m, a, r, rot) => {
      const o = new THREE.Mesh(new THREE.SphereGeometry(1, 22, 16), m);
      o.position.set(...a);
      o.scale.set(...r);
      if (rot) o.rotation.set(...rot);
      o.castShadow = true;
      g.add(o);
      return o;
    },
    limb = (g, m, a, b, r1, r2 = r1) => {
      const A = new THREE.Vector3(...a),
        Bb = new THREE.Vector3(...b),
        o = new THREE.Mesh(new THREE.CylinderGeometry(r2, r1, A.distanceTo(Bb), 10), m);
      o.position.copy(A).lerp(Bb, 0.5);
      o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), Bb.clone().sub(A).normalize());
      o.castShadow = true;
      g.add(o);
      return o;
    };
  // bocian na stĺpe
  const stork = new THREE.Group();
  {
    const x = -10,
      z = -56,
      y = ground(x, z);
    add(new THREE.CylinderGeometry(0.13, 0.19, 8.4, 12), std({ color: 0x8c8a84 }), x, y + 4.2, z);
    add(new THREE.BoxGeometry(2.4, 0.12, 0.12), std({ color: 0x77736a }), x, y + 7.7, z);
    for (const s of [-1, 1]) {
      const P = [];
      for (let k = 0; k <= 16; k++) {
        const t = k / 16;
        P.push(new THREE.Vector3(x + s, y + 7.8 - 1.4 * 4 * t * (1 - t), z - t * 45));
      }
      S.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0x222222 })));
    }
    const tw = std({ color: 0x6d5a42 }),
      L = [];
    const ng = new THREE.CylinderGeometry(0.018, 0.022, 1, 5);
    ng.rotateZ(PI / 2);
    const o = new THREE.InstancedMesh(ng, tw, 260);
    for (let k = 0; k < 260; k++) {
      const a = rnd() * TAU,
        r = rr(0.35, 0.72);
      D.position.set(x + cos(a) * r, y + 8.42 + rnd() * 0.42, z + sin(a) * r);
      D.rotation.set(rr(-0.25, 0.25), -a + PI / 2 + rr(-0.6, 0.6), rr(-0.25, 0.25));
      D.scale.set(rr(0.5, 1), 1, 1);
      D.updateMatrix();
      o.setMatrixAt(k, D.matrix);
    }
    S.add(o);
    const wh = std({ color: 0xf2f0ea }),
      bl = std({ color: 0x15161a, roughness: 0.6 }),
      rd = std({ color: 0xc8402a, roughness: 0.55 });
    stork.position.set(x, y + 8.75, z);
    S.add(stork);
    limb(stork, rd, [-0.05, 0, 0.05], [-0.03, 0.52, 0.04], 0.018);
    limb(stork, rd, [0.06, 0, -0.05], [0.03, 0.52, -0.04], 0.018);
    lump(stork, wh, [0, 0.66, 0], [0.3, 0.17, 0.16], [0, 0, 0.28]);
    for (const s of [-1, 1]) lump(stork, bl, [-0.17, 0.62, s * 0.11], [0.27, 0.1, 0.045], [0, 0, 0.3]);
    const nk = (stork.neck = new THREE.Group());
    nk.position.set(0.22, 0.76, 0);
    stork.add(nk);
    limb(nk, wh, [0, 0, 0], [0.1, 0.22, 0], 0.065, 0.045);
    limb(nk, wh, [0.1, 0.22, 0], [0.09, 0.4, 0], 0.045, 0.04);
    lump(nk, wh, [0.12, 0.44, 0], [0.075, 0.055, 0.05]);
    limb(nk, rd, [0.16, 0.44, 0], [0.44, 0.38, 0], 0.024, 0.006);
    for (const s of [-1, 1]) lump(nk, bl, [0.14, 0.455, s * 0.042], [0.014, 0.011, 0.008]);
  }
  // srnka na lúke
  const deer = new THREE.Group();
  {
    const x = 21,
      z = -94,
      br = std({ color: 0x8a5a34 }),
      li = std({ color: 0xc9ab84 }),
      dk = std({ color: 0x2a2019 });
    deer.position.set(x, ground(x, z), z);
    deer.rotation.y = -0.5;
    deer.scale.setScalar(1.35);
    S.add(deer);
    lump(deer, br, [0, 0.72, 0], [0.42, 0.19, 0.155]);
    lump(deer, br, [0.27, 0.74, 0], [0.19, 0.2, 0.145]);
    lump(deer, br, [-0.28, 0.74, 0], [0.2, 0.2, 0.15]);
    lump(deer, li, [-0.45, 0.76, 0], [0.05, 0.09, 0.08]);
    lump(deer, li, [0, 0.62, 0], [0.32, 0.11, 0.12]);
    for (const [a, b, s] of [
      [0.3, 0.33, 1],
      [0.27, 0.24, -1],
      [-0.3, -0.36, 1],
      [-0.33, -0.28, -1],
    ]) {
      const k = a > 0 ? 0.02 : -0.06;
      limb(deer, br, [a, 0.68, s * 0.08], [a + k, 0.36, s * 0.08], 0.055, 0.026);
      limb(deer, br, [a + k, 0.37, s * 0.08], [b, 0.05, s * 0.08], 0.024, 0.018);
      lump(deer, dk, [b + 0.01, 0.03, s * 0.08], [0.032, 0.03, 0.022]);
    }
    const nk = (deer.neck = new THREE.Group());
    nk.position.set(0.38, 0.84, 0);
    deer.add(nk);
    limb(nk, br, [-0.04, -0.06, 0], [0.15, 0.33, 0], 0.1, 0.058);
    lump(nk, br, [0.2, 0.38, 0], [0.115, 0.066, 0.058], [0, 0, -0.25]);
    lump(nk, br, [0.3, 0.345, 0], [0.075, 0.038, 0.036], [0, 0, -0.25]);
    lump(nk, dk, [0.366, 0.335, 0], [0.018, 0.018, 0.02]);
    for (const s of [-1, 1]) {
      lump(nk, br, [0.11, 0.47, s * 0.085], [0.03, 0.075, 0.022], [s * 0.7, 0, 0.2]);
      lump(nk, dk, [0.215, 0.405, s * 0.053], [0.014, 0.014, 0.008]);
      limb(nk, dk, [0.14, 0.43, s * 0.03], [0.1, 0.6, s * 0.055], 0.01, 0.006);
      limb(nk, dk, [0.115, 0.53, s * 0.045], [0.17, 0.6, s * 0.055], 0.006, 0.003);
    }
  }
  // partia pri ceste
  const kids = gang.map(({ rig, clip, x, off, s, t0 }) => {
    const z = roadZ(x) + off,
      o = new THREE.Group(),
      i = new THREE.Group();
    o.position.set(x, ground(x, z) + 0.04, z);
    o.rotation.y = atan2(-x, -z) + 0;
    o.scale.setScalar(s);
    i.rotation.x = -PI / 2;
    o.add(i);
    i.add(rig.g);
    S.add(o);
    return { rig, clip, o, i, t0, P: pose() };
  });
  const paper = new THREE.Mesh(
    new THREE.PlaneGeometry(0.46, 0.32, 10, 6),
    std({
      map: canvas(1024, 712, (x, w, h) => {
        x.fillStyle = '#f4f1e6';
        x.fillRect(0, 0, w, h);
        for (let i = 0; i < 2500; i++) {
          x.fillStyle = `rgba(90,80,60,${rnd() * 0.05})`;
          x.fillRect(rnd() * w, rnd() * h, rr(1, 6), rr(1, 4));
        }
        x.strokeStyle = 'rgba(120,110,90,.22)';
        x.lineWidth = 4;
        x.beginPath();
        x.moveTo(w / 2, 0);
        x.lineTo(w / 2 + 6, h);
        x.moveTo(0, h / 2);
        x.lineTo(w, h / 2 - 5);
        x.stroke();
        x.strokeStyle = '#b3221c';
        x.lineCap = x.lineJoin = 'round';
        const Lt = {
          G: [[0.95, 0.18, 0.6, 0.0, 0.15, 0.12, 0.05, 0.5, 0.15, 0.88, 0.6, 1, 0.95, 0.82, 0.95, 0.55, 0.58, 0.55]],
          O: [[0.5, 0, 0.12, 0.12, 0.04, 0.5, 0.14, 0.88, 0.5, 1, 0.88, 0.88, 0.96, 0.5, 0.86, 0.12, 0.5, 0]],
          U: [[0.05, 0, 0.07, 0.62, 0.2, 0.94, 0.5, 1, 0.8, 0.92, 0.94, 0.6, 0.95, 0]],
          T: [
            [0, 0.03, 1, 0],
            [0.5, 0.02, 0.52, 1],
          ],
          '!': [
            [0.5, 0, 0.5, 0.62],
            [0.5, 0.97, 0.5, 0.98],
          ],
        };
        const put = (s, X, Y, W, HH, g) => {
          for (const c of s) {
            const ww = c === '!' ? W * 0.4 : W;
            for (const l of Lt[c])
              for (let q = 0; q < 3; q++) {
                x.lineWidth = 34 + q * 8;
                x.globalAlpha = 0.55;
                x.beginPath();
                for (let i = 0; i < l.length; i += 2) {
                  const px = X + l[i] * ww + rr(-5, 5),
                    py = Y + l[i + 1] * HH + rr(-5, 5);
                  i ? x.lineTo(px, py) : x.moveTo(px, py);
                }
                x.stroke();
              }
            X += ww + g;
          }
        };
        put('GO', 300, 70, 180, 240, 70);
        put('OUT!', 110, 390, 180, 250, 62);
        x.globalAlpha = 1;
      }),
      side: 2,
      roughness: 0.95,
    }),
  );
  {
    const p = paper.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, 0.012 * sin(p.getX(i) * 9) + 0.006 * cos(p.getY(i) * 14));
    paper.geometry.computeVertexNormals();
    paper.castShadow = true;
    kids[0].i.add(paper);
  }
  const center = kids.reduce((a, k) => a.add(k.o.position), new THREE.Vector3()).divideScalar(kids.length);
  center.y += 0.95;
  const tower = new THREE.Vector3(-55, ground(-52, -210) + 20, -199);
  const targets = [
    { id: 'kostol', name: 'Church on the hill', p: tower, r: 11 },
    { id: 'bocian', name: 'Stork on its nest', p: stork.position.clone().add(new THREE.Vector3(0, 0.5, 0)), r: 1 },
    { id: 'srnka', name: 'Deer in the meadow', p: deer.position.clone().add(new THREE.Vector3(0, 0.9, 0)), r: 1.3 },
    { id: 'partia', name: 'Who is that by the road?', p: center, r: 1.3 },
  ];
  const vv = new THREE.Vector3(),
    va = new THREE.Vector3();
  return {
    scene: S,
    cam,
    targets,
    kids,
    update(t) {
      for (const k of kids) {
        sample(k.clip, (t + k.t0) % 4, k.P);
        applyPose(k.P, k.rig);
      }
      const L = kids[0].rig.bones,
        iL = kids[0].rig.idx['hand.L'],
        iR = kids[0].rig.idx['hand.R'];
      kids[0].i.updateWorldMatrix(true, true);
      L[iL].getWorldPosition(vv);
      L[iR].getWorldPosition(va);
      vv.add(va).multiplyScalar(0.5);
      kids[0].i.worldToLocal(vv);
      paper.position.set(vv.x, vv.y - 0.115, vv.z - 0.035);
      paper.rotation.set(PI / 2 - 0.1, 0, 0.02 * sin(t * 3));
      stork.neck.rotation.z = 0.25 * sin(t * 0.5) + 0.12 * sin(t * 1.7);
      stork.neck.rotation.y = 0.8 * sin(t * 0.33);
      const g = ss(0.1, 0.5, sin(t * 0.35));
      deer.neck.rotation.z = -1.75 * g + 0.05 * sin(t * 5) * g;
      deer.neck.rotation.y = 0.7 * sin(t * 0.4) * (1 - g);
    },
  };
}
