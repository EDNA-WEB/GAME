// Detail coordinates follow the bind pose, including when clothes bend or change.
// All measurements are in metres, Z up. Only Edward's private materials use this hook.
export const highDetail = { value: false };

const skin = `
  vec3 p = vec3(abs(edPos.x), edPos.yz);
  float cheek = 1. - smoothstep(.005, .029, distance(p,vec3(.04,-.117,1.228)));
  float nose = 1. - smoothstep(.006,.021,distance(p,vec3(0.,-.145,1.232)));
  float ear = smoothstep(.068,.086,p.x) * (1.-smoothstep(.021,.044,abs(p.z-1.239)));
  float forehead = (1.-smoothstep(.02,.055,abs(p.z-1.285))) * (1.-smoothstep(-.115,-.075,p.y));
  float fingers = smoothstep(.365,.402,p.x);
  float flush = clamp(cheek*.78 + nose*.63 + ear + fingers*.42,0.,1.);
  diffuseColor.rgb *= mix(vec3(1.025,1.,.98),vec3(1.22,.84,.80),flush);
  roughnessFactor = clamp(roughnessFactor + .065 - .21*nose - .135*forehead,.29,.72);
  if(edHigh){
    float pore = texture2D(uDet, vMapUv*26.).g-.5;
    roughnessFactor += .18*pore;
    diffuseColor.rgb *= 1.+.065*pore;
  }`;

const eyes = `
  vec3 p = vec3(abs(edPos.x),edPos.yz) - vec3(.028,-.118,1.252);
  float lid = smoothstep(-.001,.007,p.z);
  float duct = 1.-smoothstep(.001,.0048,length(p.xz-vec2(-.011,-.001)));
  diffuseColor.rgb = mix(diffuseColor.rgb * (1.-.52*lid),vec3(.65,.245,.21),.62*duct);
  vec2 irisUV = vMapUv - (edPos.x > 0. ? vec2(.29,.29) : vec2(.705,.705));
  float irisRadius = length(irisUV);
  roughnessFactor = .11;
  if(edHigh){
    float iris = 1.-smoothstep(.09,.116,irisRadius);
    float pupil = 1.-smoothstep(.032,.045,irisRadius);
    diffuseColor.rgb *= 1.+iris*(.36-4.*irisUV.y)-pupil*1.21;
  }`;

const cloth = (jeans) => `
  float x = abs(edPos.x), z = edPos.z;
  float knee = 1.-smoothstep(.018,.10,abs(z-.38));
  float elbow = 1.-smoothstep(.01,.085,abs(x-.267));
  float waist = 1.-smoothstep(.008,.066,abs(z-.704));
  float fold = sin(170.*z + 32.*edPos.y + 3.*sin(25.*x));
  ${jeans ? `
    float outer = .14 + (.69-z)*.08;
    float seam = abs(x-outer);
    float stitch = (1.-smoothstep(.00045,.0016,abs(seam-.003))) * smoothstep(-.42,.02,sin(z*880.));
    diffuseColor.rgb *= 1.+.19*knee+.095*fold*(knee+waist);
    diffuseColor.rgb = mix(diffuseColor.rgb,vec3(.37,.21,.095),.65*stitch);
  ` : `
    // The sleeve and torso UV islands overlap. Repair both sides in bind
    // space, including the mip-filtered borders where the two colours bleed.
    if(edTee && edPos.x < -.095 && z > .83 && z < 1.03){
      float repair = 1.-smoothstep(.059,.086,length((vMapUv-vec2(.8,.3))*vec2(1.,.86)));
      vec3 thread = edPos.x < -.153 ? vec3(.018,.081,.108) : vec3(.69,.62,.52);
      diffuseColor.rgb = mix(diffuseColor.rgb,thread,repair);
    }
    float hem = 1.-smoothstep(.0008,.0027,abs(z-.686));
    diffuseColor.rgb *= 1.+.10*fold*(elbow+waist)+.12*hem;
  `}
  if(edHigh){
    vec2 weave = vec2(x+edPos.y*.76,z)*vec2(2330.,3150.);
    float visibility = 1.-smoothstep(.8,3.8,max(fwidth(weave.x),fwidth(weave.y)));
    float yarn = ${jeans ? 'sin(weave.x+weave.y*.72)*.75 + .25*sin(weave.y)' : 'sin(weave.x)*cos(weave.y)'};
    diffuseColor.rgb *= 1.+.22*yarn*visibility;
    roughnessFactor = clamp(.88+.08*yarn*visibility,.7,1.);
  }`;

export function detailMaterial(material, part, tee) {
  if (!['skin', 'eyes', 'hair', 'shirt', 'pants'].includes(part)) return;
  const compile = material.onBeforeCompile;
  const key = material.customProgramCacheKey();
  material.customProgramCacheKey = () => key + ':edward:' + part;
  material.onBeforeCompile = function (shader) {
    compile.call(this, shader);
    shader.uniforms.edHigh = highDetail;
    // hodnota sa dá zmeniť aj neskôr, keď sa hrdina prezlečie
    shader.uniforms.edTee = this.userData.ed = { value: this.map === tee };
    const hair = part === 'hair';
    const curl = hair ? `
      float tip = uv.y*uv.y;
      float wave = 60.*position.x+48.*position.y+12.*uv.y;
      transformed.xy += tip*.007*vec2(sin(wave),cos(wave));
      transformed.z -= .003*tip*(.5+.5*cos(wave));` : '';
    shader.vertexShader = 'varying vec3 edPos;\n' + shader.vertexShader.replace(
      '#include <begin_vertex>', '#include <begin_vertex>\nedPos=position;\n' + curl,
    );
    let frag = 'varying vec3 edPos; uniform bool edHigh, edTee;\n' + shader.fragmentShader;
    if (hair) {
      frag = frag.replace('#include <alphatest_fragment>', `
        if(edHigh){
          float strands = texture2D(map, vMapUv+vec2(.0025*sin(vMapUv.y*14.),0.)).a;
          diffuseColor.a = max(diffuseColor.a, strands*.64);
        }
        diffuseColor.a = smoothstep(.07,.38,diffuseColor.a)*(1.-.55*smoothstep(.78,1.,vMapUv.y));
        #include <alphatest_fragment>`);
    } else {
      const code = part === 'skin' ? skin : part === 'eyes' ? eyes : cloth(part === 'pants');
      frag = frag.replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + code);
    }
    if (part === 'eyes') frag = frag.replace('#include <opaque_fragment>', `
      vec2 glint = irisUV-vec2(-.034,.036)-.012*normal.xy;
      float shine = 1.-smoothstep(.007,.018+min(.01,fwidth(irisRadius)),length(glint));
      outgoingLight *= .58+.42*smoothstep(.03,.113,irisRadius);
      outgoingLight += vec3(.78,.89,1.) * shine * (.36+.45*clamp(uEnv.g,0.,1.));
      #include <opaque_fragment>`);
    if (part === 'skin') frag = frag.replace('#include <opaque_fragment>', `
      float rim = 1.-abs(dot(normal,normalize(vViewPosition)));
      outgoingLight += vec3(.24,.041,.016)*ear*rim*rim*uEnv;
      #include <opaque_fragment>`);
    shader.fragmentShader = frag;
  };
}
