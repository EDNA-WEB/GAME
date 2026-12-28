import * as THREE from './three.module.min.js';
const ss = (a, b, x) => {
  x = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return x * x * (3 - 2 * x);
};
const li = (P, x) => {
  for (let i = 0; i < P.length - 1; i++)
    if (x <= P[i + 1][0]) {
      const t = ss(P[i][0], P[i + 1][0], x);
      return P[i][1] + (P[i + 1][1] - P[i][1]) * t;
    }
  return P.at(-1)[1];
};
function grid(F, U, V) {
  const p = [],
    ix = [];
  for (let i = 0; i <= U; i++) for (let j = 0; j <= V; j++) p.push(...F(i / U, j / V));
  for (let i = 0; i < U; i++)
    for (let j = 0; j < V; j++) {
      const a = i * (V + 1) + j,
        b = a + V + 1;
      ix.push(a, b, a + 1, b, b + 1, a + 1);
    }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
  g.setIndex(ix);
  g.computeVertexNormals();
  return g;
}
const L = 2.12;
const bodyF = (u, v) => {
  // u pozdĺž, v obvod (zľava dole cez vrch doprava dole)
  let s = -1 + 2 * u,
    kk = 1,
    x;
  const S_ = Math.sign(s),
    as = Math.abs(s);
  if (as > 0.88) {
    const a_ = (((as - 0.88) / 0.12) * Math.PI) / 2;
    x = S_ * (L - 0.09 + 0.09 * Math.pow(Math.sin(a_), 0.7));
    kk = Math.pow(Math.max(0, Math.cos(a_)), 0.4);
  } else x = (S_ * (L - 0.09) * as) / 0.88;
  const q = Math.abs(x) / L,
    e = 1 - 0.25 * ss(0.9, 1, q);
  const top = li(
      [
        [-2.12, 0.86],
        [-1.9, 0.93],
        [-1.3, 0.97],
        [0.9, 0.95],
        [1.6, 0.86],
        [2.12, 0.7],
      ],
      x,
    ),
    bot = li(
      [
        [-2.12, 0.34],
        [-1.7, 0.24],
        [1.7, 0.22],
        [2.12, 0.28],
      ],
      x,
    ),
    w = 0.87 * (1 - 0.1 * Math.pow(q, 5)),
    m = top * 0.52 + bot * 0.48,
    h = ((top - bot) / 2) * (0.55 + 0.45 * e),
    a = Math.PI * (1.5 - 2 * v),
    c = Math.cos(a),
    n = Math.sin(a);
  const P = (t, k) => Math.sign(t) * Math.pow(Math.abs(t), k);
  let y = -w * (0.8 + 0.2 * e) * P(c, 0.26),
    z = m + h * P(n, 0.42);
  const f = (z - bot) / (top - bot);
  y *=
    1 -
    0.055 * Math.pow(Math.max(0, f - 0.45) / 0.55, 2) -
    0.06 * Math.pow(Math.max(0, 0.4 - f) / 0.4, 2) +
    0.012 * Math.exp(-Math.pow((f - 0.72) / 0.05, 2));
  if (n > 0) z += 0.035 * (1 - c * c) * ss(1, 0.5, q);
  return [x, y * kk, m + (z - m) * kk];
};
// bežné auto z blízka; pre autá v diaľke je carLo (asi 30× menej trojuholníkov)
const body = grid(bodyF, 92, 64);
const cabF = (u, v) => {
  const a = u * Math.PI * 2,
    c = Math.cos(a),
    s = Math.sin(a),
    P = (t, k) => Math.sign(t) * Math.pow(Math.abs(t), k);
  const t = Math.min(1, v / 0.72),
    r = Math.max(0, (v - 0.72) / 0.28);
  const xf = 1.12 - 0.72 * Math.pow(t, 0.92),
    xb = -1.62 + 0.7 * Math.pow(t, 1.15),
    w = 0.785 - 0.155 * Math.pow(t, 1.25);
  let k = 1 - ss(0, 1, r) * 0;
  k = Math.cos((r * Math.PI) / 2);
  k = Math.pow(k, 0.55);
  const mx = (xf + xb) / 2,
    hx = ((xf - xb) / 2) * (k * 0.999 + 0.001) * (1 + 0.0 * t),
    z = 0.9 + 0.47 * t + 0.055 * Math.sin((r * Math.PI) / 2);
  return [mx + hx * P(c, 0.34) + s * s * 0, -w * k * P(s, 0.42), z];
};
const cab = grid(cabF, 72, 28);
export const carLo = new Map([
  [body, grid(bodyF, 34, 26)],
  [cab, grid(cabF, 26, 10)],
]);
const carGeoOld = (U, V, U2, V2) =>
  [
    [bodyF, U, V],
    [cabF, U2, V2],
  ].map(([f, a, b]) => {
    const g = grid(f, a, b),
      p = g.attributes.position;
    g.setAttribute('aO', new THREE.BufferAttribute(p.array.slice(), 3));
    g.setAttribute('aS', new THREE.BufferAttribute(new Float32Array(p.count), 1));
    return g;
  });
const lathe = (P, n = 48) =>
  new THREE.LatheGeometry(
    P.map((p) => new THREE.Vector2(...p)),
    n,
  );
const tyre = lathe(
  [
    [0.2, -0.095],
    [0.27, -0.105],
    [0.315, -0.1],
    [0.332, -0.075],
    [0.334, 0],
    [0.332, 0.075],
    [0.315, 0.1],
    [0.27, 0.105],
    [0.2, 0.095],
  ],
  30,
);
const rim = lathe(
  [
    [0, 0.052],
    [0.045, 0.055],
    [0.05, 0.045],
    [0.06, 0.03],
    [0.165, 0.0],
    [0.18, 0.02],
    [0.195, 0.085],
    [0.212, 0.096],
    [0.214, 0.08],
  ],
  30,
);
const PM = (o, r, me, env, envRef, sun) => {
  const m = new THREE.MeshStandardMaterial({ color: o, roughness: r, metalness: me, envMap: env, envMapIntensity: 0.9 });
  m.onBeforeCompile = (s) => {
    s.uniforms.uEnv = envRef;
    s.uniforms.uS = sun;
    s.fragmentShader =
      'uniform vec3 uEnv;uniform float uS;\n' +
      s.fragmentShader.replace(
        '#include <lights_fragment_end>',
        '#include <lights_fragment_end>\nreflectedLight.directDiffuse*=uS;reflectedLight.directSpecular*=uS;reflectedLight.indirectDiffuse*=uEnv;reflectedLight.indirectSpecular*=uEnv;',
      );
  };
  m.customProgramCacheKey = () => 'carp';
  return m;
};
const HUB = new THREE.CylinderGeometry(0.17, 0.17, 0.01, 32),
  SPK = new THREE.BoxGeometry(0.155, 0.03, 0.045);
export function mkWheel(env, envRef, sun) {
  if (AU.ok) {
    const g = new THREE.Group();
    auMesh('wheel', auMat(0xffffff, env, envRef, sun, 0), g).scale.set(1.079, 0.904, 1.079);
    return g;
  }
  const g = new THREE.Group(),
    T = PM(0x101113, 0.82, 0, env, envRef, sun),
    A = PM(0xb9bdc2, 0.28, 0.95, env, envRef, sun),
    D = PM(0x050506, 0.9, 0, env, envRef, sun);
  A.side = 2;
  const add = (G, m) => {
    const o = new THREE.Mesh(G, m);
    o.castShadow = true;
    g.add(o);
    return o;
  };
  add(tyre, T);
  add(rim, A);
  add(HUB, D).position.y = -0.03;
  for (let i = 0; i < 5; i++) {
    const b = add(SPK, A),
      a = (i / 5) * 6.2832;
    b.position.set(Math.cos(a) * 0.115, 0.052, Math.sin(a) * 0.115);
    b.rotation.y = -a;
  }
  return g;
}
const WRK = `{float n=fb3(vO*3.1+uW.w),n2=fb3(vO*11.+uW.w*2.),st=clamp(vS,0.,1.);
  float ru=smoothstep(.76-uW.x*.42,.86-uW.x*.36,n+.22*(n2-.5)+.10*smoothstep(.75,.25,vO.z))*(1.-gG);
  float sc=smoothstep(.72-.42*st,.78-.36*st,n2)*smoothstep(.10,.45,st)*(1.-gG);
  diffuseColor.rgb*=.95+.4*n;diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.30,.30,.31),vec3(.07,.06,.055),n),sc*.85);
  diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.075,.028,.012),vec3(.27,.105,.035),n2),ru*.92);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.17,.12,.075),(1.-gG*.6)*.55*smoothstep(.62,.18,vO.z+.35*(n2-.5)));
  gM=max(gM,max(ru,sc*.7));if(!gl_FrontFacing){diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.05,.045,.04),.7);gM=1.;gG=0.;}
  if(uW.z!=0.){float e=vO.x+.05+.13*sin(vO.z*9.+vO.y*2.)+.08*sin(vO.y*13.+2.)+.06*(n2-.5);if(e*uW.z<0.)discard;diffuseColor.rgb=mix(vec3(.45),diffuseColor.rgb,smoothstep(.0,.05,abs(e)));}}`,
  GLS = `if(gl>.5&&uW.y>.001){vec2 gp=(isS>.5?vO.xz:vO.yz)*8.5,ip=floor(gp),fp=fract(gp);float d1=9.,d2=9.;vec2 id;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 g=vec2(float(i),float(j)),o=vec2(h13(vec3(ip+g,1.)),h13(vec3(ip+g,7.)));float d=length(g+o-fp);if(d<d1){d2=d1;d1=d;id=ip+g;}else if(d<d2)d2=d;}
  if(h13(vec3(id,uW.w))<(uW.y-.12)*1.2)discard;float cr=(1.-smoothstep(.02,.09,d2-d1))*min(1.,uW.y*7.);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.62,.68,.70),cr*.8+.12*min(1.,uW.y*3.));gG*=1.-cr*.8;}`,
  NZ3 =
    'float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb3(vec3 p){return vn3(p)*.56+vn3(p*2.3+5.)*.29+vn3(p*5.1+9.)*.15;}';
// ---- nové auto: "Generic Sedan Car" od Márcio Meireles (MMC Works), CC BY 4.0, upravené pre hru
const AU = { ok: 0, n: 0 };
export const carNew = () => !!AU.ok;
// typy áut: 0 sedan, 1 malé SUV, 2 hatchback, 3 kombi (kým sa typ nenačíta, použije sa sedan)
AU.t = [];
const auT = (k) => AU.t[k | 0] || AU.t[0];
const SED = { f: 1.427, r: -1.197, y: 0.734, z: 0.31, lf: [2.153, 0.542, 0.643], lr: [-2.155, 0.513, 0.852] };
const auGeo = (e, g1) => {
  const at = {
    position: new THREE.BufferAttribute(
      Float32Array.from(g1(Int16Array, e.p), (v) => v / 10000),
      3,
    ),
    normal: new THREE.BufferAttribute(g1(Int8Array, e.n), 3, true),
    uv: new THREE.BufferAttribute(g1(Float32Array, e.uv), 2),
    aC: new THREE.BufferAttribute(g1(Uint8Array, e.c), 3, true),
    aM: new THREE.BufferAttribute(g1(Uint8Array, e.m), 4, true),
  };
  const L = e.i.map((i) => {
    const g = new THREE.BufferGeometry();
    for (const n in at) g.setAttribute(n, at[n]);
    g.setIndex(new THREE.BufferAttribute(g1(e.b === 2 ? Uint16Array : Uint32Array, i), 1));
    return g;
  });
  carLo.set(L[1], L[2]);
  return L;
};
export function carSet({ h, g1 }, map) {
  map.wrapS = map.wrapT = THREE.RepeatWrapping;
  AU.map = map;
  AU.t[0] = { m: SED, body: auGeo(h.body, g1), glass: auGeo(h.glass, g1), wheel: auGeo(h.wheel, g1) };
  AU.ok = 1;
}
export function carMore({ h, g1 }) {
  ['suv', 'hat', 'kom'].forEach((n, i) => {
    AU.t[i + 1] = { m: h.meta[n], body: auGeo(h[n + '_body'], g1), glass: auGeo(h[n + '_glass'], g1), wheel: auGeo(h[n + '_wheel'], g1) };
  });
}
// vlastná kópia tvaru (dá sa krčiť, hrdzavieť a lámať): aO = pôvodná poloha, aS = poškodenie
function auSub(k, lv, keep) {
  const g = AU.t[0][k][lv],
    ix = g.index.array,
    mz = g.attributes.aM.array,
    I = [],
    M = new Map(),
    V = [];
  for (let i = 0; i < ix.length; i += 3) {
    if (keep && !keep(mz[ix[i] * 4 + 2])) continue;
    for (let j = 0; j < 3; j++) {
      let v = M.get(ix[i + j]);
      if (v === undefined) {
        M.set(ix[i + j], (v = V.length));
        V.push(ix[i + j]);
      }
      I.push(v);
    }
  }
  const o = new THREE.BufferGeometry();
  for (const n in g.attributes) {
    const a = g.attributes[n],
      z = a.itemSize,
      f = n === 'normal',
      b = f ? new Float32Array(V.length * z) : new a.array.constructor(V.length * z);
    V.forEach((v, i) => {
      for (let q = 0; q < z; q++) b[i * z + q] = f ? a.array[v * z + q] / 127 : a.array[v * z + q];
    });
    o.setAttribute(n, new THREE.BufferAttribute(b, z, !f && a.normalized));
  }
  o.setIndex(I);
  o.setAttribute('aO', new THREE.BufferAttribute(o.attributes.position.array.slice(), 3));
  o.setAttribute('aS', new THREE.BufferAttribute(new Float32Array(V.length), 1));
  o.setAttribute('aN', new THREE.BufferAttribute(o.attributes.normal.array.slice(), 3));
  return o;
}
const isLid = (z) => (z > 20 && z < 40) || (z > 215 && z < 245);
export const carGeo = (U, V, U2, V2) => {
  if (!AU.ok) return carGeoOld(U, V, U2, V2);
  const l = U >= 110 ? 0 : U >= 60 ? 1 : 2;
  return [auSub('body', l), auSub('glass', l)];
};
// auto s kufrom, ktorý sa dá otvoriť: [karoséria, sklá, veko]
export const carGeoLid = () => (AU.ok ? [auSub('body', 0, (z) => !isLid(z)), auSub('glass', 0), auSub('body', 0, isLid)] : null);
// normály po náraze: kde sa nič nepohlo, ostanú pôvodné
export function carNorm(g) {
  g.computeVertexNormals();
  const { aN: n, aS: s, aO: o, position: p, normal: m } = g.attributes;
  if (!n || !s || !o) return;
  for (let j = 0, i = 0; j < s.count; j++, i += 3)
    if (
      s.array[j] < 0.004 &&
      Math.abs(o.array[i] - p.array[i]) + Math.abs(o.array[i + 1] - p.array[i + 1]) + Math.abs(o.array[i + 2] - p.array[i + 2]) < 0.004
    )
      for (let q = 0; q < 3; q++) m.array[i + q] = n.array[i + q];
  m.needsUpdate = true;
}
// kde má auto svetlá: [x, y, z] vpredu a vzadu
export const carLt = (k = 0) =>
  AU.ok && k && AU.t[k]
    ? { f: AU.t[k].m.lf, r: AU.t[k].m.lr, bf: AU.t[k].m.lf, br: AU.t[k].m.lr }
    : AU.ok
      ? { f: [2.153, 0.542, 0.643], r: [-2.155, 0.513, 0.852], bf: [2.05, 0.678, 0.648], br: [-2.1, 0.658, 0.847] }
      : { f: [2.13, 0.57, 0.625], r: [-2.13, 0.57, 0.7], bf: [2.13, 0.76, 0.625], br: [-2.13, 0.76, 0.7] };
// vlastné (vymyslené) ŠPZ
function plate() {
  const c = document.createElement('canvas'),
    x = c.getContext('2d'),
    n = AU.n++,
    A = 'BDFHKLRTVZ',
    r = (k) => Math.floor(Math.abs(Math.sin(n * 12.9 + k * 78.2) * 43758.5)) % 1000;
  c.width = 256;
  c.height = 56;
  x.fillStyle = '#e9e8e0';
  x.fillRect(0, 0, 256, 56);
  x.strokeStyle = '#1a1c20';
  x.lineWidth = 4;
  x.strokeRect(3, 3, 250, 50);
  x.fillStyle = '#15171b';
  x.font = '600 44px "Barlow Condensed",Arial,sans-serif';
  x.textAlign = 'center';
  x.textBaseline = 'middle';
  x.fillText(`${A[r(1) % 10]}${A[r(2) % 10]} ${String(100 + (r(3) % 900))} ${A[r(4) % 10]}${A[r(5) % 10]}`, 128, 31);
  const t = new THREE.CanvasTexture(c);
  t.anisotropy = 4;
  return t;
}
function auMat(col, env, envRef, sun, gl, pl, W) {
  const pol = !gl && pl && !W && col === POLC,
    m = new THREE.MeshPhysicalMaterial({
      color: col,
      roughness: 1,
      metalness: 1,
      clearcoat: gl ? 0 : 1,
      clearcoatRoughness: 0.04,
      envMap: env,
      envMapIntensity: gl ? 1.3 : 0.95,
      transparent: !!gl,
      depthWrite: !gl,
    });
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, {
      uEnv: envRef,
      uS: sun,
      uP: { value: AU.map },
      uPl: { value: pl || null },
      uLv: { value: pol ? polTex() : null },
    });
    s.vertexShader =
      'attribute vec3 aC;attribute vec4 aM;varying vec3 vO,vC;varying vec4 vQ;varying vec2 vU;\n' +
      s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;vC=aC*aC;vQ=aM;vU=uv;');
    s.fragmentShader =
      'varying vec3 vO,vC;varying vec4 vQ;varying vec2 vU;uniform vec3 uEnv;uniform float uS;uniform sampler2D uP,uPl,uLv;\n' +
      s.fragmentShader
        .replace('void main() {', 'float kR,kM,kC,kA;\nvoid main() {')
        .replace(
          '#include <map_fragment>',
          gl
            ? `kR=.065;kM=0.;kC=0.;kA=1.;
  float tint=smoothstep(.88,1.48,vO.z);
  diffuseColor=vec4(vec3(.006,.013,.016),mix(.12,.86,vQ.z));
  diffuseColor.a+=tint*(1.-diffuseColor.a)*.24;`
            : `kR=vQ.x;kM=vQ.y;kA=vQ.w;kC=step(vQ.x,.2)*(1.-vQ.y);
  if(vQ.z>.75){vec3 t=texture2D(uP,vU).rgb;float k=smoothstep(.35,.65,t.g);kA=t.r;kC=k;kM=.45*k;kR=mix(.5,.36,k);
    ${
      pol
        ? 'if(abs(vO.y)>.55&&vO.x>-.834&&vO.x<.909&&vO.z<1.02){vec3 w=texture2D(uLv,vec2((vO.y>0.?.909-vO.x:vO.x+.834)/1.743,(vO.z-.36)/.58)).rgb;diffuseColor.rgb=w*w*.9;kM=0.;}'
        : ''
    }
    diffuseColor.rgb=mix(vec3(.012)+t.b*t.b*.05,diffuseColor.rgb*.8,k)*mix(.7,1.,smoothstep(.2,.5,vO.z+.02*sin(vO.x*9.+vO.y*7.)));}
  else if(vQ.z>.57){kA*=.9;kC=1.;kM=.45;kR=.36;diffuseColor.rgb*=.8*mix(.7,1.,smoothstep(.2,.5,vO.z+.02*sin(vO.x*9.+vO.y*7.)));}
  else if(vQ.z>.25){vec3 t=texture2D(uPl,vU).rgb;diffuseColor.rgb=t*t;}
  else diffuseColor.rgb=vC;
  // Jemný cestný prach na spodku lakovaných panelov, čistejší lak pri streche.
  if(vQ.z>.57){
    float dust=(1.-smoothstep(.16,.58,vO.z+.025*sin(13.*vO.x+7.*vO.y)))*kC;
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.12,.095,.07),.19*dust);
    kR+=.23*dust;kC*=1.-.56*dust;
  }`,
        )
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=kR;')
        .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=kM;')
        .replace(
          '#include <lights_physical_fragment>',
          '#include <lights_physical_fragment>\n#ifdef USE_CLEARCOAT\nmaterial.clearcoat*=kC;\n#endif',
        )
        .replace(
          '#include <lights_fragment_end>',
          `#include <lights_fragment_end>
  reflectedLight.directDiffuse*=uS;reflectedLight.directSpecular*=uS;reflectedLight.indirectDiffuse*=uEnv;reflectedLight.indirectSpecular*=uEnv;
  {float ao_=kA*mix(.4,1.,smoothstep(.12,.6,vO.z));reflectedLight.indirectDiffuse*=ao_;reflectedLight.indirectSpecular*=mix(.3,1.,ao_);
  #ifdef USE_CLEARCOAT
  clearcoatSpecularDirect*=uS;clearcoatSpecularIndirect*=uEnv*mix(.15,1.,ao_);
  #endif
  }`,
        );
    if (gl)
      s.fragmentShader = s.fragmentShader.replace(
        '#include <opaque_fragment>',
        '{vec3 sp=reflectedLight.directSpecular+reflectedLight.indirectSpecular;float a=diffuseColor.a,l=clamp(max(sp.r,max(sp.g,sp.b)),0.,1.),b=max(a,l);outgoingLight=(outgoingLight-sp)*a/b+sp/b;diffuseColor.a=b;}\n#include <opaque_fragment>',
      );
  };
  if (W) {
    const f = m.onBeforeCompile,
      wr = WRK.replace('(1.-gG*.6)*.55*', '(1.-gG*.6)*.55*clamp(uW.x*4.+.12+vS,0.,1.)*');
    m.side = 2;
    m.onBeforeCompile = (s) => {
      f(s);
      s.uniforms.uW = { value: W.u };
      s.uniforms.uLt = { value: (W.lt ||= new THREE.Vector4()) };
      s.vertexShader = 'attribute vec3 aO;attribute float aS;varying float vS;' + s.vertexShader.replace('vO=position;', 'vO=aO;vS=aS;');
      s.fragmentShader =
        'uniform vec4 uW,uLt;varying float vS;' +
        NZ3 +
        s.fragmentShader.replace(
          gl ? 'mix(.12,.86,vQ.z));' : 'else diffuseColor.rgb=vC;',
          gl
            ? `mix(.12,.86,vQ.z));float gM=0.,gG=1.,gl=1.,isS=step(.8,abs(normalize(cross(dFdx(vO),dFdy(vO))).y));float a0=diffuseColor.a;${GLS}
  if(uW.z!=0.&&(vO.x+.05)*uW.z<0.)discard;kR=mix(.5,.05,gG);diffuseColor.a=mix(max(a0,.8),a0,gG);`
            : `else diffuseColor.rgb=vC;float gM=0.,gG=0.;vec3 d0=diffuseColor.rgb;${wr}
  if(vQ.z<.75){float k=clamp(uW.x+vS,0.,1.)*.6;diffuseColor.rgb=mix(d0,diffuseColor.rgb,k);gM*=k;}
  kR=mix(kR,.78,gM);kM*=1.-gM;kC*=1.-gM;`,
        );
      // svetlá svietia priamo v reflektoroch: uLt = (vpredu, vzadu, smerovky)
      s.fragmentShader = s.fragmentShader.replace(
        '#include <opaque_fragment>',
        gl
          ? '#include <opaque_fragment>\nif(vQ.z<.5&&vO.x>1.5){float y_=abs(vO.y),b_=smoothstep(.668,.697,y_),e_=uLt.x*(1.-b_)*(.35+.65*smoothstep(.13,.0,length(vec2(y_-.58,(vO.z-.643)*1.5))));gl_FragColor.rgb+=vec3(3.2,2.9,2.3)*e_+vec3(3.,1.1,.08)*uLt.z*b_;gl_FragColor.a=max(gl_FragColor.a,clamp(e_+uLt.z*b_,0.,.95));}'
          : '#include <opaque_fragment>\nif(vO.x<-1.8&&vO.z>.767&&vC.r>.2&&vC.g<.02&&vQ.z<.25){float b_=step(.64,abs(vO.y));gl_FragColor.rgb+=vec3(2.2,.05,.03)*uLt.y*(.35+.65*fract(vO.z*22.))*(1.-b_*step(.01,uLt.z))+vec3(2.6,.9,.05)*uLt.z*b_;}',
      );
    };
  }
  m.customProgramCacheKey = () => 'auN' + (gl ? 1 : 0) + (W ? 'w' : '') + (pol ? 'p' : '');
  return m;
}
// policajný náter: biele dvere s nápisom
const POLC = 0x1d3f78;
let polT = null;
function polTex() {
  if (polT) return polT;
  const c = document.createElement('canvas'),
    x = c.getContext('2d');
  c.width = 1024;
  c.height = 320;
  x.fillStyle = '#e8eaec';
  x.fillRect(0, 0, 1024, 320);
  x.fillStyle = '#c8a02c';
  x.fillRect(0, 214, 1024, 14);
  x.fillStyle = '#16305e';
  x.fillRect(0, 234, 1024, 26);
  x.font = '700 150px "Barlow Condensed",Arial,sans-serif';
  x.textAlign = 'center';
  x.textBaseline = 'middle';
  x.fillText('P O L I C E', 512, 128);
  polT = new THREE.CanvasTexture(c);
  polT.anisotropy = 8;
  return polT;
}
const auV = new THREE.Vector3();
// podrobnosť podľa vzdialenosti (vrcholy sú spoločné, mení sa len zoznam trojuholníkov)
function auMesh(k, m, p, kd = 0) {
  const L = auT(kd)[k],
    o = new THREE.Mesh(L[1], m);
  o.castShadow = k !== 'glass';
  o.onBeforeRender = (R, s, c) => {
    const d = auV.setFromMatrixPosition(o.matrixWorld).distanceTo(c.position) * Math.tan(((c.fov || 60) * Math.PI) / 360) * 1.73;
    o.geometry = L[d < 13 ? 0 : d < 38 ? 1 : 2];
  };
  p.add(o);
  return o;
}
function mkAuto(col, env, envRef, sun, W, kd = 0) {
  const g = new THREE.Group(),
    m = auMat(col, env, envRef, sun, 0, plate(), W);
  g.au = 1;
  const T = auT(kd).m;
  g.kd = AU.t[kd] ? kd : 0;
  const gm = auMat(0xffffff, env, envRef, sun, 1, 0, W);
  if (W) {
    W.lt ||= new THREE.Vector4();
    g.add((g.bd = new THREE.Mesh(W.geo[0], m)), (g.cb = new THREE.Mesh(W.geo[1], gm)));
    g.bd.castShadow = true;
    g.lt = W.lt;
  } else {
    g.bd = auMesh('body', m, g, kd);
    g.cb = auMesh('glass', gm, g, kd);
  }
  g.cb.renderOrder = 2;
  if (W && W.bare) return g;
  const wm = auMat(0xffffff, env, envRef, sun, 0);
  for (const x of [T.f, T.r])
    for (const s of [1, -1]) {
      const w = new THREE.Group(),
        k = new THREE.Group();
      w.position.set(x, s * T.y, T.z);
      w.rotation.z = s > 0 ? 0 : Math.PI;
      w.isWh = true;
      w.spin = k;
      w.sg = s;
      w.add(k);
      auMesh('wheel', wm, k, kd);
      g.add(w);
    }
  return g;
}
// W = {u: Vector4(hrdza, rozbité sklá, polovica -1|0|1, semienko), geo: [karoséria, kabína]}
export function mkCar(col, env, envRef, sun, W, kd) {
  if (AU.ok) return mkAuto(col, env, envRef, sun, W, W ? 0 : kd);
  const g = new THREE.Group(),
    S = { value: new THREE.Color(col) };
  const pm = (part) => {
    const m = new THREE.MeshPhysicalMaterial({
      color: col,
      roughness: 0.38,
      metalness: 0.25,
      clearcoat: 1,
      clearcoatRoughness: 0.05,
      envMap: env,
      envMapIntensity: 1.25,
      side: 2,
    });
    m.onBeforeCompile = (s) => {
      s.uniforms.uEnv = envRef;
      s.uniforms.uS = sun;
      s.vertexShader = 'varying vec3 vO;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;');
      s.fragmentShader =
        'varying vec3 vO;uniform vec3 uEnv;uniform float uS;float gE;float ln(float d,float w){return 1.-smoothstep(w,w+max(fwidth(d),.0008),abs(d));}float bx(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}float in_(float d){return 1.-smoothstep(0.,max(fwidth(d),.001),d);}\n' +
        s.fragmentShader
          .replace(
            '#include <map_fragment>',
            part
              ? `
  float ay=abs(vO.y),t=clamp((vO.z-.90)/.47,0.,1.);gE=0.;float xf=1.12-.72*pow(t,.92),xb=-1.62+.70*pow(t,1.15),side=step(.80,abs(normalize(cross(dFdx(vO),dFdy(vO))).y));
  float up=smoothstep(.015,.02,vO.z-.945)*(1.-smoothstep(1.352,1.357,vO.z));
  float sg=in_(-(vO.x-xb-.24+.0))*in_(vO.x-xf+.16)*(1.-ln(vO.x+.16+.03*t,.032));
  float w=.785-.155*pow(t,1.25);float fg=in_(ay-w+.085)*(1.-smoothstep(1.375,1.38,vO.z))*smoothstep(.93,.935,vO.z);
  float isS=smoothstep(w-.075,w-.07,ay);float gl=mix(fg,sg*up,isS);
  float seal=isS*(1.-gl)*in_(-(vO.x-xb-.20))*in_(vO.x-xf+.12)*smoothstep(.925,.93,vO.z)*(1.-smoothstep(1.367,1.372,vO.z));
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012),max(gl,seal));gM=max(gl,seal);gG=gl;
 `
              : `
  float ay=abs(vO.y);gE=0.;float wx=min(length(vec2(vO.x-1.30,vO.z-.34)),length(vec2(vO.x+1.28,vO.z-.34)));if(wx<.385&&ay>.5)discard;
  float sd=smoothstep(.70,.74,ay);float lip=(1.-smoothstep(.405,.408,wx))*sd;
  float gap=max(ln(vO.x-.93-.05*sin(vO.z*3.),.0035),ln(vO.x+.16,.0035));float ra=length(vec2(vO.x+1.28,vO.z-.34))-.47;gap=max(gap,vO.z>.48?ln(vO.x+.98+.18*(vO.z-.9),.0035):ln(ra,.0035)*step(-1.28,vO.x));gap*=sd*smoothstep(.31,.312,vO.z);gap=max(gap,ln(vO.z-.31,.003)*sd*step(vO.x,.93)*step(-.9,vO.x));
  gap=max(gap,ln(ay-.66-.02*vO.x,.003)*step(1.05,vO.x)*step(.72,vO.z)*step(vO.x,1.98));gap=max(gap,ln(ay-.64,.003)*step(vO.x,-1.62)*step(.70,vO.z));
  float hd=in_(-(bx(vec2(vO.x-1.03,vO.z-.79),vec2(.0),.0)-10.))*0.;
  float hnd=max(in_(bx(vec2(vO.x-.10,vO.z-.80),vec2(.085,.014),.013)),in_(bx(vec2(vO.x+.88,vO.z-.80),vec2(.085,.014),.013)))*sd;
  float fr=smoothstep(1.86,1.87,vO.x),bk=smoothstep(-1.93,-1.94,vO.x);
  float hl=fr*in_(bx(vec2(ay-.62,vO.z-.625),vec2(.185,.058),.03)),gr=fr*in_(bx(vec2(ay,vO.z-.61),vec2(.36,.045),.02));
  float lo=fr*in_(bx(vec2(ay,vO.z-.36),vec2(.52,.045),.02)),bm=(fr+bk)*(1.-smoothstep(.498,.50,vO.z))*smoothstep(.445,.447,vO.z);
  float tl=bk*in_(bx(vec2(ay-.62,vO.z-.70),vec2(.17,.06),.02)),tr=sd*in_(bx(vec2(vO.x,vO.z-.50),vec2(.86,.016),.01));
  float plt=(fr*in_(bx(vec2(vO.y,vO.z-.45),vec2(.26,.055),.008))+bk*in_(bx(vec2(vO.y,vO.z-.62),vec2(.26,.055),.008)));
  float bars=.35+.65*step(.45,fract(vO.z*48.));
  vec3 c=diffuseColor.rgb;c*=mix(.62,1.,smoothstep(.24,.52,vO.z+.02*sin(vO.x*9.+vO.y*7.)));c=mix(c,vec3(.02),max(max(lip,gap),max(max(lo,bm),tr)));c=mix(c,vec3(.03)*bars,gr);c=mix(c,vec3(.02),(1.-smoothstep(.27,.275,vO.z)));c=mix(c,vec3(.55),hnd);
  float rr=length(vec2(ay-.66,(vO.z-.625)));c=mix(c,mix(vec3(.75,.78,.8)*(.5+.5*step(.5,fract(ay*40.))),vec3(.95),smoothstep(.05,.03,rr)),hl);c=mix(c,vec3(.42,.012,.01)*(.75+.5*step(.5,fract(ay*55.))),tl);c=mix(c,vec3(.8),plt);c=mix(c,vec3(.05),plt*step(.5,fract(ay*13.))*in_(abs(vO.z-(fr>.5?.45:.62))-.03)*in_(ay-.2));
  diffuseColor.rgb=c;gM=max(max(max(lip,gap),max(bm,tr)),max(lo,1.-smoothstep(.27,.275,vO.z)));gG=max(hl,tl);gM=max(gM,plt);`,
          )
          .replace('void main() {', 'float gM=0.,gG=0.;\nvoid main() {')
          .replace(
            '#include <roughnessmap_fragment>',
            '#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.65,gM);roughnessFactor=mix(roughnessFactor,.04,gG);',
          )
          .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor*=1.-max(gM,gG);')
          .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.clearcoat*=1.-gM*(1.-gG);')
          .replace(
            '#include <lights_fragment_end>',
            '#include <lights_fragment_end>\nreflectedLight.directDiffuse*=uS;reflectedLight.directSpecular*=uS;clearcoatSpecularDirect*=uS;reflectedLight.indirectDiffuse*=uEnv;reflectedLight.indirectSpecular*=uEnv;clearcoatSpecularIndirect*=uEnv;float ao_=mix(.35,1.,smoothstep(.15,.75,vO.z));reflectedLight.indirectDiffuse*=ao_;clearcoatSpecularIndirect*=mix(.25,1.,smoothstep(.3,.8,vO.z));',
          );
    };
    if (W) {
      const f = m.onBeforeCompile;
      m.onBeforeCompile = (s) => {
        f(s);
        s.uniforms.uW = { value: W.u };
        s.vertexShader = 'attribute vec3 aO;attribute float aS;varying float vS;' + s.vertexShader.replace('vO=position;', 'vO=aO;vS=aS;');
        s.fragmentShader =
          'uniform vec4 uW;varying float vS;' +
          NZ3 +
          s.fragmentShader.replace('gG=gl;', 'gG=gl;' + GLS + WRK).replace('gM=max(gM,plt);', 'gM=max(gM,plt);' + WRK);
      };
    }
    m.customProgramCacheKey = () => (W ? 'carw' : 'car') + part;
    return m;
  };
  const M = (o, r, me) => PM(o, r, me || 0, env, envRef, sun);
  const D = M(0x050506, 0.9);
  const add = (G, m, p = g) => {
    const o = new THREE.Mesh(G, m);
    o.castShadow = true;
    p.add(o);
    return o;
  };
  g.bd = add(W ? W.geo[0] : body, pm(0));
  g.cb = add(W ? W.geo[1] : cab, pm(1));
  if (W && W.bare) return g;
  const inn = (g.inn = add(new THREE.BoxGeometry(3.5, 1.16, 0.4), D));
  inn.position.z = 0.46;
  for (const x of [1.3, -1.28])
    for (const s of [1, -1]) {
      const w = new THREE.Group(),
        k = mkWheel(env, envRef, sun);
      w.position.set(x, s * 0.755, 0.335);
      w.rotation.z = s > 0 ? 0 : Math.PI;
      w.isWh = true;
      w.spin = k;
      w.sg = s;
      w.add(k);
      g.add(w);
    }
  for (const s of [1, -1]) {
    const m = add(new THREE.SphereGeometry(1, 24, 16), pm(2));
    m.isMir = true;
    m.material = M(col, 0.3, 0.2);
    m.scale.set(0.055, 0.1, 0.065);
    m.position.set(0.8, s * 0.93, 1.0);
  }
  return g;
}
