# prechod celou kapitolou 1
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(500000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:400]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("""async()=>{await loadAll();R.render=()=>{};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.D=async t=>{for(let i=0;i<t*30;i++){tick(1/30);if(i%6===0)await W8(3)}};window.go2=async(x,y,sn)=>{keys.KeyC=sn?1:0;const P=path(TR.x,TR.y,x,y);if(!P)return 'NOPATH';for(const q of P){let n=0;while(Math.hypot(q[0]-TR.x,q[1]-TR.y)>.10&&n++<1500&&G.st==='walk'){const a=Math.atan2(q[0]-TR.x,-(q[1]-TR.y)),v=sn?.016:.033;TR.yaw=a;TR.x+=Math.sin(a)*v;TR.y-=Math.cos(a)*v;collide(TR);G.sp=.5;tick(1/30);if(n%8===0)await W8(2)}if(n>=1500)return 'STUCK '+TR.x.toFixed(2)+','+TR.y.toFixed(2);if(G.st!=='walk')return 'ST '+G.st}keys.KeyC=0;return 'ok'};window.A=i=>acts.find(a=>a.id==i);window.A2=async i=>{const a=A(i);if(!a.ok()||!a.z.split(' ').includes(zoneOf(TR.x,TR.y)))return i+' NEJDE('+a.ok()+','+zoneOf(TR.x,TR.y)+')';a.run();await W8(30);await D(3.4);await W8(60);await D(.6);return i+' ok'};window.st=()=>'c1='+G.c1+'.'+C1.sub+' '+G.st+' '+zoneOf(TR.x,TR.y)+' '+TR.x.toFixed(1)+','+TR.y.toFixed(1)+' '+hhmm(G.clk)+' €'+G.euro+' resp'+G.resp+' | '+(inC1()?c1Goal():'')+' | '+document.getElementById('say').textContent.slice(0,50)}""")
    import sys
    skip=[sys.argv[1] if len(sys.argv)>1 else None]
    def run(n,js):
        if skip[0] and n!='zaciatok':
            if n!=skip[0]: return
            skip[0]=None
            pg.evaluate("async()=>{G.c1=5;G.clk=1300;c1Put(-60.9,-.3,0);await D(.3);await A2('c1wrd');c1Put(11.4,-25,0);await D(.4);await A2('c1st')}")
        try:print(n,'|',pg.evaluate("async()=>{"+js+"}"))
        except Exception as e:print('ERR',n,str(e)[:500])
    pg.evaluate("window.skipF=async()=>{let n=0;while(G.st==='film'&&n++<20){document.getElementById('skip2').click();await W8(20);await D(.3)}await W8(60);await D(.6)}")
    pg.evaluate("async()=>{fresh();startIntro();IN.w=1;endIntro();await W8(200);await D(1)}")
    pg.evaluate("window.J=async(c,x,y,k)=>{if(G.st==='film')await skipF();G.st='walk';C1.stay=0;G.c1=c;if(k)G.clk=k;c1Put(x,y,0);await D(.4);}")
    run('hluk babka',"await J(7,-102.2,.3,1300);const a=st();C1.nz=1.2;await D(.2);let r=G.st;await W8(100);await D(4);await skipF();await W8(100);await D(2);return a+' > '+r+' > '+st()")
    run('cas vyprsi',"await J(9,-100,-1,1310);C1.tm=.5;await D(1.5);let r=G.st;await W8(100);await D(4);await skipF();await W8(100);await D(2);return r+' > '+st()+' tm '+C1.tm")
    run('mama v spalni',"await J(1,.4,-7,440);await D(.2);C1.nz=1;C1.crk[0].on=0;c1Slap(1);await W8(100);await D(3);await skipF();await W8(200);await D(12);await W8(200);await D(10);return st()+' lock '+C1.lockd")
    for c in range(12):
        run('load %d'%c,"await J(%d,%s,%d);G.sv=1;save();const o=JSON.parse(localStorage.mr_save);fresh();resume();await W8(100);await D(1.5);return o.c1+' -> '+st()+' blk '+!!C1.blk+' inv '+JSON.stringify(G.inv)"%(c,'-100,-8' if c in(7,8,9) else '1.2,-5.4',420+c if c<4 else 1300 if c<10 else 175))
    run('stary save bez c1',"const o=JSON.parse(localStorage.mr_save);delete o.c1;localStorage.mr_save=JSON.stringify(o);fresh();resume();await W8(100);await D(1);return st()")
    run('novy den x3',"let r='';G.c1=13;for(let i=0;i<2;i++){G.clk=1300;c1Put(-60.9,-.3,0);await D(.3);A('c1slp').run();await W8(200);await D(8);await W8(200);let n=0;while(G.st==='wake'&&n++<60)await D(1);document.getElementById('act').click();await D(5);r+=G.day+' '+st()+' ; '}return r")
