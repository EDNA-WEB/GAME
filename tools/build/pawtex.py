# tabule a obrazy záložne -> rt/pw_sgn.jpg (2048)
src=open('hosntex.py').read();exec(src[:src.index("sg(0,0,760,150")])
I.paste((96,84,66),(0,0,4096,4096));GO=(196,148,66)
R_(0,0,1000,266,(40,26,18));R_(12,12,988,254,(40,26,18),GO,5,12);t(500,110,'FAIR FRED',128,GO);t(500,212,'we buy it. we do not ask.',38,CR,SE)
def sky(x0,y0,w,h,A,B):
    for i in range(h*S):k=i/(h*S);D.line((x0*S,y0*S+i,(x0+w)*S,y0*S+i),fill=tuple(int(a*(1-k)+b*k) for a,b in zip(A,B)))
sky(0,280,600,420,(70,84,96),(206,160,104)) # loď na mori
for j in range(40):q=random.Random(j);y=560+j*3.5;L_([(q.randint(0,560),y),(q.randint(0,560)+30,y)],(60+j,84+j,92),3)
D.polygon([(p*S,q*S) for p,q in((170,560),(430,560),(390,612),(220,612))],fill=(58,36,24));L_([(300,560),(300,360)],(50,32,22),7);D.polygon([(p*S,q*S) for p,q in((306,372),(306,540),(420,540))],fill=(222,208,176));D.polygon([(p*S,q*S) for p,q in((294,392),(294,540),(196,540))],fill=(206,188,150))
sky(610,280,390,250,(52,70,58),(120,130,86));E_(805,400,70,82,(206,164,130));D.polygon([(p*S,q*S) for p,q in((690,530),(720,478),(890,478),(920,530))],fill=(38,34,40));E_(805,332,76,30,(60,42,30));E_(782,396,6,7,BK);E_(828,396,6,7,BK);L_([(780,440),(805,432),(830,440)],(120,60,50),6)
sky(0,720,600,420,(168,178,170),(96,120,80));[D.polygon([((x)*S,1140*S),((x+110)*S,(820+i*26)*S),((x+240)*S,1140*S)],fill=(74+i*10,92+i*8,72)) for i,x in enumerate((-40,140,300,440))]
R_(1010,0,1610,450,CR);R_(1022,12,1598,438,CR,RD,6,10);t(1310,90,'NO REFUNDS',96,RD);t(1310,190,'NO RECEIPTS',74,BK);t(1310,280,'NO POLICE',84,BK);t(1310,380,'no crying',40,RD,SE)
R_(1010,460,1610,910,(30,46,40));R_(1022,472,1598,898,(30,46,40),GO,5,10);t(1310,550,'WE BUY',92,CR);t(1310,650,'GOLD · CLOCKS',62,GO);t(1310,730,'GUITARS · TEETH',62,GO);t(1310,830,'anything that fits the door',30,CR,SE)
a=np.asarray(I.resize((2048,2048),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(2048,6,6,611);f2=fbm(2048,6,30,612);a*=(.78+.36*f)[...,None];k=np.clip(f2-.62,0,1)[...,None]*2.;a=a*(1-k*.5)+np.array([36,60,90],np.float32)*k*.5;a=a[:1200,:1640];a=cv2.resize(a,(1024,1024)) if 0 else a
b=np.zeros((2048,2048,3),np.float32)+60;b[:1200,:1640]=a;wr('pw_sgn',b,90)
