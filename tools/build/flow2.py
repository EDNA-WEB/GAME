from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True);pg=c.new_page();pg.on('pageerror',lambda e:print('E',e))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000);pg.wait_for_timeout(1000)
    ims=[];S=lambda t:pg.evaluate(f"sim(null,{t})");st=lambda:pg.evaluate("G.st+' '+G.t.toFixed(1)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' made '+G.made+' open '+G.open+' dr '+G.dressed+' near '+(G.near&&G.near.id)")
    def s(l):
        pg.wait_for_timeout(700);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'));print(l,st())
    pg.tap('#act');S(.3);pg.tap('#skip');S(1);pg.tap('#act');S(3);s('vstal')
    pg.touchscreen.tap(215,560);S(2.5);s('tuk podlaha')
    # joystick drag
    pg.evaluate("""()=>{const c=document.getElementById('c'),f=(t,x,y,el)=>el.dispatchEvent(new PointerEvent(t,{pointerId:7,pointerType:'touch',clientX:x,clientY:y,bubbles:true}));f('pointerdown',90,600,c);f('pointermove',90,570,window);f('pointermove',90,540,window);sim(null,1.2)}""");s('joystick');pg.evaluate("window.dispatchEvent(new PointerEvent('pointerup',{pointerId:7,pointerType:'touch',clientX:90,clientY:540}))");S(.4)
    for q,t in(('bed',12),('ward',9),('dress',8),('ward',7)):
        pg.evaluate(f"acts.find(a=>a.id=='{q}').el.onclick()");S(t);print(q,st())
    s('hotovo');pg.evaluate("acts.find(a=>a.id=='ball').el.onclick()");S(5);
    pg.evaluate("document.getElementById('kickb').dispatchEvent(new PointerEvent('pointerdown',{pointerId:3}))");S(.6);s('mieri');pg.evaluate("document.getElementById('kickb').dispatchEvent(new PointerEvent('pointerup',{pointerId:3}))");S(4);s('tichy kop')
    pg.evaluate("acts.find(a=>a.id=='desk').el.onclick()");S(13);print('desk',st());print(pg.evaluate("(()=>{const r=document.getElementById('act').getBoundingClientRect();return [r.x,r.y,document.elementsFromPoint(195,698).map(e=>e.id||e.tagName).join(),scrollX,scrollY,document.getElementById('hud').getBoundingClientRect().y,document.body.className]})()"));pg.tap('#act');S(6);print('unsit',st())
    pg.evaluate("loadHouse().then(()=>window.LH=1)");pg.wait_for_function("window.LH",timeout=200000)
    pg.evaluate("acts.find(a=>a.id=='toy').el.onclick()");S(6);print('toy',pg.evaluate('G.toy'));
    for k in range(30):
        pg.evaluate("walkTo(%s,null,null)"%(['-.6,-.6','1.1,-.4'][k%2]));S(1.3)
        if k==1:s('beh s raketou')
        if pg.evaluate("MA.ph!='off'"):break
    print('hluk',k,st(),pg.evaluate('MA.ph'));S(9);s('mama ide');S(9);s('mama2');print(pg.evaluate("MA.ph"));S(8);s('over');pg.tap('#act');S(.5);print(st(),pg.evaluate("G.toy+' '+MA.ph"))
    o=Image.new('RGB',(390*5,1520))
    for i,m in enumerate(ims[:10]):o.paste(m,(i%5*390,i//5*760))
    o.save('w2.png')
