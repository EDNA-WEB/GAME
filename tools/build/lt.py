import sys,time,json
from playwright.sync_api import sync_playwright
mb=float(sys.argv[1]) if len(sys.argv)>1 else 0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':480,'height':270});pg.set_default_timeout(560000)
    t0=time.time();N=[]
    pg.on('console',lambda m:print('C',round(time.time()-t0,1),m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR' not in m.text else None);pg.on('pageerror',lambda e:print('E',str(e)[:400]))
    pg.on('response',lambda r:N.append((round(time.time()-t0,1),r.url.split('/')[-1],int(r.headers.get('content-length',0)))))
    pg.add_init_script("window.LT=[];new PerformanceObserver(l=>{for(const e of l.getEntries())LT.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({type:'longtask',buffered:true});")
    if mb:
        c=pg.context.new_cdp_session(pg);c.send('Network.enable');c.send('Network.emulateNetworkConditions',dict(offline=False,latency=40,downloadThroughput=mb*125000,uploadThroughput=mb*125000))
    hang={}
    def rt(r):
        n=r.request.url.split('/')[-1]
        if n not in hang:hang[n]=1;return
        r.continue_()
    if 'visi' in sys.argv:[pg.route('**/a/'+q,rt) for q in('voice.json','home.json','b1_skin.jpg')]
    pg.goto('http://localhost:8123/index.html');pg.wait_for_function("document.body.classList.contains('ready')");print('menu',round(time.time()-t0,1),'stiahnute MB',round(sum(n[2] for n in N)/1e6,1),len(N))
    last=''
    if 'klik' in sys.argv:pg.click('#mnew',force=True,no_wait_after=True);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ld1.png')
    if 'visi' in sys.argv:pass
    while time.time()-t0<540:
        s=pg.evaluate("[document.getElementById('mbar').style.width,!document.getElementById('ml_').hidden, document.getElementById('ldw').hidden?'':document.getElementById('ldp').textContent+' '+document.getElementById('lds').textContent]")
        if s[0]!=last:last=s[0];print(round(time.time()-t0,1),s,'MB',round(sum(n[2] for n in N)/1e6,1),len(N))
        if not s[1]:break
        time.sleep(.5)
    json.dump([n[1].split('?')[0] for n in N],open('/tmp/order.json','w'))
    pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/ld2.png');print('po',pg.evaluate("[document.body.dataset.st,document.getElementById('menu').hidden,document.getElementById('ldw').hidden]"))
    print('dlhe ulohy',sorted(pg.evaluate("LT"),key=lambda q:-q[1])[:14])
