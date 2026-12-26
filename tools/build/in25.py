import sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();startIntro_()}");ims=[]
    for t in [1+2.05*i for i in range(28)]:
        pg.evaluate("async a=>{let n=0;while(G.t<a&&n++<3000){tick(1/30);if(n%30==0)await W8(1)}sim(null,.034)}",t)
        if t<4:continue
        c=pg.evaluate("TRF_.L.filter(c=>c.g.visible&&!c.st).map(c=>[c.g.position.x.toFixed(1),c.g.position.y.toFixed(1)].join())");print(round(t,1),pg.evaluate("IN_.i"),c)
        pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB').resize((480,270)))
    o=Image.new('RGB',(1920,270*7))
    for i,m in enumerate(ims[:28]):o.paste(m,(i%4*480,i//4*270))
    o.save(sys.argv[1])
