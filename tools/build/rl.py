# skutočný beh (bez testovacieho režimu): intro, hudba, hlasy, zaseknutia
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('warning','error') and 'GL Driver' not in m.text and print('C',m.text[:200]))
    pg.add_init_script("""window.LT=[];new PerformanceObserver(l=>{for(const e of l.getEntries())LT.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({entryTypes:['longtask']});
      const g=WebGL2RenderingContext.prototype;window.NOR=0;for(const f of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const o=g[f];g[f]=function(...a){if(!NOR)return o.apply(this,a)}}""")
    pg.goto('http://localhost:8133/index.html');pg.wait_for_function("document.body.classList.contains('ready')");pg.wait_for_timeout(500);pg.evaluate("window.NOR=1");pg.click('#mnew');pg.wait_for_function("G.st==='intro'",timeout=200000)
    pg.evaluate("""()=>{window.T0=performance.now();window.PR0=R.info.programs.length;window.EV=[];let l='';setInterval(()=>{const v=VO_ON(),s=[G.st,MUS_.m,!!DRK.src,Object.keys(v).filter(k=>v[k]).join('+')].join('|');if(s!==l){l=s;EV.push([((performance.now()-T0)/1000).toFixed(1),s,'G.t '+G.t.toFixed(1)])}},60)}""")
    pg.wait_for_function("G.st==='wake'",timeout=200000);print('nove shadery vo filme',pg.evaluate("R.info.programs.length-PR0"));pg.wait_for_timeout(8000)
    pg.evaluate("document.getElementById('act').click()");pg.wait_for_timeout(14000)
    for e in pg.evaluate("EV"):print(e)
    print('zaseky >60ms',pg.evaluate("LT.filter(q=>q[0]>T0&&q[1]>60).map(q=>[Math.round(q[0]-T0),q[1]])"),'QL',pg.evaluate("[QL.l,QL.m]"))
