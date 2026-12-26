import subprocess,json,base64,os
os.chdir('/home/claude/g')
subprocess.run(['nm/node_modules/.bin/esbuild','web/game.js','--bundle','--minify-syntax','--format=esm','--outfile=/tmp/b.js','--log-level=warning'],check=True)
A={}
for f in sorted(os.listdir('web/a')):
    p='web/a/'+f;A[f]=json.load(open(p))[0] if f.endswith('.json') else ('data:font/woff2;base64,' if f.endswith('woff2') else 'data:image/'+('jpeg' if f.endswith('jpg') else 'png')+';base64,')+base64.b64encode(open(p,'rb').read()).decode()
h=open('web/index.html').read();c=open('/tmp/b.js').read().replace('</script','<\\/script');k="<script type=\"module\">import('./game.js').catch(e=>FAIL(e&&e.message))</script>";assert k in h
h=h.replace(k,"<script>window.ASSETS="+json.dumps(A)+"</script>\n<script type=\"module\">\n"+c+"\n</script>")
open('Maly-raketar.html','w').write(h);print(len(h)/1e6)
