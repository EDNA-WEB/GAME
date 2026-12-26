from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':360});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:300]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.W8=ms=>new Promise(r=>setTimeout(r,ms))")
    pg.evaluate("G.sv=1;fresh();G.c1=13;G.c2=1;G.euro=77;dress(true);G.st='walk';localStorage.setItem('mr_save',JSON.stringify({day:3,euro:77,c1:13,c2:1}));menuShow();D(.3)");pg.wait_for_timeout(300)
    print('menu',pg.evaluate("[!!document.getElementById('mtown'),document.getElementById('mtown').disabled,document.getElementById('mtown').innerText]"));pg.screenshot(path='/tmp/menu.png')
    pg.evaluate("document.getElementById('mtown').click()");pg.wait_for_function("WT.on&&G.st==='walk'&&!document.getElementById('fade').classList.contains('on')")
    pg.evaluate("""window.GO=async(T,v=3.2)=>{ // naozajstná chôdza po trase navigácie, s kolíziami a zmenou rámov
      let R_=wtRoute(wtP(),T).slice(1),n=0,fr=[WT.fr],st=0,lz=floorZ(TR.x,TR.y)+WOF[WT.fr][2],mz=0,jump=0,lp=wtP();
      while(R_.length&&n++<60000){const P=wtP(),q=R_[0],dx=q[0]-P[0],dy=q[1]-P[1],l=Math.hypot(dx,dy);if(l<(R_.length>1?2.2:.7)){R_.shift();st=0;continue}
        const o=(st>25)?Math.sin(n*.05)*1.4:0,a=Math.atan2(dy,dx)+o;TR.x+=Math.cos(a)*v/30;TR.y+=Math.sin(a)*v/30;collide(TR);TR.yaw=Math.atan2(Math.cos(a),-Math.sin(a));G.st='walk';
        if(n%3===0){const or=R.render;R.render=()=>{};tick(1/10);R.render=or}
        const Q=wtP(),d=Math.hypot(Q[0]-P[0],Q[1]-P[1]);if(d>1.2)jump++;st=d<v/30*.3?st+1:Math.max(0,st-.5);if(st>220)return 'ZASEK '+Q.map(k=>k.toFixed(1))+' ram '+WT.fr+' ciel '+q.map(k=>k.toFixed(1));
        const z=floorZ(TR.x,TR.y)+WOF[WT.fr][2];mz=Math.max(mz,Math.abs(z-lz));lz=z;if(fr[fr.length-1]!==WT.fr)fr.push(WT.fr);if(n%60===0)await W8(1);if(n%240===0)await wtNear(1)}
      return 'ok '+(n/30).toFixed(0)+'s ramy '+fr.join('>')+' skok vysky '+mz.toFixed(2)+' skoky '+jump};0""")
    for nm,x,y in(('na skolsku ulicu',-276.7,-206.6),('skola',175,-190),('policia',0,10),('muzeum',0,95),('Crazy Hill',50,332),('nemocnica',207,3),('srotovisko',430,-30),('kostol',8,-212),('stara pani',-400,-151),('tabor',-462,117)):
        print(nm,'|',pg.evaluate("async T=>GO(T)",[x,y]),flush=True)
    print('v tabore',pg.evaluate("[WT.fr,zoneOf(TR.x,TR.y),CP.on,CP.g.visible]"))
    r=pg.evaluate("""async()=>{const o=[];for(const a of TWAC){const p=a.pos();wtFrame('twn',p[0]+3000,p[1]);let ok=0;for(let r=.4;r<3&&!ok;r+=.3)for(let k=0;k<16;k++){const q={x:p[0]+r*Math.cos(k*.393),y:p[1]+r*Math.sin(k*.393)},x0=q.x,y0=q.y;collide(q);if(Math.hypot(q.x-x0,q.y-y0)>.03)continue;TR.x=q.x;TR.y=q.y;if(a.ok()){ok=1;break}}if(!ok){o.push(a.id+' NEDOSTUPNE');continue}if(/^t_b|t_clk/.test(a.id)){o.push(a.id+' ok');continue}G.st='walk';D(.3);a.run();D(.5);o.push(a.id+' ok')}return o.join(', ')}""");print(r)
    print('bus',pg.evaluate("async()=>{const o=[];for(let k=0;k<BST.length;k++){busGo_(k);for(let i=0;i<300&&G.st!=='dett';i++)await W8(20);for(let i=0;i<1500&&G.st!=='walk';i++)await W8(40);D(.2);const P=wtP();o.push(BST[k][0]+' '+Math.hypot(P[0]-BST[k][1],P[1]-BST[k][2]).toFixed(1)+' '+WT.fr+' '+G.st)}return o.join(', ')}"))
    print('noc',pg.evaluate("async()=>{await wtNight(1);D(.5);const a=[WT.n,CP.n,PO.n,G.clk];await wtNight(0);return a+' > '+[WT.n,CP.n,PO.n,G.clk]}"))
    print('auta/chodci',pg.evaluate("async()=>{wtFrame('twn',-60,-90);for(let i=0;i<90;i++){D(.5)}return WT.car.filter(c=>c.on).length+' '+WT.car.map(c=>c.v&&c.v.toFixed(1))+' | '+WT.ped.filter(c=>c.on).length}"))
    print('mapa',pg.evaluate("()=>{mapOpen(1);const a=!document.getElementById('bmap').hidden;mapOpen(0);return a+' '+wtRoute([-280,-190],[0,10]).length}"))
    pg.evaluate("toMenu_()") if pg.evaluate("typeof toMenu_!=='undefined'") else pg.evaluate("townOff();document.getElementById('menu').hidden||0");pg.evaluate("D(.5)")
    print('po odchode',pg.evaluate("[WT.on,CP.on,PO.on,WT.fr,WT.root.visible,cam_.far,JSON.parse(localStorage.getItem('mr_save')).euro]"))
    pg.evaluate("document.getElementById('mload').disabled=false;document.getElementById('mload').click();D(1)");print('load',pg.evaluate("[G.st,G.euro,G.c1,zoneOf(TR.x,TR.y)]"),'chybne hlasy',pg.evaluate("[...(window.VMISS||[])].slice(0,9)"))
