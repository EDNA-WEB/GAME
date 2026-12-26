# počet shaderov, ktoré vzniknú až počas hry, a trvanie snímok CPU
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    print(pg.evaluate("""async()=>{const W8=ms=>new Promise(r=>setTimeout(r,ms)),out=[],P=()=>R.info.programs.length,TX=()=>R.info.memory.textures;let a=P(),t=TX();out.push('po nacitani programy '+a+' textury '+t);const st=(n)=>{out.push(n+': +'+(P()-a)+' programov, +'+(TX()-t)+' textur');a=P();t=TX()};
     fresh();startIntro_();for(let i=0;i<62*3;i++){sim(null,.34);await W8(1)}st('uvodny film');
     for(let i=0;i<8;i++){sim(null,.3);await W8(1)}st('prebudenie');dress(true);G.st='walk';for(const [n,x,y,yaw] of [['kumbal',-60.9,.4,0],['obyvacka',.4,-13,0],['kuchyna',2.9,-15.5,0],['hala',1.4,-6,0],['ulica',12,-10,3.14],['zahrada',2,-22,0],['izba',.2,.2,-1.9]]){TR.x=x;TR.y=y;for(let k=0;k<4;k++){TR.yaw=yaw+k*1.57;G.camY=TR.yaw+3.14;sim(null,.2);await W8(1)}st(n)}return out.join('\\n')}"""))
