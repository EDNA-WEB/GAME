# test kostola/múzea: plt.py out.png chu|mus "js"…
import sys,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
w,h=960,540;out=sys.argv[1];K=sys.argv[2];L=sys.argv[3:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:700]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:600]))
    pg.goto('http://localhost:8123/index.html?test=1'+('&rt=1' if os.environ.get('RT') else ''));pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""async(K)=>{for(const k of ['mr_hal','mr_msb','mr_chb','mr_chc','mr_ign'])localStorage.removeItem(k);window.X0=PLS[K].X;window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.A_=async t=>{for(let i=0;i<t*4;i++){D(.25);await W8(3)}};fresh();dress(true);G.c1=13;G.c2=1;G.sq=10;G.st='walk';G.clk=700;await townGo();await A_(1);G.euro=60;await plGo(K);for(let i=0;i<300&&!FW.on;i++)await W8(200);await A_(1);document.getElementById('chap').style.display='none';window.S=(x,y,yaw=0,p=.12)=>{TR.x=X0+x;TR.y=y;TR.yaw=yaw;G.sp=0;G.go=null;G.camP=p;G.camY=yaw+Math.PI;G.snap=true;D(.4);G.camY=yaw+Math.PI;D(.3)};window.AC=id=>acts.find(a=>a.id===id);window.RN=async(id,t,auto)=>{CE.auto=auto;const a=AC(id);const ok=a.z.split(' ').includes(zoneOf(TR.x,TR.y))&&!!a.ok();a.run();await A_(t);return [id,ok,G.st,CE.busy].join(' ')};
      window.FC=(a,b,f=70)=>{window.QB=()=>{cam_.fov=f;cam_.position.set(X0+a[0],a[2],-a[1]);cam_.lookAt(X0+b[0],b[2],-b[1]);cam_.updateProjectionMatrix();cam_.updateMatrixWorld()}};const oR=R.render.bind(R);R.render=(a,b)=>{if(window.QB&&b===cam_)QB();oR(a,b)};const st=document.createElement('style');st.textContent='.tag,#stick,#run,#shout,#bag,#goal,#mkh,#sub,#clock,#map,#say{visibility:hidden!important}';window.CL=v=>v?document.head.append(st):st.remove()}""",K)
    ims=[]
    for q in L:
        sh=not q.startswith('!');q=q.lstrip('!')
        try:
            r=pg.evaluate("async()=>{"+q+"}")
            if r is not None:print('=',r)
        except Exception as e:print('ERR',q[:70],str(e)[:500])
        if sh:pg.evaluate("sim(null,.034)");pg.wait_for_timeout(150);pg.screenshot(path='/tmp/a.png');m=Image.open('/tmp/a.png').convert('RGB');ImageDraw.Draw(m).text((6,340),str(len(ims)),fill='red');ims.append(m)
    c=3;r=max(1,-(-len(ims)//c));o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
