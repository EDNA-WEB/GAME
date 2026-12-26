"""Test ulice: premávka bez zrážok, pád po náraze auta, kopnutie do auta, šofér, polícia.   python3 tests/street.py"""
import os, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8130', '--bind', '127.0.0.1', '--directory', os.path.join(ROOT, 'game')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
bad = []
def check(n, ok, info=''):
    print('OK ' if ok else 'BAD', n, info, flush=True)
    ok or bad.append(n)
try:
    for _ in range(50):
        try: urllib.request.urlopen('http://127.0.0.1:8130/index.html'); break
        except OSError: time.sleep(.2)
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        g = b.new_page(viewport={'width': 640, 'height': 360}); g.set_default_timeout(600000)
        g.on('pageerror', lambda e: bad.append((e.stack or str(e))[:500]))
        g.goto('http://127.0.0.1:8130/index.html?test=1'); g.wait_for_function("document.body.classList.contains('ready')"); g.evaluate('() => loadAll()')
        g.evaluate("""() => { window.D = t => { const o = R.render; R.render = () => {}; for (let i = 0; i < t * 30; i++) tick(1 / 30); R.render = o; };
          window.W8 = ms => new Promise(r => setTimeout(r, ms)); window.A_ = async t => { for (let i = 0; i < t * 4; i++) { D(.25); await W8(2); } };
          window.PT = (x, y) => { wtFrame('twn', x, y); G.camY = TR.yaw + Math.PI; G.snap = true; };
          fresh(); dress(true); G.c1 = 13; G.c2 = 1; G.sq = 10; G.st = 'walk'; G.clk = 700; }""")
        r = g.evaluate("""async () => { await townGo(); await A_(2); PT(-60, -6.2); await wtNear(1); await A_(2); let ov = 0, v = 0, n = 0;
          for (let i = 0; i < 240; i++) { D(.5); G.clk = 700; const L = WT.car.filter(c => c.on); for (const c of L) { v += c.v; n++; for (const d of L) if (d !== c && hyp(d.x - c.x, d.y - c.y) < 2) ov++; } if (i % 20 == 0) await W8(1); }
          return [ov, v / n, WT.car.length]; }""")
        check('premávka', r[0] == 0 and r[1] > 4, r)
        r = g.evaluate("""async () => { let c; for (let i = 0; i < 60 && !(c = WT.car.find(c => c.on && !c.k && c.v > 5 && c.g.visible)); i++) await A_(.5);
          PT(c.x + Math.cos(c.yaw) * 3, c.y + Math.sin(c.yaw) * 3); D(.5); const f = G.ac && G.ac.clip; for (let i = 0; i < 40 && DR2.s !== 'ask'; i++) D(.5); const s = DR2.s; document.querySelector('#askb button').click(); await A_(16); return [f, s, DR2.on, G.st]; }""")
        check('náraz auta', r == ['f_fall', 'ask', 0, 'walk'], r)
        r = g.evaluate("""async () => { const u = uP(), c = WT.J.cars.slice().sort((a, b) => hyp(a[0] - 54, a[1] + 20) - hyp(b[0] - 54, b[1] + 20))[0]; PT(c[0] - Math.sin(c[2]) * 1.5, c[1] + Math.cos(c[2]) * 1.5); G.euro = 0; await A_(1);
          const f = !!kickFind(); kickCar(); for (let i = 0; i < 60 && DR2.s !== 'ask'; i++) D(.5); [...document.querySelectorAll('#askb button')].at(-1).click(); D(6); PT(54, -20);
          for (let i = 0; i < 900 && !PLC.q; i++) { D(.2); if (i % 10 == 0) await W8(1); } const q = PLC.q; if (q) document.querySelector('#askb button').click(); await W8(300); await A_(4); return [f, q, PLC.on, G.st]; }""")
        check('kopnutie a polícia', r == [True, 1, 0, 'walk'], r)
        b.close()
finally:
    srv.terminate()
print('STREET FAILED' if bad else 'STREET OK', *bad)
sys.exit(bool(bad))
