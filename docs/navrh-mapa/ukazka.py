import sys;sys.path.insert(0,'/tmp/bs')
from lib import X
import json
D='/home/claude/repo/docs/navrh-mapa/'
x=X(1600,900,css=False);x.pg.route('**/__mapa/*',lambda r:r.fulfill(path=D+r.request.url.split('/')[-1]))
x.pg.add_style_tag(content='#adm,.skip,#skh,#skb,#skip,#skip2{opacity:0!important}#stick,#jmp,#run,#jb,#rb,.tbtn{opacity:0!important}')
x.E("()=>{townGo()}")
for i in range(400):
    x.pg.wait_for_timeout(200);x.pg.evaluate("()=>{XE('tick')(1/30)}")
    if x.E("()=>WT.on&&G.st==='walk'&&!!WT.map.width"):break
x.qt(3);x.E("()=>{wtFrame('twn',-262,-62);TR.yaw=2.2;G.camY=2.2+PI}");x.pg.wait_for_timeout(500);x.qt(3)
s=x.E("()=>JSON.stringify([typeof wtNear,G.st,TR.x])");print(s)
x.pg.evaluate("s=>{XE(s)}",open(D+'mapa.js').read())
x.E("()=>{window.MAPA.im('dark');window.MAPA.im('light')}");x.pg.wait_for_timeout(1500)
print(x.E("()=>JSON.stringify(window.MAPA.PTS.filter(p=>!MAPA.IC[p.i]).map(p=>p.n))+window.MAPA.PTS.length+' WMK '+WMK.length+' chyba '+WMK.filter(q=>!window.MAPA.PTS.some(p=>p.n===q[1])).map(q=>q[1])"))

S=lambda n:x.pg.screenshot(path=f'/tmp/bs/m_{n}.png')
def w(t=900):x.pg.wait_for_timeout(t)
x.E("()=>{sim(null,.0001);draw()}");w(300);print(x.E("()=>[...document.querySelectorAll('button,div')].filter(e=>/^(Jump|Run)$/.test(e.textContent)).map(e=>e.id+'.'+e.className)"));x.E("()=>{for(const e of document.querySelectorAll('button,div'))if(/^(Jump|Run)$/.test(e.textContent))e.style.opacity=0}");S('old')
x.E("()=>{WMK.length;const p=MAPA.PTS.find(p=>p.n==='Hospital');WT.wp=[p.x,p.y,p.n];WT.rt=wtRoute(wtP(),WT.wp);const c=document.getElementById('mapc');MAPA.mini(c.getContext('2d'),c.width,c.height)}");w(300);S('mini')
x.E("()=>{WT.wp=WT.rt=null;R.render=()=>{};MAPA.M.goal={x:8,y:-236,n:'Ride to the church. Use the back door.'};MAPA.open(1);MAPA.M.tz=.1;MAPA.lim()}");w(4000);S('0')
p=x.E("()=>MAPA.PTS.find(p=>p.n==='Hospital').s");x.pg.mouse.click(p[0],p[1])
x.E("()=>{MAPA.M.tz=1.45;MAPA.M.tx=-60;MAPA.M.ty=-60;MAPA.lim()}");w(4000);S('2')
for i in range(3):x.pg.mouse.move(420,300);x.pg.mouse.wheel(0,-100);w(400)
w(2500);S('3')
x.pg.mouse.click(560,520);w(3000);S('mk');print(x.E("()=>WT.wp"));x.pg.mouse.click(560,520,button='right');w(300);print(x.E("()=>[WT.wp,MAPA.M.sel]"))
x.pg.keyboard.press('KeyC');w(1500);x.E("()=>MAPA.route(MAPA.PTS.find(p=>p.n==='School'))");x.E("()=>{MAPA.M.th='light';MAPA.M.tz=1.45;MAPA.M.tx=-60;MAPA.M.ty=-60;MAPA.lim()}");w(4000);S('5')
x.pg.keyboard.press('KeyM');w(300);print('zavrete',x.E("()=>[document.getElementById('gm').hidden,PCM.pau]"))
x.b.close();x.p.stop()
