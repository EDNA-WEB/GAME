"""Odfotí karty pre Test misií (tools/build/adm/*.jpg, spolu v game/a/adm.jpg 8x10) a zároveň overí, že sa každá misia načíta. Server hry na porte 8124.
python3 tools/build/adm_foto.py [id ...]"""
import sys, time, base64, subprocess, os
from playwright.sync_api import sync_playwright
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'adm/')
# id: (sekundy chôdze pred fotkou, záber filmu, čas v zábere); JS = čo treba ešte spustiť; LK = kamera
SH = {'c6a': (0, 4, .3), 'c6b': (1.5,), 'c6c': (0, 2, .5), 'c6d': (.5,), 'c6e': (.3,), 'c6f': (0, 2, .3), 'c6g': (0, 1, .5), 'c6h': (0, 3, .4), 'c6i': (0, 2, .3), 'c5a': (0, 5, .5), 'c5b': (4,), 'c5c': (0, 5, .6), 'c5d': (0, 2, .5), 'c5e': (.5,), 'c5f': (3,), 'c5g': (.5,), 'c5h': (0, 5, .4), 'c5i': (.5,), 'c5j': (1,), 'c4a': (0, 3, .75), 'c4h': (0, 1, .6), 'c4i': (0, 0, .5), 'c4j': (0, 6, .5), 'c4d': (2,), 'c4b': (1,), 'c4f': (2.2,), 'c4g': (1,), 'wake': (3.6,), 'pot': (0, 5, .6), 'nanny': (0, 2, .6), 'ravine': (0, 9, .6), 'grade': (0, 4, .8), 'ball': (6,), 'frank': (0, 7, .5), 'office': (1, 2, .5), 'letter': (.6, 1, .5), 'first': (0, 0, .6), 'grey': (1,), 'call': (0, 2, .4), 'sell': (0, 1, .5)}
JS = {'c6b': "await QT(()=>G.st==='cem',20);await QT(()=>0,1)", 'c6e': "document.getElementById('c6x')?.remove()", 'c5b': "await QT(()=>G.st==='cem',20);await QT(()=>0,1.2)", 'c5f': "await QT(()=>G.st==='cem',20);await QT(()=>0,.5)", 'c5j': "c5Storm(1);c5Wear(1);await QT(()=>0,1)", 'c4c': "c4Listen();await QT(()=>0,.6);await W8(50);await QT(()=>0,.6);await W8(50);await QT(()=>0,1.2)", 'c4g': "C4.rm=1;TR.x=-11000+8.15;TR.y=12.4;await QT(()=>0,.5)", 'math': "await QT(()=>SH.L,20);await QT(()=>0,1.5)", 'first': "await QT(()=>G.st==='film',20)", 'call': "c2Lock();await QT(()=>G.st==='film',20)", 'sell': "c2Sell()", 'frank': "c2Cry()", 'cata': "for(let i=0;i<60&&G.st!=='bsv';i++){await QT(()=>G.st==='bsv',.3);await W8(60)}await QT(()=>0,1.2)", 'bus': "G.clk=470;await QT(()=>BU.st==='wait',60);await QT(()=>0,1)", 'camp': "await W8(1500);await QT(()=>0,2)", 'crane': "for(let i=0;i<60&&!SCR.Y;i++){await QT(()=>0,.2);await W8(200)}await QT(()=>0,2)"}
LK = {'c6d': "[[1.0,.5,1.35],[1.85,-.05,.95],50]", 'c5e': "[[-3245.4,-28.6,1.5],[-3247.5,-26.8,1.0],52]", 'c5g': "[[-16001.7,4.15,1.8],[-16004.0,1.2,.8],62]", 'c5i': "[[-3244.6,-9.6,1.9],[-3249.5,-3.6,.8],46]", 'c5j': "[[-3245.8,-.6,1.4],[-3249.8,-2.6,.8],44]", 'c4g': "[[-10993.1,11.0,2.0],[-10991,13.5,.95],62]", 'c4e': "[[-3246.2,-28,2.35],[-3247.4,-22,1.75],54]", 'c4b': "[[KX-.55,.55,1.5],[KX-1.45,-.8,1.1],62]", 'wallet': "[[-.95,-6.0,1.5],[.45,-7.55,.7],52]", 'sim': "[[12.0,4.6,-1.15],[10.7,6.9,-1.75],50]", 'search': "[[9.2,-12.4,-1.2],[11.6,-16.6,-2.0],56]", 'bag': "(p=>[[p.x-1.45,p.y+.75,p.z+.95],[p.x-.05,p.y-.4,p.z+.2],52])(BS.o.gpH.position)", 'bus': "[[8.9,-8.6,-1.0],[11.9,-15.4,-1.3],58]", 'square': "[[-3113,-33,3.2],[-3103.5,-48,7.5],62]", 'crane': "[[TR.x-14,TR.y+4,5.5],[TR.x+10,TR.y-24,4],62]", 'lunch': "[[SX+32.2,-7.6,2.5],[SX+41,1.5,.8],62]", 'pick': "[[SX-16.4,.9,1.55],[SX-18.2,-1.8,1.25],48]", 'road': "[[8.7,-13.2,-.6],[10.2,-30,-2],58]", 'clock': "[[-97.6,-8.4,1.7],[-100.6,-1.5,1.5],58]", 'black': "[[KX-.55,.55,1.5],[KX-1.45,-.8,1.1],62]", 'town': "[[TR.x-2.2,TR.y+4,.4],[TR.x+.5,TR.y-20,-1.6],60]"}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 800, 'height': 450}); pg.set_default_timeout(400000); er = []
    pg.on('pageerror', lambda e: er.append((e.stack or str(e))[:400])); pg.on('console', lambda m: m.type == 'warning' and 'test misie' in m.text and er.append(m.text[:300]))
    pg.goto('http://localhost:8124/index.html?test=1'); pg.wait_for_function("document.body.classList.contains('ready')"); E = pg.evaluate; E('loadAll()')
    pg.add_style_tag(content='#hud,#skip,#skip2,#skb,#skh,.skip,#fb,#mt,#adm,#ldw,#fade,#say,#bsc,#bsp{opacity:0!important}')
    E("""()=>{window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.QT=async(f,T)=>{const o=R.render;R.render=()=>{};for(let i=0;i<T*30&&!f();i++){tick(1/30);if(i%20==0)await W8(2)}R.render=o;return !!f()}}""")
    ids = sys.argv[1:] or E("ADML.flatMap(s=>s.slice(1).map(q=>q[0]))"); bad = 0
    for i in ids:
        n = len(er); t0 = time.time(); s = SH.get(i, (1.5,)); r = None
        try:
            E("async id=>{const o=R.render;let d=0;admGo(id).finally(()=>d=1);for(let k=0;k<1500&&!d;k++){R.render=()=>{};tick(1/30);R.render=o;await W8(20);if(FM_.S&&G.st==='film'&&k>20)break}}", i)
            E("t=>QT(()=>0,t)", s[0])
            if i in JS: E('async()=>{'+JS[i]+'}')
            if len(s) > 1:
                E("async([i,k])=>{await QT(()=>G.st==='film'&&FM_.S,40);while(FM_.S&&FM_.i<i){FM_.t0=G.t-(FM_.S[Math.max(0,FM_.i)]||{d:0}).d-.001;await QT(()=>0,.034)}if(FM_.S)await QT(()=>!FM_.S||G.t-FM_.t0>=FM_.S[FM_.i].d*k,30)}", [s[1], s[2]])
            r = E("()=>{for(let i=0;i<3;i++)sim(null,.0001);return [G.st,zoneOf(TR.x,TR.y),Math.round(TR.x),Math.round(TR.y),document.getElementById('fade').classList.contains('on')?'TMA':'',document.getElementById('goal').textContent.slice(0,60),'']}")
            r.pop(); i in LK and E('()=>{look(...'+LK[i]+')}'); pg.wait_for_timeout(120); pg.screenshot(path='/tmp/adm.jpg', type='jpeg', quality=93); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/adm.jpg', '-vf', 'scale=480:270:force_original_aspect_ratio=increase,crop=480:270', '-q:v', '5', OUT + i + '.jpg'], check=True)
        except Exception as e: er.append(i + ': ' + str(e)[:300])
        ok = len(er) == n; bad += not ok; print('OK ' if ok else 'ZLE', i, r, round(time.time() - t0), *er[n:], flush=True)
    al = E("ADML.flatMap(s=>s.slice(1).map(q=>q[0]))"); subprocess.run(['montage', *[OUT + i + '.jpg' for i in al], '-tile', '8x10', '-geometry', '480x270+0+0', '-background', '#262a33', '-quality', '84', OUT + '../../../game/a/adm.jpg'], check=True)
    r = E("()=>{quitMenu();return [ADM.on,G.st,Object.keys(localStorage).filter(k=>/save|continue|hal|roam|c3/.test(k))]}"); print('po skončení', r); bad += r[0] != 0 or bool(r[2])
print('ADM', 'OK' if not bad else 'ZLE'); sys.exit(bool(bad))
