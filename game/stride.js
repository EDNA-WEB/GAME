import * as THREE from './three.module.min.js';

const { clamp, lerp, smoothstep } = THREE.MathUtils;
const v = () => new THREE.Vector3();
const q = () => new THREE.Quaternion();

// Solve only the displayed skeleton. Never feed pose corrections back into controls.
export function makeStride(bones, index) {
  const legs = ['L', 'R'].map((side) => ({
    hip: bones[index['thigh.' + side]],
    knee: bones[index['shin.' + side]],
    foot: bones[index['foot.' + side]],
    toes: bones[index['toes.' + side]],
    anchor: v(), planted: false, height: 0,
  }));
  const a = v(), b = v(), c = v(), toe = v(), goal = v(), pole = v(), axis = v(), joint = v();
  const parent = q(), rot = q(), ankle = q(), from = v(), to = v();
  const orient = (bone, start, end, target) => {
    bone.parent.getWorldQuaternion(parent).invert();
    from.subVectors(end, start).normalize().applyQuaternion(parent);
    to.subVectors(target, start).normalize().applyQuaternion(parent);
    bone.quaternion.premultiply(rot.setFromUnitVectors(from, to));
  };
  function plant(leg, floor, base, dt, yaw, drop) {
    const { hip, knee, foot, toes, anchor } = leg;
    toes.updateWorldMatrix(true, false);
    a.setFromMatrixPosition(hip.matrixWorld);
    b.setFromMatrixPosition(knee.matrixWorld);
    c.setFromMatrixPosition(foot.matrixWorld);
    toe.setFromMatrixPosition(toes.matrixWorld);
    const lift = Math.min(c.y - base - .055, toe.y - base - .023) + drop;
    const weight = 1 - smoothstep(lift, .012, .065);
    const terrain = clamp(floor(c.x, -c.z) - base, -.155, .155);
    const slope = clamp(floor(toe.x, -toe.z) - base - terrain, -.036, .036);
    leg.height = lerp(leg.height, terrain, Math.max(.85 * weight, 1 - Math.exp(-dt * 36)));
    if (lift > .05 || anchor.distanceToSquared(c) > .0144) leg.planted = false;
    if (!leg.planted && lift < .025) {
      anchor.copy(c);
      leg.planted = true;
    }
    goal.copy(c);
    if (leg.planted) goal.lerp(anchor, weight);
    goal.y = c.y + drop + leg.height + clamp(-lift, -.012, .038) * weight;
    if (goal.distanceToSquared(c) < 1e-8 && Math.abs(slope) < .001) return;

    // Two-link IK in world space with the animated knee as the bend reference.
    const upper = a.distanceTo(b), lower = b.distanceTo(c);
    const length = clamp(a.distanceTo(goal), .12, upper + lower - .0001);
    axis.subVectors(goal, a).normalize();
    pole.subVectors(b, a).addScaledVector(axis, -pole.dot(axis));
    if (pole.lengthSq() < .0001) pole.set(Math.sin(yaw), 0, Math.cos(yaw));
    const along = (upper * upper - lower * lower + length * length) / (2 * length);
    joint.copy(a).addScaledVector(axis, along).addScaledVector(pole.normalize(), Math.sqrt(Math.max(0, upper * upper - along * along)));
    foot.getWorldQuaternion(ankle);
    orient(hip, a, b, joint);
    foot.updateWorldMatrix(true, false);
    b.setFromMatrixPosition(knee.matrixWorld);
    c.setFromMatrixPosition(foot.matrixWorld);
    orient(knee, b, c, goal);
    knee.getWorldQuaternion(parent);
    foot.quaternion.copy(parent.invert()).multiply(ankle);
    foot.rotateX(-Math.atan2(slope, .104) * weight);
  }

  let fear = 0, fatigue = 0, pride = 0;
  return (dt, time, state, tr, floor, active, threat) => {
    if (!active) {
      for (const leg of legs) {
        leg.planted = false;
        leg.height = 0;
      }
      return;
    }
    const yaw = tr.yaw;
    const k = 1 - Math.exp(-dt * 5);
    fear = lerp(fear, threat ? 1 : 0, k);
    fatigue = lerp(fatigue, threat ? 0 : 1 - smoothstep(state.stam ?? 1, .05, .34), k);
    pride = lerp(pride, threat ? 0 : smoothstep(state.resp || 0, 40, 80) * (1 - fatigue), k);
    const still = 1 - smoothstep(state.sp, .02, .38);
    const breath = Math.sin(time * 2.45) + .55 * fatigue * Math.sin(time * 5);
    const shift = .012 * Math.sin(time * 1.28) * still;
    bones[0].position.x += Math.cos(yaw) * shift;
    bones[0].position.y += Math.sin(yaw) * shift;
    bones[index.spine02].rotateX(.013 * breath - .105 * fear - .13 * fatigue + .075 * pride);
    bones[index.neck02].rotateX(.064 * fear - .105 * fatigue + .055 * pride);
    for (const side of ['L', 'R']) {
      const sign = side === 'L' ? 1 : -1;
      bones[index['clavicle.' + side]].rotateY(sign * (.06 * fatigue - .12 * fear - .032 * pride));
      bones[index['upperarm.' + side]].rotateZ(sign * (.12 * fear - .065 * pride));
    }
    const base = floor(tr.x, tr.y);
    // Lower the pelvis where a supporting ankle would otherwise be out of reach.
    let drop = 0;
    for (const leg of legs) {
      leg.foot.getWorldPosition(c);
      if (c.y - base < .10) drop = Math.max(drop, base - floor(c.x, -c.z));
    }
    drop = Math.min(.105, drop);
    bones[0].position.z -= drop;
    for (const leg of legs) plant(leg, floor, base, dt, yaw, drop);
  };
}
