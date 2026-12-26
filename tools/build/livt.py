# livt.py out.png "js"… – obývačka; FC(a,b,fov) v súradniciach domu
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=1280,720;out=sys.argv[1];L=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:700]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""async()=>{window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();dress(true);G.st='walk';G.clk=1080;D(.5);document.getElementById('chap').style.display='none';
      window.FC=(a,b,f=70)=>{window.QB=()=>{cam_.fov=f;cam_.position.set(a[0],a[2],-a[1]);cam_.lookAt(b[0],b[2],-b[1]);cam_.updateProjectionMatrix();cam_.updateMatrixWorld()}};const oR=R.render.bind(R);R.render=(a,b)=>{if(window.QB&&b===cam_)QB();oR(a,b)};const st=document.createElement('style');st.textContent='#hud,#fps,#say{visibility:hidden!important}';document.head.append(st)}""")
    ims=[]
    for q in L:
        sh=not q.startswith('!');q=q.lstrip('!')
        try:
            r=pg.evaluate("async()=>{"+q+"}")
            if r is not None:print('=',r)
        except Exception as e:print('ERR',q[:70],str(e)[:500])
        if sh:pg.evaluate("sim(null,.034)");pg.wait_for_timeout(150);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    c=2;r=max(1,-(-len(ims)//c));o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
