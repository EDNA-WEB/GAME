from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    print(pg.evaluate("""async()=>{const o=[];await loadAll();R.render=()=>{};fresh();G.q='won';G.st='walk';dress(true);G.clk=900;lifeReset();
    const F=(sk,g)=>{G.st='walk';TR.x=12;TR.y=-20;g.T.x=12;g.T.y=-21;g.fx=null;G.stam=1;startFight(g,'gang');let t=0,mn=9;while(G.st==='fight'&&t<120){t+=1/30;if(!FG.end){FG.blk=false;if(FG.hold)fAct('punch');else if(FG.O==='atk'&&FG.ot>FG.am[0]-.22&&FG.ot<FG.am[0]&&!FG.r_){FG.r_=1;if(Math.random()<sk)fAct('dodge')}else if(/^(st|miss|dizzy|gut|hitr|hitl)$/.test(FG.O)&&Math.random()<.10){FG.r_=0;const q=Math.random();fAct(q<.7?'punch':q<.85?'kick':q<.93?'grab':'trip')}if(FG.O!=='atk')FG.r_=0;}tick(1/30)}return (FG.oh<=0?'W':'L')+t.toFixed(0)};
    for(const g of GN.m)for(const sk of [0,.3,.7]){let r=[];for(let i=0;i<10;i++)r.push(F(sk,g));o.push(g.i+' sk'+sk+' '+r.join(' '))}
    // len klikanie
    return o.join('\\n')}"""))
