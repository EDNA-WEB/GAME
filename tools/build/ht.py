import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3];L=sys.argv[4:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(240000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')||!document.getElementById('li')?.hidden",timeout=120000);print(pg.evaluate("document.getElementById('load')?.innerText"))
    pg.evaluate("loadHome().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH",timeout=300000);pg.evaluate("window.A=i=>acts.find(a=>a.id==i).run();window.D=(t)=>sim(null,t);G.st='walk';sim('walk',.3)")
    ims=[]
    for q in L:
        if q[0]=='W' and q[1:].replace('.','').isdigit():pg.wait_for_timeout(float(q[1:])*1000);continue
        shot=not q.startswith('!');q=q.lstrip('!')
        pg.evaluate("()=>{"+q+"}")
        if shot:
            pg.wait_for_timeout(500);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
        print(q[:50],'|',pg.evaluate("G.st+' '+G.t.toFixed(1)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' ma '+MA.ph+' '+MT.x.toFixed(1)+','+MT.y.toFixed(1)+' tri '+R.info.render.triangles"))
    c=5 if w<h else 4;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
