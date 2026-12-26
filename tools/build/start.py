import sys,time
from playwright.sync_api import sync_playwright
u=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=3,has_touch=True,is_mobile=True);pg=c.new_page()
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and print('C',m.text[:500]));pg.on('requestfailed',lambda r:print('RF',r.url[-60:]));pg.on('response',lambda r:r.status>=400 and print('HTTP',r.status,r.url[-60:]))
    # počítadlo GPU pamäte textúr
    pg.add_init_script("""window.GM=0;window.GT=[];for(const n of ['texImage2D','texStorage2D']){const P=WebGL2RenderingContext.prototype,o=P[n];P[n]=function(...a){let w=0,h=0,m=1;if(n==='texStorage2D'){w=a[3];h=a[4];m=a[1]>1?1.33:1;const bpp={0x8C43:4,0x8058:4,0x881A:8,0x8815:8}[a[2]]||4;GM+=w*h*bpp*m;GT.push([w,h,bpp])}return o.apply(this,a)}}""")
    t=time.time();pg.goto(u)
    for k in range(14):
        pg.wait_for_timeout(5000)
        try:print(round(time.time()-t),pg.evaluate("[document.body.className,document.body.dataset.st,document.getElementById('lt')?.textContent,document.getElementById('li')?.innerText,Math.round(GM/1e6)+' MB tex',GT.length,Math.round((performance.memory?.usedJSHeapSize||0)/1e6)+' MB js']"),flush=True)
        except Exception as e:print('X',str(e)[:200])
        if k==3 and pg.evaluate("!document.getElementById('act')?.hidden"):
            try:pg.tap('#act',timeout=8000);print('tuk zobudit')
            except Exception as e:print('TAP',str(e)[:300])
    pg.screenshot(path='/tmp/st.png');print(pg.evaluate("Object.entries(GT.reduce((o,[w,h,b])=>{const k=w+'x'+h+'x'+b;o[k]=(o[k]||0)+1;return o},{})).sort((a,b)=>{const f=k=>k[0].split('x').reduce((a,b)=>a*b,1)*k[1];return f(b)-f(a)}).slice(0,16).map(a=>a.join(': ')).join('  ')"))
