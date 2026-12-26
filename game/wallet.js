// Blízky pohľad na otcovu peňaženku. Bankovky majú vlastný vymyslený vzhľad.
import * as THREE from './three.module.min.js';
const { sin, cos, PI } = Math,
  lerp = (a, b, t) => a + (b - a) * t;
const canvas = (w, h, f) => {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  f(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
};
const NOTES = [
  [5, '#8a968f', '#5d6b66', 1.2, 0.62],
  [10, '#c98a80', '#94443c', 1.27, 0.67],
  [20, '#7f9fc4', '#34598c', 1.33, 0.72],
  [50, '#d9a35c', '#a4601c', 1.4, 0.77],
  [100, '#86ab78', '#3d6b35', 1.47, 0.82],
];
const rrect = (w, h, r) => {
  const s = new THREE.Shape(),
    x = -w / 2,
    y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h);
  s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r);
  s.quadraticCurveTo(x, y, x + r, y);
  return s;
};
export const CARD = { name: 'PETER ROCKETEER', num: '0000 4207 1985 0116', exp: '09/29', cvv: '318' };
export function drawCard(x, w = 1024, h = 646) {
  const g = x.createLinearGradient(0, 0, w, h);
  g.addColorStop(0, '#16324f');
  g.addColorStop(0.6, '#1f6472');
  g.addColorStop(1, '#e09a4a');
  x.fillStyle = g;
  x.fillRect(0, 0, w, h);
  x.globalAlpha = 0.13;
  x.strokeStyle = '#fff';
  x.lineWidth = 5;
  for (let k = 0; k < 7; k++) {
    x.beginPath();
    x.ellipse(w * 0.84, h * 0.22, 90 + k * 62, 40 + k * 34, -0.5, 0, 7);
    x.stroke();
  }
  x.globalAlpha = 1;
  const F = '"Avenir Next","Segoe UI",Roboto,sans-serif';
  x.fillStyle = '#fff';
  x.textBaseline = 'alphabetic';
  x.textAlign = 'left';
  x.font = `800 62px ${F}`;
  x.fillText('KOZMOBANKA', 62, 104);
  x.font = `600 32px ${F}`;
  x.fillText('Debit card', 64, 150);
  x.fillStyle = '#e3c37a';
  x.beginPath();
  x.roundRect(64, 208, 122, 92, 16);
  x.fill();
  x.strokeStyle = '#8d6f33';
  x.lineWidth = 4;
  x.beginPath();
  x.moveTo(64, 254);
  x.lineTo(186, 254);
  x.moveTo(104, 208);
  x.lineTo(104, 300);
  x.moveTo(146, 208);
  x.lineTo(146, 300);
  x.stroke();
  x.fillStyle = '#fff';
  x.font = `700 74px ui-monospace,Menlo,Consolas,monospace`;
  x.fillText(CARD.num, 60, 408, w - 120);
  x.font = `600 28px ${F}`;
  x.fillText('VALID THRU', 64, 462);
  x.fillText('CVV', 330, 462);
  x.font = `700 48px ui-monospace,Menlo,Consolas,monospace`;
  x.fillText(CARD.exp, 62, 512);
  x.fillText(CARD.cvv, 328, 512);
  x.font = `700 46px ${F}`;
  x.fillText(CARD.name, 62, 594);
  x.textAlign = 'right';
  x.font = `700 28px ${F}`;
  x.fillText('GAME CARD', w - 60, 594);
}
export function createWallet({ env, wood }) {
  const S = new THREE.Scene(),
    cam = new THREE.PerspectiveCamera(34, 1, 0.1, 30);
  S.background = new THREE.Color(0x15110d);
  S.environment = env;
  S.environmentIntensity = 0.55;
  const L = new THREE.DirectionalLight(new THREE.Color(1, 0.93, 0.82), 2.6);
  L.position.set(-2.2, 2.6, 4.2);
  L.castShadow = true;
  L.shadow.mapSize.set(1024, 1024);
  Object.assign(L.shadow.camera, { left: -2.2, right: 2.2, top: 2.6, bottom: -2.6, near: 0.5, far: 10 });
  L.shadow.radius = 5;
  L.shadow.bias = -0.001;
  S.add(L);
  const add = (g, m, x = 0, y = 0, z = 0) => {
    const o = new THREE.Mesh(g, m);
    o.position.set(x, y, z);
    o.castShadow = o.receiveShadow = true;
    S.add(o);
    return o;
  };
  const wt = wood.clone();
  wt.repeat.set(1.6, 1.1);
  wt.needsUpdate = true;
  add(new THREE.PlaneGeometry(14, 10), new THREE.MeshStandardMaterial({ map: wt, roughness: 0.5, color: 0xb8a690 }), 0, 0, 0);
  const lt = (stitch) =>
    canvas(1024, 640, (x, w, h) => {
      x.fillStyle = '#5d3b25';
      x.fillRect(0, 0, w, h);
      for (let i = 0; i < 26000; i++) {
        const a = Math.random();
        x.fillStyle = `rgba(${a < 0.5 ? '20,10,4' : '190,130,90'},${0.05 + 0.05 * Math.random()})`;
        x.beginPath();
        x.ellipse(Math.random() * w, Math.random() * h, 1 + Math.random() * 4, 1 + Math.random() * 3, Math.random() * 3, 0, 7);
        x.fill();
      }
      if (stitch) {
        x.strokeStyle = '#d9b98c';
        x.lineWidth = 5;
        x.setLineDash([16, 10]);
        x.strokeRect(22, 22, w - 44, h - 44);
      }
    });
  const leather = (st) => {
    const t = lt(st),
      b = lt(false);
    return new THREE.MeshStandardMaterial({ map: t, bumpMap: b, bumpScale: 1.4, roughness: 0.55 });
  };
  const slab = (w, h, d, r, m, x, y, z) => {
    const g = new THREE.ExtrudeGeometry(rrect(w, h, r), {
        depth: d,
        bevelEnabled: true,
        bevelThickness: 0.018,
        bevelSize: 0.018,
        bevelSegments: 4,
        curveSegments: 10,
      }),
      p = g.attributes.position,
      uv = g.attributes.uv;
    for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
    return add(g, m, x, y, z);
  };
  slab(1.86, 1.42, 0.05, 0.09, leather(true), 0, -0.12, 0.02); // chrbát
  const notes = NOTES.map(([v, c, d, w, h], i) => {
    const t = canvas(1024, Math.round((1024 * h) / w), (x, W, H) => {
      const g = x.createLinearGradient(0, 0, W, H);
      g.addColorStop(0, '#f3efe2');
      g.addColorStop(0.5, c);
      g.addColorStop(1, '#efe9d8');
      x.fillStyle = g;
      x.fillRect(0, 0, W, H);
      x.lineWidth = 1.4;
      for (let k = 0; k < 34; k++) {
        x.strokeStyle = d + '55';
        x.beginPath();
        for (let q = 0; q <= W; q += 8) {
          const y = H * 0.5 + sin((q / W) * PI * (3 + i) + k * 0.19) * H * 0.36 * cos(k * 0.09) + (k - 17) * 6;
          q ? x.lineTo(q, y) : x.moveTo(q, y);
        }
        x.stroke();
      }
      x.fillStyle = d;
      x.globalAlpha = 0.9;
      const cx = W * 0.6,
        cy = H * 0.55;
      for (let k = 0; k < 3; k++) {
        x.beginPath();
        x.moveTo(cx - 90 + k * 70, cy + 120);
        x.lineTo(cx - 60 + k * 70, cy - 60 - k * 25);
        x.lineTo(cx - 30 + k * 70, cy + 120);
        x.fill();
      }
      x.beginPath();
      x.arc(cx + 150, cy - 70, 44, 0, 7);
      x.fill();
      x.globalAlpha = 1; // hory a mesiac
      x.font = `800 ${H * 0.42}px "Avenir Next","Segoe UI",Roboto,sans-serif`;
      x.textBaseline = 'middle';
      x.textAlign = 'left';
      x.fillStyle = d;
      x.fillText(v, 46, H * 0.3);
      x.font = `700 ${H * 0.2}px "Avenir Next","Segoe UI",Roboto,sans-serif`;
      x.textAlign = 'right';
      x.fillText(v + ' €', W - 40, H * 0.17);
      x.fillText(v + ' €', W - 40, H * 0.86);
      x.font = `600 ${H * 0.085}px "Avenir Next","Segoe UI",Roboto,sans-serif`;
      x.textAlign = 'left';
      x.fillText('EURO · GAME MONEY', 48, H * 0.9);
      x.strokeStyle = d;
      x.lineWidth = 6;
      x.strokeRect(14, 14, W - 28, H - 28);
    });
    const g = new THREE.PlaneGeometry(w, h, 24, 8),
      p = g.attributes.position;
    for (let k = 0; k < p.count; k++) p.setZ(k, 0.01 * sin(p.getX(k) * 5 + i * 1.7) + 0.006 * cos(p.getY(k) * 9 + i));
    g.computeVertexNormals();
    const o = add(g, new THREE.MeshStandardMaterial({ map: t, roughness: 0.75, side: 2 }));
    o.userData = {
      v,
      i,
      out: 0,
      k: 0,
      home: new THREE.Vector3((i - 2) * 0.035, 0.1 + i * 0.165, 0.2 - i * 0.022),
      ho: (i % 2 ? 1 : -1) * 0.018,
    };
    return o;
  });
  slab(1.86, 0.74, 0.045, 0.08, leather(true), 0, -0.48, 0.215);
  slab(0.82, 0.3, 0.02, 0.04, leather(true), 0.44, -0.44, 0.262);
  slab(0.82, 0.3, 0.02, 0.04, leather(true), 0.44, -0.56, 0.285);
  {
    const c = canvas(512, 320, (x, w, h) => {
      x.fillStyle = '#2f6d78';
      x.fillRect(0, 0, w, h);
      x.fillStyle = '#f2ead8';
      x.font = '700 46px sans-serif';
      x.fillText('LIBRARY', 30, 70);
      x.fillRect(30, 100, 200, 10);
    });
    add(new THREE.PlaneGeometry(0.72, 0.45), new THREE.MeshStandardMaterial({ map: c, roughness: 0.35 }), 0.44, -0.24, 0.245);
  }
  // platobná karta: vymyslená banka, číslo začína nulami a nedá sa použiť
  {
    const c = canvas(1024, 646, drawCard),
      g = new THREE.ExtrudeGeometry(rrect(0.86, 0.543, 0.04), { depth: 0.006, bevelEnabled: false, curveSegments: 8 }),
      p = g.attributes.position,
      uv = g.attributes.uv;
    for (let k = 0; k < p.count; k++) uv.setXY(k, p.getX(k) / 0.86 + 0.5, p.getY(k) / 0.543 + 0.5);
    const o = add(g, new THREE.MeshStandardMaterial({ map: c, roughness: 0.28 }));
    o.userData = { v: 0, card: 1, i: 5, out: 0, k: 0, home: new THREE.Vector3(-0.44, -0.17, 0.206), ho: 0.02 };
    notes.push(o);
  }
  const ray = new THREE.Raycaster(),
    v = new THREE.Vector3();
  let taken = [];
  return {
    scene: S,
    cam,
    notes,
    card: () => taken.some((n) => n.userData.card),
    total: () => taken.reduce((a, n) => a + n.userData.v, 0),
    reset() {
      taken = [];
      for (const n of notes) {
        n.userData.out = n.userData.k = 0;
      }
    },
    tap(nx, ny) {
      ray.setFromCamera(new THREE.Vector2(nx, ny), cam);
      const h = ray.intersectObjects(S.children, false)[0];
      if (!h || (!h.object.userData.v && !h.object.userData.card)) return 0;
      const n = h.object;
      if (n.userData.out) {
        n.userData.out = 0;
        taken = taken.filter((q) => q !== n);
      } else {
        n.userData.out = 1;
        taken.push(n);
      }
      return n.userData.v || 'card';
    },
    update(dt, asp) {
      cam.aspect = asp;
      const f = asp < 1 ? 2.75 / asp ** 0.8 : 4.15,
        cy = asp < 1 ? -0.05 : 0.06;
      cam.position.set(0, cy - f * 0.36, f * 1.1);
      cam.lookAt(0, cy, 0);
      cam.fov = 36;
      cam.updateProjectionMatrix();
      cam.updateMatrixWorld();
      for (const n of notes) {
        const u = n.userData;
        u.k += ((u.out ? 1 : 0) - u.k) * (1 - Math.exp(-dt * 7));
        const s = Math.max(0, taken.indexOf(n)),
          a = u.k,
          e = sin(a * PI),
          tx = asp < 1 ? -0.36 + (s % 2) * 0.72 : (s % 2 ? 1 : -1) * 1.6,
          ty = asp < 1 ? -1.28 - (s >> 1) * 0.33 : -0.75 + (s >> 1) * 0.55;
        n.position.set(
          lerp(u.home.x, u.card && asp < 1 ? 0 : tx, a),
          lerp(u.home.y, u.card && asp < 1 ? -0.62 : ty, a) + e * 0.75,
          lerp(u.home.z, u.card && asp < 1 ? 0.38 : 0.05 + s * 0.012, a) + e * 0.55,
        );
        n.scale.setScalar(u.card ? 1 + 0.12 * a : 1);
        n.rotation.set(-e * 0.35, 0, lerp(u.ho, (s % 2 ? -1 : 1) * 0.12, a));
      }
    },
  };
}
