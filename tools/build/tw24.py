from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    ims=[]
    def sh(n):pg.evaluate("sim(null,.1)");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    pg.evaluate("""()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();dress(true);G.c1=1;G.c2=0;G.day=7;C1_.sub=0;G.euro=37;G.st='walk';G.clk=436;localStorage.setItem('mr_roam','99');document.getElementById('fade').classList.remove('on');
     window.IN=()=>[G.st,WT.on,WT.fr,G.c1,G.c2,Math.round(G.clk),G.euro,TR.x.toFixed(1),TR.y.toFixed(1),RD.on].join(' ');
     window.WK=async(to,run=0,n=1500)=>{const o=R.render;R.render=()=>{};for(let i=0;i<n;i++){const d=hypot_(to[0]-TR.x,to[1]-TR.y);if(d<.5)break;if(!WT.bk&&G.st==='walk'){const w=Math.atan2(to[0]-TR.x,-(to[1]-TR.y));G.camY=w+Math.PI;keys_.KeyW=1;if(run)keys_.ShiftLeft=1}tick(1/30);await W8(WT.bk?20:i%3?0:1)}keys_.KeyW=keys_.ShiftLeft=0;R.render=o;return IN()};window.hypot_=Math.hypot}""")
    pg.evaluate("TR.x=12.6;TR.y=-22;TR.yaw=0");sh(0);print('pred',pg.evaluate("IN()"),pg.evaluate("stOk()"))
    print('na koniec ulice',pg.evaluate("WK([12.6,-40],0,900)"));sh(1)
    print('dalej do mesta',pg.evaluate("WK([12.8,-76],1)"));print(pg.evaluate("(async()=>{const P=wtP();const t=[P[0]-3000,P[1]-14];return await WK([t[0]+0,t[1]],1,300)})()"));sh(2)
    print('spat',pg.evaluate("(async()=>{for(let k=0;k<40&&WT.fr!=='home';k++){const o=WOF[WT.fr];await WK([-277.3-o[0],-185-o[1]],1,200)}await WK([12.6,-28],1,900);await WK([11,-12.4],0);return IN()})()"));sh(3)
    print('do branky',pg.evaluate("WK([7.2,-12.4],0,400)"),pg.evaluate("[KEY.on,HWG.position.x,WT.root.visible,cam.far,localStorage.mr_roam]"));sh(4)
    print('dnu',pg.evaluate("(async()=>{acts.find(a=>a.id==='d_front').run();for(let i=0;i<150;i++){tick(1/30);await W8(3)}return IN()+' '+zoneOf(TR.x,TR.y)})()"));sh(5)
    pg.evaluate("RD.own={bike:1,scoot:1};rdLoad()");pg.wait_for_function("RD.ready")
    pg.evaluate("G.st='walk';TR.x=12.6;TR.y=-26;TR.yaw=0;G.camY=Math.PI;RD.pos.scoot=[TR.x-290,TR.y-120,0];rdOn('scoot');G.clk=1300");print('kolobezka v noci',pg.evaluate("WK([12.6,-45],0,900)"));sh(6)
    pg.evaluate("TR.x=17.2;TR.y=1;rdOff(1);WT.on&&0");print('nazad na kolobezke',pg.evaluate("(async()=>{TR.x=10;TR.y=-12.4;stHome();for(let i=0;i<30;i++){tick(1/30);await W8(10)}return IN()})()"))
    print('druhy vstup',pg.evaluate("WK([12.6,-40],0,1500)"));print('menu',pg.evaluate("(()=>{toMenu_();return [WT.on,!!WT.story,G.c1,localStorage.mr_roam,JSON.parse(localStorage.mr_save||'{}').c1]})()"))
    o=Image.new('RGB',(1920,1080))
    for i,m in enumerate(ims[:9]):o.paste(m,(i%3*640,i//3*360))
    o.save('/tmp/tw.png')
