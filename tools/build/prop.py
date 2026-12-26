import subprocess,sys,json
hid="for(const i of ['hud','act','title','map','c1t'])document.getElementById(i)&&(document.getElementById(i).style.visibility='hidden');document.getElementById('say').style.display='none';G.c1=1;G.day=7;G.clk=440;"
V=["G.clk=440;S(13.2,-20.4,2.4,.02)","S(12.4,-13,.45,.02)","S(9.9,-21,3.0,.06)","G.camY=0;S(.8,-12.6,0,.0);G.camY=.5;D(1)","S(3.4,-14.5,.6,.12)","G.clk=1290;S(12.4,-13,.45,.02)"]
A="LOOK={look:[1.18,1.0,.42,.0],hi:[1.06,1,.91],lo:[.93,.98,1.07],vol:.004};UWET.value=0;"
B="LOOK={wet:1,look:[1.10,.74,.55,.0],hi:[1.0,1.0,.95],lo:[.84,.98,1.08],vol:.008};UWET.value=1;"
if sys.argv[1]=='now': # dnešná hra na najvyššej kvalite
    s=open('hd.py').read().replace("window.C1T&&","");open('/tmp/x.py','w').write(s);subprocess.run(['python3','/tmp/x.py','/tmp/p_now.png','!'+hid+"{const b=[...document.querySelectorAll('button')].find(b=>b.dataset.q==='vysoka'||/vysoka/.test(b.id+b.value));b&&b.click()};return (b=>b&&b.outerHTML)([...document.querySelectorAll('button')].find(b=>/vysoka/.test(b.outerHTML)))"]+V)
elif sys.argv[1]=='A':subprocess.run(['python3','hd2.py','/tmp/p_A.png','!'+hid+"SETQ('vysoka');newCars();"+A]+V)
else:subprocess.run(['python3','hd2.py','/tmp/p_B.png','!'+hid+"SETQ('vysoka');newCars();"+B]+V)
