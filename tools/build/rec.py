from playwright.sync_api import sync_playwright
import json
sv=dict(day=1,clk=600,euro=5,card=0,spent=0,have=0,wait=0,made=True,dressed=True,td={"hands":1},key=1,hair=0,pocket=0,labd=1,items=[],resp=10,fr=0,sch=0,miss=0,q=0,eq=None,got=0,bl=0,pl=0,sq=4,tray=0,inS=1,c1=13,c2=1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:300]))
    pg.goto('http://localhost:8123/a/lod.json');pg.evaluate("s=>{for(const k in s)if(s[k]===null)delete s[k];localStorage.setItem('mr_save',JSON.stringify(s));localStorage.setItem('mr_auto','1')}",sv)
    pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('insch')");pg.wait_for_timeout(25000);pg.screenshot(path='/tmp/rec1.png')
    print(pg.evaluate("document.body.dataset.st+' '+document.getElementById('goal').textContent+' crash hidden '+document.getElementById('crash').hidden+' '+localStorage.mr_save"))
    with pg.expect_navigation(timeout=60000):pg.evaluate("document.getElementById('c').getContext('webgl2').getExtension('WEBGL_lose_context').loseContext()")
    print('restart');pg.wait_for_function("document.body.classList.contains('insch')");pg.wait_for_timeout(15000);pg.screenshot(path='/tmp/rec2.png');print(pg.evaluate("document.body.dataset.st+' '+document.getElementById('goal').textContent+' crash hidden '+document.getElementById('crash').hidden"))
