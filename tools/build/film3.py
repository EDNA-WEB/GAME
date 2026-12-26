import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=800,450;F=sys.argv[1];sel=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2] else None;fr=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [.25,.8]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(200000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:400]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("setPost(true);window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();dress(true);G.td={hands:1};SH.nof=1;schoolArrive()");pg.wait_for_timeout(300);pg.evaluate("D(.5);SH.nof=0;G.sq=1;mkFx();")
    if F=='FILM3':pg.evaluate("G.lq=1;TR.x=86.2;TR.y=-3;D(.2);film(FILM3,()=>{window.OK=1;G.st='walk'})")
    else:pg.evaluate("G.lq=2;TR.x=81.8;TR.y=-1.1;corr();D(.2);film("+F+",()=>{window.OK=1;G.st='walk'})")
    ims=[]
    for i in range(pg.evaluate(F+'.length')):
        for f in fr:
            pg.evaluate("([i,f])=>{let k=0;while(G.st==='film'&&(FM_.i<i||FM_.i===i&&G.t-FM_.t0<FM_.S[i].d*f)&&k++<900)D(.034)}",[i,f])
            if sel is None or i in sel:pg.evaluate("sim(null,.034)");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    pg.evaluate("D(8)");print('end',pg.evaluate("window.OK+' '+G.st"))
    c=min(4,len(ims));r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    k=.625 if c==4 else .8;o.resize((int(w*c*k),int(h*r*k)),Image.LANCZOS).save('/tmp/fl.png')
