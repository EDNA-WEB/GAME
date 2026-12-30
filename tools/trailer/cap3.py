# natáčanie: python3 cap.py zoznam.json [test]   polozka: {n:meno, id:misia|intro, pre:js, i:zaber, t0:cas v zabere, d:dlzka, look:[cam,ciel,fov] alebo js, spd:1}
import sys,time,base64,json,os,subprocess
from playwright.sync_api import sync_playwright
W,H=1600,900;OUT='/home/claude/tr/s/';os.makedirs(OUT,exist_ok=True)
L=json.load(open(sys.argv[1]));TEST=len(sys.argv)>2
CSS='#hud,#skip,#skip2,#skb,#skh,.skip,#fb,#mt,#adm,#ldw,#fade,#say,#bsc,#bsp,#ask,#act,#pad,#stick{opacity:0!important}'
def boot(p):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':W,'height':H});pg.set_default_timeout(400000)
    pg.on('pageerror',lambda e:print('E',(e.stack or str(e))[:300],flush=True));pg.on('console',lambda m:m.type=='warning' and 'test misie' in m.text and print(m.text[:300]))
    pg.goto('http://localhost:8124/index.html?test=1&rt=1');pg.wait_for_function("document.body.classList.contains('ready')");pg.evaluate("loadAll()")
    pg.evaluate("""()=>{const E=q=>XE(q);document.querySelector('#pq [data-q=vysoka]').click();window.W8=ms=>new Promise(r=>setTimeout(r,ms));
      window.QT=async(f,T)=>{const o=R.render;R.render=()=>{};for(let i=0;i<T*30&&!f();i++){tick(1/30);if(i%20==0)await W8(2)}R.render=o;return !!f()};
      window.ST=()=>G.st==='intro'?[E('IN.i'),G.t-E('IN.t0')]:FM_.S?[FM_.i,G.t-FM_.t0]:[-9,0]}""")
    pg.add_style_tag(content=CSS);return b,pg
with sync_playwright() as p:
    b=None;prev=None
    for q in L:
        f=OUT+q['n']+'.mp4'
        if not TEST and (os.path.exists(f) or os.path.exists(f+'.tmp.mp4')):continue
        if not b or q['id']!=prev or q.get('new'):
            if b:b.close()
            b,pg=boot(p);prev=q['id'];t0=time.time();E=pg.evaluate
            if q['id']=='intro':E("()=>{const r=R.render;fresh();XE('startIntro')()}")
            elif q['id']!='-':
                E("async id=>{let d=0;admGo(id).finally(()=>d=1);const o=R.render;for(let k=0;k<2500&&!d;k++){R.render=()=>{};tick(1/30);R.render=o;await W8(20);if(FM_.S&&G.st==='film'&&k>20)break}}",q['id'])
        try:
            if q.get('pre'):E('async()=>{'+q['pre']+'}')
            if 'i' in q:
                E("""async([i,t,ns])=>{for(let k=0;k<4000;k++){const s=ST();if(s[0]>i||s[0]===i&&s[1]>=t-.02)break;if(!ns&&s[0]<i&&G.st!=='intro'&&FM_.S&&s[0]>=0)FM_.t0=G.t-FM_.S[s[0]].d-.001;await QT(()=>0,.034)}}""",[q['i'],q.get('t0',0),q.get('ns',0)])
            st=E("()=>[G.st,...ST()]")
            n=max(1,int(round(q['d']*30)));print(q['n'],st,'snimok',n,flush=True)
            E("async()=>{for(let i=0;i<3;i++){sim(null,.0001);await W8(60)}}")
            ff=None if TEST else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',f+'.tmp.mp4'],stdin=subprocess.PIPE)
            t1=time.time()
            fr=[0] if TEST and TEST and n<20 else [0,n//2,n-1] if TEST else range(n)
            look=q.get('look');js="""async([look,step,u,shot])=>{const r=R.render;R.render=()=>{};for(let i=0;i<step;i++)tick(1/30);R.render=r;if(!shot)return;const U=u;sim(null,.0001);if(look)XE('u=>{look(...('+look+'))}')(U);const c=document.getElementById('c');const s=c.toDataURL('image/jpeg',.94);await W8(1);return s+'|'+document.getElementById('say').textContent}"""
            last=-1;SY=[]
            for k in fr:
                s=E(js,[look,(k-last),k/max(1,n-1),1]);last=k;s,sy=s.split('|',1);J=base64.b64decode(s.split(',')[1]);SY.append(sy)
                if TEST:open(f'/home/claude/tr/t_{q["n"]}_{list(fr).index(k)}.jpg','wb').write(J)
                else:ff.stdin.write(J)
            if ff:
                ff.stdin.close();assert ff.wait()==0;os.rename(f+'.tmp.mp4',f);json.dump(SY,open(f[:-4]+'.json','w'))
            print('  hotovo',round(time.time()-t1),'s',round((time.time()-t1)/len(fr),2),'s/snimka',flush=True)
        except Exception as e:print(q['n'],'CHYBA',str(e)[:300],flush=True)
    b and b.close()
