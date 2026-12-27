// Nový Edward: jemnejšia hlava, maľovaná tvár, vlasy z prameňov, plátenné tenisky, látka so švami.
// Súradnice sú v základnom postoji (metre, Z hore). Dáta vyrába tools/build/edward2.
const B64 = { f4: Float32Array, i1: Int8Array, u1: Uint8Array, u2: Uint16Array, i2: Int16Array, u4: Uint32Array };
const dec = (o) => {
  const r = {};
  for (const k in o) {
    const [t, , b] = o[k],
      s = atob(b),
      u = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i);
    r[k] = new B64[t](u.buffer);
  }
  return r;
};
const BUMP = `vec3 edBump(vec3 n, float h, float k){ vec3 px=dFdx(vViewPosition),py=dFdy(vViewPosition),r1=cross(py,n),r2=cross(n,px);float d=dot(px,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2)*k;return normalize(abs(d)*n-g); }
float edH(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float edN2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(edH(i),edH(i+vec2(1,0)),f.x),mix(edH(i+vec2(0,1)),edH(i+vec2(1,1)),f.x),f.y);}
float edL(float d,float w){float a=fwidth(d);return 1.-smoothstep(w-a,w+a,abs(d));}
float edS(float e,float d){float a=max(fwidth(d),1e-6);return smoothstep(e-a,e+a,d);}
float edV(float f){return 1.-smoothstep(.25,.9,f);}
`;
// čo má kto na sebe: farby sú v lineárnom priestore
export const LOOKS = {
  ed2: {
    base: [0.799, 0.497, 0.366],
    hair: [
      [0.03, 0.0145, 0.0075],
      [0.105, 0.053, 0.026],
      [0.215, 0.118, 0.058],
    ],
    iris: [
      [0.05, 0.092, 0.125],
      [0.185, 0.27, 0.315],
    ],
    shoe: [
      [0.36, 0.04, 0.028],
      [0.36, 0.04, 0.028],
    ],
    shirt: 'tee',
    jeans: [
      [0.02, 0.04, 0.092],
      [0.165, 0.25, 0.37],
      [0.5, 0.26, 0.075],
    ],
    print: 'ed2_print.webp',
  },
  // Kevin: tmavomodrá mikina na zips s pruhom, čierne tenisky
  b1: {
    base: [0.73, 0.434, 0.296],
    hair: [
      [0.008, 0.006, 0.0055],
      [0.026, 0.018, 0.0145],
      [0.075, 0.05, 0.038],
    ],
    iris: [
      [0.03, 0.016, 0.008],
      [0.12, 0.062, 0.026],
    ],
    shoe: [
      [0.018, 0.019, 0.022],
      [0.3, 0.03, 0.025],
    ],
    shirt: 'zip',
    jeans: [
      [0.012, 0.018, 0.034],
      [0.07, 0.095, 0.15],
      [0.3, 0.2, 0.1],
    ],
  },
  // Rusty: pruhovaný sveter, sivé rifle
  b2: {
    base: [0.823, 0.479, 0.352],
    hair: [
      [0.115, 0.066, 0.026],
      [0.31, 0.195, 0.085],
      [0.56, 0.4, 0.2],
    ],
    iris: [
      [0.045, 0.075, 0.045],
      [0.2, 0.26, 0.14],
    ],
    shoe: [
      [0.045, 0.06, 0.1],
      [0.05, 0.07, 0.12],
    ],
    shirt: 'stripe',
    jeans: [
      [0.05, 0.052, 0.056],
      [0.23, 0.235, 0.24],
      [0.3, 0.3, 0.29],
    ],
  },
  // Micky: zelené tričko so sedmičkou, svetlé rifle
  b3: {
    base: [0.847, 0.552, 0.423],
    hair: [
      [0.085, 0.019, 0.005],
      [0.29, 0.072, 0.016],
      [0.56, 0.2, 0.05],
    ],
    iris: [
      [0.03, 0.075, 0.06],
      [0.17, 0.32, 0.22],
    ],
    shoe: [
      [0.62, 0.6, 0.54],
      [0.05, 0.16, 0.06],
    ],
    shirt: 'seven',
    jeans: [
      [0.035, 0.075, 0.15],
      [0.26, 0.37, 0.5],
      [0.5, 0.26, 0.075],
    ],
  },
};
// potlač a strih vrchného dielu; premenné: p, sl = vzdialenosť od raglánového švu, hm = lem, hz a mt = nite
const RAG = `float sl=(edA.x-.5)*.04, k=edS(0.,sl), dash=smoothstep(-.3,.3,sin((p.z*1.05+p.x*.4)*2300.));
       float st=(edL(sl-.0030,.00030)+edL(sl+.0030,.00030))*dash*(1.-hm), gv=exp(-pow(sl/.00075,2.))*(1.-hm);`;
const SHIRT = {
  tee: `float sl=(edA.x-.5)*.04;
       float k=edS(0.,sl); vec3 cr=vec3(.735,.690,.600)*(.93+.09*hz+.06*mt), te=vec3(.026,.118,.148)*(.80+.42*hz+.16*mt);
       vec3 c=mix(cr,te,max(k,hm));
       float dash=smoothstep(-.3,.3,sin((p.z*1.05+p.x*.4)*2300.));
       float st=(edL(sl-.0030,.00030)+edL(sl+.0030,.00030))*dash*(1.-hm), gv=exp(-pow(sl/.00075,2.))*(1.-hm);
       c*=1.-.42*gv; c=mix(c,mix(vec3(.50,.46,.38),vec3(.05,.19,.23),k),st*.75); hB+=st*1.1-gv*1.6;
       vec2 q=vec2((edP.x+.068)/.136,(p.z-.8625)/.154); if(edP.y<.0&&q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&k<.5){ vec4 t=texture2D(pT,q); float w=t.a*smoothstep(.0,.3,-edN.y+.15); c=mix(c,t.rgb*(.86+.12*hz),w*.94); rG=mix(rG,.72,w); hB+=w*.6; }`,
  seven: `${RAG} vec3 cr=vec3(.062,.128,.040)*(.86+.24*hz+.12*mt), te=vec3(.022,.030,.022)*(.80+.5*hz+.2*mt); vec3 c=mix(cr,te,max(k,hm));
       c*=1.-.42*gv; c=mix(c,vec3(.12,.17,.09),st*.7); hB+=st*1.1-gv*1.6;
       vec2 q=vec2((edP.x+.075)/.150,(p.z-.865)/.170); if(edP.y<.0&&q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&k<.5){ vec4 t=texture2D(pT,q); float cr2=smoothstep(.62,.70,edN2(p.xz*vec2(700.,260.)+edP.x*90.)*.6+edN2(edP.xz*900.)*.4); float w=t.a*smoothstep(.0,.3,-edN.y+.15)*(1.-.8*cr2); c=mix(c,t.rgb*(.86+.12*hz),w); rG=mix(rG,.66,w); hB+=w*.6; }`,
  stripe: `float tz=p.z*(p.x>.17?1.:1.), ph=fract((tz-.01*sin(edP.x*9.))/.0560); float a_=max(fwidth(tz)/.056,1e-4); float b=smoothstep(.0,a_*1.5,ph)*(1.-smoothstep(.5,.5+a_*1.5,ph));
       vec3 ra=vec3(.255,.046,.024)*(.82+.32*hz+.16*mt), nv=vec3(.016,.019,.030)*(.80+.5*hz+.2*mt); vec3 c=mix(nv,ra,b*(1.-hm)); c=mix(c,vec3(.150,.030,.018)*(.8+.3*hz),hm*.0);
       float rw=sin(p.z*1750.), sw=sin((p.x*1.05+edP.y*.8)*1500.+(rw>0.?1.6:-1.6)); float vw=edV(px*1750.*.42); c*=1.+.16*rw*sw*vw*(1.-hm); hB+=rw*sw*vw*.9*(1.-hm);
       float pil=smoothstep(.80,.92,edN2(edP.xz*430.+edP.y*300.)); c=mix(c,c*1.5+.02,pil*.35);`,
  zip: `float sl=(edA.x-.5)*.04; vec3 nv=vec3(.0135,.0195,.036)*(.80+.45*hz+.2*mt); vec3 c=nv; float fr=smoothstep(.0,.25,-edN.y);
       float z0=p.z-.906; float w1=edL(z0-.0215,.0052)+edL(z0+.0215,.0052), r1=edL(z0,.0128); float tor=1.-smoothstep(.139,.142,p.x)*step(p.z,.93); tor*=step(p.x,.17);
       c=mix(c,vec3(.62,.60,.55)*(.92+.1*hz),clamp(w1,0.,1.)*tor); c=mix(c,vec3(.33,.035,.026)*(.9+.14*hz),r1*tor); hB+=(w1+r1)*tor*.5;
       float zz=step(.985,p.z)*step(edP.y,.0); float x=edP.x; float tape=(1.-edS(.0078,abs(x)))*zz, te2=(1.-edS(.0024,abs(x)))*zz; c=mix(c,vec3(.007),tape*(1.-hm*.0)); float tt=sin(p.z*3300.+(x>0.?3.1416:0.)); c=mix(c,vec3(.36,.35,.33)*(.55+.45*smoothstep(-.2,.4,tt)),te2); rG=mix(rG,.34,te2); hB+=te2*(1.2+1.4*tt)-tape*.6;
       float dz=smoothstep(-.3,.3,sin(p.z*2300.)); float zs=edL(abs(x)-.0112,.0003)*zz*dz; c=mix(c,vec3(.075,.085,.11),zs); hB+=zs;
       float pu=(1.-edS(.0030,length(vec2(x*1.1,max(0.,abs(p.z-.977)-.0065)))))*step(edP.y,.0); c=mix(c,vec3(.40,.39,.37),pu); rG=mix(rG,.30,pu); hB+=pu*4.;
       float k=edS(0.,sl), gv=exp(-pow(sl/.0008,2.))*(1.-hm); c*=1.-.4*gv; hB-=gv*1.4; float st=edL(sl+.0028,.0003)*dz*(1.-hm); c=mix(c,vec3(.075,.085,.11),st*.8); hB+=st;`,
};
// zuby: jednotlivé zuby s medzerami, ďasná a tieň dozadu (kreslí sa v súradniciach základného postoja)
export const teethFx = (m) => {
  const old = m.onBeforeCompile,
    key = m.customProgramCacheKey();
  m.color.set(0xffffff);
  m.roughness = 0.42;
  m.onBeforeCompile = (s, r) => {
    old.call(m, s, r);
    s.vertexShader = 'varying vec3 tP;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntP=position;');
    s.fragmentShader =
      'varying vec3 tP;\n' +
      s.fragmentShader
        .replace(
          '#include <map_fragment>',
          `#include <map_fragment>
      { float x=abs(tP.x), w=max(fwidth(tP.x),.0002), g=min(min(x,abs(x-.0082)),min(abs(x-.0146),abs(x-.0208)));
        float r=min(g,.0035)/.0035; if(tP.z<1.1838-.0011*r*(2.-r)) discard;
        float gap=1.-smoothstep(.0001,.0005+w,g), e=tP.z-(1.1985+.0016*r*(2.-r));
        vec3 c=vec3(.60,.53,.42)*(1.-.10*smoothstep(.010,.022,x)); c*=1.-.5*gap; c=mix(c,vec3(.34,.10,.10),smoothstep(-.0004,.0006,e));
        diffuseColor.rgb=c*mix(.22,1.,smoothstep(-.104,-.128,tP.y)); }`,
        )
        .replace('#include <opaque_fragment>', 'outgoingLight*=.62;\n#include <opaque_fragment>');
  };
  m.customProgramCacheKey = () => key + 'zub';
  m.needsUpdate = true;
};
const DATA = {};
export const loadLook = (id, { tex, loadJson }) =>
  (DATA[id] ||= (async () => {
    const n = id === 'ed2' ? 'ed2_' : id + 'n_',
      [J, K, L_, faceT, faceH, printT, hairT] = await Promise.all([
        loadJson(n + 'a.json'),
        loadJson(n + 'skin.json'),
        loadJson(n + 'cloth.json'),
        tex(n + 'face.jpg'),
        tex(n + 'faceh.jpg', false),
        LOOKS[id].print ? tex(LOOKS[id].print) : null,
        (DATA.hairT ||= tex('ed2_hair.webp')),
      ]);
    return { id, J, K, L_, faceT, faceH, printT, hairT, g: {} };
  })().catch((e) => {
    delete DATA[id];
    throw e;
  }));
// sedmička na Mickyho tričku
const seven = (THREE) => {
  const c = document.createElement('canvas');
  c.width = 900;
  c.height = 1020;
  const x = c.getContext('2d'),
    p = (o) => {
      x.beginPath();
      for (const q of [
        [130, 120],
        [770, 120],
        [770, 300],
        [500, 900],
        [290, 900],
        [545, 310],
        [310, 310],
        [310, 380],
        [130, 380],
      ])
        x.lineTo(...q);
      x.closePath();
      x.lineJoin = 'miter';
      x.lineWidth = o;
      x.stroke();
    };
  x.strokeStyle = x.fillStyle = '#d8d2bf';
  p(74);
  x.strokeStyle = '#1d2b16';
  p(40);
  x.fillStyle = '#d8d2bf';
  x.fill();
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
};
export function makeLook(data, { THREE, C, like: LK, cloneM, mat, eyesGeo }) {
  const { J, K, L_, faceT, faceH, printT, hairT, id, g: GEO } = data,
    O = LOOKS[id],
    print = printT || (O.shirt === 'seven' ? (data.pr ||= seven(THREE)) : null),
    v3 = (a) => ({ value: new THREE.Vector3(...a) }),
    at = (g, n, a, s, nm) => g.setAttribute(n, new THREE.BufferAttribute(a, s, nm)),
    geo = (d) => {
      const g = new THREE.BufferGeometry();
      at(g, 'position', d.position, 3);
      at(g, 'normal', d.normal, 4, true);
      // tretia zložka stačí: three číta vec3 zo štvorice
      if (d.uv) at(g, 'uv', d.uv, 2);
      at(g, 'skinIndex', d.skinIndex, 4);
      at(g, 'skinWeight', d.skinWeight, 4, true);
      g.setIndex(new THREE.BufferAttribute(d.index, 1));
      return g;
    },
    mesh = (g, m, like) => {
      const o = new THREE.SkinnedMesh(g, m);
      o.bind(C.skel, new THREE.Matrix4());
      o.frustumCulled = false;
      o.castShadow = o.receiveShadow = true;
      o.visible = false;
      C.g.add(o);
      return o;
    },
    // nový materiál prevezme svetlo a prostredie od pôvodného Edwardovho materiálu
    make = (part, like, set, hook) => {
      const m = cloneM(mat(part));
      Object.assign(m, set);
      m.sunRef = like.sunRef;
      m.envRef = like.envRef;
      m.envMap = like.envMap;
      const obc = m.onBeforeCompile,
        key = m.customProgramCacheKey();
      m.onBeforeCompile = function (s) {
        obc.call(this, s);
        hook(s);
      };
      m.customProgramCacheKey = () => key + ':ed2:' + part + hook.length + (set.k2 || '');
      return m;
    },
    vs = (s, decl, code) => {
      s.vertexShader = decl + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + code);
    },
    fs = (s, decl, L) => {
      let f = decl + s.fragmentShader.replace('#include <common>', '#include <common>\n');
      f = f.replace('void main() {', BUMP + 'void main() {');
      for (const [a, b] of L) {
        if (!f.includes(a)) console.warn('ed2: chýba', a);
        f = f.replace(a, b);
      }
      s.fragmentShader = f;
    },
    E = {},
    foot = { value: 0 },
    wet = { value: 0 };
  // ---------------------------------------------------------------- koža
  {
    const skinGeo = () => {
      const d = dec(K.skin),
        g = geo(d);
      at(g, 'scalp', d.scalp, 1, true);
      at(g, 'can', d.can, 3);
      const n = d.position.length / 3;
      g.morphAttributes.position = Array.from({ length: 10 }, (_, j) => {
        const a = new Float32Array(n * 3),
          q = d['m' + j];
        for (let i = 0; i < a.length; i++) a[i] = q[i] * K.mo;
        return new THREE.BufferAttribute(a, 3);
      });
      g.morphTargetsRelative = true;
      return g;
    };
    const g = (GEO.skin ||= skinGeo());
    const like = LK.skin,
      m = make('skin', like, { roughness: 0.52, k2: 's' }, (s) => {
        s.uniforms.fT = { value: faceT };
        s.uniforms.fH = { value: faceH };
        s.uniforms.uFoot = foot;
        s.uniforms.uB = v3(O.base);
        s.uniforms.uS = v3(O.hair[0].map((v, i) => v * 0.8 + O.hair[1][i] * 0.25));
        vs(
          s,
          'attribute float scalp; attribute vec3 can; varying vec3 edP; varying vec3 edN; varying float edC;\n',
          'edP=can; edN=normal; edC=scalp;',
        );
        // presvitanie: červené svetlo sa v koži rozleje ďalej než modré, okraj tieňa je mäkký
        const a = s.fragmentShader.replace(/float dd = texture2D\(uDet[^;]*;/, 'float dd = 0.;');
        s.fragmentShader = a
          .replace(/vec3 wr = vec3\([^;]*;/, 'vec3 wr = vec3(.24,.165,.135);')
          .replace('/ (1. + wr))', '/ (1. + wr)) * vec3(.93,1.,1.)');
        fs(
          s,
          'uniform sampler2D fT, fH; uniform float uFoot; uniform vec3 uB, uS; varying vec3 edP; varying vec3 edN; varying float edC; float edF=0.; float edB=0.; float edM=0.;\n',
          [
            [
              '#include <map_fragment>',
              `if(edP.z<uFoot) discard;
            #include <map_fragment>
            { vec2 q=vec2((edP.x+.075)/.15,(edP.z-1.165)/.16); vec3 nn=normalize(edN);
              edF=smoothstep(.12,.48,-nn.y)*smoothstep(-.02,-.075,edP.y)*smoothstep(1.166,1.182,edP.z)*(1.-smoothstep(1.302,1.322,edP.z))*(1.-smoothstep(.066,.072,abs(edP.x)));
              float lipL=exp(-pow((edP.z-1.1885+1.8*edP.x*edP.x)/.0016,2.))*(1.-smoothstep(.018,.022,abs(edP.x)))*smoothstep(-.10,-.115,edP.y);
              vec3 fc=texture2D(fT,q).rgb;
              vec3 bs=uB;
              float ear=smoothstep(.071,.080,abs(edP.x))*step(1.17,edP.z);
              float kn=(1.-smoothstep(.0,.03,abs(abs(edP.x)-.392)))*step(edP.z,1.);
              vec3 body=mix(diffuseColor.rgb,bs*(.93+.14*edN2(edP.xz*90.+edP.y*70.)),.72);
              body=mix(body,body*vec3(1.0,.72,.66),.45*ear+.28*kn);
              float mouth=step(diffuseColor.g,.075)*step(.09,diffuseColor.r)*step(-.112,edP.y);
              float inm=step(abs(edP.x),.036)*step(1.155,edP.z)*step(edP.z,1.222)*step(edP.y,-.07)*max(smoothstep(.0,.25,nn.y),step(-.120,edP.y)*step(.5,nn.z)); // vnútro pier a úst
              diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.23,.055,.055),vec3(.035,.008,.008),smoothstep(-.138,-.095,edP.y)),inm); mouth=max(mouth,inm); edM=inm;
              diffuseColor.rgb=mix(mix(body,diffuseColor.rgb,mouth),fc,edF*(1.-mouth));
              diffuseColor.rgb=mix(diffuseColor.rgb,uS*(.7+.6*edN2(edP.xy*1400.)),edC*.94);
              diffuseColor.rgb*=1.-.85*lipL; edB=edF*texture2D(fH,q).r+(1.-edF)*.5; }`,
            ],
            [
              '#include <roughnessmap_fragment>',
              `#include <roughnessmap_fragment>
            { float ns=exp(-dot(vec2(edP.x,edP.z-1.226)*62.,vec2(edP.x,edP.z-1.226)*62.)), fo=exp(-pow((edP.z-1.296)/.016,2.));
              float lip=exp(-pow(edP.x/.018,2.)-pow((edP.z-1.186)/.008,2.));
              roughnessFactor=mix(.60,.47,max(ns,fo*.7)*edF); roughnessFactor=mix(roughnessFactor,.36,lip*edF);
              roughnessFactor=clamp(roughnessFactor-(edB-.5)*.45,.25,.85); roughnessFactor=mix(roughnessFactor,.9,edC); }`,
            ],
            [
              '#include <normal_fragment_maps>',
              `normal=normalize(vNormal)*faceDirection; { float px_=max(length(dFdx(vViewPosition)),length(dFdy(vViewPosition))); normal=edBump(normal,edB,.00012*(1.-smoothstep(.0002,.0011,px_))); }`,
            ],
            [
              '#include <opaque_fragment>',
              `{ float ear=smoothstep(.072,.082,abs(edP.x))*step(1.17,edP.z), rm=pow(1.-abs(dot(normal,normalize(vViewPosition))),3.);
              outgoingLight*=1.-.72*edM; outgoingLight+=vec3(.20,.035,.014)*ear*rm*uEnv; float m_=max(outgoingLight.r,max(outgoingLight.g,outgoingLight.b)); outgoingLight*=1./(1.+1.1*max(0.,m_-.55)); }
            #include <opaque_fragment>`,
            ],
          ],
        );
      });
    E.skin = mesh(g, m);
    E.skin.updateMorphTargets();
  }
  // ---------------------------------------------------------------- oči: dúhovka kreslená v shaderi, ostrá aj zblízka
  {
    const like = LK.eyes,
      m = make('eyes', like, { roughness: 0.08, k2: 'e' }, (s) => {
        Object.assign(s.uniforms, {
          eC: v3([K.eye[0], K.eye[1] + 0.005, K.eye[2]]),
          eR: { value: 0.0158 / K.er },
          iA: v3(O.iris[0]),
          iB: v3(O.iris[1]),
        });
        vs(s, 'varying vec3 edP;\n', 'edP=position;');
        fs(s, 'uniform vec3 eC, iA, iB; uniform float eR; varying vec3 edP; vec2 iU; float iR;\n', [
          [
            '#include <roughnessmap_fragment>',
            `iU=vMapUv-(edP.x>0.?vec2(.29,.29):vec2(.705,.705)); iR=length(iU);
            { vec3 q=(vec3(abs(edP.x),edP.yz)-eC)*eR; float an=atan(iU.y,iU.x), lid=smoothstep(-.002,.0065,q.z), duct=1.-smoothstep(.001,.0048,length(q.xz-vec2(-.011,-.001)));
              float t=clamp(iR/.113,0.,1.), f1=edN2(vec2(an*22.,t*3.)), f2=edN2(vec2(an*58.+7.,t*7.)), cr=edN2(vec2(an*9.,t*8.+3.));
              vec3 a=iA, b=iB, am=vec3(.24,.17,.075);
              vec3 c=mix(a,b,clamp(.15+.75*f1*f2*1.6+.25*cr,0.,1.)); c=mix(c,am*(.6+.8*f2),.75*exp(-pow((t-.44)/.10,2.))*(.5+.6*f1));
              c*=mix(1.,.16,smoothstep(.80,.98,t)); c*=1.+.9*smoothstep(.25,-.9,iU.y/.113)*(1.-smoothstep(.7,.95,t)); c*=smoothstep(.31,.38,t+.03*(f2-.5));
              vec3 w=diffuseColor.rgb*vec3(1.02,.99,.985); w=mix(w,vec3(.62,.25,.21),.6*duct); w*=1.-.30*smoothstep(.115,.150,.265-iR);
              diffuseColor.rgb=mix(c,w,smoothstep(.108,.118,iR))*(1.-.50*lid); }
            float roughnessFactor=.07;`,
          ],
          [
            '#include <opaque_fragment>',
            `{ vec2 g=iU-vec2(-.036,.040)-.012*normal.xy; float s1=1.-smoothstep(.010,.021,length(g*vec2(1.,.85))); vec2 g2=iU-vec2(.040,-.030); float s2=1.-smoothstep(.004,.016,length(g2));
              outgoingLight+=vec3(.80,.90,1.)*(s1*(.34+.5*clamp(uEnv.g,0.,1.))+s2*.07); }
            #include <opaque_fragment>`,
          ],
        ]);
      });
    E.eyes = mesh(eyesGeo, m);
    E.eyes.castShadow = false;
  }
  // ---------------------------------------------------------------- vlasy
  {
    const g = (GEO.hair ||= (() => {
      const d = dec(J.hair),
        g = geo(d);
      at(g, 'ed', d.ed, 4, true);
      return g;
    })());
    hairT.wrapS = hairT.wrapT = THREE.ClampToEdgeWrapping;
    hairT.flipY = false;
    hairT.anisotropy = 8;
    hairT.needsUpdate = true;
    const like = LK.hair,
      m = make(
        'shirt',
        like,
        { map: hairT, normalMap: null, side: 2, alphaTest: 0.3, alphaToCoverage: true, roughness: 0.62, k2: 'h' },
        (s) => {
          Object.assign(s.uniforms, { hA: v3(O.hair[0]), hM: v3(O.hair[1]), hL: v3(O.hair[2]) });
          vs(s, 'attribute vec4 ed; varying vec4 edA; varying vec3 edP;\n', 'edA=ed; edP=position;');
          fs(s, 'uniform vec3 hA, hM, hL; varying vec4 edA; varying vec3 edP;\n', [
            [
              '#include <map_fragment>',
              `vec4 tx=texture2D(map,vMapUv);
            { float t=vMapUv.y; vec3 dk=hA, md=hM, lt=hL;
              float g=clamp(tx.r*.80+(edA.x-.5)*.30+.03,0.,1.);
              vec3 c=mix(mix(dk,md,smoothstep(.05,.6,g)),lt,smoothstep(.45,1.05,g+.22*t));
              float rt=mix(.30,1.,smoothstep(.0,.42,t)), ly=mix(.42,1.,smoothstep(.0,.62,edA.z+.18*t));
              diffuseColor=vec4(c*rt*ly,clamp(tx.a*(1.15+.55*t),0.,1.)*step(.02+.34*fract(tx.r*7.31+edA.x),t)); }`,
            ],
            ['#include <normal_fragment_maps>', 'normal=normalize(vNormal);'],
            [
              '#include <lights_fragment_end>',
              `#include <lights_fragment_end>
            #if NUM_DIR_LIGHTS > 0
            { vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition); vec2 sx=dFdx(vMapUv),sy=dFdy(vMapUv);
              vec3 T=dy*sx.x-dx*sy.x; float tl=length(T); if(tl>1e-9){ T/=tl;
                vec3 Lh=normalize(directionalLights[0].direction+normalize(vViewPosition)); float sh=clamp(directLight.color.r/max(directionalLights[0].color.r,1e-5),0.,1.);
                float s1=dot(normalize(T+normal*(.10+.10*(tx.r-.5))),Lh), s2=dot(normalize(T-normal*(.16-.12*(tx.r-.5))),Lh);
                float a1=pow(max(0.,1.-s1*s1),70.), a2=pow(max(0.,1.-s2*s2),14.), w=clamp(dot(normal,directionalLights[0].direction)*.7+.45,0.,1.);
                reflectedLight.directSpecular=directionalLights[0].color*sh*w*(diffuseColor.rgb*1.3*a1+diffuseColor.rgb*1.0*a2)*(.35+.9*tx.r)*smoothstep(.08,.5,vMapUv.y)*uSun; } }
            #endif
            { vec3 d_=reflectedLight.directDiffuse+reflectedLight.directSpecular; float m_=max(d_.r,max(d_.g,d_.b)), k_=1./(1.+1.6*max(0.,m_-.16)); reflectedLight.directDiffuse*=k_*.8; reflectedLight.directSpecular*=k_; float g_=dot(reflectedLight.directDiffuse,vec3(.3,.59,.11)); reflectedLight.directDiffuse=mix(reflectedLight.directDiffuse,vec3(g_),.38); g_=dot(reflectedLight.indirectDiffuse,vec3(.3,.59,.11)); reflectedLight.indirectDiffuse=mix(reflectedLight.indirectDiffuse,vec3(g_),.22); }
            reflectedLight.indirectSpecular*=.45;`,
            ],
          ]);
        },
      );
    E.hair = mesh(g, m);
    E.hair.customDepthMaterial = new THREE.MeshDepthMaterial({
      depthPacking: THREE.RGBADepthPacking,
      map: hairT,
      alphaMap: null,
      alphaTest: 0.35,
      side: 2,
    });
  }
  // ---------------------------------------------------------------- tenisky
  {
    const g = (GEO.shoes ||= (() => {
      const d = dec(J.shoes),
        g = geo(d);
      at(g, 'ed', d.ed, 4);
      return g;
    })());
    const m = make('shirt', LK.shirt, { map: null, normalMap: null, side: 0, roughness: 0.85, k2: 't' }, (s) => {
      Object.assign(s.uniforms, { sA: v3(O.shoe[0]), sB: v3(O.shoe[1]) });
      vs(s, 'attribute vec4 ed; varying vec4 edA; varying vec3 edP; varying vec3 edN;\n', 'edA=ed; edP=position; edN=normal;');
      const cut = (x) => x.replace(/float dd = texture2D\(uDet[^;]*;/, 'float dd = 0.;');
      s.fragmentShader = cut(s.fragmentShader);
      fs(s, 'uniform vec3 sA, sB; varying vec4 edA; varying vec3 edP; varying vec3 edN; float hB=0.; float rG=.85;\n', [
        [
          '#include <map_fragment>',
          `{ vec3 p=vec3(abs(edP.x),edP.yz); float pt=floor(edA.x+.5); float dx=p.x-(.1612-.45*(p.y+.055)*(p.y+.055));
            float sp=.006*smoothstep(-.115,-.175,p.y)+.002*smoothstep(.02,.045,p.y); float fz=p.z-sp;
            vec3 rub=vec3(.70,.68,.62), red=sA; float dirt=edN2(edP.xy*vec2(120.,120.)+edP.z*60.);
            float px=max(length(dFdx(edP)),length(dFdy(edP)));
            vec2 wv=vec2(dx*.8+p.y,p.z*.9+dx*.5)*1250.; float vis=edV(px*1250.*.35); float yarn=(sin(wv.x*3.1416)*sin(wv.y*3.1416));
            if(pt<.5){ vec3 c=rub; float st=edL(fz-.0122,.0009)+edL(fz-.0052,.00045)*.55; c=mix(c,sB*1.1,clamp(st,0.,1.)*step(-.0025,fz)); rG=.62;
              float rib=step(p.y,-.128)*step(fz,.0105)*step(.0,fz); hB=rib*sin(edP.x*2600.)*.5*edV(px*900.); c*=mix(1.,.80+.2*hB,rib);
              c*=mix(.42+.25*dirt,1.,smoothstep(-.004,.009,fz+.003*dirt)); if(edN.z<-.6) c*=.45; diffuseColor.rgb=c; }
            else if(pt<1.5){ float cp=p.y+9.*dx*dx; float cap=1.-edS(-.1345,cp);
              vec3 c=red*(.86+.22*edN2(edP.xz*55.)+.14*yarn*vis); hB=yarn*vis*.55; rG=.92;
              float th=smoothstep(-.1165,-.112,p.y)*(1.-edS(.0118+.05*max(0.,p.y+.105),abs(dx)))*step(p.y,.0);
              vec3 tg=red*.62*(.9+.2*yarn*vis); c=mix(c,tg,th); float te=abs(dx)-(.0118+.05*max(0.,p.y+.105));
              float inr=step(-.112,p.y)*step(p.y,-.02); c*=1.-.45*exp(-pow((te+.0012)/.0016,2.))*inr*step(te,0.);
              float dsh=smoothstep(-.35,.25,sin(p.y*2600.));
              float sew=max(edL(te-.0024,.00032),edL(te-.0092,.00032)*step(-.108,p.y))*inr*dsh; float sw2=edL(cp+.1310,.00033)*smoothstep(-.35,.25,sin(dx*2600.));
              float bk=(1.-edS(.0075,abs(dx+.0015)))*step(.02,p.y); c=mix(c,rub*.92,bk); float sw3=edL(abs(dx+.0015)-.0062,.0003)*step(.02,p.y)*smoothstep(-.35,.25,sin(p.z*2600.));
              c=mix(c,vec3(.78,.74,.66),clamp(sew+sw2,0.,1.)*(1.-cap)); c=mix(c,sB,sw3); hB+=(sew+sw2)*1.4-.8*exp(-pow((te-.0002)/.0006,2.))*inr;
              vec3 cc=rub*(.95+.06*dirt); c=mix(c,cc,cap); hB=mix(hB,0.,cap); rG=mix(rG,.50,cap); c*=mix(1.,.6,exp(-pow((cp+.1343)/.0008,2.)));
              c*=mix(.55+.2*dirt,1.,smoothstep(.0175,.026,fz)); c*=.94+.10*edN2(edP.xy*40.); diffuseColor.rgb=c; }
            else if(pt<2.5){ float w=sin((edP.x*.9+edP.y*1.3+edP.z)*5200.); diffuseColor.rgb=vec3(.72,.70,.64)*(.90+.14*w*edV(px*5200.*.25)); hB=w*.35*edV(px*5200.*.25); rG=.9; }
            else { diffuseColor.rgb=vec3(.40,.39,.37); rG=.32; } }
            `,
        ],
        ['#include <roughnessmap_fragment>', 'float roughnessFactor=rG;'],
        ['#include <normal_fragment_maps>', 'normal=edBump(normalize(vNormal)*faceDirection,hB,.00022);'],
      ]);
    });
    E.shoes = mesh(g, m);
  }
  // ---------------------------------------------------------------- tričko a rifle: záhyby sú priamo v sieti, švy a tkanina v shaderi
  const day = (E.day = { value: 1 }),
    cloth = (k, like, frag, uni = {}) => {
      const g = (GEO[k] ||= (() => {
        const d = dec(L_[k]),
          g = geo(d);
        at(g, 'rest', d.rest, 3);
        at(g, 'arm', d.arm, 1, true);
        at(g, 'hem', d.hem, 1, true);
        return g;
      })());
      const m = make(
        'shirt',
        like,
        { map: like.map, normalMap: null, side: 2, roughness: 0.92, k2: k + (k === 'shirt' ? O.shirt : '') },
        (s) => {
          s.uniforms.uDay2 = day;
          s.uniforms.uWt = wet;
          Object.assign(s.uniforms, uni);
          vs(
            s,
            'attribute vec3 rest; attribute float arm, hem; varying vec3 edP; varying vec3 edN; varying vec2 edA;\n',
            'edP=rest; edN=normal; edA=vec2(arm,hem);',
          );
          s.fragmentShader = s.fragmentShader.replace(/float dd = texture2D\(uDet[^;]*;/, 'float dd = 0.;');
          fs(
            s,
            'uniform float uDay2, uWt; uniform sampler2D pT; uniform vec3 jA, jB, jT; varying vec3 edP; varying vec3 edN; varying vec2 edA; float hB=0.; float rG=.92;\n',
            [
              [
                '#include <map_fragment>',
                '#include <map_fragment>\n{ vec3 p=vec3(abs(edP.x),edP.yz); float px=max(length(dFdx(edP)),length(dFdy(edP)));\n' +
                  frag +
                  '\n if(!gl_FrontFacing) diffuseColor.rgb*=.45; diffuseColor.rgb*=1.-.35*uWt; rG=mix(rG,.42,uWt); }',
              ],
              ['#include <roughnessmap_fragment>', 'float roughnessFactor=rG;'],
              ['#include <normal_fragment_maps>', 'normal=edBump(normalize(vNormal)*faceDirection,hB,.00030);'],
              // látka rozptyľuje svetlo: v izbách a v noci nesmie sčernieť
              ['#include <lights_fragment_end>', '#include <lights_fragment_end>\nreflectedLight.indirectDiffuse*=1.4;'],
            ],
          );
        },
      );
      return mesh(g, m);
    };
  if (print) print.wrapS = print.wrapT = THREE.ClampToEdgeWrapping;
  E.shirt = cloth(
    'shirt',
    LK.shirt,
    `float an=atan(edP.x,-(edP.y+.03)), wd=p.z>1.05?.0135:p.x>.2?.020:.017, hd=edA.y*.05-wd, hm=1.-edS(0.,hd);
     float knit=sin((p.x*1.05+edP.y*.8)*4300.), kn2=sin(p.z*5200.+knit*1.2), vk=edV(px*4300.*.45);
     float hz=edN2(vec2(p.x*420.,p.z*2600.)+edP.y*300.), mt=edN2(edP.xz*34.+edP.y*20.);
     float rb=p.x>.17&&p.z<.93?sin((p.x*.55-p.z*.83+edP.y*1.6)*1150.):sin(an*(p.z>1.05?150.:230.)); float vr=edV(px*1250.*.30);
     if(uDay2>2.5){
       // nemocničné pyžamo: zvislé prúžky
       float sx=p.x>.165?(p.x*.57+p.z*.82)*0.+edP.y*1.: an*.135; float a_=max(fwidth(sx),1e-5); float q=abs(fract(sx/.0125)-.5)*.0125; float b=1.-smoothstep(.0019-a_,.0019+a_,q);
       vec3 c=mix(vec3(.40,.60,.65),vec3(.16,.36,.44),b*.8)*(.90+.12*hz+.06*mt); float pl=edL(edP.x,.012)*step(edP.y,.0); float e2=exp(-pow((abs(edP.x)-.012)/.0007,2.))*step(edP.y,.0); c*=1.-.35*e2; hB-=e2;
       float bt=1.; for(int i=0;i<5;i++) bt=min(bt,length(vec2(edP.x,p.z-(1.085-.085*float(i))))); float bb=(1.-edS(.0046,bt))*step(edP.y,.0); c=mix(c,vec3(.62,.64,.62)*(1.-.5*(1.-edS(.0009,abs(bt-.0015)))),bb); hB+=bb*3.; rG=mix(rG,.4,bb);
       diffuseColor.rgb=c;
     } else if(uDay2>1.5){
       // mikina s kapucňou: vrecko, šnúrky, hrubší úplet
       vec3 c=diffuse*(.78+.40*hz+.22*mt); float fr=step(edP.y,.0)*smoothstep(.0,.2,-edN.y); float dz=smoothstep(-.3,.3,sin((p.z*1.05+p.x*.7)*2300.));
       float pk=max(max(p.z-.800,.706-p.z),p.x-(.098-.42*max(0.,p.z-.752))); float pg=exp(-pow(pk/.0010,2.))*fr; c*=1.-.5*pg; hB-=pg*2.; hB+=smoothstep(.0,-.004,pk)*fr*1.2;
       float ps=(edL(pk+.0030,.0003)+edL(pk+.0062,.0003))*fr*dz; c=mix(c,diffuse*2.1+.01,ps*.7); hB+=ps;
       float sl=(edA.x-.5)*.04, gv=exp(-pow(sl/.0008,2.))*(1.-hm); c*=1.-.35*gv; hB-=gv*1.3; float st=edL(abs(sl)-.0030,.0003)*dz*(1.-hm); c=mix(c,diffuse*1.9+.008,st*.6);
       float wob=.0022*sin(p.z*46.+(edP.x>0.?0.:1.7)); float co=abs(p.x-.024-wob); float cz=step(.985,p.z)*step(p.z,1.125)*fr; float cd=(1.-edS(.0024,co))*cz; float tw=sin(p.z*2100.+edP.x*900.); c=mix(c,vec3(.50,.48,.43)*(.82+.2*tw),cd); hB+=cd*(2.2+tw*.5); c*=1.-.35*(1.-smoothstep(.0024,.0058,co))*cz*(1.-cd);
       float ti=(1.-edS(.0031,co))*step(.972,p.z)*step(p.z,.988)*fr; c=mix(c,vec3(.30,.29,.27),ti); rG=mix(rG,.35,ti); hB+=ti*2.;
       diffuseColor.rgb=c;
     } else if(uDay2>.5){
       ${SHIRT[O.shirt]}
       diffuseColor.rgb=c*diffuse;
     } else diffuseColor.rgb*=.90+.20*hz;
     diffuseColor.rgb*=1.+.10*knit*kn2*vk*(1.-hm); hB+=knit*kn2*vk*.35*(1.-hm);
     float he=exp(-pow(hd/.0009,2.)); diffuseColor.rgb*=1.-.25*he*min(uDay2,1.); diffuseColor.rgb*=mix(1.,.80+.20*rb,hm*vr); hB+=rb*hm*vr*1.5;`,
    { pT: { value: print }, jA: v3(O.jeans[0]), jB: v3(O.jeans[1]), jT: v3(O.jeans[2]) },
  );
  E.pants = cloth(
    'pants',
    LK.pants,
    `float s=edP.x>0.?1.:-1.; float mt=edN2(edP.xz*26.+edP.y*31.), slub=edN2(vec2((p.x+edP.y*.8)*900.,p.z*38.));
     float tw=sin((p.x*.9+edP.y*.75+p.z*.8)*3100.), vt=edV(px*3100.*.42);
     if(uDay2>2.5){ float sx=atan(edN.x*s,-edN.y)*.052; float a_=max(fwidth(sx),1e-5); float q=abs(fract(sx/.0125)-.5)*.0125; float b=1.-smoothstep(.0019-a_,.0019+a_,q); diffuseColor.rgb=mix(vec3(.40,.60,.65),vec3(.16,.36,.44),b*.8)*(.90+.16*slub); }
     else if(uDay2>.5){
       float cx=p.x-(.150-.115*smoothstep(.10,.70,p.z)+.03*smoothstep(.5,.70,p.z)); // os nohavice
       float fr=smoothstep(.1,.9,-edN.y), bk=smoothstep(.1,.9,edN.y);
       float knee=exp(-pow((p.z-.375)/.075,2.))*fr, thi=exp(-pow((p.z-.53)/.10,2.))*fr, seat=exp(-pow((p.z-.60)/.05,2.))*bk;
       float w=clamp(.10+.36*knee+.26*thi+.20*seat+.16*(mt-.5)+.22*(slub-.5),0.,1.);
       vec3 c=mix(jA,jB,w); c*=1.+.20*tw*vt; hB=tw*vt*.30;
       float side=atan(edP.y+.012+.028*exp(-pow((p.z-.45)/.12,2.)),p.x-(.165-.145*p.z+.012*(1.-smoothstep(.2,.42,p.z)))); // 0 = vonkajší šev
       float so=side*.064, si=(abs(side)-3.14159)*.062; float seam=min(abs(so),abs(si)); float gv=exp(-pow(seam/.0008,2.));
       float dz=smoothstep(-.25,.3,sin(p.z*1850.)); vec3 th=jT;
       float st=(edL(abs(so)-.0034,.00042)+edL(abs(so)-.0066,.00042))*dz*step(.10,p.z);
       float puck=sin(p.z*620.+3.*mt)*exp(-pow(so/.010,2.)); c*=1.+.10*puck; hB+=puck*.8;
       float hz=.0985; float hd=smoothstep(-.25,.3,sin(side*46.)); float hst=edL(p.z-hz,.00045)*hd; float hw=smoothstep(.0855,.080,p.z); c=mix(c,jB*1.25,hw*.5); c*=1.-.25*exp(-pow((p.z-hz)/.0011,2.));
       vec2 b=vec2(p.x-.072-.10*(.60-p.z)*.3,p.z-.585); vec2 bs=vec2(.034-.05*max(0.,-b.y),.040); float bx=max(abs(b.x)-bs.x,abs(b.y+.10*abs(b.x)*step(b.y,0.)*-1.)-bs.y); float bp=bk*step(.0,edP.y);
       float bst=(edL(bx+.0016,.00040)+edL(bx+.0048,.00040))*smoothstep(-.25,.3,sin((p.x*1.1+p.z)*1850.))*bp; float be=exp(-pow(bx/.0009,2.))*bp; c*=1.-.45*be; hB-=be*1.5; c*=1.+.05*step(bx,0.)*bp;
       float ss=clamp(st+hst+bst,0.,1.); c*=1.-.40*gv; hB+=ss*1.6-gv*1.8; c=mix(c,th*(.8+.4*mt),ss*(.9-.5*smoothstep(.0004,.0016,px))); diffuseColor.rgb=c*diffuse; rG=.90;
     } else { diffuseColor.rgb*=.92+.16*slub; }`,
    { pT: { value: print }, jA: v3(O.jeans[0]), jB: v3(O.jeans[1]), jT: v3(O.jeans[2]) },
  );
  E.wet = wet;
  E.foot = foot;
  // dekódované: surové dáta už netreba držať v pamäti
  J.hair = J.shoes = K.skin = L_.shirt = L_.pants = null;
  return E;
}
