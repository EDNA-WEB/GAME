// Prirodzený pohyb nad hotovou animáciou: protipohyb ramien a bokov, prenášanie váhy, dych,
// drobné pohyby hlavy a dobiehajúce ruky. Vychádza len z pózy, preto sedí na každú chôdzu.
// Kosti majú v základnom postoji osi sveta: X do strany, Z hore, postava hľadí na −Y.
import * as THREE from './three.module.min.js';
const Q = new THREE.Quaternion(),
  Z = new THREE.Vector3(0, 0, 1),
  cl = (v, a, b) => (v < a ? a : v > b ? b : v),
  sm = (a, b, x) => ((x = cl((x - a) / (b - a), 0, 1)), x * x * (3 - 2 * x));
let SEED = 0;
// nohy: chodidlo ostáva presne tam, kde ho dala animácia, aj keď sa panva pohne (dvojkosťová IK)
const V = () => new THREE.Vector3(),
  leg = (n) => ({ n, h: V(), k: V(), f: V(), qt: new THREE.Quaternion(), qs: new THREE.Quaternion(), qf: new THREE.Quaternion() }),
  LEG = [leg('.L'), leg('.R')],
  ax = V(),
  po = V(),
  v1 = V(),
  v2 = V(),
  qi = new THREE.Quaternion();
function feet(B, root) {
  for (const l of LEG) {
    const t = B('thigh' + l.n),
      s = B('shin' + l.n),
      f = B('foot' + l.n);
    l.h.copy(t.position).applyQuaternion(root.quaternion).add(root.position);
    l.qt.multiplyQuaternions(root.quaternion, t.quaternion);
    l.k.copy(s.position).applyQuaternion(l.qt).add(l.h);
    l.qs.multiplyQuaternions(l.qt, s.quaternion);
    l.f.copy(f.position).applyQuaternion(l.qs).add(l.k);
    l.qf.multiplyQuaternions(l.qs, f.quaternion);
    l.a = s.position.length();
    l.b = f.position.length();
  }
}
// o koľko sa dá zdvihnúť panva, kým sa niektorá noha celkom nevystrie
const room = () => Math.min(...LEG.map((l) => (l.a + l.b) * 0.985 - l.h.distanceTo(l.f)));
function plant(B, root) {
  for (const l of LEG) {
    const t = B('thigh' + l.n),
      s = B('shin' + l.n),
      f = B('foot' + l.n);
    v1.copy(t.position).applyQuaternion(root.quaternion).add(root.position);
    ax.subVectors(l.f, v1);
    const d = cl(ax.length(), Math.abs(l.a - l.b) + 0.01, (l.a + l.b) * 0.997);
    ax.normalize();
    po.subVectors(l.k, v1).addScaledVector(ax, -po.dot(ax));
    if (po.lengthSq() < 1e-6) po.set(0, -1, 0).applyQuaternion(root.quaternion).addScaledVector(ax, -po.dot(ax));
    po.normalize();
    const x = (l.a * l.a - l.b * l.b + d * d) / (2 * d),
      y = Math.sqrt(Math.max(0, l.a * l.a - x * x));
    // stehno
    v2.copy(ax).multiplyScalar(x).addScaledVector(po, y);
    ax.multiplyScalar(d).sub(v2).normalize();
    v2.normalize();
    v1.copy(s.position).normalize().applyQuaternion(l.qt);
    l.qt.premultiply(Q.setFromUnitVectors(v1, v2));
    v1.copy(f.position).normalize().applyQuaternion(l.qs);
    l.qs.premultiply(Q.setFromUnitVectors(v1, ax));
    t.quaternion.multiplyQuaternions(qi.copy(root.quaternion).invert(), l.qt);
    s.quaternion.multiplyQuaternions(qi.copy(l.qt).invert(), l.qs);
    f.quaternion.multiplyQuaternions(qi.copy(l.qs).invert(), l.qf);
  }
}
// t = čas hry, o: { lie: leží alebo spí, sit: sedí, calm: 0–1 stlmenie }
export function natural(C, BI, t, o) {
  const b = C.bones,
    S = (C.nat ||= { t, s: (SEED += 1.713), d: 0, v: 0, w: 0, r: 0, L: [0, 0], V: [0, 0], F: [0, 0] }),
    dt = cl(t - S.t, 0, 0.05);
  S.t = t;
  if (o.lie) return;
  const B = (n) => b[BI[n]],
    tL = B('thigh.L').quaternion,
    tR = B('thigh.R').quaternion,
    d = cl(tL.x - tR.x, -0.8, 0.8),
    sit = tL.x < -0.45 && tR.x < -0.45 ? 1 : 0;
  if (dt > 0) {
    const v = cl((d - S.d) / dt, -9, 9),
      k = 1 - Math.exp(-dt * 7);
    S.v += (v - S.v) * (1 - Math.exp(-dt * 14));
    S.w += (sm(0.25, 1.3, Math.abs(v)) - S.w) * (1 - Math.exp(-dt * (Math.abs(v) > 0.3 ? 8 : 2.2)));
    S.r += (sm(3.2, 7, Math.abs(v)) - S.r) * k * 0.5;
    S.d = d;
  }
  const amp = 1 - (o.calm || 0),
    w = S.w * (1 - sit) * amp,
    idle = (1 - S.w) * amp,
    s = S.s,
    // chôdza: predná noha ťahá bok dopredu, hrudník ide opačne, hlava ostáva rovno
    ph = 0.17 * d * w,
    roll = cl(S.v * 0.011, -0.05, 0.05) * w,
    bob = Math.abs(d) * w,
    ik = !sit && amp > 0.02;
  if (ik) feet(B, b[0]);
  if (w > 0.01) {
    b[0].rotateZ(ph);
    b[0].rotateY(roll);
    B('spine05').rotateZ(-ph * 0.9);
    B('spine05').rotateY(-roll * 0.9);
    B('spine03').rotateZ(-ph * 1.0);
    B('spine02').rotateY(-roll * 0.5);
    B('spine02').rotateX(0.03 * w + 0.05 * S.r - 0.05 * bob);
    B('neck02').rotateZ(ph * 0.7);
    B('neck02').rotateX(0.03 * bob - 0.03 * S.r);
    B('head').rotateY(roll * 0.35);
  }
  // státie: váha sa pomaly prenáša z nohy na nohu, ramená ju vyrovnávajú
  const a = Math.sin(t * 0.61 + s) + 0.45 * Math.sin(t * 1.37 + s * 2.3),
    br = Math.sin(t * (1.9 + 1.6 * S.r) + s) * (1 + 1.4 * S.r);
  if (idle > 0.02) {
    const q = (sit ? 0.35 : 1) * idle;
    if (!sit) {
      b[0].rotateY(0.013 * a * q);
      b[0].position.addScaledVector(v1.set(1, 0, 0).applyQuaternion(b[0].quaternion), 0.007 * a * q);
    }
    B('spine04').rotateY(-0.018 * a * q);
    B('spine02').rotateY(-0.012 * a * q);
    B('spine02').rotateZ(0.018 * Math.sin(t * 0.43 + s * 1.9) * q);
    B('neck02').rotateY(0.02 * a * q);
    B('head').rotateZ((0.035 * Math.sin(t * 0.37 + s * 3.1) + 0.02 * Math.sin(t * 0.93 + s)) * idle);
    B('head').rotateX((0.018 * Math.sin(t * 0.52 + s * 1.3) + 0.01 * Math.sin(t * 1.71 + s * 2)) * idle);
  }
  if (ik) {
    b[0].position.z += cl(room() * 0.8, 0, 0.03) * w * (1 - 0.75 * S.r);
    plant(B, b[0]);
  }
  // dych
  B('spine03').rotateX(-0.01 * br * amp);
  B('neck02').rotateX(0.008 * br * amp);
  for (let i = 0; i < 2; i++) {
    const e = i ? '.R' : '.L',
      g = i ? -1 : 1,
      u = B('upperarm' + e),
      f = B('forearm' + e);
    B('clavicle' + e).rotateY(-g * 0.011 * br * amp);
    // predlaktie a ruka dobiehajú za ramenom (pružina)
    const x = u.quaternion.x + f.quaternion.x * 0.6;
    if (dt > 0) {
      const vel = cl((x - S.F[i]) / dt, -8, 8);
      S.F[i] = x;
      S.V[i] += (-S.L[i] * 130 - S.V[i] * 15 - vel * 9) * dt;
      S.L[i] = cl(S.L[i] + S.V[i] * dt, -0.32, 0.32);
    }
    if (!o.hold) {
      B('hand' + e).rotateX(S.L[i] * 0.95 * amp);
      f.rotateX(S.L[i] * 0.22 * amp);
      // uvoľnené prsty sa nehýbu všetky naraz
      if (idle > 0.02) for (let j = 2; j < 6; j++) B('finger' + j + '-1' + e).rotateX(0.03 * Math.sin(t * 0.8 + j * 1.1 + s + i) * idle);
    }
  }
}
