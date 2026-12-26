from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for u in ('http://localhost:8123/index.html',):
       pg=b.new_page(viewport={'width':420,'height':300});pg.on('pageerror',lambda e:print('E',e));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:300]))
        pg.route('**/three.module.min.js',lambda r:r.fulfill(path='nm/node_modules/three/build/three.module.min.js',content_type='text/javascript'))
        pg.goto(u);pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000);pg.wait_for_timeout(1500);pg.click('#act');pg.wait_for_timeout(5000);print(u[:5],pg.evaluate("document.body.dataset.st+' | '+document.getElementById('goal').textContent"));pg.close()
