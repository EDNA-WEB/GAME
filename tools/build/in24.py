# zábery z konca úvodného filmu: python3 in24.py out.png i:t ...
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();startIntro_();window.IT_=0}")
    ims=[]
    for a in sys.argv[2:]:
        i,t=a.split(':');pg.evaluate("async a=>{let n=0;while(!(IN_.i>a[0]||IN_.i==a[0]&&G.t-IN_.t0>=a[1])&&n++<3000){tick(1/30);if(n%30==0)await W8(1)}sim(null,.034);const f=document.getElementById('fade');window.FO=IN_.i+' '+f.className+' '+WR_.wet.toFixed(2)}",[int(i),float(t)])
        print(a,pg.evaluate("FO"));pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    o=Image.new('RGB',(1920,360*((len(ims)+2)//3)))
    for i,m in enumerate(ims):o.paste(m,(i%3*640,i//3*360))
    o.save(sys.argv[1])
