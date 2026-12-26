# python3 film1.py "FC1truck:0,1;FC1ear" zlomky
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=640,360;J=sys.argv[1].split(';');fr=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [.6]
PRE=dict(FC2tel='SCH(10.1,-.9);G.sq=0',FC2trip='SCH(44.7,3.4);G.sq=2;C2.sub=1;C2.food=1;SH.ph="";phase()',FC2cry='BAS()',FC2cry2='BAS();frk(1,-208.62,-2.2,Math.PI-.5,"dr_flsit")',FC2pick='SCH(-35.5,4.2);G.sq=4;SH.ph="";phase()',FC2F='SCH(-12,-4);G.sq=5;SH.ph="";phase()',FC2buy='SCH(-33,.5);G.sq=7;SH.ph="";phase()',FC2end='SCH(.6,-25);G.sq=9;SH.ph="";phase()',FC1truck="c1Put(9,-12.4,1.5)",FC1ok="c1Put(9,-12.4,1.5)",FC1dad="G.c1=1;c1Put(.36,-6.7,0)",FC1mom="G.c1=1;c1Put(.36,-7,0)",FC1ear="c1Put(.5,-13.2,0)",FC1sc="G.c1=3;c1Put(1.4,.7,3.1)",FC1pol="G.c1=10;G.clk=170;c1Black(1);c1Put(1.4,.7,3.1)",FC1cam="G.c1=7;G.clk=1400;c1Black(1);C1.tdo=1;c1Put(-102.3,.6,1.5)",FC1ej="G.c1=8;G.clk=1400;c1Black(1);C1.tdo=1;c1Put(-100.6,8.9,0)",FC1end="G.c1=11;G.clk=180;c1Put(-60.9,.4,0)")
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:400]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll().then(()=>loadSchool()).then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("setPost(true);window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};fresh();G.c1=13;G.c2=1;dress(true);window.SCH=(x,y)=>{if(!SH.in){SH.nof=1;schoolArrive()}C2.on=0;SH.gr.visible=true;C2.g.visible=false;TR.x=100+x;TR.y=y;SH.fl=0;G.st=`walk`};window.BAS=()=>{SCH(0,0);SH.gr.visible=false;C2.g.visible=true;C2.on=1;TR.x=-207;TR.y=1.2};G.td={hands:1};document.getElementById('title').hidden=true");ims=[]
    for j in J:
        F,_,sel=j.partition(':');sel=[int(x) for x in sel.split(',')] if sel else None
        pg.evaluate("c1Black(0);G.clk=600;G.st='walk';"+PRE[F]+";lifeReset();D(.4);window.OK=0;film("+F+",()=>{window.OK=1;C1.fd=C1.fm=C1.hang=null;G.st='walk';document.getElementById('lens').hidden=true;document.getElementById('ccam').hidden=true;BOY.g.position.set(0,0,0);BOY.g.rotation.set(0,0,0);for(const k in C1.act)C1.act[k].g.visible=false;for(const k in C1.N)C1.N[k].film=0;C1.d.trk.visible=false})")
        for i in range(pg.evaluate(F+'.length')):
            for f in fr:
                pg.evaluate("([i,f])=>{let k=0;while(G.st==='film'&&(FM_.i<i||FM_.i===i&&G.t-FM_.t0<FM_.S[i].d*f)&&k++<900)D(.034)}",[i,f])
                if sel is None or i in sel:pg.evaluate("sim(null,.034)");pg.wait_for_timeout(120);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
        pg.evaluate("D(8)");print(F,'end',pg.evaluate("window.OK+' '+G.st"))
    c=min(4,len(ims));r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    k=.78;o.resize((int(w*c*k),int(h*r*k)),Image.LANCZOS).save('/tmp/fl.png')
