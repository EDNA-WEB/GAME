import sys,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    for u in sys.argv[1:]:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':200,'height':390},has_touch=True,is_mobile=True);pg=c.new_page();pg.set_default_timeout(120000)
        pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR' not in m.text and print('C',m.text[:300]))
        pg.add_init_script("""window.GM=0;window.GB=0;window.LT=[];{const P=WebGL2RenderingContext.prototype,o=P.texStorage2D,q=P.bufferData;P.texStorage2D=function(...a){GM+=a[3]*a[4]*({0x881A:8,0x8815:8}[a[2]]||4)*(a[1]>1?1.33:1);return o.apply(this,a)};P.bufferData=function(...a){GB+=a[1]?.byteLength||0;return q.apply(this,a)}}new PerformanceObserver(l=>l.getEntries().forEach(e=>e.duration>400&&LT.push(Math.round(e.startTime/100)/10+'s:'+Math.round(e.duration)))).observe({entryTypes:['longtask']})""")
        t=time.time();pg.goto(u)
        for k in range(3):
            pg.wait_for_timeout(5000);print(round(time.time()-t),pg.evaluate("[document.body.dataset.st,'tex '+Math.round(GM/1e6),'buf '+Math.round(GB/1e6),'js '+Math.round(performance.memory.usedJSHeapSize/1e6),LT.splice(0).join(' ')].join(' | ')"),flush=True)
        b.close();print('---')
