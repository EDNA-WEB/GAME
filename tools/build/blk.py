from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:900]))
    ims=[]
    def sh(n):pg.evaluate("sim(null,.4)");pg.wait_for_timeout(500);pg.evaluate("sim(null,.1)");pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    for mode in (0,1):
        pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
        pg.evaluate("()=>{fresh();dress(true);G.c1=1;G.c2=0;G.day=7;G.st='walk';G.clk=436;TR.x=12.6;TR.y=-24;TR.yaw=0;G.camY=Math.PI;document.getElementById('fade').classList.remove('on')}")
        if not mode:sh(0)
        pg.evaluate("stTown()" if mode==0 else "townGo()")
        for q in ("TR.x=12.6;TR.y=-60","wtFrame('twn',-276,-240)","TR.x=-3270.7;TR.y=-195.2","TR.x=-3276;TR.y=-205;TR.yaw=1.57;G.camY=4.7"):pg.evaluate("()=>{"+q+"}");sh(1)
    o=Image.new('RGB',(1920,1080))
    for i,m in enumerate(ims[:9]):o.paste(m,(i%3*640,i//3*360))
    o.save('/tmp/bk.png')
