import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(400000)
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:900]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("SH.nof=1;fresh();dress(true);G.td={hands:1};G.st='walk'");pg.evaluate("schoolArrive()");pg.wait_for_timeout(1500)
    print(pg.evaluate('''()=>{let b=0,n=0,L=[];const S=new Set();const T=t=>{if(!t||!t.isTexture||S.has(t))return;S.add(t);const i=t.image||{},w=i.width||0,h=i.height||0;const k=(t.isCompressedTexture?1:(t.type===1016?8:t.type===1015?16:4))*w*h*(t.generateMipmaps||t.mipmaps?.length?1.33:1);b+=k;n++;L.push([k/1048576,w+'x'+h,t.name||i.src?.slice(-24)||''])};W.parent;let sc=W;while(sc.parent)sc=sc.parent;sc.traverse(o=>{for(const m of [].concat(o.material||[])){for(const k in m)T(m[k]);for(const u in m.uniforms||{})T(m.uniforms[u].value)}});L.sort((a,b)=>b[0]-a[0]);return n+' textur '+(b/1048576|0)+' MB\\n'+L.slice(0,25).map(l=>l[0].toFixed(1)+' '+l[1]+' '+l[2]).join('\\n')}'''))
    print(pg.evaluate("""()=>{const out=[],r0=R.render;let rn=0;
     const run=(t,rend)=>{for(let i=0;i<t*20;i++){R.render=rend&&i%10==0?r0:()=>{};tick(1/20);gmTick(.05)}R.render=r0};
     const inf=()=>(GM.sum/1048576|0)+'MB '+R.info.memory.geometries+'g '+R.info.memory.textures+'t '+R.info.render.calls+'c '+R.info.render.triangles+' tri prog'+R.info.programs.length;
     const go=(l,x,y,f)=>{try{SH.fl=f;TR.x=100+x;TR.y=y;G.sp=0;SH.cool=999;if(!/walk/.test(G.st)){out.push('ST '+G.st);SH.L=null;G.st='walk'};for(const c of [0,1.57,3.14,4.71]){G.camY=c;TR.yaw=c;run(.6,1)}out.push(l+' ok '+SH.sec+' '+G.st+' '+inf())}catch(e){out.push('!!! '+l+' sq'+G.sq+' '+SH.ph+' '+(e.stack||e).slice(0,700))}};
     for(const sq of [1,10]){G.sq=sq;SH.cool=999;go('hall',0,0,0);
      // schody chodza
      try{TR.x=101.5;TR.y=2.4;SH.fl=0;for(let y=2.4;y<7.6;y+=.15){TR.y=y;run(.05,y%.6<.15)}for(let x=1.5;x>-1.5;x-=.15){TR.x=100+x;run(.05)}for(let y=7.6;y>1.5;y-=.15){TR.y=y;run(.05,y%.6<.15)}out.push('schody f'+SH.fl+' '+SH.sec)}catch(e){out.push('!!! schody '+(e.stack||e).slice(0,700))}
      go('hall1',0,0,1);for(const x of[-28,-20,-12,-6,6,12,20,28])go('cor'+x,x,0,1);for(const x of[-22,-10,10,22])for(const y of[-6,6])go('r'+x+','+y,x,y,1)}
     return out.join('\\n')}"""))
