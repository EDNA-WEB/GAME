from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':300,'height':500});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')",timeout=120000)
    print(pg.evaluate("""()=>{sim('walk',.1);let n=0,bad=0,close=0,ex=[];for(const wa of [0,1.5]){G.wa=wa;for(let x=-1.9;x<1.9;x+=.25)for(let y=-1.6;y<1.6;y+=.25){if(!isFree(x,y))continue;for(let k=0;k<8;k++){TR.x=G.cx=x;TR.y=G.cy=y;G.sp=0;G.camY=k*Math.PI/4;G.snap=false;tick(1/60);n++;const cx=cam.position.x,cy=-cam.position.z;if(inTall(cx,cy)){bad++;ex.push([x,y,k])}if(Math.hypot(cx-x,cy-y)<.35)close++;}}}G.wa=0;return JSON.stringify({n,bad,close,ex:ex.slice(0,5)})}"""))
    # joystick / smery
    print(pg.evaluate("""()=>{const r={};for(const [k,n] of [['KeyW','hore'],['KeyS','dole'],['KeyA','vlavo'],['KeyD','vpravo']]){TR.x=0;TR.y=-.2;TR.yaw=Math.PI;G.sp=0;G.camY=0;G.cx=0;G.cy=-.2;keys[k]=1;for(let i=0;i<20;i++)tick(1/30);keys[k]=0;r[n]=[TR.x.toFixed(2),(TR.y+.2).toFixed(2)];for(let i=0;i<20;i++)tick(1/30)}return JSON.stringify(r)}"""))
