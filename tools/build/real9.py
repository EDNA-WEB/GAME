# skutočné časovanie (bez skrátených čakaní) - hlavné scény
from playwright.sync_api import sync_playwright
import re
src=open('/home/claude/g/web/game.js').read()
src=re.sub(r"TEST \? \d+ : ","false ? 5 : ",src)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(300000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]))
    pg.route('**/game.js',lambda r:r.fulfill(body=src,content_type='text/javascript'));pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("""async()=>{await loadAll();await loadSchool();R.render=()=>{};fresh();dress(true);G.st='walk';window.LOG=[];let l='';setInterval(()=>{const now=performance.now();const dt=Math.min(.1,(now-(window.T0||now))/1000);window.T0=now;let k=Math.max(1,Math.round(dt*30));for(let i=0;i<k;i++)tick(dt/k);const s=G.sq+' '+G.st+' '+SH.g+' '+SH.sec+' '+document.getElementById('say').textContent.slice(0,40);if(s!==l){l=s;LOG.push((now/1000).toFixed(1)+' '+s)}},33)}""")
    L=lambda:[print('   ',x) for x in pg.evaluate("LOG.splice(0)")]
    pg.evaluate("document.addEventListener=document.addEventListener;schoolArrive()");pg.wait_for_timeout(4000);L()
    print('hodina');pg.evaluate("G.sq=1;phase();TR.x=92;TR.y=-6;lesson()")
    for i in range(90):
        pg.wait_for_timeout(700);pg.evaluate("if(SH.L&&SH.L.st==='q'&&SH.L.t>1.5)SH.L.ans(SH.L.c);if(SH.L&&SH.L.st==='ball')SH.L.dk=.6")
        if pg.evaluate("G.st==='walk'"):break
    L();print('zachod');pg.evaluate("TR.x=93.4;TR.y=4.6");pg.wait_for_timeout(17000);pg.evaluate("if(G.st==='fight')FG.ph=.01");pg.wait_for_timeout(28000);L()
    print('telocvik');pg.evaluate("SH.cool=99;TR.x=65;TR.y=1;dodgeball()");pg.wait_for_timeout(40000);L();print(pg.evaluate("G.st+' '+G.sq+' '+[...(window.VMISS||[])].join(' # ')"))
