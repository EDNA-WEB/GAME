from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':854,'height':480});pg.set_default_timeout(200000);pg.on('pageerror',lambda e:print('E',str(e)[:300]));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text and print('C',m.text[:300]))
    pg.add_init_script("window.SR=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&this.buffer.duration>60)SR.push(['play',this.buffer.duration,this.loop,this.loopStart,this.loopEnd,Math.round(performance.now())]);return o.apply(this,a)};const q=AudioBufferSourceNode.prototype.stop;AudioBufferSourceNode.prototype.stop=function(...a){if(this.buffer&&this.buffer.duration>60)SR.push(['stop',Math.round(performance.now())]);return q.apply(this,a)}")
    pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('ready')");pg.mouse.click(700,200);pg.wait_for_timeout(5000);print('hudba v menu',pg.evaluate("SR"))
    pg.screenshot(path='/tmp/m1.png');pg.click('#mtown',force=True,no_wait_after=True);t=time.time();seen=[]
    while time.time()-t<150:
        s=pg.evaluate("[document.getElementById('ldw').hidden?'':document.getElementById('ldn').textContent+' '+document.getElementById('ldp').textContent+' '+document.getElementById('lds').textContent,document.getElementById('fade').classList.contains('on'),document.getElementById('menu').hidden]")
        if not seen or seen[-1]!=s:seen.append(s);print(round(time.time()-t,1),s)
        if s[2] and not s[1] and not s[0]:break
        time.sleep(.4)
    print(pg.evaluate("performance.getEntriesByType('resource').slice(-12).map(e=>[e.name.split('/').pop(),Math.round(e.startTime),Math.round(e.duration)])"));pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/m2.png');print(pg.evaluate("SR"))
