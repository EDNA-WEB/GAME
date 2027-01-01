"""Automatický hráč prejde hru bez skákania medzi misiami a zapíše, kde sa zasekol.

python3 tests/play.py new 5400 /tmp/bot          od novej hry, najviac 5400 s skutočného času
python3 tests/play.py c9a 1800 /tmp/bot c10a     od misie z testovacieho menu po inú misiu
"""
import json, os, sys, time
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
start, lim, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
STUCK = float(os.getenv('STUCK', '150'))
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 360}); pg.set_default_timeout(600000)
    pg.on('pageerror', lambda e: print('!! CHYBA', (e.stack or str(e))[:500], flush=True))
    pg.on('console', lambda m: print('!! KONZOLA', m.text[:300], flush=True) if m.type == 'error' else None)
    pg.goto(os.getenv('URL', 'http://localhost:8124') + '/index.html?test=1'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.evaluate('()=>loadAll()')
    pg.evaluate("()=>{window.R0=R.render;R.render=()=>{};window.requestAnimationFrame=()=>0}")
    pg.evaluate(open(os.path.join(H, 'play.js')).read())
    pg.evaluate('g=>{BOT.god=g}', int(os.getenv('GOD', '1')))
    if start == 'new': pg.evaluate("()=>{XE('startNew')()}")
    else: pg.evaluate("i=>{XE('admGo')(i)}", start)
    pg.wait_for_timeout(3000)
    t0 = time.time(); n = 0; nl = 0; ns = 0
    def shot(tag):
        global n
        try:
            pg.evaluate("()=>{const t=XE('tick');R.render=R0;t(1/120);R.render=()=>{}}"); pg.screenshot(path=f'{out}/{n:03d}_{tag}.jpg', type='jpeg', quality=70, timeout=60000)
        except Exception as e: print('foto', str(e)[:100])
        n += 1
    while time.time() - t0 < lim:
        r = pg.evaluate("([a,b])=>BOT.go(a,b)", [15000, STUCK])
        L = pg.evaluate("()=>BOT.log"); [print(l[:420], flush=True) for l in L[nl:]]; nl = len(L)
        if r == 'NOVE' and os.getenv('FOTO', '1') == '1': shot('krok')
        if r == 'STOJI':
            s = pg.evaluate("()=>[BOT.state(),BOT.mark(),BOT.acts().slice(0,12)]"); print('## ZASEKNUTE', json.dumps(s, ensure_ascii=False)[:1500], flush=True); shot('ZASEK'); ns += 1; break
    print('KONIEC', round(time.time() - t0), 's', json.dumps(pg.evaluate("()=>BOT.state()"), ensure_ascii=False), 'zasek', ns, flush=True)
    b.close()
