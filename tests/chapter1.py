# Kapitola 1 od cesty k starej panej po návrat domov: peši, bez prenášania, okno, útek pred policajným autom
import sys
from playwright.sync_api import sync_playwright
bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('OK ' if c else 'ZLE',n,x,flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(600000);er=[]
    pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg.goto('http://localhost:8124/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll()")
    pg.evaluate("""async()=>{R.render=()=>{};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.D=async t=>{for(let i=0;i<t*30;i++){tick(1/30);if(i%30==0)await W8(1)}};
      await loadC1();fresh();dress(true);G.c1=6;G.clk=1380;G.st='walk';c1Put(11,-14,0);
      window.RUN=async(W_,T,end,slow)=>{let t=0,k=0;keys.ShiftLeft=slow?0:1;keys.KeyC=slow?1:0;keys.KeyW=1;while(t<T&&!end()&&k<W_.length){if(G.st!=='walk'){tick(1/30);t+=1/30;await W8(1);continue}const w=W_[k];if(w[2]&&zoneOf(TR.x,TR.y)===w[2]||(!w[2]&&Math.hypot(w[0]-TR.x,w[1]-TR.y)<.6)){k++;continue}G.camY=Math.atan2(w[1]-TR.y,w[0]-TR.x)+Math.PI/2+Math.PI;tick(1/30);t+=1/30;if((t*30|0)%60==0)await W8(1)}keys.ShiftLeft=0;keys.KeyW=0;keys.KeyC=0;return [+t.toFixed(1),k]}}""")
    r=pg.evaluate("RUN([[10,-120],[9.6,-134.2],[.2,-134.2],[.2,-130,'gg']],150,()=>G.c1===7)")
    ok('cesta pešo do záhrady',pg.evaluate("G.c1===7&&zoneOf(TR.x,TR.y)==='gg'"),r)
    pg.evaluate("async()=>{await RUN([[-100,-3.6]],20,()=>0);acts.find(a=>a.id==='c1ter').run();await D(1);await RUN([[-100,-1.2],[-102.2,.6]],20,()=>0)}")
    pg.evaluate("async()=>{acts.find(a=>a.id==='c1clk').run();for(let i=0;i<60&&G.c1!==8;i++)await D(.5)}");ok('hodiny',pg.evaluate("G.c1===8&&G.st==='walk'"))
    r=pg.evaluate("RUN([[-98.05,1.6],[-98.05,3.2],[-98,8.2],[-98,9.95],[-99.6,9.9],[-100.4,9.0]],70,()=>0,1)")
    ok('schody hore',pg.evaluate("TR.y>7.8&&floorZ(TR.x,TR.y)>2.6"),r)
    pg.evaluate("async()=>{acts.find(a=>a.id==='c1ej').run();for(let i=0;i<60&&G.c1!==9;i++)await D(.5);await D(.5)}");ok('kazeta',pg.evaluate("G.c1===9&&!XT.win"))
    r=pg.evaluate("RUN([[-98.1,9.95],[-98,8],[-98.05,3.2],[-98.05,1.4],[-99.2,-1.5]],40,()=>G.st==='film')")
    ok('film pri dverách',pg.evaluate("G.st==='film'"),r)
    pg.evaluate("async()=>{for(let i=0;i<100&&G.st==='film';i++)await D(.5)}");ok('vonku porezaný',pg.evaluate("G.st==='walk'&&!!XT.win&&G.bl===2&&zoneOf(TR.x,TR.y)==='gg'"))
    pg.evaluate("C1.tm=63")
    r=pg.evaluate("RUN([[-100,-14,'str'],[.2,-134],[9.6,-134.2],[10,-120],[10,-16],[5.9,-12.35]],80,()=>G.c1===10)")
    ok('útek domov',pg.evaluate("G.c1===10"),r+[pg.evaluate("+C1.tm.toFixed(1)")])
    ok('beh trvá aspoň 45 s',r[0]>=45,r[0]);ok('bez chýb',not er,er[:3])
print('CHAPTER1','OK' if not bad else 'ZLE');sys.exit(bad)
