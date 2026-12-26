from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1100,'height':640});pg.set_default_timeout(400000)
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("()=>{fresh();dress(true);G.c1=0;G.st='walk';G.clk=560;TR.x=-3;TR.y=-15;G.camY=0;TR.yaw=3.14;sim(null,.4);1;look([.1,-14.6,-1.2],[.1,-11.1,-1.65],50);for(const e of document.querySelectorAll('body>*'))if(e.id!=='c')e.style.display='none'}");pg.screenshot(path='/tmp/wl.png')
    # simulácia slabej grafiky: 40 ms na snímku, zlepšuje sa s rozlíšením
    print(pg.evaluate("""()=>{const o=[];QL.stop=0;document.getElementById('fade').classList.remove('on');document.getElementById('ldw').hidden=true;qlSet(0,0);for(let i=0;i<900;i++){const d=[.045,.036,.028,.021,.018][QL.l];qlTick(d);if(!o.length||o.at(-1)[1]!==QL.l)o.push([i,QL.l,R.getPixelRatio().toFixed(2)])}return JSON.stringify(o)}"""))
