# kapitola 1: c1A kumbál, c1B Mayina izba, c1C babkin dom (noc), c1D väzenie, c1E ulica pred babkou + dynamické kusy
_s=open('/home/claude/g/sch9.py').read();exec(_s[:_s.index("# ================================================================ prízemie")])
for n in('tablelamp','picy','picx','lampc'):_grab(_g,n)
AT=json.load(open('/home/claude/g/c1sg.json'))
from mathutils import noise
mt('c1sg',tex='c1sg.jpg',r=.6)
for n_,c_,r_ in(('pnk','e59ab5',.8),('pnk2','f6dbe4',.85),('orng','d8702a',.8),('pgrn','5f6f62',.6),('pgry','a9aea4',.7),('trk','34704a',.4),('polb','1a3468',.3),('polw','e9ebee',.3),('rubb','17181a',.8),('hivis','e8e23a',.7),('blk','23262b',.55),('gold','c79a3e',.3),('lred','d02a20',.4),('lblu','2050d8',.4),('soot','4a4038',.95),('wd','665040',.8),('wd2','80674f',.8),('gwall','c7b998',.9)):mt(n_,s(c_),r_)
mt('pict',s('8aa07a'),.6)
def sg1(n,p,g=None,m='c1sg'): # p: 4 rohy LD,PD,PH,LH
    u=AT[n];quad([zz(q) for q in p],m,g or GG,uv=((u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])))
def wp(n,ax,q,a,b,z0,z1,sg,ops=()): # tapeta po dlaždiciach 1.2 m
    T=1.2;u=AT[n]
    def cell(a0,a1,c0,c1):
        x=a0
        while x<a1-1e-4:
            xe=min(a1,(math.floor(x/T+1e-6)+1)*T);z=c0
            while z<c1-1e-4:
                ze=min(c1,(math.floor(z/T+1e-6)+1)*T);f=lambda v:(v/T+1e-6)%1
                ua=f(x);ub=ua+(xe-x)/T;va=f(z);vb=va+(ze-z)/T;U=lambda t:u[0]+(u[2]-u[0])*t;V_=lambda t:u[1]+(u[3]-u[1])*t
                P_=[(x,q,z),(xe,q,z),(xe,q,ze),(x,q,ze)] if ax=='x' else [(q,x,z),(q,xe,z),(q,xe,ze),(q,x,ze)]
                uv=[(U(ua),V_(va)),(U(ub),V_(va)),(U(ub),V_(vb)),(U(ua),V_(vb))]
                if (sg>0)==(ax=='x'):P_=P_[::-1];uv=uv[::-1]
                quad([zz(p) for p in P_],'c1sg',GG,uv=tuple(uv));z=ze
            x=xe
    c=a
    for o in sorted(ops):
        if o[0]>c:cell(c,o[0],z0,z1)
        if o[2]>z0:cell(o[0],o[1],z0,o[2])
        if o[3]<z1:cell(o[0],o[1],o[3],z1)
        c=o[1]
    if c<b:cell(c,b,z0,z1)
SOL={0:[]};FL=0;LTS=[]
def pil(x0,x1,y0,y1,z,m='linen'):box(zz((x0,y0,z)),zz((x1,y1,z+.12)),m,GG,bev=.05,seg=4)
# ================================================================ kumbál pod schodmi (súradnice pôvodnej izby -60)
GG='c1A';ZO=0.;ox=-60.
x0,x1,y0,y1=ox-2.02,ox-.42,-1.10,1.78
def cz(y):return 2.42-(y-y0)/(y1-y0)*1.32   # šikmý strop pod schodmi
hq(x0,x1,y0,y1,0,'plank')
def sw(x,sg): # bočná stena so šikmou hranou, dosky
    n=12
    for i in range(n):
        a=y0+(y1-y0)*i/n;b=y0+(y1-y0)*(i+1)/n;p=[(x,a,0),(x,b,0),(x,b,cz(b)),(x,a,cz(a))];P(p if sg>0 else p[::-1],'wd' if i%3 else 'wd2');B((min(x,x+sg*.012),b-.006,0),(max(x,x+sg*.012),b+.006,cz(b)),'soot',bev=0)
sw(x0,1);sw(x1,-1);wx(y1,x0,x1,0,cz(y1),'concr',-1);wxo(y0,x0,x1,0,cz(y0),'concr',1,[(ox-1.10,ox-.50,0,1.52)])
B((ox-1.16,y0-.02,0),(ox-1.10,y0+.03,1.518),'wd2',bev=0);B((ox-.50,y0-.02,0),(ox-.44,y0+.03,1.518),'wd2',bev=0);B((ox-1.16,y0-.02,1.52),(ox-.44,y0+.03,1.58),'wd2',bev=0)
for i in range(6):B((ox-1.10+i*.1,y0-.03,.02),(ox-1.005+i*.1,y0-.005,1.51),'wd' if i%2 else 'wd2',bev=.003)
for z in(.25,1.25):B((ox-1.09,y0-.006,z),(ox-.51,y0+.012,z+.09),'wd2',bev=.003)
B((ox-1.04,y0+.0,.72),(ox-.97,y0+.05,.80),'metal',bev=.004)
n=9 # spodok schodov
for i in range(n):
    a=y0+(y1-y0)*i/n;b=y0+(y1-y0)*(i+1)/n;h=cz((a+b)/2);hq(x0,x1,a,b,h,'wd2',False);wx(b,x0,x1,min(h,cz((a+b)/2+(b-a)))-.0,h,'wd',-1);B((x0,b-.03,h-.05),(x1,b,h),'soot',bev=0)
# posteľ: matrac na paletách, rovnaké miesto ako v pôvodnej izbe
bz=.36
for y in(-.22,.42,1.06):B((ox-1.98,y,0),(ox-1.24,y+.55,.10),'plank',bev=0);B((ox-1.98,y+.02,.11),(ox-1.24,y+.53,.21),'wd',bev=0)
box(zz((ox-1.99,-.28,.215)),zz((ox-1.23,1.70,.345)),'bedgrey',GG,bev=.05,seg=4);pil(ox-1.93,ox-1.30,1.28,1.66,.325,'linen')
box(zz((ox-2.0,-.28,.31)),zz((ox-1.215,.02,.40)),'denim',GG,bev=.035,seg=3);sol(ox-2.02,-.28,ox-1.24,1.7,.4)
# úzka skriňa pri dverách
B((ox-2.0,-1.06,0),(ox-1.50,-.50,1.98),'wd2',bev=.008)
for a,b in((ox-1.505,ox-1.49),):
    B((a,-1.04,.06),(b,-.785,1.94),'wd',bev=.004);B((a,-.775,.06),(b,-.52,1.94),'wd',bev=.004)
B((ox-1.49,-.82,.95),(ox-1.465,-.80,1.05),'metal',bev=0);B((ox-1.49,-.76,.95),(ox-1.465,-.74,1.05),'metal',bev=0);sol(ox-2.02,-1.10,ox-1.48,-.48,2)
# debnička so budíkom, žiarovka, náradie, pavučiny, kresby
B((ox-1.16,1.24,0),(ox-.86,1.54,.42),'plank',bev=.004);B((ox-1.17,1.23,.42),(ox-.85,1.55,.445),'wd2',bev=.003);sol(ox-1.17,1.23,ox-.85,1.55,.45)
CY((ox-1.0,.15,cz(.15)-.02),(ox-1.0,.15,1.62),.004,'dark');LA([(0,.0),(.018,0),(.02,.05),(.0,.05)],'dark',c=(ox-1.0,.15,1.57));LA([(0,-.075),(.02,-.07),(.032,-.045),(.026,-.02),(.014,0),(0,0)],'glow',c=(ox-1.0,.15,1.57),n=18);LTS.append(('c1A',ox-1.0,.15,1.45,14))
sg1('sk1',[(x0+.015,.62,.62),(x0+.015,.98,.62),(x0+.015,.98,1.10),(x0+.015,.62,1.10)]);sg1('sk2',[(x0+.015,.16,.72),(x0+.015,.50,.72),(x0+.015,.50,1.17),(x0+.015,.16,1.17)])
LA([(0,0),(.12,0),(.14,.26),(.13,.26),(.11,.02),(0,.02)],'steel',c=(ox-.62,1.52,0));sol(ox-.78,1.36,ox-.46,1.7,.3)
# ================================================================ Mayina izba
GG='c1B';mx=-75.;X0,X1,Y0,Y1=mx-1.8,mx+1.8,-1.7,1.7;H_=2.5
hq(X0,X1,Y0,Y1,0,'floor');hq(X0,X1,Y0,Y1,H_,'ceil',False)
wp('wpp','y',X0,Y0,Y1,0,H_,1,[(-.75,.75,.85,2.1)]);wp('wpp','y',X1,Y0,Y1,0,H_,-1);wp('wpp','x',Y1,X0,X1,0,H_,-1);wp('wpp','x',Y0,X0,X1,0,H_,1,[(mx+.6,mx+1.4,0,2.05)])
for a in((X0,Y0,X1,Y0+.015),(X0,Y1-.015,X1,Y1),(X0,Y0,X0+.015,Y1),(X1-.015,Y0,X1,Y1)):
    if a[1]==Y0 and a[3]<Y0+.1:B((a[0],a[1],0),(mx+.6,a[3],.10),'white',bev=0);B((mx+1.4,a[1],0),(a[2],a[3],.10),'white',bev=0)
    else:B((a[0],a[1],0),(a[2],a[3],.10),'white',bev=0)
winx(X0,-1,-.75,.75,.85,2.1);curt_=lambda x,a,b:[B((x,a+i*(b-a)/9,.55),(x+.05,a+(i+.8)*(b-a)/9,2.25),'pnk',bev=.018) for i in range(9)];curt_(X0+.04,-1.15,-.72);curt_(X0+.04,.72,1.15);CY((X0+.07,-1.25,2.27),(X0+.07,1.25,2.27),.012,'gold')
P([(X0-.6,-1.6,.2),(X0-.6,1.6,.2),(X0-.6,1.6,2.9),(X0-.6,-1.6,2.9)],'outq')
wx(Y0-.02,mx+.6,mx+1.4,0,2.05,'pnk2',1);[B(q[0],q[1],'white',bev=.004) for q in(((mx+.53,Y0-.02,0),(mx+.6,Y0+.02,2.048)),((mx+1.4,Y0-.02,0),(mx+1.47,Y0+.02,2.048)),((mx+.53,Y0-.02,2.05),(mx+1.47,Y0+.02,2.12)))];B((mx+.68,Y0+.0,.98),(mx+.74,Y0+.05,1.04),'gold',bev=.004)
B((mx-.9,-1.0,0),(mx+.7,.5,.014),'pnk2',bev=.005)
# posteľ s baldachýnom v rohu
bx0,bx1,by0,by1=mx+.85,X1-.02,-.10,1.66
B((bx0,by0,.16),(bx1,by1,.32),'white',bev=.02);box(zz((bx0+.02,by0+.03,.30)),zz((bx1-.02,by1-.05,.50)),'linen',GG,bev=.05,seg=4);box(zz((bx0-.02,by0+.0,.40)),zz((bx1,by1-.55,.55)),'pnk',GG,bev=.05,seg=4);pil(bx0+.10,bx1-.12,by1-.48,by1-.10,.49,'pnk2')
for x in(bx0+.02,bx1-.04):
    for y in(by0+.02,by1-.04):B((x-.02,y-.02,0),(x+.02,y+.02,1.968),'white',bev=.004)
for y in(by0,by1-.04):B((bx0,y,1.97),(bx1,y+.04,2.0),'white',bev=0)
for x in(bx0,bx1-.04):B((x,by0,1.97),(x+.04,by1,2.0),'white',bev=0)
for i in range(7):B((bx0+.0,by0+.02+i*.03,.6),(bx0+.02,by0+.045+i*.03,1.98),'pnk2',bev=.008);B((bx0+.0,by1-.25+i*.03,.6),(bx0+.02,by1-.225+i*.03,1.98),'pnk2',bev=.008)
sol(bx0,by0,bx1,by1,.5)
# medveď, domček pre bábiky, polica, stolík, vláčik
def teddy(x,y,z,s_,m,g=None):
    SP=lambda dx,dy,dz,r,mm=m:LA([(r*math.sin(t),-r*math.cos(t)) for t in [k*math.pi/9 for k in range(10)]],mm,c=(x+dx*s_,y+dy*s_,z+dz*s_),n=16)
    SP(0,0,.13,.12*s_);SP(0,-.01,.32,.10*s_)
    for q in(-1,1):SP(.075*q,0,.41,.035*s_);SP(.12*q,-.04,.17,.045*s_);SP(.07*q,-.12,.05,.05*s_);SP(.035*q,-.093,.345,.011*s_,'dark')
    SP(0,-.095,.30,.035*s_,'linen')
teddy(mx+1.3,1.2,.56,1.,'wd2');teddy(mx-1.45,1.35,.0,1.9,'pnk')
def dollh(x,y):
    B((x,y,0),(x+.8,y+.36,.05),'white');B((x,y+.34,.05),(x+.8,y+.36,.85),'pnk2',bev=0)
    for q in(0,.39,.78):B((x+q,y,.05),(x+q+.02,y+.36,.85),'white',bev=0)
    for z in(.44,.84):B((x,y,z),(x+.8,y+.36,z+.02),'white',bev=0)
    P([(x-.06,y-.03,.84),(x+.4,y-.03,1.22),(x+.4,y+.39,1.22),(x-.06,y+.39,.84)][::-1],'pnk');P([(x+.86,y-.03,.84),(x+.4,y-.03,1.22),(x+.4,y+.39,1.22),(x+.86,y+.39,.84)],'pnk')
    for a,b,c,m in((.06,.05,.12,'teal'),(.22,.05,.18,'ylw'),(.46,.05,.10,'red'),(.60,.05,.2,'wd2'),(.08,.46,.12,'pnk'),(.5,.46,.14,'teal')):B((x+a,y+.1,b),(x+a+.13,y+.28,b+c),m,bev=.01)
dollh(mx-.75,Y1-.40);sol(mx-1.75,1.1,mx+.1,Y1,1.2)
B((X0+.02,-1.62,0),(X0+.42,-.95,.70),'white',bev=.01);books_(X0+.05,X0+.36,-1.60,-1.42,.70,hmax=.24) if 0 else None
for i,m in enumerate(('pnk','ylw','teal','red','pnk2','wd2')):B((X0+.08,-1.58+i*.055,.70),(X0+.28,-1.535+i*.055,.70+.17+.02*(i%3)),m,bev=0)
tablelamp((X0+.22,-1.08,.70),.36,'pnk');sol(X0,-1.65,X0+.44,-.93,.7);LTS.append(('c1B',mx,0,2.36,34))
for i in range(12): # svetielka
    t=i/11;x=X0+.1+t*(X1-X0-1.15);z=2.28-.10*math.sin(math.pi*((t*3)%1));LA([(0,-.03),(.018,-.02),(.018,0),(0,.01)],'glow',c=(x,Y1-.03,z),n=8)
for (x,y,m) in((mx-.35,-.55,'red'),(mx-.18,-.62,'ylw'),(mx-.27,-.40,'teal'),(mx-.27,-.55,'pnk')):B((x,y,.014 if m!='pnk' else .114),(x+.1,y+.1,.114 if m!='pnk' else .214),m,bev=.006)
# ================================================================ babkin dom
GG='c1C';gx=-100.
hq(gx-7,gx+7,-13.5,-2.62,-.02,'grass')
B((gx-.6,-13.5,-.02),(gx+.6,-4.8,.012),'slab',bev=0);B((gx-2.6,-4.8,-.02),(gx+2.6,-2.62,.05),'slab',bev=0)
for sx in(-1,1): # plot okolo
    for i in range(24):y=-13.0+i*.44;B((gx+sx*5.8-.02,y,0),(gx+sx*5.8+.02,y+.36,1.5),'plank',bev=0)
    sol(gx+sx*5.8-.1,-13.2,gx+sx*5.8+.1,-2.5,1.5)
    for i in range(11):
        x=gx+sx*(.95+i*.44);B((min(x,x+sx*.36),-13.02,0),(max(x,x+sx*.36),-12.98,1.3),'white',bev=0)
    sol(gx+sx*.8,-13.1,gx+sx*5.8,-12.9,1.3)
for x,y,r in((gx-4.6,-10.8,.7),(gx+4.6,-9.2,.8),(gx-4.7,-6.4,.6),(gx+4.5,-5.3,.55)):LF=blob_((x,y,.55),(r,r,.65),70);cards(LF,'foliage',.24,'c1C');sol(x-r*.7,y-r*.7,x+r*.7,y+r*.7,1.2)
for x,y in((gx-2.1,-4.2),(gx+2.15,-4.3)):plant((x,y,.05),.18,.3,12,.5,'cush') if 0 else LA([(0,0),(.13,0),(.17,.30),(.15,.30),(.12,.03),(0,.27)],'cush',c=(x,y,.05),n=18);sol(x-.2,y-.2,x+.2,y+.2,.5)
LF=[];[LF.extend(blob_((x,y,.50),(.22,.22,.2),26)) for x,y in((gx-2.1,-4.2),(gx+2.15,-4.3))];cards(LF,'foliage',.16,'c1C')
# záhradní trpaslíci
for x,y in((gx-1.3,-7.4),(gx+1.5,-9.6)):LA([(0,0),(.11,0),(.13,.1),(.10,.26),(0,.27)],'teal',c=(x,y,0),n=14);LA([(0,0),(.07,.02),(.075,.08),(0,.14)],'linen',c=(x,y,.25),n=14);LA([(.085,0),(.05,.12),(0,.27)],'red',c=(x,y,.33),n=14)
# steny zvonka
yb=-2.62;H_=2.6
wxo(yb,gx-3.3,gx+3.3,0,2.8,'facb',-1,[(gx-.95,gx+.95,0,2.15),(gx-2.7,gx-1.5,.9,2.1),(gx+1.5,gx+2.7,.9,2.1)]);wxo(yb,gx-3.3,gx+3.3,2.8,5.6,'facb',-1,[(gx-2.3,gx-1.1,3.6,4.8),(gx+1.1,gx+2.3,3.6,4.8)])
for a,b,c,d_ in((gx-2.7,gx-1.5,.9,2.1),(gx+1.5,gx+2.7,.9,2.1),(gx-2.3,gx-1.1,3.6,4.8),(gx+1.1,gx+2.3,3.6,4.8)):
    winy(yb,1,a,b,c,d_)
    if c>3:wx(yb+.10,a,b,c,d_,'winx',-1)
P([(gx-3.7,-3.1,5.45),(gx+3.7,-3.1,5.45),(gx+3.7,.4,7.4),(gx-3.7,.4,7.4)],'roof');B((gx+1.15,-2.9,2.0),(gx+1.29,-2.62,2.25),'dark',bev=0);B((gx+1.17,-2.92,1.93),(gx+1.27,-2.70,2.0),'glow',bev=0);LTS.append(('c1C',gx+1.2,-3.0,1.9,16))
sol(gx-3.4,-2.75,gx-.95,-2.4,3);sol(gx+.95,-2.75,gx+3.4,-2.4,3)
# obývačka
LX0,LX1,LY0,LY1=gx-3.,gx+3.,-2.5,2.5
hq(LX0,LX1,LY0,LY1,0,'floor');hq(LX0,LX1,LY0,LY1,H_,'ceil',False)
ops=[(gx-.95,gx+.95,0,2.15),(gx-2.7,gx-1.5,.9,2.1),(gx+1.5,gx+2.7,.9,2.1)]
wp('wpg','x',LY0,LX0,LX1,0,H_,1,ops);jamb('x',yb,LY0,gx-.95,gx+.95,2.15,'white')
wp('wpg','y',LX0,LY0,LY1,0,H_,1);wp('wpg','y',LX1,LY0,LY1,0,H_,-1);do=(gx+1.5,gx+2.4);wp('wpg','x',LY1,LX0,LX1,0,H_,-1,[(do[0],do[1],0,2.1)])
for a in((LX0,LY1-.015,do[0],LY1),(do[1],LY1-.015,LX1,LY1),(LX0,LY0,LX0+.015,LY1),(LX1-.015,LY0,LX1,LY1)):B((a[0],a[1],0),(a[2],a[3],.12),'walnut',bev=0)
sol(LX0-.2,LY0,LX0+.02,LY1,3);sol(LX1-.02,LY0,LX1+.2,LY1,3);sol(LX0,LY1-.02,do[0],LY1+.16,3);sol(do[1],LY1-.02,LX1,LY1+.16,3)
B((gx-1.6,-1.2,0),(gx+1.4,1.3,.012),'rug',bev=.004)
def sofa_(x0,x1,y0,y1,yb_,m):
    B((x0,y0,.06),(x1,y1,.30),m,bev=.03)
    for a,b in((x0,x0+.18),(x1-.18,x1)):box(zz((a,y0,.06)),zz((b,y1,.60)),m,GG,bev=.07,seg=5)
    box(zz((x0,yb_-.1,.06)),zz((x1,yb_+.1,.86)),m,GG,bev=.08,seg=5);n=2;w=(x1-x0-.36)/n
    for i in range(n):box(zz((x0+.18+i*w,y0-.01,.28)),zz((x0+.18+(i+1)*w-.01,y1-.1,.46)),m,GG,bev=.05,seg=4)
    sol(x0,y0,x1,y1,.8)
sofa_(gx-1.5,gx+.5,1.35,2.2,2.1,'cush');B((gx-1.0,.2,.40),(gx+.05,.75,.44),'walnut',bev=.01);[B((x,y,0),(x+.05,y+.05,.40),'walnut',bev=0) for x in(gx-.97,gx-.03) for y in(.23,.67)];sol(gx-1.0,.2,gx+.05,.75,.45)
LA([(0,0),(.13,0),(.14,.01),(0,.012)],'linen',c=(gx-.45,.48,.44));[LA([(0,0),(.03,0),(.04,.06),(.036,.06),(.028,.005),(0,.005)],'pnk2',c=(gx-.75,.42,.44)),LA([(0,0),(.05,0),(.07,.05),(.05,.10),(.02,.12),(0,.13)],'pnk2',c=(gx-.62,.62,.44))]
# komoda s čipkou, starý televízor
B((gx-1.2,LY0+.05,0),(gx-1.0,LY0+.1,.1),'walnut') if 0 else None
B((LX0+.03,-2.2,0),(LX0+.5,-1.0,.85),'walnut',bev=.01);[B((LX0+.5,-2.15+i*.38,.1+j*.36),(LX0+.515,-1.82+i*.38,.40+j*.36),'wd2',bev=.004) for i in range(3) for j in(0,1)];B((LX0+.02,-2.25,.85),(LX0+.53,-.95,.86),'linen',bev=0);sol(LX0,-2.25,LX0+.53,-.95,.9)
for y,h in((-2.0,.2),(-1.75,.26),(-1.45,.16),(-1.2,.22)):B((LX0+.14,y,.86),(LX0+.17,y+.16,.86+h),'gold',bev=.004);B((LX0+.171,y+.015,.875),(LX0+.173,y+.145,.86+h-.015),'linen',bev=0)
B((LX1-.55,-1.6,0),(LX1-.05,-.6,.5),'walnut',bev=.01);B((LX1-.55,-1.5,.5),(LX1-.08,-.72,1.08),'wd2',bev=.03);B((LX1-.56,-1.42,.56),(LX1-.545,-.92,1.0),'screen',bev=.01);[CY((LX1-.3,-1.1,1.08),(LX1-.3+q,-1.1-q,1.45),.005,'metal') for q in(-.15,.15)];sol(LX1-.56,-1.6,LX1,-.6,1.1)
sofa_(LX1-1.0,LX1-.1,.5,1.3,1.25,'teal') if 0 else None
picx(LX1-.001,.6,1.6,.7,.5,-1,(0,0,.5,1));picy(gx-.4,LY1-.001,1.75,1.0,.62,-1,(0,0,1,.5))
tablelamp((LX0+.3,-.98-.35,.86),.36,'teal') if 0 else None;LA([(0,0),(.16,0),(.16,.02),(.015,.03),(.015,1.45),(0,1.45)],'gold',c=(gx+1.0,2.15,0),n=20);LA([(.20,1.32),(.12,1.62),(.118,1.62),(.198,1.32)],'lampshade',c=(gx+1.0,2.15,0),n=36);LTS.append(('c1C',gx+1.0,2.05,1.45,20));sol(gx+.85,2.0,gx+1.15,2.4,1.5)
# kamera v rohu
B((LX1-.10,2.36,2.30),(LX1-.02,2.44,2.38),'dark',bev=.004);box(zz((LX1-.32,2.14,2.20)),zz((LX1-.10,2.26,2.32)),'dark',GG,bev=.01,rot=Matrix.Rotation(math.radians(38),3,'Z'))
# chodbička a schody
SX0,SX1=gx+1.35,gx+2.85;SY0,SY1=4.0,7.6;UZ=2.7
hq(SX0,SX1,LY1+.12,SY0,0,'floor');jamb('x',LY1,LY1+.12,do[0],do[1],2.1,'walnut')
wp('wpg','y',SX0,LY1+.12,12.,0,5.3,1,[(9.5,10.35,UZ,UZ+2.05)]);wp('wpg','y',SX1,LY1+.12,12.,0,5.3,-1);wp('wpg','x',LY1+.12,SX0,SX1,0,5.3,1,[(do[0],do[1],0,2.1)]);wp('wpg','x',12.,SX0,SX1,0,5.3,-1);hq(SX0,SX1,LY1+.12,12.,5.3,'ceil',False)
sol(SX0-.12,LY1+.12,SX0+.02,9.5,6);sol(SX0-.12,10.35,SX0+.02,12.,6);sol(SX1-.02,LY1+.12,SX1+.15,12.,6);sol(SX0,11.98,SX1,12.2,6)
n=12
for i in range(n):
    y=SY0+i*.30;z=(i+1)*UZ/n;B((SX0,y-.02,z-.035),(SX1,y+.30,z),'walnut',bev=.004);wx(y,SX0,SX1,z-UZ/n,z-.035,'white',-1);B((SX0+.3,y-.025,z),(SX1-.3,y+.30,z+.008),'cush',bev=0)
hq(SX0,SX1,SY1,12.,UZ,'floor');B((SX0+.3,SY1,UZ),(SX1-.3,11.6,UZ+.008),'cush',bev=0)
for i in range(8):CY((SX0+.05,SY0+i*.5,.9+max(0,i*.5)*UZ/3.6-.9 if 0 else i*.5*UZ/3.6),(SX0+.05,SY0+i*.5,.85+i*.5*UZ/3.6),.012,'white',n=6)
CY((SX0+.05,SY0,.87),(SX0+.05,SY1,.87+UZ),.025,'walnut')
for y,z in((8.4,4.2),(11.1,4.2)):picx(SX1-.001,y,z,.5,.6,-1,(0,.5,.5,1))
LTS.append(('c1C',gx+2.1,8.6,5.0,5))
# babkina spálňa
ZO=UZ;BX0,BX1,BY0,BY1=gx-3.,SX0-.12,7.9,12.
hq(BX0,BX1,BY0,BY1,0,'floor');hq(BX0,BX1,BY0,BY1,2.6,'ceil',False);jamb('y',BX1,SX0,9.5,10.35,2.05,'walnut')
wp('wpg','y',BX0,BY0,BY1,0,2.6,1);wp('wpg','y',BX1,BY0,BY1,0,2.6,-1,[(9.5,10.35,0,2.05)]);wp('wpg','x',BY0,BX0,BX1,0,2.6,1);wp('wpg','x',BY1,BX0,BX1,0,2.6,-1,[(gx-1.9,gx-.7,.9,2.1)]);winy(BY1,1,gx-1.9,gx-.7,.9,2.1);wx(BY1+.4,gx-2.4,gx-.2,.5,2.5,'moonw' if 0 else 'winx',-1)
sol(BX0-.2,BY0,BX0+.02,BY1,6);sol(BX0,BY0-.2,BX1,BY0+.02,6);sol(BX0,BY1-.02,BX1,BY1+.2,6);sol(BX1-.02,BY0,BX1+.02,9.5,6);sol(BX1-.02,10.35,BX1+.02,BY1,6)
# posteľ, hlava pri západnej stene
B((BX0+.03,9.3,.0),(BX0+.09,11.0,1.15),'walnut',bev=.02);B((BX0+.09,9.35,.18),(BX0+2.05,10.95,.34),'walnut',bev=.01);box(zz((BX0+.10,9.38,.32)),zz((BX0+2.03,10.92,.54)),'linen',GG,bev=.06,seg=4);pil(BX0+.14,BX0+.52,9.5,10.8,.52,'linen');sol(BX0,9.3,BX0+2.1,11.0,.6)
# deka s obrysom babky
bm=bmesh.new();g_=[];nu,nv=40,30
for j in range(nv+1):
    r=[]
    for i in range(nu+1):
        u,v=i/nu,j/nv;x=BX0+.62+u*1.46;y=9.30+v*1.70;e=min(1,min(v,1-v)/.10,(1-u)/.06);b=.20*math.exp(-((y-10.12)/.24)**4)*(1-.25*u)*(1 if u<.93 else .6);r.append(bm.verts.new((x,y,ZO+.555+b+.008*math.sin(x*14+y*6)-.24*(1-e)**1.5)))
    g_.append(r)
for j in range(nv):
    for i in range(nu):bm.faces.new((g_[j][i],g_[j][i+1],g_[j+1][i+1],g_[j+1][i]))
o=new('rose',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'rose',GG)
B((BX0+.03,8.75,0),(BX0+.48,9.18,.55),'walnut',bev=.01);tablelamp((BX0+.25,8.97,.55),.34,'pnk2');sol(BX0,8.7,BX0+.5,9.2,.6);LTS.append(('c1C',BX0+.25,8.97,ZO+.95,4))
# stolík s monitorom a videorekordérom pri južnej stene
VX=gx-.6;B((VX-.55,BY0+.03,0),(VX+.55,BY0+.52,.62),'walnut',bev=.01);B((VX-.30,BY0+.08,.80),(VX+.28,BY0+.46,1.26),'dark',bev=.02);sg1('mon',[(VX+.22,BY0+.465,.86),(VX-.24,BY0+.465,.86),(VX-.24,BY0+.465,1.21),(VX+.22,BY0+.465,1.21)])
B((VX-.26,BY0+.10,.64),(VX+.26,BY0+.46,.76),'blk',bev=.006);B((VX-.10,BY0+.455,.70),(VX+.14,BY0+.465,.735),'screen',bev=0);B((VX+.17,BY0+.455,.665),(VX+.22,BY0+.47,.685),'red',bev=.002);B((VX-.22,BY0+.455,.69),(VX-.14,BY0+.464,.73),'glow',bev=0);sol(VX-.55,BY0,VX+.55,BY0+.54,1.2)
B((gx+.55,11.4,0),(gx+1.15,11.9,1.9),'walnut',bev=.012);sol(gx+.5,11.35,gx+1.2,12.,2);B((BX0+2.2,10.6,0),(BX0+2.9,11.5,.012),'carpet',bev=0)
ZO=0.
# ================================================================ väzenská jedáleň
GG='c1D';px=-130.;X0,X1,Y0,Y1=px-4.5,px+4.5,-3.6,3.6;H_=3.3
hq(X0,X1,Y0,Y1,0,'concr');hq(X0,X1,Y0,Y1,H_,'pgry',False)
wo=[(px-3.4+i*2.4,px-2.2+i*2.4,2.1,2.8) for i in range(3)]
for fn,q,a,b,sg,op in((wxo,Y1,X0,X1,-1,wo),(wxo,Y0,X0,X1,1,[]),(wyo,X0,Y0,Y1,1,[]),(wyo,X1,Y0,Y1,-1,[])):band(fn,q,a,b,0,1.35,'pgrn',sg,op);band(fn,q,a,b,1.35,1.40,'dark',sg,op);band(fn,q,a,b,1.40,H_,'pgry',sg,op)
for a,b,c,d_ in wo:
    B((a,Y1,c-.03),(b,Y1+.25,c),'concr',bev=0);wx(Y1+.26,a,b,c,d_,'outq',-1)
    for i in range(7):CY((a+.1+i*(b-a-.2)/6,Y1+.08,c),(a+.1+i*(b-a-.2)/6,Y1+.08,d_),.014,'dark',n=8)
def ptable(x,y,l=2.6):
    B((x-l/2,y-.36,.72),(x+l/2,y+.36,.76),'grey',bev=.01)
    for q in(-l/2+.3,l/2-.35):B((x+q,y-.05,0),(x+q+.06,y+.05,.72),'dark',bev=0)
    for sg in(-1,1):B((x-l/2,y+sg*.72-.14,.42),(x+l/2,y+sg*.72+.14,.46),'grey',bev=.01);[B((x+q,y+sg*.72-.03,0),(x+q+.05,y+sg*.72+.03,.42),'dark',bev=0) for q in(-l/2+.3,l/2-.35)];B((x-.03,min(y,y+sg*.72),.18),(x+.03,max(y,y+sg*.72),.22),'dark',bev=0)
for x,y in((px-2.2,-1.6),(px+2.0,-1.6),(px-2.2,1.4),(px+2.0,1.4)):ptable(x,y)
for x in(px-2.2,px+2.):
    for y in(-1.6,1.4):light(x,y,H_,1.2);LTS.append(('c1D',x,y,H_-.2,60))
sg1('pr1',[(px-1.0,Y0+.01,1.75),(px-2.6,Y0+.01,1.75),(px-2.6,Y0+.01,2.55),(px-1.0,Y0+.01,2.55)][::1]) if 0 else sg1('pr1',[(X0+.01,-.8,1.7),(X0+.01,.8,1.7),(X0+.01,.8,2.5),(X0+.01,-.8,2.5)])
for i in range(16):CY((X1-.35,-1.6+i*.2,0),(X1-.35,-1.6+i*.2,H_),.018,'dark',n=8) # mreža
for z in(.3,1.5,2.7):CY((X1-.35,-1.7,z),(X1-.35,1.5,z),.022,'dark',n=8)
# ================================================================ ulica pred babkou
GG='c1E';ex=-160.
hq(ex-14,ex+14,-5.2,0,-.01,'grass');hq(ex-14,ex+14,-7.0,-5.2,0,'slab');hq(ex-14,ex+14,-14,-7.0,-.12,'asph');B((ex-14,-7.05,-.14),(ex+14,-6.95,.01),'concr',bev=0)
[B((ex-13+i*2.6,-10.6,-.119),(ex-11.7+i*2.6,-10.46,-.115),'white',bev=0) for i in range(10)]
B((ex+1.2,-5.2,-.02),(ex+2.4,0,.012),'slab',bev=0)
FO=[(ex-3.4,ex-1.0,.75,2.25),(ex+1.35,ex+2.25,0,2.1),(ex+2.9,ex+3.7,1.0,2.1),(ex-3.0,ex-1.8,3.5,4.7),(ex-.6,ex+.6,3.5,4.7),(ex+1.8,ex+3.0,3.5,4.7)]
wxo(0,ex-4.3,ex+4.3,0,2.8,'facb',-1,FO[:3]);wxo(0,ex-4.3,ex+4.3,2.8,5.4,'facb',-1,FO[3:]);wy(ex-4.3,0,5,0,5.3,'facb',-1);wy(ex+4.3,0,5,0,5.3,'facb',1)
for i,(a,b,c,d_) in enumerate(FO):
    if i==1:B((a,.05,0),(b,.10,2.1),'red',bev=0);[B((a+.12,.03,z),(b-.12,.05,z+.7),'cush',bev=.006) for z in(.2,1.1)];LA([(0,-.03),(.03,0),(0,.03)],'gold',c=(a+.1,.0,1.0));jamb('x',0,.05,a,b,2.1,'white');continue
    winy(0,1,a,b,c,d_)
    if i:wx(.10,a,b,c,d_,'winx',-1)
P([(ex-4.7,-.5,5.25),(ex+4.7,-.5,5.25),(ex+4.7,2.8,7.6),(ex-4.7,2.8,7.6)],'roof');B((ex-4.7,-.52,5.15),(ex+4.7,-.42,5.27),'white',bev=0);B((ex+2.6,1.6,6.4),(ex+3.2,2.2,8.0),'brick',bev=0)
# vnútro za veľkým oknom, hodiny visia na zadnej stene
hq(ex-4.2,ex-.2,.13,3.2,0,'floor');hq(ex-4.2,ex-.2,.13,3.2,2.6,'ceil',False);wp('wpg','x',3.2,ex-4.2,ex-.2,0,2.6,-1);wp('wpg','y',ex-4.2,.13,3.2,0,2.6,1);wp('wpg','y',ex-.2,.13,3.2,0,2.6,-1)
B((ex-3.4,2.65,0),(ex-1.6,3.15,.8),'walnut',bev=.01);picy(ex-3.4,3.199,1.7,.5,.6,-1,(0,.5,.5,1));picy(ex-1.0,3.199,1.7,.5,.6,-1,(.5,0,1,.5));LTS.append(('c1E',ex-2.2,1.6,2.45,16))
for x in(ex-12.8+i*.44 for i in range(58)):
    if not ex+1.0<x<ex+2.5:B((x,-5.22,0),(x+.09,-5.18,.95),'white',bev=0)
for z in(.25,.7):B((ex-12.8,-5.2,z),(ex+1.05,-5.17,z+.07),'white',bev=0);B((ex+2.55,-5.2,z),(ex+12.8,-5.17,z+.07),'white',bev=0)
for h_,m in((ex-11.5,'facg'),(ex+11.5,'facr')):
    wx(.5,h_-4.6,h_+4.6,0,5.2,m,-1);wy(h_-4.6 if h_>ex else h_+4.6,.5,4,0,5.2,m,-1 if h_>ex else 1);P([(h_-5,0,5.1),(h_+5,0,5.1),(h_+5,3.4,7.4),(h_-5,3.4,7.4)],'roof')
    for a in(-3.2,1.2):
        for z in(.9,3.4):B((h_+a,.40,z),(h_+a+1.4,.49,z+1.2),'white',bev=0);B((h_+a+.06,.385,z+.06),(h_+a+1.34,.40,z+1.14),'winx',bev=0)
LF=[];[LF.extend(blob_((x,-.55,.45),(.5,.35,.4),30)) for x in(ex-3.9,ex-2.2,ex-.6,ex+3.6)]
for x in(ex-6.6,ex+6.4):tube([(x,-3,-.1),(x,-3,.9),(x+.05,-3,1.9),(x,-3,2.8)],[.17,.12,.09,.05],'bark',10);LF.extend(blob_((x,-3,3.4),(1.3,1.3,1.2),190))
cards(LF,'foliage',.24,'c1E')
CY((ex-1.0+5.4,-6.6,0),(ex+4.4,-6.6,4.4),.045,'dark');CY((ex+4.4,-6.6,4.4),(ex+3.5,-6.6,4.6),.028,'dark');B((ex+3.1,-6.7,4.55),(ex+3.6,-6.5,4.64),'dark',bev=0);B((ex+3.13,-6.67,4.535),(ex+3.57,-6.53,4.55),'glow',bev=0);LTS.append(('c1Ex',ex+3.35,-6.6,4.45,130));LTS.append(('c1Ex',ex-9,-6.6,4.45,110))
# ================================================================ dynamické
def G(g):
    global GG;GG=g
G('c1dm') # dvere Mayinej izby: rám + krídlo, počiatok stred dole, čelom -y
B((-.47,-.03,0),(-.40,.02,2.048),'white',bev=.004);B((.40,-.03,0),(.47,.02,2.048),'white',bev=.004);B((-.47,-.03,2.05),(.47,.02,2.12),'white',bev=.004);B((-.40,-.012,.005),(.40,.01,2.05),'pnk2',bev=0)
for z0_,z1_ in((.12,.95),(1.08,1.92)):B((-.30,-.018,z0_),(.30,-.011,z1_),'white',bev=.003)
LA([(0,-.03),(.03,0),(0,.03)],'gold',c=(.33,-.045,1.0));sg1('maya',[(-.22,-.021,1.45),(.22,-.021,1.45),(.22,-.021,1.67),(-.22,-.021,1.67)])
G('c1dk') # dvierka kumbálu
B((-.40,-.03,0),(-.35,.02,1.448),'wd2',bev=.003);B((.35,-.03,0),(.40,.02,1.448),'wd2',bev=.003);B((-.40,-.03,1.45),(.40,.02,1.50),'wd2',bev=.003)
for i in range(7):B((-.35+i*.1,-.014,.01),(-.253+i*.1,.0,1.45),'wd' if i%2 else 'wd2',bev=.003)
for z in(.2,1.18):B((-.34,-.026,z),(.34,-.012,z+.09),'wd2',bev=.003)
B((.20,-.05,.74),(.33,-.024,.78),'metal',bev=.004);B((.27,-.06,.70),(.31,-.05,.82),'metal',bev=.004)
G('c1bn') # smetný kôš na kolieskach, čelom -y
bm=bmesh.new();v=[bm.verts.new(p) for p in((-.22,-.24,.08),(.22,-.24,.08),(.22,.22,.08),(-.22,.22,.08),(-.28,-.33,1.0),(.28,-.33,1.0),(.28,.30,1.0),(-.28,.30,1.0))]
for f in((3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):bm.faces.new([v[i] for i in f])
bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.02,segments=2,affect='EDGES');o=new('blk',bm);fin(o,'blk',GG)
B((-.30,-.35,1.0),(.30,.33,1.05),'blk',bev=.015);CY((-.24,.36,.98),(.24,.36,.98),.018,'dark');[CY((sg*.20,.24,.10),(sg*.28,.24,.10),.10,'rubb',n=22) for sg in(-1,1)];B((-.12,-.31,.55),(.12,-.285,.72),'ylw',bev=0)
G('c1tb');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.2)
for q in bm.verts:
    c=q.co;k=1+.10*noise.noise(c*9)+.05*noise.noise(c*22);q.co=Vector((c.x*k*.95,c.y*k*.9,(c.z*k*1.05+.20 if c.z<.13 else c.z*.9+.23)))
    if c.z>.17:q.co.x*=.45;q.co.y*=.45;q.co.z+=.05
o=new('blk',bm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));fin(o,'blk',GG)
G('c1gt') # smetiarske auto dĺžka 7.4, vpredu +y
bg=lambda a,b,m,bev=.03,**k:B(a,b,m,bev=bev,**k)
bg((-1.15,1.75,.75),(1.15,3.7,2.55),'orng',.10);bg((-1.10,1.75,.45),(1.10,3.72,.80),'dark',.03);B((-1.02,3.66,1.55),(1.02,3.725,2.40),'screen',bev=.03)
for sg in(-1,1):B((min(sg*1.10,sg*1.165),2.15,1.55),(max(sg*1.10,sg*1.165),3.35,2.35),'screen',bev=.02);B((min(sg*1.0,sg*1.2),3.70,.95),(max(sg*1.0,sg*1.2)-.0,3.74,1.12),'glow',bev=.005) if 0 else CY((sg*.82,3.70,1.0),(sg*.82,3.745,1.0),.11,'glow');B((min(sg*1.2,sg*1.36),3.3,1.75),(max(sg*1.2,sg*1.36),3.36,2.15),'dark',bev=.01)
bg((-1.2,-2.9,.85),(1.2,1.6,3.05),'trk',.06);[B((min(sg*1.19,sg*1.23),-2.7+i*.62,.95),(max(sg*1.19,sg*1.23),-2.62+i*.62,2.95),'trk',bev=.008) for sg in(-1,1) for i in range(8)]
B((-1.0,-3.6,.65),(1.0,-2.85,2.95),'trk',bev=.08);B((-.92,-3.72,.75),(.92,-3.50,1.55),'dark',bev=.02);B((-1.0,-3.72,1.55),(1.0,-3.5,1.68),'hivis',bev=.01)
for sg in(-1,1):
    B((min(sg*.95,sg*1.2),-3.75,.42),(max(sg*.95,sg*1.2),-3.35,.48),'steel',bev=.005);CY((sg*1.12,-3.55,.9),(sg*1.12,-3.55,2.2),.018,'hivis')
    for y in(2.75,-1.3,-2.35):CY((sg*.78,y,.48),(sg*1.12,y,.48),.48,'rubb',n=30);CY((sg*1.10,y,.48),(sg*1.135,y,.48),.24,'steel',n=20)
    p=[(1.236,-2.2,1.35),(1.236,1.0,1.35),(1.236,1.0,2.4),(1.236,-2.2,2.4)];q=p if sg>0 else [(-1.236,1.0,1.35),(-1.236,-2.2,1.35),(-1.236,-2.2,2.4),(-1.236,1.0,2.4)];sg1('truck',q)
    CY((sg*.85,-3.62,2.75),(sg*.85,-3.68,2.75),.09,'lred')
B((-.9,3.68,.62),(.9,3.76,.74),'steel',bev=.01);CY((0,2.7,2.55),(0,2.7,2.72),.10,'ylw')
G('c1pc') # policajné auto (rovnaký profil ako ostatné autá), vpredu +x
_c5=S5[S5.index("def car(x,y,yaw,m):"):S5.index("car(15.15,-17.5")];exec(_c5);car(0,0,0,'polb')
B((-.35,-.62,1.36),(.0,.62,1.42),'dark',bev=.01);B((-.33,.05,1.42),(-.03,.60,1.53),'lred',bev=.02);B((-.33,-.60,1.42),(-.03,-.05,1.53),'lblu',bev=.02)
for sg in(-1,1):p=[(-.85,sg*.874,.42),(.85,sg*.874,.42),(.85,sg*.874,.80),(-.85,sg*.874,.80)];sg1('police',p if sg<0 else [(.85,.874,.42),(-.85,.874,.42),(-.85,.874,.80),(.85,.874,.80)])
G('c1cl') # kukučkové hodiny Tucker, čelom -y, počiatok stred
B((-.13,-.02,-.17),(.13,.10,.13),'walnut',bev=.012);sg1('face',[(-.105,-.0215,-.14),(.105,-.0215,-.14),(.105,-.0215,.07),(-.105,-.0215,.07)])
for sg in(-1,1):o=box((min(0,sg*.21),-.055,.0),(max(0,sg*.21),.11,.022),'wd',GG,bev=.004);o.data.transform(Matrix.Translation(Vector((0,0,.245)))@Matrix.Rotation(sg*.62,4,'Y'))
P([(-.13,-.019,.13),(.13,-.019,.13),(.0,-.019,.235),(.0,-.019,.235)],'walnut') if 0 else B((-.075,-.018,.12),(.075,.08,.19),'walnut',bev=.004)
B((-.032,-.026,.09),(.032,-.018,.165),'dark',bev=.002);SPh=lambda x,y,z,r,m:LA([(r*math.sin(t),-r*math.cos(t)) for t in [k*math.pi/8 for k in range(9)]],m,c=(x,y,z),n=14);SPh(0,-.045,.125,.02,'ylw');LA([(.006,0),(0,.02)],'red',c=(0,-.068,.125))
for x,l in((-.05,.42),(.05,.30)):CY((x,.03,-.17),(x,.03,-.17-l),.0025,'gold',n=5);LA([(0,0),(.012,.01),(.017,.05),(.012,.10),(0,.12)],'gold',c=(x,.03,-.17-l-.12),n=12)
CY((0,.03,-.17),(0,.03,-.36),.003,'gold',n=5);CY((0,.02,-.38),(0,.035,-.38),.032,'gold',n=18)
for sg in(-1,1):SPh(sg*.14,-.01,.10,.024,'leaf' if 'leaf' in MAT else 'trk');SPh(sg*.125,-.015,-.16,.02,'leaf' if 'leaf' in MAT else 'trk')
G('c1vt');B((-.094,-.012,-.052),(.094,.012,.052),'blk',bev=.003);sg1('vhs',[(-.07,-.0125,-.02),(.07,-.0125,-.02),(.07,-.0125,.03),(-.07,-.0125,.03)]);[CY((x,-.0128,-.032),(x,-.0135,-.032),.012,'linen',n=14) for x in(-.045,.045)]
G('c1td') # krídlo terasových dverí .95
for q in((0,.09,0,2.13),(.86,.95,0,2.13),(.09,.86,0,.12),(.09,.86,2.03,2.13),(.09,.86,1.04,1.09)):B((q[0],-.02,q[2]),(q[1],.02,q[3]),'white',bev=0)
B((.09,-.004,.12),(.86,.004,2.03),'glass',bev=0);CY((.90,-.05,1.0),(.90,-.05,1.12),.01,'gold')
G('c1st');CY((0,0,0),(0,0,.80),.012,'walnut',n=10);tube([(0,0,.80),(0,-.02,.87),(0,-.07,.89),(0,-.12,.86)],[.012,.012,.012,.012],'walnut',8)
G('c1tr');B((-.20,-.14,0),(.20,.14,.012),'teal',bev=.006);[B((a,b,.012),(c,d_,.03),m,bev=.006) for a,b,c,d_,m in((-.18,-.12,-.02,.02,'wd2'),(.01,-.12,.17,-.01,'linen'),(.02,.01,.17,.12,'cush'))];LA([(0,0),(.03,0),(.035,.07),(0,.07)],'steel',c=(-.10,.08,.012),n=14)
G('c1hc');LA([(.112,0),(.122,.012),(.118,.045),(.125,.07),(.10,.092),(0,.10)],'polb',n=28);box((-.075,-.185,.004),(.075,-.095,.016),'dark',GG,bev=.01);box((-.018,-.128,.045),(.018,-.118,.08),'gold',GG,bev=.004) # čiapka
# ================================================================ spojenie
GR={}
for o in OB:GR.setdefault(o['g'],[]).append(o)
for g,os_ in GR.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
    if len(os_)>1:bpy.ops.object.join()
    bpy.context.object.name='zz_'+g
for g in GR:bpy.data.objects['zz_'+g].name=g
for g in GR:o=bpy.data.objects[g];o.data.calc_loop_triangles();print('TRI',g,len(o.data.loop_triangles),sorted(m.name for m in o.data.materials))
k=src.index("def lm(n,ang,mar):");exec(src[k:src.index("lm('shell'",k)])
for n,m in(('c1A',.0012),('c1B',.0012),('c1C',.0006),('c1D',.0012),('c1E',.0008)):lm(n,1.15,m);print('LM',n,flush=True)
json.dump(dict(sol=SOL[0],lt=LTS),open('/home/claude/g/c1.json','w'));bpy.ops.wm.save_as_mainfile(filepath='/home/claude/g/c1.blend');print('OK')
