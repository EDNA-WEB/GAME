from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(600000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and print('C',m.text[:600]))
    t=time.time();pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('ready')");print('ready',round(time.time()-t,1))
    pg.wait_for_function("!document.getElementById('mnew').disabled");print('all',round(time.time()-t,1));pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/r1.png')
    pg.click('#mset');pg.wait_for_timeout(500);pg.screenshot(path='/tmp/r2.png');pg.click('[data-q=nizka]');pg.click('#pback')
    pg.click('#mnew');pg.wait_for_timeout(6000);pg.screenshot(path='/tmp/r3.png');print(pg.evaluate("document.body.dataset.st"));pg.click('#skip')
    pg.wait_for_function("document.body.dataset.st=='wake'");pg.wait_for_timeout(2500);pg.click('#skip');pg.wait_for_function("document.body.dataset.st=='bedsit'");pg.keyboard.press('KeyE');pg.wait_for_function("document.body.dataset.st=='walk'");pg.wait_for_timeout(1500)
    pg.keyboard.press('KeyI');pg.wait_for_timeout(800);print(pg.evaluate("document.body.dataset.st"));pg.screenshot(path='/tmp/r4.png');pg.keyboard.press('KeyI');pg.wait_for_timeout(500);print(pg.evaluate("document.body.dataset.st+' '+document.getElementById('goal').textContent+' '+document.getElementById('crash').hidden+' '+document.getElementById('clk').textContent"))
    pg.mouse.click(320,180);pg.wait_for_timeout(1000);pg.keyboard.press('KeyQ');pg.wait_for_timeout(600);print(pg.evaluate("document.getElementById('say').textContent"))
    print('lock',pg.evaluate("!!document.pointerLockElement"));pg.keyboard.press('Escape');pg.evaluate('document.exitPointerLock()');pg.wait_for_timeout(1500);print('pause',pg.evaluate("document.getElementById('pause').hidden"));
    if pg.evaluate("!document.getElementById('pause').hidden"):pg.click('#pmenu');pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/r5.png');print(pg.evaluate("document.body.dataset.st+' '+document.getElementById('mload').disabled"));pg.click('#mload');pg.wait_for_timeout(2500);print(pg.evaluate("document.body.dataset.st+' '+document.getElementById('clk').textContent"))
from PIL import Image
o=Image.new('RGB',(1920,720))
for i in range(5):
    try:o.paste(Image.open('/tmp/r%d.png'%(i+1)),(i%3*640,i//3*360))
    except Exception:pass
o.save('/tmp/r.png')
