# dlhé zaseknutia hlavného vlákna (bez vykresľovania) v prvých minútach hry
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.add_init_script("""window.LT=[];new PerformanceObserver(l=>{for(const e of l.getEntries())LT.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({entryTypes:['longtask']});
      const g=WebGL2RenderingContext.prototype;window.NOR=0;for(const f of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const o=g[f];g[f]=function(...a){if(!NOR)return o.apply(this,a)}}""")
    pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('ready')");pg.wait_for_timeout(500)
    pg.evaluate("window.NOR=1");pg.click('#mnew');pg.wait_for_function("!document.getElementById('menu')||document.getElementById('menu').hidden||getComputedStyle(document.getElementById('menu')).display==='none'",timeout=200000)
    t0=pg.evaluate("performance.now()");n=pg.evaluate("LT.length");print('hra od',t0)
    pg.wait_for_timeout(int(sys.argv[1])*1000 if len(sys.argv)>1 else 60000)
    L=pg.evaluate("LT")[n:];print('dlhych uloh',len(L),'max',max([q[1] for q in L] or [0]));print([[q[0]-int(t0),q[1]] for q in L if q[1]>70][:60])
