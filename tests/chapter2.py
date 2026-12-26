# Kapitola 2: skriňa, SIM karta, inzerát, obchod, telefonát, písomka, predaj, riaditeľňa, list domov, autobus
import sys
from playwright.sync_api import sync_playwright
bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('OK ' if c else 'ZLE',n,x,flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(600000);er=[]
    pg.on('pageerror',lambda e:er.append((e.stack or str(e))[:400]));pg.on('console',lambda m:m.type in('warning','error') and 'hluk' in m.text and er.append(m.text))
    E=pg.evaluate
    pg.goto('http://localhost:8124/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");E("loadAll()")
    E("""async()=>{R.render=()=>{};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.D=async t=>{for(let i=0;i<t*30;i++){tick(1/30);if(i%30==0)await W8(1)}};
      window.UN=async(f,T=120)=>{for(let i=0;i<T*2&&!f();i++)await D(.5);return !!f()};window.A=id=>acts.find(a=>a.id===id);
      await loadC1();fresh();dress(true);G.c1=0;G.clk=400;G.st='walk';c1Put(13.1,6.2,Math.PI);await D(.5)}""")
    ok('obchod sa dá otvoriť aj v 1. kapitole',E("A('shopd').ok()&&!A('shopd').el.hidden"))
    E("async()=>{A('shopd').run();for(let i=0;i<1500&&!(FW.on&&!FW.ld&&G.st==='walk');i++)await W8(100);await D(1)}");ok('vnútri obchodu',E("!!FW.on&&zoneOf(TR.x,TR.y)==='mkt'"),E("[FW.on,FW.ld,G.st,zoneOf(TR.x,TR.y),G.go&&1]"))
    E("async()=>{mkOff();go('walk',0);await D(.5)}")
    E("async()=>{G.c1=0;c1Put(KX-.9,-.5,0);C1.sub=0;await D(.6);A('c1wrd').run();await D(5)}");ok('skriňa v 1. kapitole',E("CU.ok===1&&CU.d.length===2&&G.st==='walk'&&!G.ronp"))
    E("async()=>{G.c1=13;G.c2=0;G.sq=0;G.lq=0;G.inv.tuck=1;G.clk=460;G.euro=2;await D(.3)}")
    ok('cieľ: inzerát',"put an ad" in E("adGoal()"),E("adGoal()"))
    E("async()=>{adPage();document.getElementById('swn').click();await D(1)}");ok('bez čísla to nejde',E("G.adn===1&&!G.c2&&/wardrobe/.test(adGoal())"))
    E("async()=>{go('walk',0);await D(1);A('c1wrd').run();await D(1);await W8(60);await D(1)}");ok('mobil zo skrine',E("G.ronp===1&&/Freshway/.test(adGoal())"))
    E("async()=>{go('walk',0);c1Put(10.4,5.9,Math.PI);await D(1);A('simau').run();await UN(()=>G.sim,20)}");ok('SIM karta kopnutím do automatu',E("G.sim===1&&G.euro===2"))
    E("async()=>{adPage();document.getElementById('swn').click();await D(1)}");ok('inzerát je vonku',E("G.c2===1"))
    E("async()=>{await loadSchool();await loadC2();SH.nof=0;G.sq=1;go('walk',0);await schoolArrive();G.sq=0;await UN(()=>G.st==='walk');TR.x=SX+10.1;TR.y=-.9;TR.yaw=Math.PI;await D(.5);A('s_lock').run();await UN(()=>G.st==='film',10)}")
    ok('film telefonát',E("G.st==='film'"));ok('po telefonáte',E("UN(()=>G.st==='walk'&&G.sq===1,120)"))
    E("async()=>{G.lq=2;mkFx();pickWin();await UN(()=>G.st==='walk',120);await D(1)}");ok('mobil späť, hodina čaká',E("G.sq===1&&G.lq===3&&/room 102/.test(schGoal())&&SH.ph==='les'"),E("[G.sq,G.lq,SH.ph,schGoal()]"))
    E("async()=>{TR.x=SX-13.8;TR.y=-3.4;await UN(()=>!document.getElementById('mt').hidden,60)}");ok('písomka na stole',E("document.querySelectorAll('#mt fieldset').length===20&&document.querySelectorAll('#mt .an button').length===100&&document.getElementById('mth').disabled"))
    ok('učiteľka je v triede',E("(n=>n.T.x-SX<-13&&Math.abs(n.T.y+5.3)<.6&&n.f===0&&n.C.g.visible)(nd('pike'))"),E("[nd('pike').T.x-SX,nd('pike').T.y,nd('pike').C.g.visible]"))
    E("async()=>{await D(200)}");ok('po 200 s stále beží',E("G.st==='les'&&!document.getElementById('mt').hidden"));E("G.resp=40")
    E("async()=>{await UN(()=>G.st==='film',160)}");ok('čas vypršal, opravovanie',E("G.st==='film'"));ok('po písomke obed a rešpekt 0',E("UN(()=>G.st==='walk'&&G.sq===2,140)") and E("G.resp===0"),E("[G.sq,G.resp]"))
    E("async()=>{G.sq=4;c2Ball();await UN(()=>G.st==='dball',10);await D(6)}");ok('vybíjaná: súperi sú pred hrdinom',E("SH.D.L.filter(e=>e.on).every(e=>e.T.x<TR.x-1)"))
    r=E("""async()=>{let t=0,c=0;while(SH.D&&!SH.D.end&&t<150){const D_=SH.D,b=SH.balls.find(q=>q.on&&!q.me&&!q.dead&&Math.hypot(q.p[0]-TR.x,q.p[1]-TR.y)<2.2);
       if(b&&D_.cd<=0){dispatchEvent(new KeyboardEvent('keydown',{code:'KeyE'}));c++}else if(D_.hb&&D_.tg)ffThrow(D_);else{const l=SH.balls.find(q=>q.lie&&q.p[0]>SX+HX_[0]-.5);keys.KeyD=l&&l.p[1]>TR.y+.2?1:0;keys.KeyA=l&&l.p[1]<TR.y-.2?1:0;keys.KeyW=l&&l.p[0]<TR.x-.2?1:0;keys.KeyS=l&&l.p[0]>TR.x+.2?1:0}
       tick(1/30);t+=1/30;if((t*30|0)%30==0)await W8(1)}keys.KeyA=keys.KeyD=keys.KeyW=keys.KeyS=0;return [+t.toFixed(0),SH.D&&SH.D.L.filter(e=>e.on).length,SH.D&&SH.D.lf,c]}""")
    ok('vybíjaná sa dá dohrať',r[0]<150,r);ok('po telocviku hneď hodiny',E("UN(()=>G.st==='walk'&&G.sq===6,40)"),E("[G.st,G.sq]"))
    E("async()=>{G.sq=7;G.euro=2;TR.x=SX-33;TR.y=.5;await D(.5);c2Sell();await UN(()=>G.st==='walk',120)}");ok('predané',E("G.sq===9&&G.euro===102&&!G.offd"))
    E("async()=>{TR.x=SX-24;TR.y=0;await D(1.5)}");ok('riaditeľ ho chytil',E("G.st==='film'"));E("UN(()=>G.st==='walk',120)");ok('peniaze späť, vylúčený na 2 dni',E("G.euro===2&&G.offd>0&&G.sus===G.day+2"))
    E("async()=>{schoolLeave();await UN(()=>!SH.in,80);await D(1)}");ok('po škole',E("!SH.in&&G.sq===10"))
    E("async()=>{G.day++;G.clk=430;ok_=school();go('walk',0);busSet&&0;c1Put(0,0,0);await D(.3)}");ok('škola nie je',E("!school()"))
    E("async()=>{go('walk',0);c1Put(.46,-14.2,0);await D(1)}");ok('list domov',E("G.st==='film'&&G.let===1"));ok('po liste',E("UN(()=>G.st==='walk',60)"))
    E("G.day+=2");ok('o dva dni zase škola',E("school()||((G.day-1)%7>4)"));ok('v autobuse nepustí nikto',E("G.resp=100,thrK({thr:8})>100"))
    ok('chýbajúce hlasy',not E("[...(window.VMISS||[])].filter(k=>true)"),E("[...(window.VMISS||[])].slice(0,6)"));ok('bez chýb',not er,er[:3])
print('CHAPTER2','OK' if not bad else 'ZLE');sys.exit(bad)
