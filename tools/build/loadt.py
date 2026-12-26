# herná slučka beží počas načítavania každej časti
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':320,'height':200});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:500]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    print(pg.evaluate("""async()=>{const er={};let n=0,stop=0;const zs=[[-.3,-.3],[1.4,-4],[-.4,-3],[3.4,-3.4]];G.st='walk';sim('walk',.05);
      const run=async()=>{while(!stop){const z=zs[(n/3|0)%zs.length];TR.x=z[0];TR.y=z[1];try{tick(1/30);R.render(scene,cam)}catch(e){const k=(e.stack||''+e).split('\\n').slice(0,3).join(' < ');er[k]=(er[k]||0)+1}n++;await new Promise(r=>setTimeout(r,4))}};
      const q=run();await loadHouse();const a=n;await loadHome();const b=n;await loadGang();await loadAll();await loadFire();const c=n;zs.push([-2,-12.3],[3,-12.4],[2.6,-15.4],[0,-19],[-6.3,-9],[7,-12.4],[12,-9],[6.3,-26],[-3,-10.5]);await new Promise(r=>setTimeout(r,25000));for(const h of [500,1200,1300,1400]){G.clk=h;lifeReset();await new Promise(r=>setTimeout(r,6000))}stop=1;await q;return JSON.stringify([a,b,c,n,er],null,1)}"""))
    pg.close()
    pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(500000);rq=[];pg.on('request',lambda r:rq.append(r.url));pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:500]))
    pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('ready')");pg.click('#act');pg.wait_for_timeout(1500);pg.evaluate("document.getElementById('skip').click()");pg.wait_for_timeout(2500);pg.keyboard.press('KeyE');pg.wait_for_function("document.body.dataset.st=='walk'")
    for i in range(50):
        pg.mouse.move(200+(i%2)*60,130,steps=3);pg.wait_for_timeout(2000)
        if any('b3_pants_n' in u for u in rq) and i>25:break
    pg.wait_for_timeout(15000);print('real',i,pg.evaluate("[document.getElementById('crash').hidden,document.getElementById('crt').textContent,document.body.dataset.st,document.getElementById('clk').textContent]"),[n for n in('house.json','home.json','life.json','gang.json','voice.json') if any(n in u for u in rq)])
