# zábery: python3 shots.py menu|intro
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=800,450
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(600000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:700]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("setPost(true);window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o}")
    ims=[];sel=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None
    def shot():
        pg.wait_for_timeout(200);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    if sys.argv[1]=='menu':
        pg.evaluate("menuShow();sim(null,.1)")
        for i in range(6):
            if sel is None or i in sel:
                pg.evaluate("D(2.4);sim(null,.034)");shot();pg.evaluate("D(3.4);sim(null,.034)");shot()
            pg.evaluate("{const k=MN.i;while(MN.i===k)D(.1)}")
    else:
        pg.evaluate("fresh();startIntro()")
        n=pg.evaluate("SHOTS.length")
        for i in range(n):
            pg.evaluate("i=>{while(G.st==='intro'&&IN.i<i)D(.1)}",i)
            if sel is None or i in sel:
                for f in (.3,.75):pg.evaluate("f=>{const S=SHOTS[IN.i];while(G.t-IN.t0<S.d*f)D(.034);sim(null,.034)}",f);shot()
    c=4;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.resize((w*c*5//8,h*r*5//8),Image.LANCZOS).save(sys.argv[2])
