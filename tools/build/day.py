from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':320,'height':200});pg.set_default_timeout(600000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:600]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000)
    pg.evaluate("loadHome().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH",timeout=300000)
    print(pg.evaluate("""()=>{const o=[];for(const k in JOB){const j=JOB[k];o.push(k+' at '+(isFree(j.at[0],j.at[1])?'ok':'BLOCKED')+' '+zoneOf(j.at[0],j.at[1]))}
      const t0=performance.now();const q=[[3.5,-6.05,4.42,-15.62],[4.42,-15.62,-.4,-2.54],[3.62,-15.06,1.95,-26.72],[1,-20.55,3.22,-2.62],[-2.05,-13.62,.4,-6.95],[3.1,-15.06,6.22,-26.7],[4,-12.3,13,6.6],[-2,-12,-6.4,-9]].map(a=>{const T=performance.now();const P=path(...a);return a.join()+' -> '+(P?P.length+' end '+P[P.length-1].map(v=>v.toFixed(2)):'NULL')+' '+(performance.now()-T|0)+'ms'});return o.join('\\n')+'\\n'+q.join('\\n')}"""))
    pg.evaluate("G.st='walk';sim('walk',.1);TR.x=-.2;TR.y=.2;drawOff=1")
    last=None
    for m in range(425,1400,5):
        r=pg.evaluate("""()=>{const o=R.render;R.render=()=>{};for(let i=0;i<150;i++)tick(1/30);R.render=o;const f=N=>N.w+':'+N.job.id+'/'+N.st+' '+N.T.x.toFixed(1)+','+N.T.y.toFixed(1)+(N.st=='go'&&N.T.sp<.1?' STOP':'');return hhmm(G.clk)+' '+f(DAD)+'  '+f(MUM)+' '+G.st}""")
        k=r.split(' ',1)[1]
        if k!=last:print(r)
        last=k
