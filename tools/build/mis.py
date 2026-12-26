from playwright.sync_api import sync_playwright
from PIL import Image
w,h=960,540
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(200000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:400]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("setPost(true);window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();dress(true);G.td={hands:1};SH.nof=1;document.body.classList.add('mouse');schoolArrive()");pg.wait_for_timeout(300)
    ims=[];S="G.st+' lq'+G.lq+' sq'+G.sq+' '+SH.ph+' '+SH.sec+' L:'+(SH.L&&SH.L.st)+' goal:'+schGoal()+' | '+document.getElementById('say').textContent.slice(0,60)"
    def shot(n):
        pg.evaluate("sim(null,.034)");pg.wait_for_timeout(250);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'));print(n,pg.evaluate(S))
    def D(t):pg.evaluate("D(%s)"%t);pg.wait_for_timeout(60)
    D(.5);pg.evaluate("G.sq=1;TR.x=86.2;TR.y=-3.2;SH.fl=0");D(1);pg.wait_for_timeout(200);D(1);shot('hodina')
    for i in range(60):
        if pg.evaluate("SH.L&&SH.L.st==='wc'"):break
        pg.evaluate("if(SH.L&&SH.L.st==='q')SH.L.ans(SH.L.c)");D(1)
    shot('pytat');pg.keyboard.press('Space');pg.wait_for_timeout(300);D(1);shot('chodba')
    print('ludia na chodbe',pg.evaluate("SH.N.filter(n=>/cor|hall/.test(secOf(n.T.x,n.T.y,n.f))&&n.f===0).map(n=>n.id).join()"))
    pg.evaluate("TR.x=81.9;TR.y=-1.1;TR.yaw=0;G.camY=Math.PI");D(.4);print('akcia',pg.evaluate("acts.find(a=>a.id=='s_ed').ok()"));shot('pri skrinke');pg.evaluate("acts.find(a=>a.id=='s_ed').run()");D(4);pg.wait_for_timeout(100);D(.2);shot('mobil')
    pg.evaluate("ctPage('list')");pg.wait_for_timeout(700);shot('ct');pg.evaluate("document.querySelector('#ctl button').click()");D(8);shot('video');D(8.5);shot('video2');D(7);pg.wait_for_timeout(100);D(.3);shot('pick')
    # prasknutie
    pg.evaluate("pickHold(1)");D(1.0);shot('drzim');D(5);pg.wait_for_timeout(200);D(1.5);pg.wait_for_timeout(200);D(.3);shot('po prasknuti');pg.keyboard.press('Space');pg.wait_for_timeout(300);D(.6);print('druhy pokus',pg.evaluate(S))
    pg.evaluate("TR.x=81.9;TR.y=-1.1");D(.3);pg.evaluate("acts.find(a=>a.id=='s_ed').run()");D(1);print(pg.evaluate("document.getElementById('askb').innerText"));pg.evaluate("document.getElementById('askb').children[0].click()");D(.4)
    pg.evaluate("()=>{const S=PK.S;for(let k=0;k<5;k++){const p=S.pins[PK.i];pickHold(1);let n=0;while(p.l<(p.lo+p.hi)/2&&n++<400)tick(1/60);if(k===3)window.STOP=1;pickHold(0)}}");shot('odomknute');D(1.2);pg.wait_for_timeout(200);D(.5);shot('po');D(1);print('batoh',pg.evaluate("JSON.stringify(G.inv)+' resp '+G.resp"))
    c=4;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.resize((w*c//2,h*r//2),Image.LANCZOS).save('/tmp/mis.png')
