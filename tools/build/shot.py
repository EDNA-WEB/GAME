import sys,asyncio,json
from playwright.sync_api import sync_playwright
# args: out w h  then "state:time[:joy]" ...
out,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);L=sys.argv[4:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':w,'height':h});pg.on('console',lambda m:print('C',m.text[:1500]));pg.on('pageerror',lambda e:print('E',e))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000);pg.wait_for_timeout(1000)
    from PIL import Image
    ims=[]
    for i,s in enumerate(L):
        a=s.split(':')
        if a[0]=='js':pg.evaluate(':'.join(a[1:]));
        elif a[0]=='+':pg.evaluate(f"sim(null,{a[1]})")
        else:pg.evaluate(f"sim('{a[0]}',{a[1]})")
        if a[0]=="js" and "look(" not in s:continue
        pg.screenshot(path=f'/tmp/s{i}.png',timeout=120000);ims.append(Image.open(f'/tmp/s{i}.png').convert('RGB'));print(s,pg.evaluate("G.st+' '+G.t.toFixed(2)+' '+TR.x.toFixed(2)+','+TR.y.toFixed(2)+' '+(TR.yaw*57.3).toFixed(0)+' tri '+R.info.render.triangles+' calls '+R.info.render.calls"))
    c=min(len(ims),4 if w<h else 3 if len(ims)>4 else 2);r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r))
    for i,m in enumerate(ims):o.paste(m,(i%c*w,i//c*h))
    o.save(out)
