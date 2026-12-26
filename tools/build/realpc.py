from playwright.sync_api import sync_playwright
from PIL import Image
import sys
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8123/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:400]));pg.on('console',lambda m:m.type in('error',) and print('C',m.text[:300]))
    pg.goto(U);pg.wait_for_function("document.body.classList.contains('ready')",timeout=400000);pg.wait_for_timeout(1500)
    ims=[]
    def s(l):
        pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'));print(l,pg.evaluate("document.body.dataset.st+' lock '+(document.pointerLockElement&&document.pointerLockElement.id)+' '+document.body.className+' clk '+document.getElementById('clk').textContent+' say '+document.getElementById('say').textContent+' pause '+!document.getElementById('pause').hidden+' tags '+[...document.querySelectorAll('.tag:not([hidden])')].map(e=>e.textContent).filter(Boolean).join('/')"),flush=True)
    s('title');pg.mouse.move(320,200);pg.click('#act');pg.wait_for_timeout(1500);s('wake')
    pg.click('#skip',force=True) if False else pg.evaluate("document.getElementById('skip').click()");pg.wait_for_timeout(3000);s('bedsit')
    pg.keyboard.press('KeyE');pg.wait_for_function("document.body.dataset.st=='walk'",timeout=120000);pg.wait_for_timeout(1500);s('walk')
    pg.mouse.move(420,200,steps=6);pg.wait_for_timeout(1500);s('mys vpravo')
    pg.mouse.down();pg.mouse.up();pg.wait_for_timeout(1500);s('klik=zamok')
    pg.mouse.move(520,230,steps=6);pg.wait_for_timeout(1500);s('mys 2')
    pg.keyboard.down('KeyW');pg.wait_for_timeout(3000);pg.keyboard.up('KeyW');s('W')
    pg.evaluate("document.exitPointerLock()");pg.wait_for_timeout(1200);s('esc')
    pg.click('#pgo');pg.wait_for_timeout(1500);s('spat')
    pg.keyboard.press('Escape');pg.wait_for_timeout(500);s('esc2')
    o=Image.new('RGB',(640*4,360*3))
    for i,m in enumerate(ims):o.paste(m,(i%4*640,i//4*360))
    o.save('/tmp/r1.png')
