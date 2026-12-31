# Nová veľká mapa (návrh): ostrejšia, 4 body na meter, dve farebné verzie. Dáta sú tie isté ako pri modeli mesta (lay.py, town_ok.json).
import sys,json;sys.path.insert(0,'/home/claude/g/town')
from lay import *
from PIL import Image,ImageDraw,ImageFilter
PAL=dict(
 dark=dict(land=(62,65,69),wood=(48,62,54),lawn=(62,88,66),water=(32,66,92),shore=(48,88,114),case=(38,40,44),road=(142,146,152),main=(200,170,98),mcase=(38,35,28),dirt=(92,78,62),h=(86,88,92),s=(98,100,106),c=(126,123,138),out=(44,46,50),plaza=(92,90,86),pave=(80,82,86),sh=.55,key=(196,130,58)),
 light=dict(land=(214,210,196),wood=(160,180,142),lawn=(150,186,128),water=(120,168,196),shore=(150,190,210),case=(172,166,150),road=(252,250,244),main=(246,204,92),mcase=(176,138,48),dirt=(184,154,112),h=(196,184,166),s=(184,176,166),c=(160,150,166),out=(140,132,118),plaza=(224,214,196),pave=(190,188,182),sh=.8,key=(214,130,56)))
K=6;w,h=1100*K,820*K;P=lambda c:[((x-X0)*K,(Y1-y)*K) for x,y in c]
gx,gy=np.meshgrid(np.arange(X0,X1,1.),np.arange(Y1,Y0,-1.));zr=hr(gx,gy);wt=hh(gx,gy)<-.13
sh=np.clip((np.roll(zr,1,1)-np.roll(zr,-1,1))*.16,-.22,.22);sh[:,:2]=sh[:,-2:]=0
J=json.load(open('/home/claude/g/town_ok.json'))
for name,C in PAL.items():
    im=Image.new('RGB',(w,h),C['land'])
    def ply(G,c):
        global im
        m=Image.new('L',(w,h),0);e=ImageDraw.Draw(m)
        for g in(G.geoms if hasattr(G,'geoms') else [G]):
            if g.geom_type=='Polygon':
                e.polygon(P(g.exterior.coords),fill=255);[e.polygon(P(r.coords),fill=0) for r in g.interiors]
        im.paste(c,mask=m)
    ply(FOR.buffer(-14).buffer(14).difference(rivA),C['wood'])
    a=np.asarray(im).astype(np.float32);s2=np.asarray(Image.fromarray((sh*400+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)).resize((w,h),Image.BICUBIC)).astype(np.float32);a*=(1+(s2-128)/400*C['sh'])[...,None];im=Image.fromarray(a.clip(0,255).astype(np.uint8));del a
    lake=campz(*np.meshgrid(np.arange(-496,-364,1.),np.arange(219,96,-1.)))<-.13;m=Image.new('L',(1100,820),0);m.paste(Image.fromarray((lake*255).astype(np.uint8)),(int(-496-X0),int(Y1-219)))
    def soft(m,t):return m.filter(ImageFilter.GaussianBlur(1.6)).resize((w,h),Image.BICUBIC).point(lambda v:255 if v>t else 0)
    rv=rivA.buffer(6).buffer(-6);ply(rv.buffer(1.6),C['shore']);im.paste(C['shore'],mask=soft(m,70));ply(rv,C['water']);im.paste(C['water'],mask=soft(m,128))
    ply(box(-286,76,-242,148),C['lawn']);ply(box(-286,10,-238,62),C['lawn']);ply(box(278,29,308,55),C['water']);ply(box(407,18,455,74),C['pave']);ply(box(403,-90,459,-22),C['dirt']);ply(Point(302,336).buffer(17),C['pave'])
    ply(box(100,-203,262,-112),C['pave']);ply(box(-46,-3,46,60),C['pave'])
    ext=[box(-46,-4.5,46,4.5),box(100,-210,250,-203.2),box(-279.6,-195,-273.8,-104)]
    ply(unary_union([dirt]+[LineString(smo(p)).buffer(q/2+.3) for p,q in XTR]),C['dirt'])
    R_=unary_union([road]+ext+[LineString(p).buffer(q/2,cap_style=2) for p,q in XRD]).buffer(.8);main=buf(ln(RD[0]),5.2).intersection(WORLD)
    ply(R_.buffer(1.8),C['case']);ply(R_,C['road']);ply(main.buffer(1.4),C['mcase']);ply(main,C['main'])
    ply(box(-138,-88,-69,-8),C['plaza']);[ply(box(-103.5+a_,-48+b,-103.5+c,-48+e),C['lawn']) for a_,b,c,e in((-32,-38,-9,-9),(9,-38,32,-9),(-32,9,-9,38),(9,9,32,38))]
    d=ImageDraw.Draw(im);rl=C['out'] if name=='light' else (96,96,98)
    d.line(P([(300,-400),(300,-112)]),fill=rl,width=8);[d.line(P([(297.4,y),(302.6,y)]),fill=rl,width=4) for y in range(-400,-112,6)]
    def bl(b,c):x0,y0,x1,y1=b;d.rectangle(((x0-X0)*K,(Y1-y1)*K,(x1-X0)*K,(Y1-y0)*K),fill=c,outline=C['out'],width=4)
    for b in J['bld']:bl(b[:4],C[b[4]])
    for b in((-18,19,18,41),(122.7,-180.3,144.8,-157.7),(144.8,-181.7,205.2,-160.7),(205.2,-180.3,225.3,-160.7),(-106.4,-50.9,-100.6,-45.1)):bl(b,C['c'])
    for q in((-64.1,-53.4,-51.9,-44.6),(-48.2,-53.4,-35.8,-44.6),(-31.6,-53.4,-20.4,-44.6),(-15.4,-53.4,-4.6,-44.6),(2.5,-53.4,13.5,-44.6),(18.4,-53.4,29.6,-44.6),(33.2,-53.4,46.8,-44.6),(49.2,-53.4,62.8,-44.6)):bl((q[0]+175,q[1]-170,q[2]+175,q[3]-170),C['h'])
    for q in((-2.8,-11.6,6,2.5),(19.9,-30.4,26.7,-22.1),(20.2,-21.6,27.1,-12.9),(19.9,-12.4,26.7,-4.2),(20,6.1,26.9,13.4),(20,-38.8,26.9,-31.1),(1.1,-38.3,7.9,-30.6),(43.2,-9.4,50,1.4)):bl((q[0]-290,q[1]-120,q[2]-290,q[3]-120),C['key'] if q[0]==-2.8 else C['h'])
    for q in((-9,-24,9,-14),(-27,-17,-19,-10.6),(18,-24,26,-17),(30,-29,39,-21),(17,13,23,19.6),(-34.3,-6,-28.9,0),(-34.3,3,-28.9,9),(28.9,-15,34.3,-9),(28.9,-6,34.3,0)):bl((q[0]-430,q[1]+150,q[2]-430,q[3]+150),C['c'])
    im.resize((4400,3280),Image.LANCZOS).save(f'map_{name}.jpg',quality=82);print(name)
