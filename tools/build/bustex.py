# nápisy školského autobusu -> rt/by_sgn.jpg (2048)
src=open('hosntex.py').read();exec(src[:src.index("sg(0,0,760,150")])
Y=(244,172,14);K=(22,22,22);I.paste(Y,(0,0,4096,4096))
t(700,90,'SCHOOL  BUS',190,K);                                   # 0,0,1400,180
t(700,250,'BLACKWOOD  SCHOOL  DISTRICT',92,K)                    # 0,190,1400,310
t(1560,90,'13',170,K)                                            # 1420,0,1700,180
t(480,370,'EMERGENCY  DOOR',92,(160,30,24))                      # 0,320,960,420
t(480,470,'STOP WHEN RED LIGHTS FLASH',60,K)                     # 0,430,960,510
# stopka
import math as _m
def oc(cx,cy,r,f):D.polygon([((cx+r*_m.cos(_m.pi/8+i*_m.pi/4))*S,(cy+r*_m.sin(_m.pi/8+i*_m.pi/4))*S) for i in range(8)],fill=f)
R_(1420,190,2040,810,(150,24,20));oc(1730,500,300,(238,234,224));oc(1730,500,278,(178,26,22));t(1730,500,'STOP',210,(240,236,226))
# tabuľa nad čelným sklom (vnútri)
R_(0,530,1400,730,CR);R_(10,540,1390,720,CR,(34,32,30),5,10);t(700,590,'NO STANDING · NO SPITTING · NO ROCKETS',62,(150,42,32));t(700,675,'your driver is watching. your driver does not like you.',34,BK,SE)
# núdzový východ
R_(0,750,700,870,(160,30,24));t(350,812,'EMERGENCY EXIT',92,(240,236,226))
# lekárnička
R_(720,750,960,990,(226,224,214));R_(815,780,865,960,(170,30,26));R_(750,845,930,895,(170,30,26))
# budík (prístroj)
for i,(s_,a) in enumerate((('MPH',-.6),('OIL',.4),('FUEL',1.1),('AIR',-.2))):
    x=130+i*250;y=1130;E_(x,y,118,118,(20,20,20),(150,148,140),6)
    for j in range(25):
        w=-2.3+4.6*j/24;q=92 if j%4 else 84;L_([(x+q*_m.sin(w),y-q*_m.cos(w)),(x+104*_m.sin(w),y-104*_m.cos(w))],(228,222,200),3 if j%4 else 5)
    L_([(x,y),(x+84*_m.sin(a),y-84*_m.cos(a))],(220,70,40),6);E_(x,y,10,10,(40,40,40));t(x,y+52,s_,30,(228,222,200))
# ŠPZ
R_(1020,1010,1400,1200,(232,228,214),(40,60,110),6,16);t(1210,1052,'BLACKWOOD',34,(40,60,110));t(1210,1126,'SB 0013',100,(40,60,110))
a=np.asarray(I.resize((2048,2048),Image.LANCZOS)).astype(np.float32)[...,::-1].copy();f=fbm(2048,6,6,711);a*=(.90+.16*f)[...,None];wr('by_sgn',a,90)
# potah sedadiel: tmavozelená koženka s prešívaním a prasklinami
n=512;v=np.zeros((n,n,3),np.float32)+np.array([74,108,84],np.float32);g1=fbm(n,5,5,31);g2=fbm(n,40,40,32);v*=(.82+.3*g1+.12*(g2-.5))[...,None]
c=np.clip(fbm(n,8,30,33)-.66,0,1)[...,None]*3;v=v*(1-c*.5)+np.array([130,160,168],np.float32)*c*.5
for x in range(0,n,128):v[:,x:x+3]*=.55;v[:,x+5:x+7]*=1.18
wr('by_vin',v,90);print('ok')
