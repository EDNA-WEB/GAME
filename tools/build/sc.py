# zábery v škole: python3 sc.py out.png "js" ...   (!js = bez záberu)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=960,540;out=sys.argv[1];L=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""()=>{window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.S=(x,y,yaw=0,f=0,cp=.16)=>{SH.fl=f;TR.x=100+x;TR.y=y;TR.yaw=yaw;G.sp=0;G.st='walk';G.go=null;G.camY=yaw+Math.PI;G.camP=cp;G.snap=false;D(.7);G.camY=yaw+Math.PI;D(.1)};window.A=i=>acts.find(a=>a.id==i).run();SH.nof=1;fresh();dress(true);G.td={hands:1};G.st='walk'}""")
    pg.mouse.move(400,300);pg.mouse.move(420,300);ims=[]
    for q in L:
        shot=not q.startswith('!');q=q.lstrip('!')
        try:
            r=pg.evaluate("()=>{"+q+"}")
            if r is not None:print('=',r)
        except Exception as e:print("ERR",q[:80],str(e)[:400])
        if shot:
            pg.evaluate("sim(null,.034)");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
        print(q[:50],'|',pg.evaluate("hhmm(G.clk)+' '+G.st+' '+(TR.x-100).toFixed(1)+','+TR.y.toFixed(1)+' f'+SH.fl+' '+SH.sec+' sq'+G.sq+' '+SH.ph+' g:'+SH.g+' near '+(G.near&&G.near.id)+' say:'+document.getElementById('say').textContent.slice(0,50)+' ask:'+(document.getElementById('ask').hidden?'':document.getElementById('askb').innerText.replace(/\\n/g,'/'))"))
    c=3;r=max(1,-(-len(ims)//c));o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.resize((w*c*2//3,h*r*2//3),Image.LANCZOS).save(out)
