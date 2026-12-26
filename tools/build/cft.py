# kapitola 3: ctest.py out.png "js"…  (S(x,y,yaw) v miestnych súradniciach)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
w,h=640,360;out=sys.argv[1];L=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:700]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""async()=>{window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.A_=async t=>{for(let i=0;i<t*4;i++){D(.25);await W8(3)}};fresh();dress(true);G.c1=13;G.c2=1;G.sq=10;G.st='walk';G.clk=700;localStorage.setItem('mr_ride','{}');RD.own={bike:1,scoot:1};await rdLoad();await townGo();await A_(1);G.euro=60;await cfGo();for(let i=0;i<300&&!FW.on;i++)await W8(200);await A_(1);G.go=null;document.getElementById('chap').style.display='none';const st_=document.createElement("style");st_.textContent=".tag,#stick,#run,#shout,#bag,#goal,#mkh,#sub,#clock{visibility:hidden!important}";window.CLN=()=>document.head.append(st_);window.ST=(x,y,yaw)=>{TR.x=x;TR.y=y;TR.yaw=yaw;G.camY=yaw-Math.PI;RD.lp=null;};window.S=(x,y,yaw=0,p=.12)=>{TR.x=-7000+x;TR.y=y;TR.yaw=yaw;G.sp=0;G.go=null;G.camP=p;G.camY=yaw+Math.PI;G.snap=false;D(.6);G.camY=yaw+Math.PI;D(.2)};window.OFF=()=>{CE.id++;CE.busy=0;CE.wt=null;CE.h=CE.cam=null;document.getElementById('fade').classList.remove('on');document.getElementById('chap').className='';0};window.FCM=(a,b,f=60)=>{window.QB=()=>{cam_.fov=f;cam_.position.set(TR.x+a[0],G.fz+a[2],-(TR.y+a[1]));cam_.lookAt(TR.x+b[0],G.fz+b[2],-(TR.y+b[1]));cam_.updateProjectionMatrix();cam_.updateMatrixWorld()}};const oR=R.render.bind(R);R.render=(a,b)=>{if(window.QB&&b===cam_)QB();oR(a,b)}}""")
    ims=[]
    for q in L:
        sh=not q.startswith('!');q=q.lstrip('!')
        try:
            r=pg.evaluate("async()=>{"+q+"}")
            if r is not None:print('=',r)
        except Exception as e:print('ERR',q[:70],str(e)[:400])
        if sh:print(" st",pg.evaluate("[G.st,FW.on,CE.busy]"));pg.evaluate("sim(null,.034)");pg.wait_for_timeout(150);pg.screenshot(path='/tmp/a.png');m=Image.open('/tmp/a.png').convert('RGB');ImageDraw.Draw(m).text((6,340),str(len(ims)),fill='red');ims.append(m)
    c=3;r=max(1,-(-len(ims)//c));o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
