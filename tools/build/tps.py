# zábery kempu: cps.py out.png N|D "js" ...
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=960,540;out=sys.argv[1];L=sys.argv[3:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print('C',m.text[:500]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("loadAll().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""async(n)=>{window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();G.c1=13;G.c2=1;dress(true);G.st='walk';await townGo();n&&await wtNight(1);window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.S=(x,y,yaw=0,cp=.12)=>{let k='twn';for(const q in WCORE){const r=WCORE[q];if(x>r[0]&&x<r[2]&&y>r[1]&&y<r[3])k=q}wtFrame(k,x,y);WT.lp=[x,y];TR.yaw=yaw;G.sp=0;G.st='walk';G.go=null;G.camP=cp;G.snap=false;G.camY=yaw+Math.PI;D(.8);G.camY=yaw+Math.PI;D(.2)};window.FC=(a,b,f=60)=>{window.JB=()=>{cam_.fov=f;const o=WOF[WT.fr];cam_.position.set(a[0]-o[0],a[2]-o[2],-(a[1]-o[1]));cam_.lookAt(b[0]-o[0],b[2]-o[2],-(b[1]-o[1]));cam_.updateProjectionMatrix();cam_.updateMatrixWorld()}};const oR=R.render.bind(R);R.render=(a,b)=>{if(window.JB&&b===cam_)JB();oR(a,b)}}""",sys.argv[2]=='N')
    ims=[]
    for q in L:
        shot=not q.startswith('!');q=q.lstrip('!')
        try:
            import re as _r;m_=_r.search(r'S\((-?[\d.]+),(-?[\d.]+)',q);r=pg.evaluate("async()=>{"+(f'await wtLoc([{m_[1]},{m_[2]}],1);' if m_ else '')+q+(";await wtNear(1);D(.1)" if 'S(' in q and 'return' not in q else '')+"}")
            if r is not None:print('=',r)
        except Exception as e:print('ERR',q[:80],str(e)[:500])
        if shot:pg.evaluate("sim(null,.034)");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
        print(q[:50],'|',pg.evaluate("G.st+' '+WT.fr+' '+wtP().map(v=>v.toFixed(1))+' z'+floorZ(TR.x,TR.y).toFixed(2)+' '+zoneOf(TR.x,TR.y)+' near '+(G.near&&G.near.id)+' tri '+R.info.render.triangles+' calls '+R.info.render.calls"))
    c=2;r=max(1,-(-len(ims)//c));o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
