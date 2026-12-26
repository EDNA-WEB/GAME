from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':300,'height':300});pg.on('console',lambda m:print('C',m.text[:600]));pg.on('pageerror',lambda e:print('E',e.stack[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_timeout(15000);print(pg.evaluate("(document.getElementById('load')||{}).innerText"))
