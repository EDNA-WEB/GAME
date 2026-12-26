import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=960,540;out=sys.argv[1];L=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:500]))
    pg.goto('http://localhost:8123/index.html?test=1&dbg=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=200000)
    pg.evaluate("loadHome().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH",timeout=300000)
    pg.evaluate("""window.A=i=>acts.find(a=>a.id==i).run();window.D=(t)=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.AT=(x,y,w=0,c)=>{TR.x=x;TR.y=y;TR.yaw=w;G.sp=0;if(c){G.clk=c;lifeReset();lightTick(0)}G.st='walk';G.go=null;sim('walk',.1)};window.OPT=i=>{document.getElementById('askb').children[i].click()};G.st='walk';G.made=G.dressed=true;dress(true);G.td={hands:1,teeth:1};sim('walk',.1)""")
    pg.mouse.move(400,300);pg.mouse.move(420,300)
    ims=[]
    for q in L:
        shot=not q.startswith('!');q=q.lstrip('!')
        if q[0]=='W':pg.wait_for_function(q[1:],timeout=300000);continue
        if q[0]=='M':x,y=map(int,q[1:].split(','));pg.mouse.move(x,y,steps=8);continue
        try:pg.evaluate("()=>{"+q+"}")
        except Exception as e:print("ERR",q[:80],str(e)[:200])
        if shot:
            pg.evaluate("sim(null,.04)");pg.wait_for_timeout(450);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
        print(q[:60],'|',pg.evaluate("hhmm(G.clk)+' '+G.st+' '+G.t.toFixed(1)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' cy '+G.camY.toFixed(2)+' near '+(G.near&&G.near.id)+' gang '+GN.st+' say:'+document.getElementById('say').textContent.slice(0,60)+' ask:'+(document.getElementById('ask').hidden?'':document.getElementById('askb').innerText.replace(/\\n/g,'/'))"))
    c=3;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
