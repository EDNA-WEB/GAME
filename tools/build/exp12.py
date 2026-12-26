# balík mv: nové pohyby (mimo CL, aby neprepísali staré klipy pri iných exportoch)
import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L12:
    anim.CL.update(anim.L12[w]);rig(w);clips(list(anim.L12[w]));print(w,'ok')
hd['nsp']={k:round(v,3) for k,v in anim.NSP.items()}
write('old/mv.bin');pack('mv')
