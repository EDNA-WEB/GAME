"""Prejde celú misiu so starou paňou od príchodu po odchod auta. Potrebuje server hry na porte 8124."""
from playwright.sync_api import sync_playwright
import sys,time
def start(p,w=960,h=540,q=''):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(900000)
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600],flush=True));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:300],flush=True))
    pg.goto('http://localhost:8124/index.html?test=1'+q);pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll()")
    pg.evaluate("window.D=t=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++)tick(1/30);R.render=o};window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.A_=async t=>{for(let i=0;i<t*4;i++){D(.25);await W8(2)}}")
    pg.evaluate("()=>{for(const k of ['mr_hal','mr_msb','mr_chb','mr_chc','mr_ign'])localStorage.removeItem(k);fresh();dress(true);G.c1=13;G.c2=1;G.sq=10;G.st='walk';G.clk=700}")
    return b,pg
GO="()=>{window.PT=(x,y,yaw)=>{wtFrame('twn',x,y);WT.lp=[x,y];if(yaw!==undefined)TR.yaw=yaw;G.camY=TR.yaw+Math.PI;G.snap=true}}"
CSS="document.head.insertAdjacentHTML('beforeend','<style>#hud>*:not(#ask):not(#plc):not(.tag):not(#say){display:none!important}</style>')"

def boot(p, w, h):
    b, pg = start(p, w, h)
    pg.evaluate("()=>{Object.assign(G,{c3:1,day:1,clk:1190})}")
    pg.evaluate("async()=>{await loadC1();await bsLoad()}")
    return b, pg
J="""window.W8=ms=>new Promise(r=>setTimeout(r,ms));window.SK_=async(t,f)=>{const o=R.render;R.render=()=>{};for(let i=0;i<t*30;i++){tick(1/30);if(i%15==0)await W8(3);if(f&&f())break}R.render=o;return f?f():1};
window.RUN=async(id,x,y)=>{if(x!==undefined){TR.x=x;TR.y=y;await SK_(.3)}const a=acts.find(q=>q.id===id);if(!a)return 'niet '+id;const z=zoneOf(TR.x,TR.y);if(!a.z.split(' ').includes(z)||!a.ok())return 'nedostupne '+id+' '+z+' '+a.ok();a.run();await SK_(12,()=>/^(walk|bsv)$/.test(G.st)&&!G.go&&G.t>.3);return id+' -> '+G.st+' bs'+G.bs+' '+zoneOf(TR.x,TR.y)};
window.FILM=async()=>{await SK_(190,()=>G.st!=='film');return G.st+' '+G.bs+' '+document.getElementById('goal').textContent}
window.PTH=(x,y)=>{const p=path(TR.x,TR.y,x,y);return p?p.length:'NEMA CESTU'}"""
with sync_playwright() as p:
    b,pg=boot(p,480,270);pg.evaluate(J);E=lambda q:print(q[:90],'=>',pg.evaluate(q),flush=True)
    E("async()=>{G.inv={};bsStart();await SK_(4,()=>G.st==='film');return FILM()}")
    E("async()=>{await SK_(3);return RUN('c1kd',.43,-12)}")
    E("async()=>RUN('bswait',KX_=-60.9,.3)");E("async()=>{await SK_(2);return [G.bs,G.clk,document.getElementById('goal').textContent]}")
    E("async()=>RUN('c1ko',-60.8,-.5)");E("PTH(-1.9,-13.5)")
    E("async()=>RUN('bskey',-1.95,-13.6)");E("JSON.stringify(G.inv)")
    E("PTH(4.0,-12.3)");E("async()=>RUN('d_front',3.9,-12.3)");E("PTH(10.2,-16.4)")
    E("async()=>RUN('bscar',10.3,-16.2)")
    E("async()=>{const o=[];for(const w of ['ash','cons','radio','back'])0;for(let i=0;i<30;i++){for(const p of BV.pts.slice(0,8)){if(BV.on&&!BV.lock&&(!p.ok||p.ok())&&!(p.text().includes('radio')&&bsF().radio)){bvUse(p);await SK_(1.2)}}}return JSON.stringify(bsF())+JSON.stringify(G.inv)+BV.on}")
    E("async()=>{bvUse(BV.pts[8]);await SK_(3,()=>G.st==='walk');return [G.st,G.bs,TR.x,TR.y,zoneOf(TR.x,TR.y),BOY.g.visible]}")
    E("PTH(11.75,-19.4)");E("async()=>RUN('bsboot',11.7,-19.4)")
    E("async()=>{for(let i=0;i<8&&BV.on;i++){for(const p of BV.pts)if(BV.on&&!BV.lock&&(!p.ok||p.ok())&&(bsF().crow||!p.text().includes('Close'))){bvUse(p);await SK_(1.6)}}return [G.st,G.bs,JSON.stringify(G.inv),document.getElementById('goal').textContent]}")
    E("PTH(4.8,-12.0)");E("PTH(6.4,-24.6)");E("DR.shed.locked")
    E("async()=>RUN('d_shed',6.5,-24.6)");E("PTH(6.3,-26.5)");E("async()=>RUN('bssaw',6.2,-26.7)");E("async()=>RUN('bspl',6.2,-26.7)")
    E("async()=>RUN('bsund',10.3,-16.4)")
    E("async()=>{for(let k=0;k<2;k++){await SK_(5,()=>!BV.lock);bvUse(BV.pts[k]);for(let i=0;i<900&&BV.saw;i++){BV.saw.dx=(i%40<20?1:-1)*.022;await SK_(1/30)}}return [G.bs,JSON.stringify(bsF()),BS.nz]}")
    E("async()=>{await SK_(6,()=>G.bs===8&&BV.pts.length===7);const r=[];for(const i of [6,0,3,4]){await SK_(3,()=>!BV.lock);r.push(BV.pts[i].ok());bvUse(BV.pts[i]);await SK_(1.5)}await SK_(8,()=>G.st==='walk');return [r,G.st,G.bs,JSON.stringify(bsF()),JSON.stringify(G.inv)]}")
    E("async()=>RUN('bshid',6.2,-26.4)");E("JSON.stringify([G.hid,G.inv])")
    E("async()=>{await SK_(1);TR.x=2.6;TR.y=-15.5;await SK_(.5);TR.x=.6;TR.y=-14;await SK_(3,()=>G.st==='film');return G.st}")
    E("FILM()");E("async()=>{await SK_(20);const a=[document.getElementById('bsc').textContent,C1.lockd];await SK_(60,()=>G.bs===12);return [a,G.bs]}")
    E("async()=>{await SK_(1.5);RUN('bspeep',-60.8,-.6);for(let i=0;i<300&&G.st!=='film';i++){await SK_(.1);await new Promise(r=>setTimeout(r,100))}return FILM()}")
    E("async()=>{await SK_(2);return [G.st,G.bs,G.clk,C1.lockd,BS.on,zoneOf(TR.x,TR.y),BS.g.visible,document.getElementById('goal').textContent]}")
    E("async()=>{const r=await RUN('c1ko',-60.8,-.5);await SK_(2);return [r,C1.N.gra.C.g.visible,MOM.g.visible]}")
