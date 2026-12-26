import sys,time
from playwright.sync_api import sync_playwright
u=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':200,'height':390},has_touch=True,is_mobile=True);pg=c.new_page();pg.set_default_timeout(150000)
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:900]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR' not in m.text and print('C',m.text[:300]))
    pg.goto(u);pg.wait_for_function("document.body.classList.contains('ready')");t0=time.time()
    S=lambda:pg.evaluate("document.body.dataset.st+' | say: '+document.getElementById('say').textContent+' | pc '+!document.getElementById('pc').hidden+' | '+[...document.querySelectorAll('.tag')].filter(b=>!b.hidden).map(b=>b.id.slice(4)).join(',')")
    def click(i):pg.evaluate("i=>document.getElementById(i).click()",i)
    def step(n,w):
        for k in range(int(w)):
            pg.wait_for_timeout(1000)
        print(round(time.time()-t0),n,S(),flush=True)
    step('start',3);click('act');step('wake',2);click('skip');step('skip',3);click('act');step('up',9)
    for i,done in (('tag-droom',"document.getElementById('tag-droom').textContent.startsWith('Zav')"),('tag-d_stu',"document.getElementById('tag-d_stu').textContent.startsWith('Zav')"),('tag-pc',"!document.getElementById('pc').hidden")):
        try:
            pg.wait_for_function("document.body.dataset.st==='walk'",timeout=60000);click(i);pg.wait_for_function(done,timeout=110000);print(round(time.time()-t0),i,'OK',S(),flush=True)
        except Exception as e:print(round(time.time()-t0),i,'ZLE',S(),flush=True)
    pg.screenshot(path='/tmp/st.png')
