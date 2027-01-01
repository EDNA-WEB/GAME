# textúry školskej chodby -> rt/ch_* (vlastné kresby)
src=open('kutex.py').read();exec(src[:src.index("if want('flr')")])
AN='/home/claude/g/fnt/anton.ttf';fnt=lambda k:next(f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if k in f);SE,SA=fnt('DejaVuSerif-Bold'),fnt('DejaVuSans-Bold')
rg=np.random.default_rng(7)
# ---- dvierka skriniek: 8 kusov 256 x 1024
W,H=2048,1024;y,x=np.mgrid[0:H,0:W].astype(np.float32);f=np.tile(fbm(1024,6,4,301),(1,2));f2=np.tile(fbm(1024,6,14,302),(1,2));f3=np.tile(fbm(1024,4,2,303),(1,2));sx=cv2.resize(rg.random((H,64)).astype(np.float32),(W,H))
c=np.zeros((H,W,3),np.float32);ht=np.zeros((H,W),np.float32);cols=['4a7472','456f70','4d7670','486e6c','4a7472','426a6b','82392d','7a352c']
for i,k in enumerate(cols):c[:,i*256:(i+1)*256]=hx(k)
c*=(.78+.42*f)[...,None];c*=(1+.05*(sx-.5))[...,None]
u=(x%256)/256;v=y/1024;e=np.minimum(np.minimum(u,1-u)*256,np.minimum(v,1-v)*1024)
c*=(1-.30*np.clip((v-.72)/.28,0,1)*f3*1.6)[...,None];c*=(.86+.14*np.clip(e/22,0,1))[...,None]
c=c*(1+.16*np.exp(-((u-.32)/.13)**2)*(1-v*.5))[...,None]
ch=np.clip((f2-.665-.05*np.clip(e/14,0,1)+.07*(v>.90))*30,0,1);c=c*(1-ch[...,None])+hx('54503f')*(.6+.7*f)[...,None]*ch[...,None];ht-=ch*1.5
I=Image.fromarray(np.clip(c[...,::-1],0,255).astype(np.uint8));D=ImageDraw.Draw(I)
def sc(n,col,s=5): # škrabance
    r=np.random.default_rng(s)
    for _ in range(n):
        a,b=r.uniform(0,W),r.uniform(260,1000);l=r.uniform(8,46);t=r.normal(.2,.5);D.line((a,b,a+l*math.cos(t),b+l*math.sin(t)),fill=col,width=1)
sc(150,(168,182,170));sc(70,(40,48,46),9)
def T_(cx,cy,s,k,col,fn=AN,rot=0):
    F=ImageFont.truetype(fn,k);b=F.getbbox(s);g=Image.new('L',(b[2]+20,b[3]+20),0);ImageDraw.Draw(g).text((10,10),s,font=F,fill=255);g=g.rotate(rot,expand=True,resample=Image.BICUBIC);I.paste(Image.new('RGB',g.size,col),(int(cx-g.width/2),int(cy-g.height/2)),g)
def ro(cx,cy,r,col,o=(240,236,224)):D.ellipse((cx-r-3,cy-r-3,cx+r+3,cy+r+3),fill=o);D.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
X=4*256
ro(X+80,560,30,(212,160,50));D.ellipse((X+68,548,X+74,556),fill=(30,30,30));D.ellipse((X+86,548,X+92,556),fill=(30,30,30));D.arc((X+62,548,X+98,582),200,340,fill=(30,30,30),width=3)
D.rounded_rectangle((X+118,600,X+216,650),6,fill=(236,228,206));T_(X+167,622,'KEEP OUT',22,(150,40,30),rot=0)
D.polygon([(X+170,440),(X+186,474),(X+186,520),(X+154,520),(X+154,474)],fill=(228,224,210));D.polygon([(X+154,505),(X+138,532),(X+154,526)],fill=(170,50,40));D.polygon([(X+186,505),(X+202,532),(X+186,526)],fill=(170,50,40));D.ellipse((X+162,474,X+178,490),fill=(70,110,130))
X=5*256;T_(X+128,640,'ROCKETS\nARE DUMB'.split('\n')[0],38,(214,206,184),rot=8);T_(X+132,690,'ARE DUMB',34,(214,206,184),rot=5);T_(X+120,800,'says who?',17,(222,190,90),SA,rot=-6)
X=7*256;ro(X+176,500,32,(44,62,92));T_(X+176,496,'W',40,(224,176,70));D.rounded_rectangle((X+34,610,X+130,674),5,fill=(222,206,150));T_(X+82,630,'BLACKWOOD',17,(60,50,40));T_(X+82,654,'WOLVES',21,(150,40,30))
X=2*256;D.rounded_rectangle((X+60,450,X+190,540),4,fill=(232,226,208));[D.line((X+72,466+i*12,X+(178 if i%3 else 150),466+i*12),fill=(120,124,150),width=2) for i in range(6)];D.rectangle((X+106,440,X+144,456),fill=(206,196,150))
a=np.asarray(I).astype(np.float32)[...,::-1].copy();a*=(.90+.2*f2)[...,None];wr('ch_lkr',a,91)
d=bl(np.random.default_rng(77).normal(0,1,(1024,1024)).astype(np.float32),26);d=np.tile(d/np.abs(d).max(),(1,2));h=ht*1.4+d*6*np.clip(e/30,0,1)+f2*.5;n=nrm(h,.7);wr('ch_lkr_n',cv2.resize(n,(1024,512),interpolation=cv2.INTER_AREA),88)
# ---- tabuľky, nápisy, plagáty 2048 x 2048
S=2;I=Image.new('RGB',(4096,4096),(90,70,50));D=ImageDraw.Draw(I)
def t(cx,cy,s,k,col,fn=AN):F=ImageFont.truetype(fn,k*S);D.text((cx*S,cy*S),s,font=F,fill=col,anchor='mm')
def fit(cx,cy,s,k,w,col,fn=AN):
    while ImageFont.truetype(fn,k*S).getlength(s)>w*S:k-=1
    t(cx,cy,s,k,col,fn)
def R_(a,b,c_,d,fill,o=None,w=2,r=0):D.rounded_rectangle((a*S,b*S,c_*S,d*S),r*S,fill=fill,outline=o,width=w*S)
CR=(238,228,200);GR=(34,62,52);RD=(118,36,28)
P1=['101','102','103','104','201','202','203','204','PRINCIPAL','STAFF ROOM','BOYS','JANITOR','NURSE','DETENTION','LIBRARY','SCIENCE LAB','CLUB ROOM','EXIT','FIRE','PUSH']
for i,s in enumerate(P1):
    a,b=(i%8)*256,(i//8)*128;bg=RD if s in('EXIT','FIRE') else GR;R_(a,b,a+256,b+128,bg);R_(a+7,b+7,a+249,b+121,bg,CR,4,8);fit(a+128,b+62,s,84,190,CR);[D.ellipse(((a+q-5)*S,(b+w-5)*S,(a+q+5)*S,(b+w+5)*S),fill=(150,122,66),outline=(50,40,24)) for q in(18,238) for w in(18,110)]
def board(a,b,w,h,s,k):R_(a,b,a+w,b+h,(40,58,50));R_(a+10,b+10,a+w-10,b+h-10,(40,58,50),(196,154,78),4,6);fit(a+w/2+2,b+h/2+3,s,k,w-60,(20,26,22),SE if len(s)>10 else AN);fit(a+w/2,b+h/2-3,s,k,w-60,(214,172,92),SE if len(s)>10 else AN)
board(0,400,1100,160,'BLACKWOOD SCHOOL',92);board(1110,400,440,160,'GYM',120);board(1560,400,488,160,'CAFETERIA',110)
def pp(i,bg,o=(30,30,30)):a,b=(i%6)*341,580+(i//6)*480;R_(a,b,a+334,b+470,bg);R_(a+12,b+12,a+322,b+458,bg,o,3);return a,b
a,b=pp(0,(158,54,38),CR);t(a+167,b+84,'NO',110,CR);t(a+167,b+190,'RUNNING',78,CR)
D.ellipse(((a+130)*S,(b+262)*S,(a+160)*S,(b+292)*S),fill=CR);D.line([((a+q)*S,(b+w)*S) for q,w in((150,296),(170,345),(140,385),(110,380))],fill=CR,width=16*S,joint='curve');D.line([((a+q)*S,(b+w)*S) for q,w in((170,345),(208,372),(214,412))],fill=CR,width=16*S,joint='curve');D.line([((a+q)*S,(b+w)*S) for q,w in((120,322),(155,308),(196,330),(222,306))],fill=CR,width=12*S,joint='curve');t(a+167,b+436,'unless Principal Crane is behind you',13,CR,SA)
a,b=pp(1,(56,48,84),(224,186,96));t(a+167,b+80,'SPRING',84,(228,190,100));t(a+167,b+176,'DANCE',92,(228,190,100));[D.line(((a+60+q*36)*S,(b+250)*S,(a+60+q*36)*S,(b+300+(q*37)%50)*S),fill=(200,190,220),width=2*S) or D.regular_polygon(((a+60+q*36)*S,(b+306+(q*37)%50)*S,13*S),5,rotation=q*20,fill=(228,190,100)) for q in range(7)];t(a+167,b+396,'Friday, school gym',19,CR,SA);t(a+167,b+428,'Bring your own friend',14,CR,SA)
a,b=pp(2,(34,46,70),(214,166,64));t(a+167,b+88,'GO',110,(224,176,70));t(a+167,b+200,'WOLVES!',88,(224,176,70));D.polygon([((a+q)*S,(b+w)*S) for q,w in((97,270),(125,300),(209,300),(237,270),(232,345),(167,412),(102,345))],fill=(170,176,184));D.polygon([((a+q)*S,(b+w)*S) for q,w in((128,330),(152,342),(130,348))],fill=(224,176,70));D.polygon([((a+q)*S,(b+w)*S) for q,w in((206,330),(182,342),(204,348))],fill=(224,176,70));D.ellipse(((a+156)*S,(b+386)*S,(a+178)*S,(b+404)*S),fill=(30,30,34));t(a+167,b+438,'Home game Saturday',16,CR,SA)
a,b=pp(3,(44,92,84),CR);t(a+167,b+76,'SCIENCE',82,CR);t(a+167,b+166,'CLUB',88,CR);D.polygon([((a+q)*S,(b+w)*S) for q,w in((150,240),(184,240),(184,300),(236,394),(98,394),(150,300))],fill=(214,224,214));D.polygon([((a+q)*S,(b+w)*S) for q,w in((128,340),(206,340),(228,388),(106,388))],fill=(206,140,50));[D.ellipse(((a+q-w)*S,(b+z-w)*S,(a+q+w)*S,(b+z+w)*S),fill=(236,196,110)) for q,z,w in((150,360,7),(176,372,9),(190,352,5))];t(a+167,b+424,'We are not weird. Ask Lin.',15,CR,SA)
a,b=pp(4,(230,222,200),(40,40,40));t(a+167,b+80,'CHESS',100,(34,32,32));t(a+167,b+176,'TODAY',84,(150,44,32));[D.rectangle(((a+87+q*40)*S,(b+250+w*40)*S,(a+127+q*40)*S,(b+290+w*40)*S),fill=(50,46,42) if (q+w)%2 else (206,190,156)) for q in range(4) for w in range(4)];t(a+167,b+436,'Room 203. Quietly.',16,(40,40,40),SA)
a,b=pp(5,(206,168,104),(80,50,28));t(a+167,b+66,'LOST',90,(60,36,22));t(a+167,b+144,'ONE HAMSTER',44,(60,36,22));D.ellipse(((a+87)*S,(b+206)*S,(a+247)*S,(b+356)*S),fill=(170,104,50),outline=(60,36,22),width=3*S);[D.ellipse(((a+q-18)*S,(b+192)*S,(a+q+18)*S,(b+228)*S),fill=(150,88,42),outline=(60,36,22),width=3*S) for q in(112,222)];[D.ellipse(((a+q-7)*S,(b+262)*S,(a+q+7)*S,(b+276)*S),fill=(20,16,14)) for q in(140,194)];D.ellipse(((a+130)*S,(b+284)*S,(a+204)*S,(b+338)*S),fill=(236,214,176));D.ellipse(((a+160)*S,(b+288)*S,(a+174)*S,(b+298)*S),fill=(120,50,44));t(a+167,b+392,'Answers to Gary',24,(60,36,22),SA);t(a+167,b+426,'Bites.',16,(60,36,22),SA)
# erb do dlažby 480 + obrázky do rámov
cx,cy=256,1320;E_=lambda r,f_,o=None,w=0:D.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),fill=f_,outline=o,width=w*S)
E_(250,(176,138,70));E_(238,(36,62,54));E_(172,(176,138,70));E_(164,(206,192,158))
s='BLACKWOOD SCHOOL  *  SINCE 1911  *  '
for i,q in enumerate(s):
    F=ImageFont.truetype(AN,46*S);g=Image.new('L',(80*S,80*S),0);ImageDraw.Draw(g).text((40*S,40*S),q,font=F,fill=255,anchor='mm');an=2*math.pi*i/len(s)-1.3;g=g.rotate(-math.degrees(an),resample=Image.BICUBIC);I.paste(Image.new('RGB',g.size,(214,176,96)),(int((cx+204*math.sin(an)-40)*S),int((cy-204*math.cos(an)-40)*S)),g)
D.polygon([((cx+q)*S,(cy+w)*S) for q,w in((-80,-100),(-46,-66),(46,-66),(80,-100),(76,-6),(0,84),(-76,-6))],fill=(52,58,64));D.polygon([((cx+q)*S,(cy+w)*S) for q,w in((-50,-20),(-20,-4),(-46,2))],fill=(200,150,60));D.polygon([((cx+q)*S,(cy+w)*S) for q,w in((50,-20),(20,-4),(46,2))],fill=(200,150,60));D.polygon([((cx+q)*S,(cy+w)*S) for q,w in((-26,30),(26,30),(0,82))],fill=(150,154,152));D.ellipse(((cx-12)*S,(cy+58)*S,(cx+12)*S,(cy+78)*S),fill=(20,20,22));t(cx,cy+126,'WE TRY',36,(120,36,28))
def fr(x0,y0,w,h,fn):
    g=Image.new('RGB',(w*S,h*S));fn(ImageDraw.Draw(g),w*S,h*S);I.paste(g,(x0*S,y0*S))
def hills(d,w,h,sky,cs,seed):
    r=np.random.default_rng(seed)
    for i in range(h):k=i/h;d.line((0,i,w,i),fill=tuple(int(sky[0][q]*(1-k)+sky[1][q]*k) for q in range(3)))
    for j,c_ in enumerate(cs):
        ph=r.uniform(0,6);b_=h*(.45+.16*j);d.polygon([(0,h)]+[(q,b_+h*.05*math.sin(q/w*7+ph)+h*.025*math.sin(q/w*19+ph*2)) for q in range(0,w+8,8)]+[(w,h)],fill=c_)
def p1(d,w,h):hills(d,w,h,((92,108,122),(206,172,120)),[(92,98,96),(66,80,70),(44,58,48)],3);d.rectangle((w*.40,h*.46,w*.72,h*.70),fill=(112,62,46));d.polygon([(w*.38,h*.46),(w*.56,h*.32),(w*.74,h*.46)],fill=(52,46,46));[d.rectangle((w*(.43+.07*i),h*.52,w*(.46+.07*i),h*.60),fill=(232,196,110)) for i in range(4)];d.rectangle((w*.545,h*.20,w*.575,h*.40),fill=(80,70,62))
def p2(d,w,h):hills(d,w,h,((60,70,96),(196,120,84)),[(74,72,86),(50,56,62),(34,40,42)],8);d.ellipse((w*.66,h*.14,w*.76,h*.14+w*.10),fill=(238,224,184))
def p3(d,w,h):hills(d,w,h,((150,170,176),(222,206,160)),[(120,132,110),(88,104,76),(64,78,54)],14);[(d.rectangle((w*q-6,h*.55,w*q+6,h*.80),fill=(60,44,32)),d.ellipse((w*q-52,h*.30,w*q+52,h*.62),fill=(150,84,36))) for q in(.18,.32,.84)]
def man(coat,hair,skin,bg,ol=0):
    def g(d,w,h):
        d.rectangle((0,0,w,h),fill=bg);d.ellipse((w*.10,h*.66,w*.90,h*1.5),fill=coat);d.polygon([(w*.42,h*.70),(w*.58,h*.70),(w*.50,h*.90)],fill=(222,214,196));d.ellipse((w*.30,h*.20,w*.70,h*.72),fill=skin);d.pieslice((w*.27,h*.13,w*.73,h*.62),180,360,fill=hair);[d.ellipse((w*q-7,h*.45,w*q+7,h*.45+14),fill=(26,22,20)) for q in(.42,.58)];d.line((w*.43,h*.60,w*.57,h*.60),fill=(100,52,44),width=6)
        if ol:d.polygon([(w*.38,h*.56),(w*.62,h*.56),(w*.58,h*.74),(w*.42,h*.74)],fill=hair)
    return g
fr(520,1060,360,240,p1);fr(520,1310,360,240,p2);fr(890,1060,360,240,p3)
fr(890,1310,180,240,man((60,40,34),(150,146,138),(206,166,134),(70,62,46),1));fr(1080,1310,180,240,man((40,52,66),(70,46,32),(212,172,140),(58,66,58)));fr(1270,1310,180,240,man((78,34,40),(176,150,96),(220,182,150),(66,56,52)))
R_(1270,1060,1450,1300,(232,226,206),(120,40,30),4);[t(1360,1090+i*24,q,15 if i else 22,(120,40,30) if not i else (50,48,60),SA) for i,q in enumerate(('RULES','No running.','No shouting.','No rockets.','No, really.','No rockets.','- P. Crane'))]
a=np.asarray(I.resize((2048,2048),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(2048,6,6,401);f2=fbm(2048,6,30,402);a*=(.80+.34*f)[...,None];k=np.clip((f2-.74)*20,0,1)[...,None]*.4;a=a*(1-k)+hx('5a4632')*k;wr('ch_sgn',a,90)
