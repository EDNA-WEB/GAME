# žltý americký školský autobus. Vnútro 'busi2' (so svetelnou mapou) v súradniciach vnútra, vonkajšok v metroch: 'busx2','busxg2','busw3','busd2','busg2','bsw2'
import os
_h=open('/home/claude/g/hosn.py').read();exec(_h[:_h.index("# ---------------- obal")]);R=random.Random(13);U=R.uniform
MM('by_sgn','by_sgn',(1,1),r=.45,nr=0,dbl=True);MM('by_vin','by_vin',(.5,.5),r=.55,nr=0,dbl=True)
for n,c,r in(('by_yel','f2a60c',.35),('by_blk','131313',.5),('by_wal','aeb8a4',.5),('by_cei','e6e3d6',.55),('by_rub','26282a',.85),('by_alu','a8acac',.32),('by_chr','c8caca',.14),('by_lmp','fff2d8',.4),('by_red','b0160e',.2),('by_amb','e07a08',.2),('by_hl','e8ecec',.06),('by_drk','0c0d0e',.9),('by_gls','9fb4b4',.05),('by_ylw','d8a020',.5),('by_rim','d8d6cc',.45),('by_tir','17181a',.9),('by_dsh','202326',.6)):mt(n,s(c),r)
exec(_h[_h.index("# ================= spojiť"):].split("O=join(OB,'hosn')")[0].split('_l=_v[')[0])
DONE=[]
def out(n):
    o=join(OB,n);OB.clear();DONE.append(o);o.hide_render=n!='busi2';return o
def q4(m,ps,nr,uv=None):b_=Mb(m);pol(b_,ps,uv,nr);return b_.end()
X,Y0,Y1,H0,H1=1.17,-3.45,3.45,1.74,2.12
YR=[-1.28+.74*r for r in range(6)];WN=[(y-.33,y+.33) for y in YR]
# =============== VNÚTRO
DX=(-3.40,-2.56) # dvere na strane −x
for a,b,c,d in((-1.14,-.74,DX[1],Y1),(-1.14,-.74,Y0,DX[0]),(-.74,1.14,Y0,Y1)):F1([(a,c,0),(b,c,0),(b,d,0),(a,d,0)],'by_rub')
for i in range(15):bx((-.245+i*.034,-2.4,0),(-.245+i*.034+.014,Y1-.02,.005),'by_blk',0)
bx((-1.20,DX[0],-.26),(-.74,DX[1],-.24),'by_rub',0);q4('by_wal',[(-.74,DX[0],-.24),(-.74,DX[1],-.24),(-.74,DX[1],0),(-.74,DX[0],0)],(-1,0,0))
for y in DX:q4('by_wal',[(-1.20,y,-.24),(-.74,y,-.24),(-.74,y,0),(-1.17,y,0),(-1.17,y,1.9),(-1.20,y,1.0)],(0,1 if y<-3 else -1,0))
bx((-.765,DX[0],-.012),(-.72,DX[1],.008),'by_ylw',.003);bx((-1.21,DX[0],-.25),(-1.16,DX[1],-.232),'by_ylw',.003)
OPL=[(a,b,.82,1.62) for a,b in WN];DRW=(-2.95,-2.0,.82,1.62)
wall('y',-X,Y0,Y1,0,H0,'by_wal',1,OPL+[(DX[0],DX[1],0,H0)]);wall('y',X,Y0,Y1,0,H0,'by_wal',-1,OPL+[DRW])
# strop: oblúk s rebrami
AR=[(X*math.cos(t) if t<math.pi/2 else 0,H0+(H1-H0)*math.sin(t)) for t in np.linspace(0,math.pi/2,9)]
AR=[(x,z) for x,z in AR];PR=AR+[(-x,z) for x,z in AR[-2::-1]]
mb=Mb('by_cei')
for (x0,z0),(x1,z1) in zip(PR,PR[1:]):pol(mb,[(x0,Y0,z0),(x0,Y1,z0),(x1,Y1,z1),(x1,Y0,z1)],None,(-(x0+x1)*.5,0,-1))
mb.end()
for y in [Y0+.03]+[y-.37 for y in YR]+[YR[-1]+.37,Y1-.03,-2.48,-1.9]:
    mb=Mb('by_cei')
    for (x0,z0),(x1,z1) in zip(PR,PR[1:]):
        k=.985;pol(mb,[(x0*k,y-.03,z0-.014),(x0*k,y+.03,z0-.014),(x1*k,y+.03,z1-.014),(x1*k,y-.03,z1-.014)],None,(-(x0+x1)*.5,0,-1));[pol(mb,[(x0,y+q*.03,z0),(x1,y+q*.03,z1),(x1*k,y+q*.03,z1-.014),(x0*k,y+q*.03,z0-.014)],None,(0,q,0)) for q in(-1,1)]
    mb.end()
    for x,z in PR[1:-1:2]:la([(0,0),(.007,0),(.005,-.004),(0,-.005)],'by_alu',(x*.98,y,z-.016),6)
for q in(-1,1):bx((q*.62-.06,-1.7,1.975),(q*.62+.06,3.0,1.992),'by_alu',.004);[bx((q*.62-.045,y-.28,1.962),(q*.62+.045,y+.28,1.976),'by_lmp',.006) for y in(-1.3,-.2,.9,2.0)]
# parapet, lišty, okná s posuvným sklom
for sg in(-1,1):
    A_=sg*X;lo=lambda d0,d1:(min(A_-sg*d0,A_-sg*d1),max(A_-sg*d0,A_-sg*d1))
    def B3(d0,d1,y0,y1,z0,z1,m,k=.004):a,b=lo(d0,d1);bx((a,y0,z0),(b,y1,z1),m,k)
    seg=[(DX[1]+.02,Y1)] if sg<0 else[(Y0,Y1)]
    for a,b in seg:B3(0,.02,a,b,.755,.80,'by_alu');B3(0,.016,a,b,1.655,1.70,'by_alu');B3(0,.018,a,b,.0,.11,'by_blk',.003)
    for a,b in WN+([DRW[:2]] if sg>0 else[]):
        for y in(a,b):B3(-.035,.018,y-.014,y+.014,.80,1.64,'by_blk')
        for z in(.815,1.625):B3(-.035,.018,a,b,z-.014,z+.014,'by_blk')
        B3(-.028,.006,a,b,1.215,1.243,'by_blk',.003);[B3(.0,.016,y-.03,y+.03,1.243,1.262,'by_alu',.003) for y in(a+.12,b-.12)]
    for i in range(7): # nity na stĺpikoch
        y=YR[0]-.37+i*.74
        for z in(.90,1.10,1.30,1.50):la([(0,0),(.006,0),(.004,.004),(0,.005)],'by_alu',(A_,y,z),6,Matrix.Rotation(-sg*math.pi/2,3,'Y'))
# predná stena a čelné sklo
q4('by_dsh',[(-X,Y0,0),(X,Y0,0),(X,Y0,.80),(-X,Y0,.80)],(0,1,0));q4('by_cei',[(-X,Y0,1.80),(X,Y0,1.80),(X*.9,Y0,1.95),(0,Y0,H1),(-X*.9,Y0,1.95)],(0,1,0))
for x in(-X+.03,0,X-.03):bx((x-.03,Y0-.02,.80),(x+.03,Y0+.035,1.80),'by_blk',.006)
for z in(.80,1.80):bx((-X,Y0-.02,z-.03),(X,Y0+.035,z+.03),'by_blk',.006)
lab(-.62,.62,1.835,2.012,Y0+.05,(0,1-730/2048,1400/2048,1-530/2048),'by_sgn',1);bx((-.635,Y0+.02,1.825),(.635,Y0+.047,2.022),'by_alu',.004)
# palubná doska
bx((-.62,Y0,.0),(1.14,Y0+.30,.66),'by_dsh',.02);mb=Mb('by_dsh');pol(mb,[(-.62,Y0+.30,.64),(1.14,Y0+.30,.64),(1.14,Y0+.16,.90),(-.62,Y0+.16,.90)],None,(0,1,.6));pol(mb,[(-.62,Y0,.90),(-.62,Y0+.16,.90),(1.14,Y0+.16,.90),(1.14,Y0,.90)],None,(0,0,1));pol(mb,[(-.62,Y0,.6),(-.62,Y0+.30,.64),(-.62,Y0+.16,.90),(-.62,Y0,.90)],None,(-1,0,0));mb.end()
def dsh(x,t,o=0):z=.64+.26*t;y=Y0+.30-.14*t;return(x,y+.88*o,z+.474*o)
for i,(x,r) in enumerate(((.61,.085),(.42,.05),(.80,.05),(.30,.05))):
    c=dsh(x,.5,.006);a=128/2048;ux=(130+i*250)/2048;uy=1-1130/2048;n=28;mb=Mb('by_sgn')
    P=[dsh(x+r*math.cos(t),.5+r*math.sin(t)/.295,.006) for t in np.linspace(0,2*math.pi,n+1)[:-1]];mb.add(P,[(ux-118/2048*math.cos(t),uy+118/2048*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]);mb.end()
    tb([dsh(x+r*1.04*math.cos(t),.5+r*1.04*math.sin(t)/.295,.008) for t in np.linspace(0,2*math.pi,25)],.005,'by_chr',6)
for i in range(7):p=dsh(-.05-.07*i,.55,.0);q=dsh(-.05-.07*i,.55,.03);cy(p,q,.012,('by_red','by_alu','by_amb','by_alu','by_alu','by_ylw','by_alu')[i],10)
bx((-.50,Y0+.10,.90),(-.24,Y0+.15,.99),'by_blk',.01);tb([(.61,Y0+.20,.40),(.61,-2.93,.80),(.61,-2.815,.952)],.030,'by_blk',10)
tb([(.02,-2.95,0),(.02,-2.93,.55),(.0,-2.90,.62)],.012,'by_chr',8);la([(0,0),(.028,.006),(.032,.03),(.02,.052),(0,.056)],'by_blk',(.0,-2.90,.60),14);tb([(-.42,-2.98,0),(-.42,-2.98,.72),(-.46,-2.90,.95)],.013,'by_chr',8);la([(0,0),(.022,.004),(.024,.03),(0,.045)],'by_red',(-.46,-2.90,.94),12)
for x in(.48,.60,.74):bx((x-.035,-3.08,.05),(x+.035,-3.05,.20),'by_blk',.006)
# sedadlo šoféra, stĺpik, zábrany
bx((.34,-2.52,.40),(.88,-2.02,.49),'by_vin',.03);bx((.36,-2.06,.48),(.86,-1.96,1.20),'by_vin',.035);bx((.50,-2.42,.02),(.72,-2.12,.40),'by_dsh',.02)
for sg,a,b in((1,.26,1.13),(-1,.42,1.13)):
    x0,x1=sorted((sg*a,sg*b));bx((x0,-1.80,.18),(x1,-1.765,.98),'by_vin',.016);tb([(x0+.02,-1.783,0),(x0+.02,-1.783,1.06),(x1-.02,-1.783,1.06)],.016,'by_chr',10);tb([(x1-.02,-1.783,0),(x1-.02,-1.783,1.06)],.016,'by_chr',8)
tb([(-.44,-1.783,1.0),(-.44,-1.783,2.0)],.016,'by_chr',10);tb([(-.70,-2.50,.0),(-.70,-2.50,.75),(-.92,-2.45,1.02),(-1.12,-2.45,1.02)],.016,'by_chr',10)
# lavice s vysokým operadlom
def seat(sg,yr):
    x0,x1=sorted((sg*.27,sg*1.13));bx((x0,yr-.25,.335),(x1,yr+.20,.445),'by_vin',.035)
    mb=Mb('by_vin');n=10;F=[];
    prof=[(.155,.40),(.150,.60),(.165,.85),(.185,1.04),(.205,1.10),(.235,1.11),(.262,1.08),(.262,.85),(.245,.60),(.235,.40)]
    for (a,za),(b,zb) in zip(prof,prof[1:]):pol(mb,[(x0,yr+a,za),(x1,yr+a,za),(x1,yr+b,zb),(x0,yr+b,zb)],None,(0,-1 if a<.2 and zb>za else 1,.3 if za>1 else 0))
    for x,d in((x0,-1),(x1,1)):pol(mb,[(x,yr+a,z) for a,z in prof],None,(d,0,0))
    mb.end();xa=sg*.36;[tb([(xa,yr+y,0),(xa,yr+y,.33)],.016,'by_blk',8) for y in(-.18,.16)];tb([(xa,yr-.18,.02),(xa,yr+.16,.02)],.014,'by_blk',8);bx((min(sg*1.10,sg*1.16),yr-.2,.28),(max(sg*1.10,sg*1.16),yr+.18,.33),'by_blk',0)
for yr in YR:seat(1,yr);seat(-1,yr)
# zadná stena s núdzovými dverami
wall('x',Y1,-X,X,0,H0,'by_wal',-1,[(-.36,.36,.95,1.60),(-1.05,-.46,.95,1.60),(.46,1.05,.95,1.60)]);q4('by_cei',[(x,Y1,z) for x,z in PR],(0,-1,0))
for a,b in((-.36,.36),(-1.05,-.46),(.46,1.05)):
    for x in(a,b):bx((x-.016,Y1-.02,.94),(x+.016,Y1+.03,1.61),'by_blk',.004)
    for z in(.95,1.60):bx((a,Y1-.02,z-.016),(b,Y1+.03,z+.016),'by_blk',.004)
for x in(-.41,.41):bx((x-.012,Y1-.012,.04),(x+.012,Y1,1.80),'by_blk',.003)
bx((-.41,Y1-.012,1.79),(.41,Y1,1.815),'by_blk',.003);tb([(-.28,Y1-.02,.80),(-.28,Y1-.06,.80),(.05,Y1-.06,.72)],.013,'by_red',8);lab(-.33,.33,1.64,1.753,Y1-.012,(0,1-870/2048,700/2048,1-750/2048),'by_sgn',-1)
bx((-1.05,Y0+.0,1.84),(-.80,Y0+.10,2.0) if 0 else (-.80,Y0+.06,1.94),'by_alu',.008);lab(-.96,-.84,1.85,1.93,Y0+.062,(720/2048,1-990/2048,960/2048,1-750/2048),'by_sgn',1)
bx((-.32,Y0+.10,1.66),(.32,Y0+.13,1.80),'by_blk',.012);q4('by_hl',[(-.30,Y0+.131,1.675),(.30,Y0+.131,1.675),(.30,Y0+.131,1.785),(-.30,Y0+.131,1.785)],(0,1,0));la([(0,0),(.055,0),(.055,.30),(.03,.35),(.015,.36),(.015,.40),(0,.40)],'by_red',(-.20,-3.02,0) if 0 else (1.06,-1.90,.05),18)
IN=out('busi2')
# sklo vnútri (samostatne)
mb=Mb('by_gls')
for sg in(-1,1):
    for a,b in WN+([DRW[:2]] if sg>0 else[]):pol(mb,[(sg*X,a,.82),(sg*X,b,.82),(sg*X,b,1.62),(sg*X,a,1.62)],None,(-sg,0,0))
for a,b in((-X,0),(0,X)):pol(mb,[(a,Y0,.82),(b,Y0,.82),(b,Y0,1.80),(a,Y0,1.80)],None,(0,1,0))
for a,b in((-.36,.36),(-1.05,-.46),(.46,1.05)):pol(mb,[(a,Y1,.95),(b,Y1,.95),(b,Y1,1.60),(a,Y1,1.60)],None,(0,-1,0))
mb.end();out('busg2')
# volant: stred v počiatku, rovina xy
tb([(.235*math.cos(t),.235*math.sin(t),0) for t in np.linspace(0,2*math.pi,49)],.016,'by_blk',10);la([(0,-.03),(.055,-.028),(.06,0),(.045,.016),(0,.02)],'by_blk',(0,0,0),22)
for t in(math.pi/2+math.pi,math.pi/6,5*math.pi/6):tb([(.04*math.cos(t),.04*math.sin(t),.0),(.225*math.cos(t),.225*math.sin(t),0)],.011,'by_alu',8)
out('bsw2')
# =============== VONKAJŠOK (metre; predok −y; dvere na −x)
B=1.20;ya,yb=-4.17,4.17;ZB=.60;ZS=2.58;ZT=3.06;OW=[(a*1.2,b*1.2) for a,b in WN];WZ=(.82+.98*.82,.82+.98*1.62);DO=(-3.74,-2.68);FD=(-3.54,-2.4)
RW,FW_,RR_=2.45,-4.98,.60
def sidew(sg):
    xs=sg*B;ops=[(a,b,*WZ) for a,b in OW]+([(DO[0],DO[1],1.12,2.50)] if sg<0 else[(FD[0],FD[1],*WZ)])
    wall('y',xs,ya,yb,1.12,ZS,'by_yel',sg,ops)
    # spodok s výrezom kolesa
    mb=Mb('by_yel');ar=[(RW+RR_*math.cos(t),.5+RR_*math.sin(t)) for t in np.linspace(0,math.pi,25)];ar=[(y,max(z,ZB)) for y,z in ar]
    for (y0,z0),(y1,z1) in zip(ar,ar[1:]):pol(mb,[(xs,y0,z0),(xs,y1,z1),(xs,y1,1.12),(xs,y0,1.12)],None,(sg,0,0))
    g=[(ya,DO[0]),(DO[1],RW-RR_)] if sg<0 else[(ya,RW-RR_)]
    for a,b in g+[(RW+RR_,yb)]:pol(mb,[(xs,a,ZB),(xs,b,ZB),(xs,b,1.12),(xs,a,1.12)],None,(sg,0,0))
    mb.end();mb=Mb('by_drk')
    for (y0,z0),(y1,z1) in zip(ar,ar[1:]):pol(mb,[(xs,y0,z0),(xs,y1,z1),(xs-sg*.42,y1,z1),(xs-sg*.42,y0,z0)],None,(0,RW-(y0+y1)/2,.5-(z0+z1)/2))
    mb.end();F1([(xs-sg*.42,RW-RR_,ZB-.1),(xs-sg*.42,RW+RR_,ZB-.1),(xs-sg*.42,RW+RR_,1.14),(xs-sg*.42,RW-RR_,1.14)],'by_drk');tb([(xs+sg*.008,y,z) for y,z in ar],.018,'by_blk',8)
    for z,h in((.90,.05),(1.24,.05),(1.55,.05),(2.47,.035)):
        for a,b in(([(ya+.02,DO[0]-.03),(DO[1]+.03,yb-.02)] if sg<0 else[(ya+.02,yb-.02)])):
            for c,d in([(a,RW-RR_-.02),(RW+RR_+.02,b)] if z<1.1 and a<RW else[(a,b)]):
                if d>c:bx((min(xs,xs+sg*.022),c,z),(max(xs,xs+sg*.022),d,z+h),'by_blk',.008)
    for a,b in OW+([FD] if sg>0 else[]):
        for y in(a,b):bx((min(xs-sg*.05,xs+sg*.012),y-.022,WZ[0]-.02),(max(xs-sg*.05,xs+sg*.012),y+.022,WZ[1]+.02),'by_blk',.006)
        for z in(*WZ,(WZ[0]+WZ[1])/2+.01):bx((min(xs-sg*.05,xs+sg*.012),a,z-.016),(max(xs-sg*.05,xs+sg*.012),b,z+.016),'by_blk',.005)
    u=(0,1-310/2048,1400/2048,1-190/2048);labx(-.95,1.75,1.31,1.535,xs+sg*.006,u,'by_sgn',sg);labx(3.35,3.75,1.30,1.545,xs+sg*.006,(1420/2048,1-180/2048,1700/2048,1),'by_sgn',sg)
    for y in(-1.9,1.1,3.9):la([(0,0),(.030,0),(.026,.012),(0,.016)],'by_amb' if y<3 else 'by_red',(xs,y,2.53),14,Matrix.Rotation(sg*math.pi/2,3,'Y'))
sidew(1);sidew(-1)
# strecha so zaoblením vpredu a vzadu
N_=14;cr=lambda k,w=1.:[(B*w*math.copysign(abs(math.cos(t))**.62,math.cos(t)),ZS+(ZT-ZS)*k*math.sin(t)**.85) for t in np.linspace(0,math.pi,N_*2+1)]
ST=[(ya-.10,.30,.94),(ya-.06,.62,.975),(ya+.02,.85,.995),(ya+.16,.97,1.),(ya+.36,1.,1.)]+[(y,1.,1.) for y in np.linspace(ya+.8,yb-.8,9)]+[(yb-.36,1.,1.),(yb-.16,.97,1.),(yb-.02,.85,.995),(yb+.04,.62,.975),(yb+.07,.30,.94)]
mb=Mb('by_yel')
for (y0,k0,w0),(y1,k1,w1) in zip(ST,ST[1:]):
    A,C=cr(k0,w0),cr(k1,w1)
    for i in range(len(A)-1):pol(mb,[(A[i][0],y0,A[i][1]),(A[i+1][0],y0,A[i+1][1]),(C[i+1][0],y1,C[i+1][1]),(C[i][0],y1,C[i][1])],None,((A[i][0]+A[i+1][0])*.4,(-1 if y1<ya+.3 else 1 if y0>yb-.3 else 0)*.6,.5))
for (y,k,w),d in((ST[0],-1),(ST[-1],1)):pol(mb,[(x,y,z) for x,z in cr(k,w)],None,(0,d,0))
mb.end()
for y in np.arange(ya+.55,yb-.3,.888):tb([(x*1.002,y,z+.004) for x,z in cr(1.)],.010,'by_yel',6)
bx((-.35,-.6,ZT-.01),(.35,.0,ZT+.05),'by_yel',.02)
# čelo nad kapotou a čelné sklo
for a,b in((-B,-.0),(0,B)):pass
q4('by_yel',[(-B,ya,ZB),(B,ya,ZB),(B,ya,1.62),(-B,ya,1.62)],(0,-1,0));q4('by_yel',[(-B,ya,2.50),(B,ya,2.50),(B*.95,ya-.10,ZS+.02),(-B*.95,ya-.10,ZS+.02)],(0,-1,0))
for x in(-B+.05,0,B-.05):bx((x-(.03 if x==0 else .05),ya-.03,1.62),(x+(.03 if x==0 else .05),ya+.03,2.50),'by_blk' if x==0 else 'by_yel',.012)
for z in(1.62,2.50):bx((-B+.06,ya-.03,z-.025),(B-.06,ya+.03,z+.025),'by_blk',.008)
for x in(-.95,.12):tb([(x+.45,ya-.035,1.66),(x+.20,ya-.05,1.95),(x+.10,ya-.05,2.22)],.008,'by_blk',6)
def boards(y,d):
    lab(-.56,.56,2.655,2.80,y+d*.014,(0,1-180/2048,1400/2048,1),'by_sgn',d);bx((-.58,min(y,y+d*.01),2.64),(.58,max(y,y+d*.01),2.815),'by_yel',.006)
    for s_ in(-1,1):
        for i,m in enumerate(('by_amb','by_red')):
            x=s_*(.70+.21*i);bx((x-.095,min(y,y+d*.012),2.625),(x+.095,max(y,y+d*.012),2.815),'by_blk',.01);la([(0,0),(.075,0),(.066,.022),(.035,.036),(0,.04)],m,(x,y+d*.012,2.72),22,Matrix.Rotation(-d*math.pi/2,3,'X'));tb([(x+.088*math.cos(t),y+d*(.05 if math.sin(t)>0 else .02),2.72+.088*math.sin(t)) for t in np.linspace(0,math.pi,11)],.006,'by_blk',5)
bx((-1.03,ya-.16,2.60),(1.03,ya-.02,2.83),'by_yel',.03);boards(ya-.16,-1)
# kapota: prierezy po dĺžke
def sec(y,w,zt,zb=.80,n=20):return[(w*math.copysign(abs(math.cos(t))**.42,math.cos(t)),y,zb+(zt-zb)*math.sin(t)**.42) for t in np.linspace(0,math.pi,n+1)]
SC=[sec(y,w,z) for y,w,z in((ya+.02,.98,1.64),(ya-.25,.96,1.62),(ya-.70,.92,1.56),(ya-1.10,.89,1.49),(ya-1.38,.87,1.43),(ya-1.47,.855,1.395),(ya-1.52,.83,1.35))]
mb=Mb('by_yel')
for A,C in zip(SC,SC[1:]):
    for i in range(len(A)-1):pol(mb,[A[i],A[i+1],C[i+1],C[i]],None,(A[i][0]+A[i+1][0],0,max(.1,A[i][2]-.9)))
pol(mb,SC[-1],None,(0,-1,0));mb.end()
tb([(x,ya-.02,z+.002) for x,_,z in SC[0]],.010,'by_blk',6);bx((-.10,ya-1.30,1.44),(.10,ya-.3,1.60) if 0 else (.10,ya-1.29,1.45),'by_yel',0)
for sg in(-1,1): # žalúzie na bokoch kapoty
    for i in range(7):bx((min(sg*.90,sg*.945),ya-.95+i*.07,1.18),(max(sg*.90,sg*.945),ya-.93+i*.07,1.36),'by_blk',.004)
# blatníky
def fender(sg):
    mb=Mb('by_yel');T=np.linspace(-.10,math.pi+.10,29);ro=.655
    pr=[(.80,.0),(.98,.015),(1.10,.0),(1.17,-.04),(1.195,-.10)]
    for t0,t1 in zip(T,T[1:]):
        for (x0,d0),(x1,d1) in zip(pr,pr[1:]):
            P=lambda x,d,t:(sg*x,FW_+(ro+d)*math.cos(t)*1.04,.5+(ro+d)*math.sin(t));pol(mb,[P(x0,d0,t0),P(x1,d1,t0),P(x1,d1,t1),P(x0,d0,t1)],None,(sg*(x1-.85),math.cos((t0+t1)/2),math.sin((t0+t1)/2)))
    mb.end();mb=Mb('by_drk')
    for t0,t1 in zip(T,T[1:]):P=lambda x,t:(sg*x,FW_+(ro-.10)*math.cos(t)*1.04,.5+(ro-.10)*math.sin(t));pol(mb,[P(.80,t0),P(1.193,t0),P(1.193,t1),P(.80,t1)],None,(0,-math.cos((t0+t1)/2),-math.sin((t0+t1)/2)))
    mb.end();tb([(sg*1.195,FW_+(ro-.10)*math.cos(t)*1.04,.5+(ro-.10)*math.sin(t)) for t in T],.012,'by_blk',7)
    bx((min(sg*.80,sg*1.17),FW_+.62,.60),(max(sg*.80,sg*1.17),ya+.01,1.00),'by_yel',.02)
    # lampa v blatníku, smerovka
    p=(sg*.74,ya-1.50,.98);Mx=Matrix.Rotation(math.pi/2,3,'X');bx((sg*.74-.17,ya-1.545,.83),(sg*.74+.17,ya-1.20,1.13),'by_blk',.02);la([(0,.02),(.10,.018),(.125,.0),(.135,.0),(.135,.05),(.118,.06),(.112,.03),(0,.045)],'by_chr',(sg*.74,ya-1.53,.98),28,Mx);la([(0,.05),(.08,.042),(.112,.02)],'by_hl',(sg*.74,ya-1.535,.98),26,Mx);la([(0,.04),(.035,.03),(.042,0)],'by_amb',(sg*1.02,ya-1.28,1.02),16,Mx)
fender(1);fender(-1)
bx((-.55,ya-1.50,.72),(.55,ya-1.20,1.30),'by_drk',.02)
bx((-.50,ya-1.55,.76),(.50,ya-1.50,.80),'by_chr',.006);bx((-.50,ya-1.55,1.24),(.50,ya-1.50,1.28),'by_chr',.006);[bx((x-.02,ya-1.55,.76),(x+.02,ya-1.50,1.28),'by_chr',.006) for x in(-.49,.49)];[bx((-.48,ya-1.54,.82+i*.06),(.48,ya-1.505,.846+i*.06),'by_alu',.004) for i in range(7)]
bx((-.86,ya-1.50,.62),(.86,ya-1.30,.84),'by_yel',.03);bx((-1.12,ya-1.74,.50),(1.12,ya-1.58,.76),'by_blk',.035);lab(-.19,.19,.56,.75,ya-1.743,(1020/2048,1-1200/2048,1400/2048,1-1010/2048),'by_sgn',-1)
# zadok
q4('by_yel',[(-B,yb,ZB),(B,yb,ZB),(B,yb,WZ[0]),(-B,yb,WZ[0])],(0,1,0));wall('x',yb,-B,B,WZ[0],ZS+.03,'by_yel',1,[(-.36,.36,.82+.98*.95,.82+.98*1.6),(-1.05,-.46,.82+.98*.95,.82+.98*1.6),(.46,1.05,.82+.98*.95,.82+.98*1.6)])
for a,b in((-.36,.36),(-1.05,-.46),(.46,1.05)):
    for x in(a,b):bx((x-.02,yb-.03,1.74),(x+.02,yb+.014,2.40),'by_blk',.005)
    for z in(1.751,2.388):bx((a,yb-.03,z-.02),(b,yb+.014,z+.02),'by_blk',.005)
for x in(-.42,.42):bx((x-.012,yb,.72),(x+.012,yb+.012,2.55),'by_blk',.004)
bx((-.42,yb,2.54),(.42,yb+.012,2.565),'by_blk',.004);lab(-.34,.34,2.42,2.50,yb+.006,(0,1-420/2048,960/2048,1-320/2048),'by_sgn',1);lab(-1.02,-.48,1.38,1.44,yb+.006,(0,1-510/2048,960/2048,1-430/2048),'by_sgn',1)
bx((-1.03,yb+.02,2.60),(1.03,yb+.13,2.83),'by_yel',.03);boards(yb+.13,1);tb([(-.25,yb+.02,1.42),(-.25,yb+.07,1.42),(.02,yb+.07,1.34)],.014,'by_chr',8);bx((-1.14,yb+.0,.52),(1.14,yb+.16,.74),'by_blk',.03)
for z in(.98,1.50):[bx((a,yb,z),(b,yb+.018,z+.05),'by_blk',.006) for a,b in((-B+.01,-.43),(.43,B-.01))]
for s_ in(-1,1):
    for i,(m,r) in enumerate((('by_red',.085),('by_amb',.065))):la([(0,0),(r+.012,0),(r+.012,.012),(r,.016),(r*.8,.034),(0,.045)],m,(s_*(1.02-.02*i),yb,1.28-.19*i),22,Matrix.Rotation(-math.pi/2,3,'X'))
lab(.52,.90,.80,.99,yb+.02,(1020/2048,1-1200/2048,1400/2048,1-1010/2048),'by_sgn',1)
# podvozok
bx((-.85,ya-1.3,.38),(.85,yb-.05,.62),'by_drk',0);F1([(-B,ya,ZB),(B,ya,ZB),(B,yb,ZB),(-B,yb,ZB)],'by_drk');cy((-.95,FW_,.5),(.95,FW_,.5),.05,'by_drk',8);cy((-.95,RW,.5),(.95,RW,.5),.06,'by_drk',8);tb([(.72,2.9,.42),(.72,yb+.10,.40)],.035,'by_blk',10)
# stopka na strane šoféra
x=B+.045;M8=[(x+.012,-2.02+.235*math.cos(math.pi/8+i*math.pi/4),1.40+.235*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)];bx((B,-2.06,1.30),(B+.04,-1.98,1.50),'by_blk',.008)
mb=Mb('by_sgn');mb.add(M8,[((1730+278*math.cos(math.pi/8+i*math.pi/4))/2048,1-(500-278*math.sin(math.pi/8+i*math.pi/4))/2048) for i in range(8)]);mb.end();tb(M8+M8[:1],.008,'by_chr',6);q4('by_alu',[(x,p[1],p[2]) for p in M8],(-1,0,0))
# zrkadlá
for s_ in(-1,1):
    tb([(s_*(B-.06),ya-.02,2.38),(s_*(B+.22),ya-.34,2.34),(s_*(B+.24),ya-.36,1.72),(s_*(B-.05),ya-.03,1.62)],.013,'by_blk',8);bx((s_*(B+.23)-.10,ya-.39,1.86),(s_*(B+.23)+.10,ya-.33,2.24),'by_blk',.025);q4('by_hl',[(s_*(B+.23)-.085,ya-.328,1.88),(s_*(B+.23)+.085,ya-.328,1.88),(s_*(B+.23)+.085,ya-.328,2.22),(s_*(B+.23)-.085,ya-.328,2.22)],(0,1,0))
    tb([(s_*.98,ya-1.15,1.10),(s_*1.14,ya-1.34,1.50),(s_*1.10,ya-1.38,1.62)],.011,'by_blk',7);la([(0,-.015),(.045,-.008),(.066,.014),(.056,.034),(0,.05)],'by_blk',(s_*1.10,ya-1.38,1.66),20,Matrix.Rotation(math.pi/2,3,'X'))
# zárubňa dverí
for y in DO:bx((-B-.012,y-.03,.44),(-B+.05,y+.03,2.52),'by_blk',.008)
bx((-B-.012,DO[0],2.48),(-B+.05,DO[1],2.53),'by_blk',.008)
out('busx2')
mb=Mb('by_gls')
for sg in(-1,1):
    for a,b in OW+([FD] if sg>0 else[]):pol(mb,[(sg*(B-.02),a,WZ[0]),(sg*(B-.02),b,WZ[0]),(sg*(B-.02),b,WZ[1]),(sg*(B-.02),a,WZ[1])],None,(sg,0,0))
for a,b in((-B,0),(0,B)):pol(mb,[(a,ya,1.62),(b,ya,1.62),(b,ya,2.5),(a,ya,2.5)],None,(0,-1,0))
for a,b in((-.36,.36),(-1.05,-.46),(.46,1.05)):pol(mb,[(a,yb-.01,1.75),(b,yb-.01,1.75),(b,yb-.01,2.39),(a,yb-.01,2.39)],None,(0,1,0))
mb.end();out('busxg2')
# koleso: os x, vonkajšia strana −x
MY=Matrix.Rotation(-math.pi/2,3,'Y')
la([(.27,-.12),(.44,-.125),(.485,-.10),(.5,-.05),(.5,.05),(.485,.10),(.44,.125),(.27,.12)],'by_tir',(0,0,0),44,MY);la([(.275,.118),(.285,.10),(.27,.06),(.22,.03),(.12,.02),(.11,.075),(.07,.09),(0,.092)],'by_rim',(0,0,0),36,MY);la([(.27,-.11),(.0,-.06)],'by_drk',(0,0,0),30,MY)
for i in range(8):a=i*math.pi/4;la([(0,0),(.016,0),(.014,.02),(0,.022)],'by_alu',(-.021,.165*math.cos(a),.165*math.sin(a)),6,MY);la([(0,0),(.030,0)],'by_drk',(-.034,.238*math.cos(a+.39),.238*math.sin(a+.39)),12,MY)
out('busw3')
# krídlo dverí: y 0..0.51, z .46..2.48, vonku −x
for y in(.02,.49):bx((-.02,y-.02,.46),(.02,y+.02,2.48),'by_blk',.005)
for z0,z1 in((.46,.56),(1.34,1.40),(2.42,2.48)):bx((-.018,.0,z0),(.018,.51,z1),'by_blk',.004)
q4('by_gls',[(0,.04,.56),(0,.47,.56),(0,.47,1.34),(0,.04,1.34)],(-1,0,0));q4('by_gls',[(0,.04,1.40),(0,.47,1.40),(0,.47,2.42),(0,.04,2.42)],(-1,0,0));tb([(.05,.10,1.0),(.05,.40,1.5)],.011,'by_chr',7)
out('busd2')
for x in list(bpy.data.objects):
    if x not in DONE:bpy.data.objects.remove(x)
if 'nolm' not in sys.argv:
    _l=_v[_v.index("def lm(o,mar)"):_v.index("if 'nolm' not in")];exec(_l);bpy.ops.object.select_all(action='DESELECT');lm(IN,.0006)
for o in DONE:print('TRI',o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/bus.blend');print('OK')
