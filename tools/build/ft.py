from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    ims=[]
    def sh(n):pg.evaluate("sim(null,.1)");pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'));print('obr',n)
    print('trojuholnikov obrazu',pg.evaluate("C1_.dt"))
    pg.evaluate("""()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));fresh();dress(true);G.c1=0;G.c2=0;C1_.sub=0;C1_.nof=1;C1_.bedOn=0;G.st='walk';G.clk=422;
     window.ST=async(x,y,yaw)=>{TR.x=x;TR.y=y;TR.yaw=yaw;G.camY=yaw+Math.PI;G.camP=.05;G.snap=true;for(let i=0;i<20;i++){tick(1/30);if(i%5==0)await W8(1)}};
     window.A=id=>acts.find(a=>a.id===id);window.OK=id=>{const a=A(id);return a.z.split(' ').includes(zoneOf(TR.x,TR.y))&&!!a.ok()};
     window.RUN=async(id,s=3)=>{A(id).run();for(let i=0;i<s*30;i++){tick(1/30);if(i%4==0)await W8(2)}return G.st+' '+zoneOf(TR.x,TR.y)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)}}""")
    pg.evaluate("ST(.2,-13.4,3.14)");sh('dvere')
    print('kumbal',pg.evaluate("[OK('c1kd'),OK('d_bsm')]"),pg.evaluate("RUN('c1kd',4)"),'von',pg.evaluate("RUN('c1ko',4)"));sh('von')
    pg.evaluate("ST(-1.0,-12.4,3.14)");print('suteren',pg.evaluate("RUN('d_bsm',3)"));
    print('chodza dnu',pg.evaluate("(async()=>{for(let k=0;k<2;k++){TR.yaw=Math.PI;G.camY=0;keys_.KeyW=1;keys_.w=1;for(let i=0;i<70;i++){tick(1/30);if(i%4==0)await W8(1)}keys_.KeyW=0;keys_.w=0}return zoneOf(TR.x,TR.y)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' '+DR.bsm.a.toFixed(2)})()"));sh('suteren')
    pg.evaluate("ST(-.76,-.42,-1.57)");print('skrina',pg.evaluate("OK('ward')"),pg.evaluate("RUN('ward',5)"),pg.evaluate("G.open"));sh('skrina otvorena');print('zatvorit',pg.evaluate("RUN('ward',5)"),pg.evaluate("G.open"))
    pg.evaluate("ST(6.9,-13.0,0)");print('kos bez vreca',pg.evaluate("[OK('c1bin'),zoneOf(TR.x,TR.y),G.clk]"));pg.evaluate("RUN('c1bin',.5)");sh('kos')
    print('hodiny vonku stoja',pg.evaluate("(async()=>{const a=G.clk;for(let i=0;i<900;i++){tick(1/30);if(i%30==0)await W8(1)}return [a,G.clk,G.c1,C1_.sub,document.getElementById('c1t').textContent]})()"))
    pg.evaluate("G.clk=429.9;ST(3.6,-15.8,0)");pg.evaluate("G.clk=426");print('vrece',pg.evaluate("OK('c1bag')"),pg.evaluate("RUN('c1bag',2)"),pg.evaluate("[C1_.sub,G.c1]"))
    pg.evaluate("ST(3.2,-12.4,1.57)");print('zart',pg.evaluate("[C1_.sub,C1_.bgp]"));pg.evaluate("ST(6.9,-13.0,0)");pg.evaluate("RUN('c1bin',.5)");print(pg.evaluate("document.body.innerText.match(/hallway[^\\n]*/)?.[0]||document.body.innerText.match(/Pytel[^\\n]*/)?.[0]"))
    pg.evaluate("ST(3.2,-12.4,-1.57)");pg.evaluate("RUN('c1bag',2)");pg.evaluate("ST(6.9,-13.0,0)");print('hod',pg.evaluate("RUN('c1bin',2)"),pg.evaluate("C1_.sub"));print('tlac',pg.evaluate("RUN('c1bin',.3)"),pg.evaluate("C1_.push"))
    pg.evaluate("sim(null,.2)");sh('tlaci')
    print('na ulicu',pg.evaluate("(async()=>{for(let i=0;i<300&&C1_.push;i++){const a=TR.x<8.0?[8.0,-12.4]:[11,-12.3];const w=Math.atan2(a[0]-TR.x,-(a[1]-TR.y));G.camY=w+Math.PI;keys_.KeyW=1;tick(1/30);if(i%4==0)await W8(2)}keys_.KeyW=0;for(let i=0;i<60;i++){tick(1/30);await W8(1)}return [C1_.sub,G.c1,G.st,TR.x,TR.y,C1_.push]})()"));sh('po')
    # druhá cesta: kôš na chodníku
    pg.evaluate("G.c1=0;C1_.sub=1;C1_.prank=1;G.clk=425;G.st='walk';ST(9.9,-13.1,0)");print('chodnik',pg.evaluate("OK('c1bi2')"),pg.evaluate("RUN('c1bi2',4)"),pg.evaluate("[C1_.sub,G.c1]"))
    o=Image.new('RGB',(1920,1080))
    for i,m in enumerate(ims[:9]):o.paste(m,(i%3*640,i//3*360))
    o.save('/tmp/ft.png')
