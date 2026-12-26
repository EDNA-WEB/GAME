import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=800,450
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(90000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:400]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("setPost(true);window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();dress(true);G.td={hands:1}");ims=[]
    def go(F):
        n=pg.evaluate(F+'.length')
        for i in range(n):
            for f in(.25,.8):
                pg.evaluate("([i,f])=>{let k=0;while(G.st==='film'&&(FM_.i<i||FM_.i===i&&G.t-FM_.t0<FM_.S[i].d*f)&&k++<900)D(.034);sim(null,.034)}",[i,f]);pg.wait_for_timeout(200);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    pg.evaluate("schoolArrive()");pg.wait_for_timeout(200);go('FILM2');pg.evaluate("D(6)");print(pg.evaluate("G.st+' '+(TR.x-100)+','+TR.y"))
    pg.evaluate("G.sq=9;phase();TR.x=106;TR.y=-31.8;G.st='walk';D(.5);schoolLeave()");go('FILM2E');pg.evaluate("D(6)");pg.wait_for_timeout(500);pg.evaluate("D(1)");print(pg.evaluate("G.st+' in'+SH.in+' sq'+G.sq"))
    c=4;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.resize((w*c*5//8,h*r*5//8),Image.LANCZOS).save('/tmp/fl.png')
