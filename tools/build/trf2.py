from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:300]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    print(pg.evaluate("""async()=>{R.render=()=>{};fresh();dress(true);G.c1=13;G.c2=1;G.sq=10;G.st='walk';
      const hx=(c,yaw)=>c, ov=(a,b)=>{ // OBB test
        const ax=[[Math.cos(a.w),Math.sin(a.w)],[-Math.sin(a.w),Math.cos(a.w)],[Math.cos(b.w),Math.sin(b.w)],[-Math.sin(b.w),Math.cos(b.w)]],H=[2.05,.86];for(const n of ax){const r=c=>H[0]*Math.abs(Math.cos(c.w)*n[0]+Math.sin(c.w)*n[1])+H[1]*Math.abs(-Math.sin(c.w)*n[0]+Math.cos(c.w)*n[1]);if(Math.abs((a.x-b.x)*n[0]+(a.y-b.y)*n[1])>r(a)+r(b))return false}return true};
      const out=[];
      // domáca ulica
      TR.x=10;TR.y=-20;tick(1/30);await new Promise(r=>setTimeout(r,50));let bad=0,mv=0,mx=0;for(let i=0;i<30*400;i++){tick(1/30);const L=TRF_.L.filter(c=>c.g.visible).map(c=>({x:c.g.position.x,y:c.g.position.y,w:c.g.rotation.z-(c.st?0:Math.PI/2),s:c.st}));mv+=L.filter(c=>!c.s).length>0;mx=Math.max(mx,...L.map(c=>c.x));for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++)if(ov(L[a],L[b])){bad++;if(!window.ZZ){window.ZZ=JSON.stringify([i,L[a],L[b]])}}if(i%600==0)await new Promise(r=>setTimeout(r,1))}
      return window.ZZ;out.push('ulica prekrytia '+bad+' s autom '+mv+' max x '+mx.toFixed(1));
      // mama vonku
      TR.x=12;TR.y=-15;G.noise=0;keys_.KeyW=1;keys_.ShiftLeft=1;let nz=0;for(let i=0;i<30*40;i++){tick(1/30);nz=Math.max(nz,G.noise||0);if(TR.y<-40||TR.y>4){TR.y=-15}}out.push('hluk vonku '+nz+' '+MA.ph);keys_.KeyW=keys_.ShiftLeft=0;
      await townGo();const P=[[-145,-10],[62,-3],[150,80],[-62,-90]];bad=0;let n=0,vs=0,stuck=0;for(const q of P){wtFrame('twn',q[0]+8,q[1]+8);for(let i=0;i<30*150;i++){tick(1/30);const L=WT.car.filter(c=>c.on).map(c=>({x:c.x,y:c.y,w:c.yaw,v:c.v}));n+=L.length;vs+=L.reduce((a,c)=>a+c.v,0);for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++)if(ov(L[a],L[b]))bad++;if(i%600==0)await new Promise(r=>setTimeout(r,1))}}
      out.push('mesto prekrytia '+bad+' priemer aut '+(n/18000).toFixed(1)+' rychlost '+(vs/n).toFixed(1));
      // beh po meste vo všetkých rámoch
      nz=0;for(const q of [[-300,-118],[-290,-122],[-286,-126],[-200,-60]]){wtFrame(q[0]<-250?'home':'twn',q[0],q[1]);keys_.KeyW=1;keys_.ShiftLeft=1;for(let i=0;i<900;i++){tick(1/30);nz=Math.max(nz,G.noise||0)}}keys_.KeyW=keys_.ShiftLeft=0;out.push('hluk v meste '+nz+' '+MA.ph);
      RD.own={};conOpen(true);document.getElementById('coni').value='SEVA';document.getElementById('conf').dispatchEvent(new Event('submit',{cancelable:true}));await new Promise(r=>setTimeout(r,1500));tick(1/30);out.push('SEVA '+RD.on+' '+JSON.stringify(RD.own)+' konzola skryta '+document.getElementById('con').hidden);return out.join('\\n')}"""))
