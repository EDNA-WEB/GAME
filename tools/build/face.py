# zábery zblízka: face.py out "js;cam a;cam b;fov" ...
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h=800,600;out=sys.argv[1];L=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:500]));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and 'KHR_par' not in m.text and print('C',m.text[:900]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadHome().then(()=>loadGang()).then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""document.getElementById('hud').style.display='none';document.getElementById('vig').style.display='none';window.AT=(x,y,w=0,c)=>{TR.x=x;TR.y=y;TR.yaw=w;G.sp=0;if(c){G.clk=c;lifeReset();lightTick(0)}G.st='walk';G.go=null;sim('walk',.4)};G.made=true;dress(true);
    1""")
    ims=[]
    for q in L:
        try:pg.evaluate("()=>{"+q+"}")
        except Exception as e:print('ERR',str(e)[:300])
        pg.wait_for_timeout(300);pg.screenshot(path='/tmp/a.png');ims.append(Image.open('/tmp/a.png').convert('RGB'))
    c=3;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
