import json,subprocess,gzip,base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':320,'height':180});pg.set_default_timeout(600000)
    pg.goto('http://localhost:8123/index.html?test=1&nolod=1');pg.wait_for_function("document.body.classList.contains('ready')")
    r=pg.evaluate("""async()=>{await loadBus();await loadGang();const o={};const e=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};scene.traverse(q=>{if(!q.isSkinnedMesh||!q.geometry.index)return;const g=q.geometry,k=g.attributes.position.count+'_'+g.index.count;if(o[k])return;const n=Object.keys(M).find(z=>M[z]===q)||'';o[k]={n,p:e(new Float32Array(g.attributes.position.array)),nr:e(new Float32Array(g.attributes.normal.array)),uv:e(new Float32Array(g.attributes.uv.array)),i:e(new Uint32Array(g.index.array)),g:g.groups.map(x=>[x.start,x.count,x.materialIndex]),at:!![].concat(q.material)[0].alphaTest,c:q.geometry.attributes.position.count}});return JSON.stringify(o)}""")
open('/tmp/lodin.json','w').write(r)
