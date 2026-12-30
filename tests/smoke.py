"""Rýchly test: hra sa načíta, dá sa chodiť, dostať do mesta a do každého interiéru, bez chýb.

python3 tests/smoke.py            všetko (niekoľko minút)
python3 tests/smoke.py home hos   len vybrané miesta
"""
import json as _j, os as _o
_v = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '../game/a/voice_x.json')))
_z = [k for k, q in _v.items() if len(q) < 2 or not q[1]]
assert not _z, f'{len(_z)} viet bez zvuku, spusti tools/build/edward_voice_x.py: {_z[:3]}'
import os
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PORT = '8129'
PLACES = ['chu', 'mus', 'hal', 'hos', 'cin', 'lib', 'gar']
want = sys.argv[1:] or ['home', 'town'] + PLACES
errors = []
HELPERS = """() => {
  window.D = t => { const o = R.render; R.render = () => {}; for (let i = 0; i < t * 30; i++) tick(1 / 30); R.render = o; };
  window.W8 = ms => new Promise(r => setTimeout(r, ms));
  window.A_ = async t => { for (let i = 0; i < t * 4; i++) { D(.25); await W8(3); } };
}"""
START = "() => { for (const k of ['mr_hal','mr_msb','mr_chb','mr_chc','mr_ign']) localStorage.removeItem(k); fresh(); dress(true); G.c1 = 13; G.c2 = 1; G.sq = 10; G.st = 'walk'; G.clk = 700; }"

srv = subprocess.Popen([sys.executable, '-m', 'http.server', PORT, '--bind', '127.0.0.1', '--directory', os.path.join(ROOT, 'game')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            urllib.request.urlopen(f'http://127.0.0.1:{PORT}/index.html')
            break
        except OSError:
            time.sleep(.2)
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        # Also exercise repeated menu returns without reloading the application.
        reuse = os.getenv('SMOKE_SESSION') == '1'
        pg = None
        for place in want:
            t0 = time.time()
            if pg is not None and reuse:
                pg.evaluate('() => { quitMenu(); menuOff(); G.sv = 0; }')
            else:
                pg = b.new_page(viewport={'width': 640, 'height': 360})
                pg.set_default_timeout(600000)
                pg.on('pageerror', lambda e: errors.append((e.stack or str(e))[:600]))
                pg.on('console', lambda m: errors.append(m.text[:400]) if m.type == 'error' else None)
                pg.goto(f'http://127.0.0.1:{PORT}/index.html?test=1')
                pg.wait_for_function("document.body.classList.contains('ready')")
                pg.evaluate('() => loadAll()')
                pg.evaluate(HELPERS)
            pg.evaluate(START)
            n = len(errors)
            if place == 'home':
                r = pg.evaluate("async () => { const z = []; for (const [x, y] of [[0, 0], [1.4, -4.6], [.6, -13.6], [3.3, -12.4], [3, -15.4]]) { TR.x = x; TR.y = y; await A_(.5); z.push(zoneOf(TR.x, TR.y)); } return z; }")
                ok = r == ['room', 'hall', 'liv', 'ves', 'kit']
            elif place == 'town':
                r = pg.evaluate("async () => { await townGo(); await A_(2); return [WT.on, G.st]; }")
                ok = r == [True, 'walk']
            else:
                r = pg.evaluate("async k => { await townGo(); await A_(1); G.euro = 60; await plGo(k); for (let i = 0; i < 900 && !FW.on; i++) await W8(200); await A_(2); return [FW.on, zoneOf(TR.x, TR.y)]; }", place)
                ok = bool(r[0])
            restored = pg.evaluate("""async place => {
                const select = n => {
                    const el = document.getElementById('mslot');
                    el.value = n;
                    el.dispatchEvent(new Event('change'));
                };
                G.sv = 1;
                G.euro = 73;
                const {x, y, yaw} = TR;
                window.dispatchEvent(new Event('pagehide'));
                if (!saved()?.pos) return 'pagehide';
                quitMenu();
                if (place === 'home') {
                    select(2);
                    if (saved()) return 'slot 2 leaked';
                    localStorage.mr_save_2 = JSON.stringify({day: 4, c1: 13, c2: 1, clk: 555, euro: 9});
                    await resume();
                    if (G.euro !== 9 || G.day !== 4) return 'legacy';
                    quitMenu();
                    select(3);
                    if (saved()) return 'slot 3 leaked';
                    select(1);
                }
                G.euro = 0;
                TR.x = 0;
                await resume();
                return [TR.x === x, TR.y === y, TR.yaw === yaw, G.euro === 73,
                        place === 'home' ? !WT.on : !!WT.on, ['home', 'town'].includes(place) || FW.pl === place];
            }""", place)
            if restored != [True] * 6:
                errors.append(f'{place}: restore failed {restored}')
            pg.evaluate('() => sim(null, .034)')
            if not ok:
                errors.append(f'{place}: unexpected result {r}')
            print('OK ' if ok and len(errors) == n else 'BAD', place, r, f'{time.time() - t0:.0f} s', flush=True)
            if not reuse:
                pg.close()
        b.close()
finally:
    srv.terminate()
for e in errors:
    print('ERROR', e)
print('SMOKE FAILED' if errors else 'SMOKE OK')
sys.exit(bool(errors))
