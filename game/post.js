// Dodatočné úpravy obrazu pre vysokú kvalitu: jemné tiene v rohoch (AO), žiara svetiel, zaostrenie.
import * as THREE from './three.module.min.js';
export function createPost(R) {
  const Q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)),
    S = new THREE.Scene(),
    C = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  S.add(Q);
  Q.frustumCulled = false;
  const V = 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }',
    M = (f, un, o = {}) =>
      new THREE.ShaderMaterial({
        vertexShader: V,
        fragmentShader: 'varying vec2 u;\n' + f,
        uniforms: un,
        depthTest: false,
        depthWrite: false,
        toneMapped: false,
        ...o,
      });
  const HF = { type: THREE.HalfFloatType, depthBuffer: false },
    sz = new THREE.Vector2();
  let W = 0,
    H = 0,
    rt,
    ao,
    ao2,
    B = [];
  const mAO = M(
    `uniform sampler2D tD; uniform mat4 pi, p; uniform vec2 px; uniform float nr, fr;
float lz(vec2 q){ float d = texture2D(tD, q).r; return nr * fr / (fr - d * (fr - nr)); }
vec3 P(vec2 q){ float z = lz(q); vec4 v = pi * vec4(q * 2. - 1., 1., 1.); return v.xyz / v.w * (z / fr); }
void main(){ vec3 c = P(u); float z = -c.z; if (z > 60.) { gl_FragColor = vec4(1., z, 0., 1.); return; }
 vec3 r = P(u + vec2(px.x, 0.)), l = P(u - vec2(px.x, 0.)), t = P(u + vec2(0., px.y)), b = P(u - vec2(0., px.y)); vec3 dx = abs(r.z - c.z) < abs(c.z - l.z) ? r - c : c - l, dy = abs(t.z - c.z) < abs(c.z - b.z) ? t - c : c - b; vec3 n = normalize(cross(dx, dy));
 float rad = .34, sr = clamp(rad * p[1][1] * .5 / z, px.y * 3., .16), a = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))) * 6.2832, o = 0.;
 for (int i = 0; i < 12; i++) { float f = (float(i) + .5) / 12., an = a + f * 14.4513; vec2 q = u + vec2(cos(an) * p[0][0] / p[1][1], sin(an)) * sr * f; vec3 v = P(q) - c; float d2 = dot(v, v), vn = dot(v, n); o += max(0., vn - .012 * (1. + z * .25)) / (d2 + .012) * smoothstep(rad * rad * 1.6, 0., d2) * rad; }
 gl_FragColor = vec4(1. - .62 * (1. - exp(-o * .30)), z, 0., 1.); }`,
    {
      tD: { value: null },
      pi: { value: new THREE.Matrix4() },
      p: { value: new THREE.Matrix4() },
      px: { value: new THREE.Vector2() },
      nr: { value: 0.04 },
      fr: { value: 110 },
    },
  );
  const mBl = M(
    `uniform sampler2D t; uniform vec2 d; void main(){ vec2 c = texture2D(t, u).rg; float s = c.r, w = 1.; for (int i = 1; i < 5; i++) for (int k = -1; k < 2; k += 2) { vec2 q = texture2D(t, u + d * float(i * k)).rg; float g = exp(-float(i * i) * .10) * step(abs(q.g - c.g), .04 * c.g + .02); s += q.r * g; w += g; } gl_FragColor = vec4(s / w, c.g, 0., 1.); }`,
    { t: { value: null }, d: { value: new THREE.Vector2() } },
  );
  const mDn = M(
    `uniform sampler2D t; uniform vec2 px; uniform float th; void main(){ vec3 c = vec3(0.); for (int i = -1; i < 3; i++) for (int j = -1; j < 3; j++) { vec3 q = texture2D(t, u + (vec2(float(i), float(j)) - .5) * px).rgb; if (!(q.r + q.g + q.b < 1e5)) q = vec3(0.); q = min(q, vec3(24.)); if (th > 0.) { float l = max(q.r, max(q.g, q.b)); q *= smoothstep(th, th * 2.4, l); } c += q; } gl_FragColor = vec4(c / 16., 1.); }`,
    { t: { value: null }, px: { value: new THREE.Vector2() }, th: { value: 0 } },
  );
  const mUp = M(
    `uniform sampler2D t; uniform vec2 px; uniform float k; void main(){ vec3 c = vec3(0.); float w = 0.; for (int i = -1; i < 2; i++) for (int j = -1; j < 2; j++) { float g = (2. - abs(float(i))) * (2. - abs(float(j))); c += texture2D(t, u + vec2(float(i), float(j)) * px).rgb * g; w += g; } gl_FragColor = vec4(c / w * k, 1.); }`,
    { t: { value: null }, px: { value: new THREE.Vector2() }, k: { value: 1 } },
    { blending: THREE.AdditiveBlending, transparent: true },
  );
  const mF = M(
    `uniform sampler2D t, ta, tb, td, tr, tv; uniform vec4 look; uniform vec3 hi, lo; uniform float kv; uniform vec2 px; uniform float ka, kb, f, r, gr, tm; uniform vec3 tint; uniform float hz; vec2 hu(){ if (hz <= 0.) return u; float z = smoothstep(.7, 3.2, texture2D(ta, u).g), y = u.y * 31. - tm * 5.2, x = u.x * 17.; return clamp(u + hz * z * .006 * vec2(sin(y + 1.7 * sin(x * .7 + tm * 1.3)) + .6 * sin(y * 2.3 + x + tm * 2.1), .55 * sin(x + y * .6 + tm * 1.9)), 0., 1.); } void main(){ vec2 u = hu(); vec3 c = texture2D(t, u).rgb; vec3 n = min(texture2D(t, u + vec2(px.x, 0.)).rgb, vec3(8.)) + min(texture2D(t, u - vec2(px.x, 0.)).rgb, vec3(8.)) + min(texture2D(t, u + vec2(0., px.y)).rgb, vec3(8.)) + min(texture2D(t, u - vec2(0., px.y)).rgb, vec3(8.)); vec3 cc = min(c, vec3(8.)); c = max(c + clamp((cc - n * .25) * .22, -.18 * cc, .18 * cc), 0.);
 float a = texture2D(ta, u).r, l = dot(c, vec3(.3, .6, .1)); a = mix(a, 1., smoothstep(1.5, 6., l)); c *= mix(vec3(1.), vec3(a, a * .985 + .015 * a * a, a), ka); { vec4 q = texture2D(tr, u); c = c * (1. - q.a) + q.rgb; } if (r > 0.) { float zz = texture2D(ta, u).g, cc2 = abs((zz - f) / max(zz, .05) * r); vec3 d1 = texture2D(td, u).rgb; c = mix(c, d1, smoothstep(.04, .16, cc2)); vec4 zn = vec4(texture2D(ta, u + px * 9.).g, texture2D(ta, u - px * 9.).g, texture2D(ta, u + vec2(px.x, -px.y) * 9.).g, texture2D(ta, u + vec2(-px.x, px.y) * 9.).g); float nz = min(min(zn.x, zn.y), min(zn.z, zn.w)); if (nz < f * .8) c = mix(c, d1, smoothstep(.06, .3, (f - nz) / max(nz, .05) * r)); } c += texture2D(tv, u).rgb * kv; c += texture2D(tb, u).rgb * kb; { float l2 = dot(c, vec3(.3, .6, .1)); c *= mix(vec3(1.), mix(vec3(.80, .97, 1.16), vec3(1.10, 1., .86), smoothstep(.02, .55, l2)), tint.x); } gl_FragColor = vec4(c, 1.);\n#include <tonemapping_fragment>\n{ vec3 q = gl_FragColor.rgb; float l3 = dot(q, vec3(.2126, .7152, .0722)); q = mix(vec3(l3), q, look.y); q *= mix(lo, hi, smoothstep(.02, .6, l3)); q = mix(q, q * q * (3. - 2. * q), look.z); q = q * look.x + look.w; vec2 vg = u - .5; q *= 1. - .55 * dot(vg, vg); gl_FragColor.rgb = clamp(q, 0., 1.); }\n#include <colorspace_fragment>\n gl_FragColor.rgb += (fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - .5) / 255.; if (gr > 0.) { float g1 = fract(sin(dot(floor(gl_FragCoord.xy / 1.5) + tm * 61.7, vec2(12.9898, 78.233))) * 43758.5453) - .5; gl_FragColor.rgb += g1 * gr * (1. - .6 * gl_FragColor.g); } }`,
    {
      t: { value: null },
      ta: { value: null },
      tb: { value: null },
      px: { value: new THREE.Vector2() },
      ka: { value: 1 },
      kb: { value: 0.055 },
      td: { value: null },
      tr: { value: null },
      tv: { value: null },
      kv: { value: 0 },
      look: { value: new THREE.Vector4(1, 1, 0, 0) },
      hi: { value: new THREE.Vector3(1, 1, 1) },
      lo: { value: new THREE.Vector3(1, 1, 1) },
      f: { value: 2 },
      r: { value: 0 },
      gr: { value: 0 },
      hz: { value: 0 },
      tm: { value: 0 },
      tint: { value: new THREE.Vector3() },
    },
    { toneMapped: true },
  );
  const mD = M(
    `uniform sampler2D t, ta; uniform vec2 px; uniform float f, r, fr; float coc(float z){ return clamp((z - f) / max(z, .05) * r, -1., 1.); }
void main(){ float z0 = texture2D(ta, u).g, c0 = coc(z0), R = 10.; vec3 s = min(texture2D(t, u).rgb, vec3(14.)); float w = 1.; float an = 6.2832 * fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715))));
 for (int i = 1; i < 44; i++) { float q = sqrt(float(i) / 44.), a = float(i) * 2.39996 + an; vec2 o = vec2(cos(a), sin(a)) * q * R; float z = texture2D(ta, u + o * px).g, c = coc(z), m = abs(c) * R; if (z > z0 + .05) m = min(m, abs(c0) * R * 2.); float g = smoothstep(q * R - 1.5, q * R + 1.5, m); s += min(texture2D(t, u + o * px).rgb, vec3(14.)) * g; w += g; } gl_FragColor = vec4(s / w, 1.); }`,
    { t: { value: null }, ta: { value: null }, px: { value: new THREE.Vector2() }, f: { value: 2 }, r: { value: 0 }, fr: { value: 110 } },
  );
  const mR = M(
    `uniform sampler2D t, tD; uniform mat4 pi, p, vi; uniform vec2 px; uniform float nr, fr, wet;
float lz(vec2 q){ float d = texture2D(tD, q).r; return nr * fr / (fr - d * (fr - nr)); }
vec3 P(vec2 q){ float z = lz(q); vec4 v = pi * vec4(q * 2. - 1., 1., 1.); return v.xyz / v.w * (z / fr); }
void main(){ float ro = texture2D(t, u).a, gl = smoothstep(.72, .16, ro); gl_FragColor = vec4(0.); if (gl < .02) return; vec3 c = P(u); if (-c.z > 45.) return;
 vec3 r = P(u + vec2(px.x, 0.)), l = P(u - vec2(px.x, 0.)), tt = P(u + vec2(0., px.y)), b = P(u - vec2(0., px.y)); vec3 dx = abs(r.z - c.z) < abs(c.z - l.z) ? r - c : c - l, dy = abs(tt.z - c.z) < abs(c.z - b.z) ? tt - c : c - b, n = normalize(cross(dx, dy)), V = normalize(c);
 float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), j2 = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453); n = normalize(n + (vec3(j, j2, fract(j + j2)) - .5) * .10 * ro); vec3 d = reflect(V, n); if (d.z > .35) return;
 float F = .05 + .95 * pow(1. - clamp(dot(-V, n), 0., 1.), 4.), s = .03, hit = 0.; vec3 q = c + n * .01; vec2 h = u; float ps = 0.;
 for (int i = 0; i < 56; i++) { ps = s * (float(i) < 1. ? j : 0.); q += d * s; s *= 1.085; vec4 k = p * vec4(q, 1.); h = k.xy / k.w * .5 + .5; if (h.x < 0. || h.x > 1. || h.y < 0. || h.y > 1. || q.z > -.05) break; float dz = -q.z - lz(h); if (dz > 0. && dz < s * 1.6 + .05) { vec3 a = q - d * s, bb = q; for (int m = 0; m < 5; m++) { vec3 e = (a + bb) * .5; vec4 w = p * vec4(e, 1.); h = w.xy / w.w * .5 + .5; if (-e.z > lz(h)) bb = e; else a = e; } hit = 1.; break; } }
 vec2 e = smoothstep(vec2(0.), vec2(.10), h) * smoothstep(vec2(1.), vec2(.90), h); gl_FragColor = vec4(min(texture2D(t, h).rgb, vec3(6.)), hit * e.x * e.y * gl * clamp(F * (1.6 + wet), 0., .9)); gl_FragColor.rgb *= gl_FragColor.a; }`,
    {
      t: { value: null },
      tD: { value: null },
      pi: { value: null },
      p: { value: null },
      vi: { value: null },
      px: { value: new THREE.Vector2() },
      nr: { value: 0.04 },
      fr: { value: 110 },
      wet: { value: 0 },
    },
  );
  const mRB = M(
    `uniform sampler2D t, ta; uniform vec2 px; void main(){ vec4 s = vec4(0.); float w = 0., z = texture2D(ta, u).g; for (int i = -2; i < 3; i++) for (int j = -3; j < 4; j++) { vec2 q = u + vec2(float(i), float(j)) * px * 1.5; float g = exp(-float(i * i + j * j) * .16) * step(abs(texture2D(ta, q).g - z), .08 * z + .03); s += texture2D(t, q) * g; w += g; } gl_FragColor = s / max(w, 1e-3); }`,
    { t: { value: null }, ta: { value: null }, px: { value: new THREE.Vector2() } },
  );
  const mV = M(
    `#include <packing>
uniform sampler2D ta, sm; uniform mat4 pi, vi, sM; uniform vec3 cp, sd, sc; uniform float k, fr; void main(){ float z = min(texture2D(ta, u).g, 26.); vec4 v = pi * vec4(u * 2. - 1., 1., 1.); vec3 d = v.xyz / v.w / fr, wd = (vi * vec4(d, 0.)).xyz; float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), s = 0.; for (int i = 0; i < 40; i++) { float f = (float(i) + j) / 40.; f = f * f * .6 + f * .4; vec3 w = cp + wd * z * f; vec4 q = sM * vec4(w, 1.); vec3 e = q.xyz / q.w; vec2 g = smoothstep(vec2(0.), vec2(.06), e.xy) * smoothstep(vec2(1.), vec2(.94), e.xy); float lit = step(e.z - .001, unpackRGBAToDepth(texture2D(sm, e.xy))); s += lit * g.x * g.y * (1.2 * f + .4); } float mu = dot(normalize(wd), sd), ph = .35 + 1.6 * pow(max(mu, 0.), 6.); gl_FragColor = vec4(sc * s / 40. * z * k * ph, 1.); }`,
    {
      ta: { value: null },
      sm: { value: null },
      pi: { value: null },
      vi: { value: null },
      sM: { value: null },
      cp: { value: null },
      sd: { value: new THREE.Vector3() },
      sc: { value: new THREE.Color() },
      k: { value: 0 },
      fr: { value: 110 },
    },
  );
  let rf, rf2, vo, vo2;
  let dof = null;
  const pass = (m, to) => {
    Q.material = m;
    R.setRenderTarget(to);
    R.render(S, C);
  };
  function size(w, h) {
    if (w === W && h === H) return;
    dispose();
    W = w;
    H = h;
    rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4 });
    rt.depthTexture = new THREE.DepthTexture(w, h, THREE.UnsignedIntType);
    const a = Math.ceil(w / 2),
      b = Math.ceil(h / 2);
    ao = new THREE.WebGLRenderTarget(a, b, HF);
    ao2 = new THREE.WebGLRenderTarget(a, b, HF);
    dof = new THREE.WebGLRenderTarget(a, b, HF);
    [rf, rf2, vo, vo2] = [0, 1, 2, 3].map(() => new THREE.WebGLRenderTarget(a, b, HF));
    B = [2, 4, 8, 16, 32, 64].map((k) => new THREE.WebGLRenderTarget(Math.max(2, Math.ceil(w / k)), Math.max(2, Math.ceil(h / k)), HF));
  }
  function dispose() {
    for (const q of [rt, ao, ao2, dof, rf, rf2, vo, vo2, ...B])
      if (q) {
        q.depthTexture && q.depthTexture.dispose();
        q.dispose();
      }
    rt = null;
    B = [];
    W = H = 0;
  }
  return {
    dispose,
    render(scene, cam, k = {}) {
      R.getDrawingBufferSize(sz);
      size(sz.x, sz.y);
      const ac = R.autoClear;
      R.setRenderTarget(rt);
      R.render(scene, cam);
      mAO.uniforms.tD.value = rt.depthTexture;
      mAO.uniforms.pi.value.copy(cam.projectionMatrixInverse);
      mAO.uniforms.p.value.copy(cam.projectionMatrix);
      mAO.uniforms.px.value.set(1 / ao.width, 1 / ao.height);
      mAO.uniforms.nr.value = cam.near;
      mAO.uniforms.fr.value = cam.far;
      pass(mAO, ao);
      mBl.uniforms.t.value = ao.texture;
      mBl.uniforms.d.value.set(1 / ao.width, 0);
      pass(mBl, ao2);
      mBl.uniforms.t.value = ao2.texture;
      mBl.uniforms.d.value.set(0, 1 / ao.height);
      pass(mBl, ao);
      const X = window.LOOK || {};
      {
        const g = mR.uniforms;
        g.t.value = rt.texture;
        g.tD.value = rt.depthTexture;
        g.pi.value = cam.projectionMatrixInverse;
        g.p.value = cam.projectionMatrix;
        g.px.value.set(1 / rf.width, 1 / rf.height);
        g.nr.value = cam.near;
        g.fr.value = cam.far;
        g.wet.value = X.wet || 0;
        pass(mR, rf);
        const h = mRB.uniforms;
        h.ta.value = ao.texture;
        h.px.value.set(1 / rf.width, 1 / rf.height);
        h.t.value = rf.texture;
        pass(mRB, rf2);
      }
      const L = window.SUNL;
      mF.uniforms.kv.value = 0;
      mF.uniforms.hz.value = X.hz || 0;
      if (X.vol && L && L.shadow.map) {
        const g = mV.uniforms;
        g.ta.value = ao.texture;
        g.sm.value = L.shadow.map.texture;
        g.pi.value = cam.projectionMatrixInverse;
        g.vi.value = cam.matrixWorld;
        g.sM.value = L.shadow.matrix;
        g.cp.value = cam.position;
        g.sd.value.copy(L.position).sub(L.target.position).normalize();
        g.sc.value.copy(L.color);
        g.k.value = X.vol;
        g.fr.value = cam.far;
        pass(mV, vo);
        mRB.uniforms.t.value = vo.texture;
        mRB.uniforms.ta.value = ao.texture;
        pass(mRB, vo2);
        mF.uniforms.kv.value = 1;
      }
      {
        const g = mF.uniforms;
        g.tr.value = rf2.texture;
        g.tv.value = vo2.texture;
        g.look.value.fromArray(X.look || [1, 1, 0, 0]);
        g.hi.value.fromArray(X.hi || [1, 1, 1]);
        g.lo.value.fromArray(X.lo || [1, 1, 1]);
      }
      let s = rt;
      for (let i = 0; i < B.length; i++) {
        mDn.uniforms.t.value = s.texture;
        mDn.uniforms.px.value.set(1 / s.width, 1 / s.height);
        mDn.uniforms.th.value = i ? 0 : (k.th ?? 1.6);
        pass(mDn, B[i]);
        s = B[i];
      }
      R.autoClear = false;
      for (let i = B.length - 1; i > 0; i--) {
        mUp.uniforms.t.value = B[i].texture;
        mUp.uniforms.px.value.set(1 / B[i].width, 1 / B[i].height);
        pass(mUp, B[i - 1]);
      }
      R.autoClear = ac;
      const f = mF.uniforms;
      f.t.value = rt.texture;
      f.ta.value = ao.texture;
      f.tb.value = B[0].texture;
      f.px.value.set(1 / rt.width, 1 / rt.height);
      f.ka.value = k.ao ?? 1;
      f.kb.value = k.bloom ?? 0.05;
      f.r.value = k.dof ? k.dof[1] : 0;
      f.f.value = k.dof ? k.dof[0] : 1;
      f.gr.value = k.grain || 0;
      f.tm.value = (k.time || 0) % 7;
      f.tint.value.x = k.tint || 0;
      if (k.dof) {
        const g = mD.uniforms;
        g.t.value = rt.texture;
        g.ta.value = ao.texture;
        g.px.value.set(1 / dof.width, 1 / dof.height);
        g.f.value = k.dof[0];
        g.r.value = k.dof[1];
        pass(mD, dof);
        f.td.value = dof.texture;
      }
      pass(mF, null);
      R.setRenderTarget(null);
    },
  };
}
