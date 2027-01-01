import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import math,shutil
from PIL import Image
D0=anim.D0
def bb_crawl(t):
    p=dict(D0);w=2*math.pi*t/1.1;s=math.sin(w);c=math.cos(w)
    p['hp']=(.018*s,.10,.345+.008*abs(c));p['hr']=(66,3*s,5*s);p['sp']=(8,0,-6*s);p['nk']=(-58,0,6*s);p['look']=(0,-10)
    p['lm']=p['rm']=0.;p['lo']=p['ro']=1.;L=max(0,c);Q=max(0,-c)
    p['lw']=(.135,-.33-.075*s,.050+.06*L);p['rw']=(-.135,-.33+.075*s,.050+.06*Q)
    p['lfd']=(-.15,-1,-.1);p['rfd']=(.15,-1,-.1);p['lpd']=(0,0,-1);p['rpd']=(0,0,-1);p['lf']=p['rf']=.12;p['lep']=(.9,.5,.2);p['rep']=(-.9,.5,.2)
    p['la']=(.085,.40+.06*s,.060);p['ra']=(-.085,.40-.06*s,.060);p['lfy']=(4,70);p['rfy']=(-4,70);p['kp']=(0,-.35,-1);p['ks']=.1;p['blink']=.05;p['smile']=.3;return p
bb_crawl.end=1.1
def bb_sit(t):
    p=dict(D0);w=2*math.pi*t/4;p['hp']=(0,.05,.125);p['hr']=(-6,0,0);p['sp']=(10+2*math.sin(w),2*math.sin(w),4*math.sin(w));p['nk']=(-4,4*math.sin(w),14*math.sin(w));p['la']=(.16,-.42,.07);p['ra']=(-.16,-.42,.07);p['lfy']=(22,-50);p['rfy']=(-22,-50);p['kp']=(0,-.3,1);p['ks']=.5
    p['lc']=(.16,-.22,.82+.02*math.sin(2*w));p['rc']=(-.16,-.22,.82-.02*math.sin(2*w));p['lf']=p['rf']=.4;p['smile']=.35;p['brow']=.3;p['blink']=max(.05,1-abs(t-2)/.1);return p
bb_sit.end=4.
def bb_held(t): # na rukách: sedí na predlaktí, drží sa
    p=bb_sit(t);p['hp']=(0,.05,.60);p['la']=(.13,-.22,.25);p['ra']=(-.13,-.22,.25);p['kp']=(0,-1,.4);p['hr']=(0,0,0);p['sp']=(4,0,3*math.sin(2*math.pi*t/4));p['lc']=(.16,-.26,.98);p['rc']=(-.14,-.26,.94);p['brow']=.7;p['smile']=.1;return p
bb_held.end=4.
def bb_rail(t): # lezie cez ohrádku
    p=dict(D0);w=2*math.pi*t/1.6;s=math.sin(w);p['hp']=(.01*s,.02,.66);p['sp']=(18,4*s,0);p['nk']=(-10,0,4*s);p['lm']=p['rm']=0.;p['lw']=(.14,-.26,.93);p['rw']=(-.14,-.26,.93);p['lo']=p['ro']=1.;p['lfd']=p['rfd']=(0,-1,-.3);p['lpd']=p['rpd']=(0,0,-1);p['lf']=p['rf']=.7
    p['la']=(.09,-.06,.06+.10*max(0,s));p['ra']=(-.09,-.06,.06+.16*max(0,-s));p['smile']=.5;return p
bb_rail.end=1.6
BC=dict(bb_crawl=bb_crawl,bb_sit=bb_sit,bb_held=bb_held,bb_rail=bb_rail);anim.CL.update(BC)
start();hd['ch']={};w='bb';rig(w);w0=w;clips(list(BC));hd['ch'][w]=[[b,B.index(R[b][3]) if R[b][3] else -1,[round(x,5) for x in R[b][0]]] for b in B];chm(m=w)
write('old/bb.bin');pack('bb');D='/home/claude/repo/game/a/';shutil.copy('web/a/bb.json',D+'bb.json')
P=lambda a,b,m,q:Image.open(a).resize((m,m),Image.LANCZOS).save(D+b,quality=q)
P('bb_skin.jpg','bb_skin.jpg',1024,85);P('bb_skin_n.jpg','bb_skin_n.jpg',512,80);P('bb_shirt.jpg','bb_shirt.jpg',1024,85);P('bb_shirt_n.jpg','bb_shirt_n.jpg',512,80);P('bb_pants.jpg','bb_pants.jpg',512,84);P('bb_pants_n.jpg','bb_pants_n.jpg',512,80)
print('BIN',os.path.getsize('old/bb.bin'))
