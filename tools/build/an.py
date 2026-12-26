# kontaktný hárok klipov: an.py out.png kto:klip:pohľad(s|f|q|t=tvár) ...
import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
out=sys.argv[1];L=sys.argv[2:];N=8
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':300,'height':420});pg.set_default_timeout(400000);pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:600]));pg.on('console',lambda m:m.type in('error','warning') and 'GL' not in m.text and print('C',m.text[:300]))
    pg.goto('http://localhost:8123/index.html?test=1');pg.wait_for_function("document.body.classList.contains('ready')")
    pg.evaluate("loadAll().then(()=>window.LH=1,e=>{window.LH=1;console.error(e.stack)})");pg.wait_for_function("window.LH")
    pg.evaluate("""()=>{fresh();dress(true);G.st='walk';G.clk=700;TR.x=8;TR.y=6;TR.yaw=0;sim(null,.2);Object.assign(G,{c1:13,c2:1});G.clk=700;TR.x=8;TR.y=6;TR.yaw=0;sim(null,1);const cam=cam_,oR=R.render.bind(R);let JOB=null;R.render=(a,b)=>{if(JOB&&b===cam)JOB();oR(a,b)};
      window.AN=(w,c,u,v,X,mv)=>{const C=w==='char'?BOY:GN.m[+w[1]-1].C,x=8,y=6;JOB=()=>{for(const g of GN.m)g.C.g.visible=false;BOY.g.visible=false;C.g.visible=true;
        const P1_=GN.m[0].q,e=clips[c].end,yw=Math.PI*.1;sample(c,u*e,P1_,{x:0,y:0,yaw:0});C.fx=null;applyPose(P1_,C);for(const o of C.faces)for(let i=0;i<10;i++)if(X&&o.morphTargetInfluences.length>i)o.morphTargetInfluences[i]=X[i];if(X)C.bones[10].quaternion.setFromAxisAngle(new THREE_.Vector3(1,0,0),X[2]*.297);
        const s=mv?(u-.5)*e*(NSP[c]||0):0;C.g.position.set(x+Math.sin(yw)*s,y-Math.cos(yw)*s,floorZ(x,y));C.g.rotation.z=yw;C.g.updateMatrixWorld(true);const K=C.g.scale.z,z=floorZ(x,y),h=v==='t'?1.22*K:.68*K,d=v==='t'?.62:2.5,a=yw+({s:Math.PI/2,f:0,q:.7,t:.35}[v]||0);
        cam.fov=v==='t'?28:40;cam.aspect=300/420;cam.updateProjectionMatrix();if(v==='t'){const q=new THREE_.Vector3();C.bones[9].getWorldPosition(q);window.hq=q}const cx=v==='t'?hq.x:x,cy=v==='t'?-hq.z:y,cz=v==='t'?hq.y+.05*K:z+h;cam.position.set(cx+Math.sin(a)*d,cz+(v==='t'?0:.3),-(cy-Math.cos(a)*d));cam.lookAt(cx,cz,-cy);cam.updateMatrixWorld()};sim(null,.001);JOB=null}}""")
    pg.add_style_tag(content='body *:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}#map,#mm{display:none!important}')
    def shot(a):
        pg.evaluate('a=>AN(...a)',a);return Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    ims=[]
    for q in L:
        w,c,v=q.split(':')[:3];r=[]
        if c=='X':
            for X in([0]*10,[0,0,.8]+[0]*7,[0,0,.35,0,0,1,0,0,0,0],[0,0,.3,0,0,0,1,0,0,0],[0,0,0,0,0,0,0,1,1,0],[0,0,0,0,0,0,0,0,0,1],[0,0,.4,0,.6,0,.5,0,0,0],[.3,0,0,0,.4,0,0,.6,0,0]):r.append(shot([w,'idle' if w=='char' else w+'_idle',0,'t',X]))
        else:
            for i in range(N):r.append(shot([w,c,i/N,v,None,1]))
        row=Image.new('RGB',(300*N,420))
        for i,d in enumerate(r):row.paste(d,(i*300,0))
        ImageDraw.Draw(row).text((6,6),q,fill='yellow');ims.append(row)
    o=Image.new('RGB',(300*N,420*len(ims)))
    for i,m in enumerate(ims):o.paste(m,(0,420*i))
    o.resize((o.width*2//3,o.height*2//3),Image.LANCZOS).save(out)
