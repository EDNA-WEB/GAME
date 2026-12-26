# atlas radnice (thsg) a mramorová dlažba (marb)
import re
s=open('pltex.py').read();exec(s[:s.index('Q=[]\n')]);b=s.index('def brd');exec('Q=[]\n'+s[b:s.index("try:\n")].split("brd(340")[0])
DG=(22,34,30);GD=(206,170,90);IV=(238,232,214);NV=(20,28,48);RDc=(168,34,28)
def plate(n,L,w=560,h=170,bg=(150,118,58),fg=(28,20,10)):
    im=Image.new('RGB',(w,h),bg);a=np.array(im,np.float32);r=np.random.default_rng(len(n)*7+w);a*=(.90+.16*np.linspace(1,0,h)[:,None,None]);a+=r.normal(0,4,(h,1,1));im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);d.rectangle((8,8,w-9,h-9),outline=fg,width=3);[d.ellipse((x-6,y-6,x+6,y+6),fill=(90,68,30)) for x in(24,w-24) for y in(24,h-24)]
    for t,y,f in L:d.text((w/2,y),t,font=f,fill=fg,anchor='mm')
    Q.append((n,im))
plate('mat',[('J. MATTHEWS',66,bl(82)),('LICENSING & PERMITS',126,bl(40))]);plate('may',[('MAYOR',66,bl(82)),('BY APPOINTMENT ONLY',126,bl(40))]);plate('rec',[('RECORDS OFFICE',84,bl(72))])
brd(700,130,NV,IV,[('COUNCIL CHAMBER',350,66,bl(92),None,'mm')],'cou');brd(620,190,RDc,IV,[('ARCHIVE',310,66,bl(104),None,'mm'),('AUTHORIZED PERSONNEL ONLY',310,146,bl(48),None,'mm')],'arc')
for i,(t,u) in enumerate((('PERMITS','Have your papers ready'),('TAXES','No, we cannot explain'),('COMPLAINTS','Closed since 1987'))):brd(560,170,NV,IV,[(str(i+1),70,86,an(120),GD,'mm'),(t,150,62,bl(74),None,'lm'),(u,150,124,cv(44),GD,'lm')],f'w{i+1}')
im=Image.new('RGB',(560,170),(12,8,8));d=ImageDraw.Draw(im);d.text((24,50),'NOW SERVING',font=bl(44),fill=(150,40,30),anchor='lm');d.text((536,96),'009',font=an(130),fill=(255,60,36),anchor='rm');Q.append(('now',im))
brd(300,360,IV,NV,[('TAKE A',150,70,bl(76),None,'mm'),('NUMBER',150,150,bl(76),None,'mm'),('and a seat.',150,230,cv(52),RDc,'mm'),('It will be a while.',150,300,cv(42),None,'mm')],'num')
brd(1000,120,(150,118,58),(34,24,10),[('ORDER  ·  PAPER  ·  PATIENCE',500,62,bl(88),None,'mm')],'mot')
im=Image.new('RGB',(620,620),(196,188,168));d=ImageDraw.Draw(im);d.ellipse((8,8,612,612),fill=DG);d.ellipse((30,30,590,590),outline=GD,width=10);d.ellipse((120,120,500,500),fill=(170,150,104));d.ellipse((132,132,488,488),fill=(28,44,62));d.polygon((150,400,260,240,330,330,400,200,470,400),fill=(70,92,80));d.rectangle((150,396,470,430),fill=(58,96,130));[d.polygon((x,410,x+22,330,x+44,410),fill=(24,46,34)) for x in(190,240,360)]
for k,ch in enumerate('CITY OF BLACKWOOD'):
    a=math.radians(-90+(k-8)*13);q=Image.new('L',(80,80));ImageDraw.Draw(q).text((40,40),ch,font=bl(66),fill=255,anchor='mm');q=q.rotate(-(k-8)*13,resample=3);im.paste(GD,(int(310+235*math.cos(a)-40),int(310+235*math.sin(a)-40)),q)
d.text((310,540),'EST. 1871',font=bl(50),fill=GD,anchor='mm');Q.append(('crs',im))
def port(n,skin,hair,suit,bg,yr,bald=0,must=0,spec=0): # olejový portrét starostu
    w,h=300,400;r=np.random.default_rng(len(yr)+sum(suit));yy,xx=np.mgrid[0:h,0:w].astype(np.float32);a=np.array(bg,np.float32)*(1.25-1.0*np.hypot((xx-130)/260,(yy-150)/320))[...,None]+r.normal(0,5,(h,w,1));im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((w*2,h*2));d=ImageDraw.Draw(im)
    d.polygon((40,800,70,600,200,520,400,520,530,600,560,800),fill=suit);d.polygon((250,500,350,500,330,680,300,740,270,680),fill=(226,222,210));d.polygon((290,540,312,540,324,700,300,740,278,700),fill=(120,30,28));d.rectangle((258,450,342,540),fill=tuple(int(c*.72) for c in skin));d.ellipse((192,190,408,500),fill=skin)
    if not bald:d.pieslice((180,150,420,430),178,362,fill=hair);d.ellipse((205,215,395,330),fill=skin)
    for sx in(-1,1):d.ellipse((300+sx*112-20,320,300+sx*112+20,390),fill=tuple(int(c*.86) for c in skin));d.ellipse((300+sx*48-22,322,300+sx*48+22,346),fill=(232,226,214));d.ellipse((300+sx*48-9,325,300+sx*48+9,345),fill=(44,34,26));d.line((300+sx*20,306,300+sx*80,298),fill=hair,width=11);bald and d.ellipse((300+sx*100-24,280,300+sx*100+24,340),fill=hair)
    d.polygon((296,330,318,402,280,404),fill=tuple(int(c*.84) for c in skin));d.line((262,440,340,440),fill=(130,64,54),width=8);must and d.polygon((240,432,300,408,360,432,300,428),fill=hair);spec and [d.ellipse((300+sx*48-36,300,300+sx*48+36,366),outline=(30,24,20),width=7) for sx in(-1,1)]
    a=np.array(im.filter(ImageFilter.GaussianBlur(4)).resize((w,h)),np.float32);Y,X=yy,xx;l=np.clip(1.12-.5*(X/w)-.22*(Y/h),.45,1.2);a*=l[...,None];s=gfl(r.normal(0,1,(h,w)),(1.2,4))*22;a+=s[...,None];im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));f=Image.new('RGB',(w+44,h+84),(120,88,40));dd=ImageDraw.Draw(f);dd.rectangle((8,8,w+35,h+75),outline=(190,150,80),width=5);f.paste(im,(22,22));dd.rectangle((70,h+34,w-26,h+70),fill=(196,160,84));dd.text(((w+44)/2,h+53),yr,font=bl(34),fill=(40,26,10),anchor='mm');Q.append((n,f))
from scipy.ndimage import gaussian_filter as gfl
port('p1',(206,160,126),(120,112,104),(34,36,44),(70,52,34),'1871 – 1902',must=1);port('p2',(196,146,112),(60,40,26),(52,42,36),(44,58,50),'1902 – 1948',bald=1,spec=1);port('p3',(214,172,140),(180,174,166),(28,34,54),(64,40,38),'1948 – 1981',must=1,bald=1);port('p4',(210,158,124),(82,54,34),(30,30,34),(58,56,70),'1981 – ?',spec=0)
m=Image.open('web/a/twmap.jpg').convert('RGB');m=m.resize((700,int(700*m.size[1]/m.size[0])));f=Image.new('RGB',(740,m.size[1]+40),(74,50,32));f.paste(m,(20,20));Q.append(('map',f))
im=Image.new('RGB',(700,440),(150,112,70));d=ImageDraw.Draw(im);r_=random.Random(4)
for t,x,y,w,h,c in(('LAWN MOWER SALE',20,20,200,120,IV),('LOST CAT\nReward: 5 €',250,24,150,170,(250,236,170)),('TOWN MEETING\nabout meetings',430,18,240,130,IV),('MISSING\nRon Grey',30,170,170,230,IV),('NO BALL GAMES\nNO SKATING\nNO NOISE',230,220,210,180,(240,200,196)),('Vote for the\nsame people again',470,180,200,210,(196,214,236))):d.rectangle((x+4,y+5,x+w+4,y+h+5),fill=(96,70,42));d.rectangle((x,y,x+w,y+h),fill=c);d.multiline_text((x+w/2,y+h/2),t,font=bl(34),fill=BK,anchor='mm',align='center',spacing=8);d.ellipse((x+w/2-7,y+4,x+w/2+7,y+18),fill=RDc)
Q.append(('nte',im))
def paper(n,w,h,f):im=Image.new('RGB',(w,h),(240,236,222));d=ImageDraw.Draw(im);f(d);Q.append((n,im))
def doc(d,ap=0):
    d.rectangle((14,14,466,626),outline=NV,width=4);d.text((240,56),'CITY OF BLACKWOOD',font=bl(40),fill=NV,anchor='mm');d.text((240,104),"DRIVER'S LICENSE",font=bl(66),fill=NV,anchor='mm');d.text((240,152),'SPECIAL PERMIT  27-B',font=bl(38),fill=RDc,anchor='mm')
    for i,(a,b) in enumerate((('Name','Zero'),('Age','old enough'),('Height','sufficient'),('Vehicle','any car'),('Valid until','further notice'))):d.text((40,214+i*52),a+':',font=bl(34),fill=NV,anchor='lm');d.text((190,212+i*52),b,font=cv(46),fill=(30,40,110),anchor='lm');d.line((186,234+i*52,440,234+i*52),fill=(150,150,150),width=2)
    d.text((40,520),'Approved by:',font=bl(34),fill=NV,anchor='lm');d.line((200,548,440,548),fill=NV,width=2)
paper('dc0',480,640,lambda d:doc(d))
def d1(d):doc(d);d.line([(206+i*4,530+14*math.sin(i*.9)*math.exp(-i/60)-i*.1) for i in range(52)],fill=(20,30,120),width=4)
paper('dc1',480,640,d1)
im=Q[-1][1].copy();st=Image.new('L',(420,150),0);dd=ImageDraw.Draw(st);dd.rounded_rectangle((6,6,413,143),16,outline=255,width=10);dd.text((210,76),'APPROVED',font=an(84),fill=255,anchor='mm');nz=np.random.default_rng(2).random((150,420));st=Image.fromarray((np.array(st)*(nz>.12)).astype(np.uint8)).rotate(14,expand=1,resample=3);im.paste((184,24,20),(40,330),st);Q.append(('dc2',im))
def tl_(d):d.rectangle((0,0,380,14),fill=RDc);d.text((190,62),'J. M.',font=cv(80),fill=(20,20,30),anchor='mm');d.text((190,122),'DO NOT COPY',font=cv(50),fill=RDc,anchor='mm')
paper('tap',380,160,tl_)
im=Image.new('RGB',(560,130),(18,18,20));d=ImageDraw.Draw(im);d.rectangle((40,24,330,66),fill=(4,4,5));d.rectangle((40,24,330,30),fill=(40,40,44));d.text((400,48),'0:00',font=dm(54),fill=(70,250,190),anchor='mm');[d.rounded_rectangle((40+i*58,86,84+i*58,108),5,fill=(52,52,56)) for i in range(5)];d.text((500,100),'VHS',font=bl(40),fill=(150,150,156),anchor='mm');Q.append(('vcr',im))
brd(420,130,IV,BK,[('BACK SOON',210,48,bl(70),None,'mm'),('since Tuesday',210,102,cv(42),None,'mm')],'bck');brd(300,90,IV,BK,[('OUT OF ORDER',150,46,bl(56),RDc,'mm')],'ooo');brd(360,120,(40,44,40),IV,[('STAIRS',180,62,bl(84),None,'mm')],'str')
for i,t in enumerate(('A – D','E – K','L – P','Q – Z')):brd(220,90,IV,BK,[(t,110,46,bl(66),None,'mm')],f's{i}')
brd(420,150,IV,BK,[('SHELF 13',210,50,bl(76),None,'mm'),('nothing here',210,112,cv(46),None,'mm')],'s13')
brd(360,260,IV,BK,[('EMPLOYEE',180,44,bl(54),None,'mm'),('OF THE MONTH',180,94,bl(54),None,'mm'),('nobody',180,180,cv(80),RDc,'mm')],'eom')
SH=dict(cou=.75,arc=.75,w1=.7,w2=.7,w3=.7,crs=.85,may=.75,rec=.75,p1=.85,p2=.85,p3=.85,p4=.95,map=.8,nte=.75,num=.8,mot=.9,eom=.8,now=.8)
Q=[(n,q.resize((round(q.size[0]*SH[n]),round(q.size[1]*SH[n])),3) if n in SH else q) for n,q in Q]
pack('thsg',Q,(70,60,48))
# mramor: šachovnica 2×2
n=1024;r=np.random.default_rng(5);yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
def tn(s):q=gfl(r.normal(0,1,(n,n)),s,mode='wrap');return q/q.std()
f=tn(60)+.6*tn(26)+.35*tn(11);v=np.exp(-np.abs(tn(38)+.5*tn(14)+.25*tn(6))*9);v2=np.exp(-np.abs(tn(30)+.5*tn(10))*14);A=np.stack([226+7*f-70*v*.6-30*v2]*3,-1)*np.array([1,.975,.93]);B=np.stack([40+4*f+92*v*.55+40*v2]*3,-1)*np.array([1,.98,.92])
k=((xx//512+yy//512)%2)[...,None];a=np.where(k>0,B,A);e=np.minimum(np.minimum(xx%512,511-xx%512),np.minimum(yy%512,511-yy%512))[...,None];a=np.where(e<2.5,a*.45+30,a);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('rt/marb.jpg',quality=92);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('web/a/marb.jpg',quality=88)
