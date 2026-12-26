import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:print('E',e));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000)
    ims=[];S=lambda t:pg.evaluate(f"sim(null,{t})")
    def s(l):
        pg.wait_for_timeout(600);pg.screenshot(path='/tmp/a.png',timeout=120000);ims.append(Image.open('/tmp/a.png').convert('RGB'));print(l,pg.evaluate("G.st+' '+G.t.toFixed(1)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' tri '+R.info.render.triangles"))
    pg.evaluate("G.st='walk';sim('walk',.5);acts.find(a=>a.id=='scope').run()");S(5.6);pg.evaluate("loadOutside().then(()=>window.LD=1)");S(.7);s('peek')
    S(.6);pg.wait_for_function("window.LD",timeout=200000);pg.wait_for_timeout(800);S(1);s('wide')
    aim=lambda i,z:pg.evaluate(f"()=>{{const q=OUTF().targets[{i}].p,c=OUTF().cam.position;G.sy=Math.atan2(-(q.x-c.x),-(q.z-c.z));G.sp2=Math.atan2(q.y-c.y,Math.hypot(q.x-c.x,q.z-c.z));setZ({z});G.z=G.zt;sim(null,1.2)}}")
    for i,z in((0,.45),(1,.95),(2,.95),(3,.62),(3,1)):aim(i,z);s(i)
    S(6.5);s('calm');pg.evaluate("leaveScope()");pg.wait_for_timeout(700);S(1.0);s('relief');S(2.2);s('relief2');S(2);print(pg.evaluate('G.st'))
    c=5 if w<h else 3;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save('w1.png')
