# textúra nemocnice -> rt/hs_sgn.jpg (2048): smaltované tabule, plagáty, röntgen, EKG, hodiny, krabičky liekov
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
import random
AN='/home/claude/g/fnt/anton.ttf';fnt=lambda k:next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if k in f);SE,SA=fnt('DejaVuSerif-Bold'),fnt('DejaVuSans-Bold')
S=2;I=Image.new('RGB',(4096,4096),(150,146,132));D=ImageDraw.Draw(I)
CR=(232,226,204);GN=(34,66,54);RD=(150,42,32);BK=(34,32,30);YL=(226,180,86)
def t(cx,cy,s,k,col,fn=AN,an='mm'):D.text((cx*S,cy*S),s,font=ImageFont.truetype(fn,int(k*S)),fill=col,anchor=an)
def R_(a,b,c_,d,fill,o=None,w=2,r=0):D.rounded_rectangle((a*S,b*S,c_*S,d*S),r*S,fill=fill,outline=o,width=w*S)
def L_(ps,col,w=4):D.line([(p*S,q*S) for p,q in ps],fill=col,width=int(w*S),joint='curve')
def E_(cx,cy,a,b,col=None,o=None,w=3):D.ellipse(((cx-a)*S,(cy-b)*S,(cx+a)*S,(cy+b)*S),fill=col,outline=o,width=w*S)
def sg(x,y,w,h,s,k,bg=CR,fg=GN):
    R_(x,y,x+w,y+h,bg);R_(x+7,y+7,x+w-7,y+h-7,bg,fg,4,10);t(x+w/2,y+h/2+1,s,k,fg)
    for a,b in((16,16),(w-16,16),(16,h-16),(w-16,h-16)):E_(x+a,y+b,5,5,(120,92,46))
sg(0,0,760,150,'RECEPTION',96);sg(0,156,460,130,'WARD 3',82);sg(466,156,460,130,'EXAM ROOM',74);sg(0,292,460,130,'X-RAY',82,YL,BK);sg(466,292,460,130,'NO ENTRY',78,RD,CR)
# 1000.. : hodiny 260
R_(940,0,1200,260,CR);E_(1070,130,128,128,CR,BK,4)
for i in range(60):
    a=i*math.pi/30;r=104 if i%5==0 else 114;L_([(1070+r*math.sin(a),130-r*math.cos(a)),(1070+120*math.sin(a),130-120*math.cos(a))],BK,5 if i%5==0 else 2)
for i,n in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')):a=i*math.pi/6;t(1070+86*math.sin(a),130-86*math.cos(a),n,20,BK,SE)
L_([(1070,130),(1070-44*math.sin(1.2),130-44*math.cos(1.2))],BK,9);L_([(1070,130),(1070+78*math.sin(2.1),130-78*math.cos(2.1))],BK,5);E_(1070,130,9,9,RD)
# EKG a röntgen zo starej tabule
old=Image.open('rt/i4sg.jpg');at=json.load(open('i4sg.json')) if 'json' in globals() else None
if at is None:
    import json as _j;at=_j.load(open('i4sg.json'))
def cp(k,x,y,w,h):u=at[k];q=old.crop((int(u[0]*2048),int((1-u[3])*2048),int(u[2]*2048),int((1-u[1])*2048))).resize((w*S,h*S),Image.LANCZOS);I.paste(q,(x*S,y*S))
cp('xr1',1220,0,240,320);cp('xr2',1466,0,240,320);cp('xr3',1712,0,240,320);cp('ecg',940,270,270,200)
# plagáty 330 x 470, y=480
def post(i,bg,ln):x=i*338;R_(x,480,x+332,952,bg);R_(x+11,491,x+321,941,bg,ln,3);return x
x=post(0,(64,104,100),CR);t(x+166,566,'WASH',104,CR);t(x+166,650,'YOUR HANDS',56,YL)
for a,b,r in((110,760,46),(220,800,58),(170,720,28),(250,700,22),(90,850,24)):E_(x+a,b,r,r,None,CR,5)
t(x+166,912,'yes, you',26,CR,SE)
x=post(1,CR,RD);t(x+166,560,'FEELING BAD?',58,RD);R_(x+96,610,x+236,750,RD,None,0,12);R_(x+152,628,x+180,732,CR);R_(x+114,666,x+218,694,CR);t(x+166,800,'Take a number.',28,BK,SE);t(x+166,850,'Feeling worse?',28,RD,SE);t(x+166,896,'Take two.',28,BK,SE)
x=post(2,(58,44,38),YL);t(x+166,566,'SILENCE',84,CR);E_(x+166,712,62,76,(206,160,126));R_(x+96,640,x+236,672,CR,None,0,8);D.polygon([((x+p)*S,q*S) for p,q in((96,672),(236,672),(220,630),(112,630))],fill=CR);R_(x+158,636,x+174,664,RD);R_(x+150,642,x+182,656,RD);E_(x+142,706,6,7,BK);E_(x+190,706,6,7,BK);(R_(x+150,752,x+182,760,(150,70,60)),R_(x+159,744,x+175,810,(226,184,150),(150,100,74),2,8),E_(x+172,820,26,20,(226,184,150),(150,100,74),2));t(x+166,876,'people are dying',26,YL,SE);t(x+166,910,'to get some rest',26,YL,SE)
x=post(3,(238,234,218),BK);k=0
for s,h in(('E',110),('F P',74),('T O Z',56),('L P E D',42),('P E C F D',32),('E D F C Z P',24),('stop squinting',16)):k+=h*.62;t(x+166,498+k,s,h*.9,BK,AN);k+=h*.62
x=post(4,(226,212,178),(96,60,40));t(x+166,530,'THE HUMAN BODY',38,(96,60,40)) # anatomická tabuľa
E_(x+166,600,30,36,(206,120,96),(96,60,40),3);D.polygon([((x+p)*S,q*S) for p,q in((112,652),(220,652),(206,780),(126,780))],fill=(206,120,96));[L_([(x+166+s*52,660),(x+166+s*84,790)],(206,120,96),20) for s in(1,-1)];[L_([(x+166+s*22,780),(x+166+s*28,915)],(206,120,96),26) for s in(1,-1)]
for j in range(5):[L_([(x+166,672+j*17),(x+166+s*(38-j*2),668+j*17),(x+166+s*(32-j*2),682+j*17)],CR,4) for s in(1,-1)]
E_(x+180,690,14,17,RD);L_([(x+166,640),(x+166,775)],CR,6)
for a,b,c in((212,600,'HEAD'),(252,690,'HEART'),(60,720,'ARM'),(250,860,'LEG')):t(x+a+10,b,c,16,BK,SA)
x=post(5,(40,58,84),YL);t(x+166,560,'GIVE BLOOD',66,CR);D.polygon([((x+166)*S,620*S)]+[((x+166+math.sin(a)*72)*S,(770-math.cos(a)*78)*S) for a in np.linspace(.75,5.53,40)],fill=RD);t(x+166,892,'we have cookies',28,YL,SE)
# automat 560x950 na (0,960)
R_(0,960,540,1910,(112,30,24));t(270,1030,'SNACKS',96,YL);R_(34,1100,390,1720,(22,24,26),(196,186,160),6,8);q=random.Random(3)
for j in range(5):
    for i in range(5):
        cx=74+i*68;cy=1160+j*120;c=[(176,54,40),(212,160,60),(70,120,96),(60,92,130),(196,186,164)][(i*2+j)%5];R_(cx-26,cy-42,cx+26,cy+42,c,None,0,6);R_(cx-26,cy-12,cx+26,cy+12,CR);t(cx,cy,q.choice(('CHIPS','NUTS','CHOC','SALT')),15,BK)
    R_(38,1205+j*120,386,1214+j*120,(150,146,130))
R_(404,1110,516,1310,(196,186,160),(40,36,30),4,6);[R_(414+i*33,1126+j*42,440+i*33,1158+j*42,(60,62,60),None,0,4) for i in range(3) for j in range(4)];R_(420,1360,500,1380,(20,20,20));t(460,1420,'2 €',40,YL);R_(50,1760,370,1870,(14,14,14),(196,186,160),4,8)
# krabičky liekov 8x4 po 150x110 na (560,960)
NM=['ASPIRON','COUGHEX','NERVOL','SLEEPIX','DIGESTO','BANDAGE','IODINE','PLASTER','VITAMIN C','RELAXOL','GAUZE','HEARTIN','MORFEX','SYRUP 7','TUMS-NO','GLUCOZ']
PC=[(226,220,200),(188,206,196),(216,190,150),(196,208,220),(222,198,190),(206,204,176)];DC=[(150,42,32),(34,66,54),(44,72,112),(112,66,34)]
for i in range(32):
    x,y=560+(i%8)*156,960+(i//8)*116;p=PC[(i*5)%6];d=DC[(i*3+i//8)%4];R_(x,y,x+150,y+110,p)
    if i%3==0:R_(x,y+74,x+150,y+110,d);t(x+75,y+38,NM[i%16],27,d);t(x+75,y+92,'30 tablets',15,p,SA)
    elif i%3==1:R_(x,y,x+34,y+110,d);t(x+92,y+44,NM[i%16],24,BK);t(x+92,y+80,'250 mg',15,d,SA)
    else:R_(x,y+14,x+150,y+56,d);t(x+75,y+35,NM[i%16],28,p);t(x+75,y+84,'keep away from',11,BK,SA);t(x+75,y+98,'children',11,BK,SA)
# štítky na poháre 8 po 100x70 na (560,1440); podložka s papierom (560,1530)
for i in range(8):x=560+i*106;R_(x,1440,x+100,1510,CR,BK,2);t(x+50,1464,['ETHER','IODUM','ALCOH.','PILLS','SALT','CAMPH.','ZINC','POISON'][i],22,RD if i in(0,7) else BK,SE);L_([(x+14,1490),(x+86,1490)],BK,2)
R_(560,1530,760,1810,(112,74,40));R_(576,1556,744,1796,(236,230,212));R_(620,1536,700,1566,(140,140,136));[L_([(590,1600+i*22),(590+random.Random(i).randint(70,140),1600+i*22)],(60,64,96),3) for i in range(8)];t(660,1580,'PATIENT',18,RD,SE)
# noviny, papiere na nástenku
for i in range(6):
    x,y=780+(i%6)*190,1530;R_(x,y,x+180,y+260,[(236,230,212),(224,214,186),(214,222,214),(236,222,214),(226,224,236),(236,230,212)][i]);t(x+90,y+34,['VISITS','MENU','LOST TEETH','DUTY','ROOMS','WANTED:'][i],28,RD if i in(2,5) else BK,SE if i!=5 else AN)
    [L_([(x+18,y+70+j*19),(x+random.Random(i*9+j).randint(80,162),y+70+j*19)],(70,70,80),3) for j in range(9)]
a=np.asarray(I.resize((2048,2048),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(2048,6,6,511);f2=fbm(2048,6,30,512);a*=(.80+.34*f)[...,None]
k=np.clip(f2-.62,0,1)[...,None]*2.2;k[:480,1220:1960]=0;k[260:480,930:1215]=0;a=a*(1-k*.5)+np.array([40,70,104],np.float32)*k*.5;wr('hs_sgn',a,91)
