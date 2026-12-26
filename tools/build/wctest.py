# scéna na záchodoch: wctest.py out.png A|B kabínka [k]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
w,h=640,360;out,F,S=sys.argv[1],sys.argv[2],int(sys.argv[3]);kk=sys.argv[4] if len(sys.argv)>4 else '';fr=[.35,.85]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(300000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:300]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1)");pg.wait_for_function("window.LH")
    pg.evaluate("window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();dress(true);G.td={hands:1};SH.nof=1;schoolArrive()");pg.wait_for_timeout(300);pg.evaluate("async()=>{let n=0;D(.5);while(G.st!=='walk'&&n++<30){if(G.st==='film')document.getElementById('skip2').click();await new Promise(r=>setTimeout(r,60));D(.4)}}");pg.evaluate("SH.nof=0;G.sq=10;G.c2=14;G.clk=600;TR.x=100-8;TR.y=5;D(.5)");pg.wait_for_function("WCA.ready")
    pg.evaluate("([F,S,k])=>{D(.3);const x=WCA.X[S];TR.x=100+x;TR.y=7.6;if(k!==''){const m=Math.random;let c=0;WCA.last=-1;window.KK=+k}D(.1);window.S0=G.st+' '+SH.sec}",[F,S,kk]);print(pg.evaluate("S0+' > '+G.st+' k='+WCA.k+' kid '+(WCA.kid&&WCA.kid.id)+' n='+(FM_.S&&FM_.S.length)"))
    if F=='B':pg.evaluate("SH.nof=1;document.getElementById('skip2').click();SH.nof=0;D(1.0);window.S1=G.st;wcaCatch()");print(pg.evaluate("S1+' > '+G.st"))
    ims=[]
    for i in range(pg.evaluate('FM_.S.length')):
        for f in fr:
            pg.evaluate("([i,f])=>{let k=0;while(G.st==='film'&&(FM_.i<i||FM_.i===i&&G.t-FM_.t0<FM_.S[i].d*f)&&k++<900)D(.034)}",[i,f]);pg.evaluate("sim(null,.034)");pg.screenshot(path='/tmp/a.png');m=Image.open('/tmp/a.png').convert('RGB');ImageDraw.Draw(m).text((6,6),f'{i} {f}',fill='red');ims.append(m)
    pg.evaluate("D(5)");print('end',pg.evaluate("G.st+' '+SH.g+' '+(TR.x-100).toFixed(2)+','+TR.y.toFixed(2)+' on '+WCA.on"))
    c=4;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.resize((w*c*3//4,h*r*3//4),Image.LANCZOS).save(out)
