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
    run('zaciatok',"fresh();startIntro();IN.w=1;endIntro();await W8(200);await D(.5);let r=st()+' bed '+C1.bedOn;let n=0;while(G.st==='wake'&&n++<60)await D(1);r+=' -> '+st();await W8(50);await D(1);document.getElementById('act').click();await D(6);await W8(50);await D(1);return r+' -> '+st()+' kel '+C1.N.kel.at")
    run('von z kumbalu',"const r=await go2(-60.8,-.6);return r+await A2('c1ko')+' '+st()")
    run('vrece',"let r=await go2(1.4,-15.2);DR.kit&&(DR.kit.t=1);await D(1);r+=await go2(3.4,-15.6);r+=await A2('c1bag');return r+st()")
    run('kelko',"DR.kit&&(DR.kit.t=1);let r=await go2(1.5,-15.2);r+=await go2(1.6,-12.6);r+=await go2(2.75,-12.5);await D(1);r+=st();r+=await A2('c1bag');return r+st()")
    run('kos',"DR.front.t=1;await D(1);let r=await go2(6.2,-12.4);r+=await go2(6.3,-13.4);r+=await A2('c1bin');r+=st();r+=await A2('c1bin');return r+st()+' push '+C1.push")
    run('tlac',"let r=await go2(7.6,-12.4);r+=await go2(9.7,-12.35);await W8(50);await D(1);r+=st();await W8(50);await D(.5);await skipF();return r+' -> '+st()")
    run('test nestihol',"const s=G.c1;G.c1=0;C1.sub=0;G.clk=429.9;c1Move(0);await D(1);const a=G.st;await skipF();return a+' '+st()")
    run('spalna',"DR.front.t=1;TR.x=1.2;TR.y=-5.6;DR.bed.t=1;await D(1.5);let r='mama '+zoneOf(MT.x,MT.y)+' dad '+DAD.job.id+DAD.st;r+=await go2(.3,-5.65,1);r+=await go2(.42,-7.3,1);r+=' nz '+C1.nz.toFixed(2);r+=await A2('c1wal');r+=' ask '+document.getElementById('askb').innerText.replace(/\\n/g,'/');document.getElementById('askb').children[0].click();await D(1);r+=st();r+=await go2(.36,-5.7,1);r+=' nz '+C1.nz.toFixed(2);r+=await go2(1.2,-5.6);await D(1);return r+st()")
    run('ucho',"C1.gt=37.5;await D(1.5);const a=G.st;await skipF();return a+' '+st()")
    run('prichytenie',"const o=G.c1;G.c1=1;TR.x=.4;TR.y=-6.2;await D(.2);C1.nz=1;C1.crk[0].on=0;TR.x=.36;TR.y=-5.98;G.sp=.5;tick(1/30);let r=G.st;await skipF();await W8(60);await D(2);r+=' '+st()+' lock '+C1.lockd;await W8(60);G.c1=o;return r")
    run('pc',"c1Put(3.0,-2.6,0);await D(.3);let r=await A2('c1pc');let n=0;while(document.getElementById('rk').hidden&&n++<30)await D(.5);r+=G.st;rkPage(1);rkPage(2);rkClose();await W8(30);n=0;while(G.st!=='walk'&&n++<30)await D(.5);return r+st()")
    run('dalekohlad',"DR.room.t=1;c1Put(1.3,-.2,0);await D(.3);let r=await A2('c1scp');r+=G.st;await skipF();return r+st()+' kel '+C1.N.kel.at")
    run('telka',"c1Put(-2.3,-14.2,0);await D(.3);A('c1tv').run();await W8(50);await D(1);await W8(50);await D(2);await W8(50);return st()+' mama '+MUM.job.id")
    run('cierne',"c1Put(-60.9,-.3,0);await D(.3);let r=await A2('c1wrd');return r+st()+' blk '+C1.blk")
    run('ulica',"c1Put(11.4,-25,0);await D(.4);let r=await A2('c1st');return r+st()")
    run('terasa',"let r=await go2(-100,-4.4);r+=await A2('c1ter');r+=await go2(-100,-1.8);r+=await go2(-102.2,.5,1);r+=' nz '+C1.nz.toFixed(2);r+=await A2('c1clk');await skipF();return r+st()+' '+JSON.stringify(G.inv)")
    run('hore',"let r=await go2(-98.4,1.0,1);r+=await go2(-98.05,2.3,1);r+=await go2(-98.0,3.7,1);r+=await go2(-97.9,7.9,1);r+=' nz '+C1.nz.toFixed(2);r+=await go2(-97.6,9.9,1);r+=await go2(-99.3,9.95,1);r+=await go2(-100.55,8.8,1);r+=' nz '+C1.nz.toFixed(2)+' '+st();r+=await A2('c1ej');await skipF();return r+st()+' tm '+C1.tm")
    run('utek',"let r=await go2(-97.7,9.9);r+=await go2(-97.9,7.8);r+=await go2(-97.95,3.4);r+=await go2(-98.05,2.0);r+=await go2(-100,-1.8);r+=await go2(-100,-4.4);r+=await go2(-100,-12.4);await W8(50);await D(.5);r+=st()+' tm '+C1.tm.toFixed(0);r+=await go2(9.4,-12.4);r+=await go2(6.2,-12.4);DR.front.t=1;await D(1);r+=await go2(3.4,-12.5);await D(.5);return r+st()")
    run('okno',"DR.room.t=1;c1Put(1.3,-.2,0);await D(.3);let r=await A2('c1scp');r+=G.st;await skipF();return r+st()+' kel '+C1.N.kel.at")
    run('spanok',"c1Put(-60.9,-.3,0);await D(.3);A('c1slp').run();await D(.5);let r=G.st;await skipF();await W8(100);await D(1);return r+st()+' den '+G.day+' '+document.getElementById('goal').textContent+' '+JSON.stringify(G.inv)")
    run('rano2',"let n=0;while(G.st==='wake'&&n++<60)await D(1);await D(1);document.getElementById('act').click();await D(6);await D(1);let r=st()+' obl '+G.dressed;r+=await go2(-60.95,-.5);r+=await A2('c1wrd');r+=G.dressed;r+=await A2('c1ko');return r+st()+' '+goalT_()") if 0 else run('rano2',"let n=0;while(G.st==='wake'&&n++<60)await D(1);await D(1);document.getElementById('act').click();await D(6);await D(1);let r=st()+' obl '+G.dressed;r+=await go2(-60.95,-.5);r+=await A2('c1wrd');r+=G.dressed;r+=await A2('c1ko');return r+st()+' '+document.getElementById('goal').textContent")
    run('load',"G.sv=1;save();const o=localStorage.mr_save;fresh();resume();await D(1);return st()+' '+o.slice(-80)")
