from playwright.sync_api import sync_playwright
import re
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    print(pg.evaluate("""async()=>{const W8=ms=>new Promise(r=>setTimeout(r,ms)),out=[];const have=new Set(R.info.programs.map(p=>p.cacheKey));fresh();startIntro_();const t=[];
     for(let i=0;i<30;i++){const n0=R.info.programs.length;sim(null,.34);t.push([IN_.i,R.info.programs.length-n0].join(':'));await W8(1)}
     out.push(t.join(' '));const nw=R.info.programs.filter(p=>!have.has(p.cacheKey)),old=[...have].map(k=>k.split(','));
     // rozdiel oproti najpodobnejšiemu
     const cnt={};for(const p of nw){const k=p.cacheKey.split(',');let b=1e9,bd='';for(const o of old){if(o.length!==k.length)continue;let d=[];for(let i=0;i<k.length;i++)if(o[i]!==k[i])d.push(i+':'+o[i].slice(0,30)+'>'+k[i].slice(0,30));if(d.length<b){b=d.length;bd=d.slice(0,4).join(' ')}}const q=p.name+' | '+bd;cnt[q]=(cnt[q]||0)+1}
     for(const k in cnt)out.push(cnt[k]+'x '+k);return out.join('\\n')}""")[:6000])
