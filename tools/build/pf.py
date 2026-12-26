import sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("""async()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();dress(true);G.c1=0;G.c2=0;C1_.sub=0;G.st='walk';G.clk=421;const o=R.render.bind(R);window.CNT=[];R.render=(a,b)=>{o(a,b);CNT.push([R.info.render.calls,R.info.render.triangles])};
    window.PF=async(x,y,yaw,n)=>{TR.x=x;TR.y=y;TR.yaw=yaw;G.camY=yaw+Math.PI;G.camP=.1;G.go=null;const rr=R.render;let t0=0;for(let i=0;i<15;i++){tick(1/30);await W8(1)}R.render=()=>{};const a=performance.now();for(let i=0;i<60;i++)tick(1/30);t0=(performance.now()-a)/60;R.render=rr;R.info.autoReset=false;R.info.reset();CNT.length=0;R.shadowMap.needsUpdate=true;sim(null,.034);const f=[R.info.render.calls,R.info.render.triangles,CNT.length];R.info.autoReset=true;return [n,'tick ms',t0.toFixed(2),'calls',f[0],'tris',(f[1]/1e6).toFixed(2)+'M','passes',f[2]].join(' ')}}""")
    ims=[]
    for a in ([0.4,-13,0,'obyvacka'],[.1,-12.9,3.14,'dvere kumbal'],[-.9,-13.0,3.14,'suteren'],[2.9,-15.5,0,'kuchyna'],[8.5,-13,1.57,'ulica kos'],[12,-10,3.14,'ulica'],[.2,.2,-1.9,'izba skrina']):
        print(pg.evaluate("a=>PF(...a)",a));pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    o=Image.new('RGB',(1920,1080))
    for i,m in enumerate(ims):o.paste(m,(i%3*640,i//3*360))
    o.save('/tmp/pf.png')
