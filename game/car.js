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
export const carGeo = (U, V, U2, V2) =>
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
// W = {u: Vector4(hrdza, rozbité sklá, polovica -1|0|1, semienko), geo: [karoséria, kabína]}
export function mkCar(col, env, envRef, sun, W) {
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
