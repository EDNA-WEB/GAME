# balík polc: nové pohyby (mimo CL, aby neprepísali staré klipy pri iných exportoch)
import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L13:
    anim.CL.update(anim.L13[w]);rig(w);clips(list(anim.L13[w]));print(w,'ok')
pass
write('old/polc.bin');pack('polc')
