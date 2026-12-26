# logo H&M Coffee House (pôvodne Tipsy Bean): nahnuté kávové zrnko v šálke, okrúhly odznak + široký nápis
import cairocffi as C,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
ESP,CRM,ORG,TEA,CAR=(46,26,18),(247,236,214),(224,122,48),(38,92,88),(120,68,38)
c1=lambda c,a=1:(c[0]/255,c[1]/255,c[2]/255,a)
FT=lambda n,s:ImageFont.truetype(f'/home/claude/g/fnt/{n}.ttf',s)
def surf(w,h):s=C.ImageSurface(C.FORMAT_ARGB32,w,h);return s,C.Context(s)
def pil(s):a=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(float);al=a[...,3:]/255;rgb=np.where(al>0,a[...,:3][...,::-1]/np.maximum(al,1e-4),0);return Image.fromarray(np.dstack([rgb.clip(0,255),a[...,3]]).astype(np.uint8),'RGBA')
def mark(x,cx,cy,k,cup,bean,seam,steam,bg): # šálka nahnutá, v nej zrnko, para
    x.save();x.translate(cx,cy);x.scale(k,k);x.save();x.rotate(-.21)
    x.save();x.translate(0,-62);x.rotate(.62) # zrnko
    x.save();x.scale(78,58);x.arc(0,0,1,0,7);x.restore();x.set_source_rgba(*bean);x.fill()
    x.move_to(-82,8);x.curve_to(-40,-34,-18,-6,0,0);x.curve_to(20,8,42,32,82,-8);x.set_line_width(11);x.set_line_cap(C.LINE_CAP_ROUND);x.set_source_rgba(*seam);x.stroke()
    x.save();x.translate(-20,-31);x.rotate(-.25);x.scale(26,7);x.arc(0,0,1,0,7);x.restore();x.set_source_rgba(1,1,1,.20);x.fill();x.restore()
    x.move_to(-122,-34);x.line_to(122,-34);x.curve_to(120,60,82,112,34,116);x.line_to(-34,116);x.curve_to(-82,112,-120,60,-122,-34);x.close_path();x.set_source_rgba(*bg);x.set_line_width(16);x.set_line_join(C.LINE_JOIN_ROUND);x.stroke_preserve();x.set_source_rgba(*cup);x.fill() # šálka
    x.move_to(-104,-14);x.curve_to(-98,48,-74,86,-46,98);x.set_line_width(9);x.set_source_rgba(1,1,1,.26);x.stroke()
    x.move_to(112,-8);x.curve_to(176,-22,178,64,92,62);x.set_line_width(21);x.set_source_rgba(*cup);x.stroke();x.restore()
    x.save();x.rotate(-.21);x.move_to(-150,140);x.curve_to(-70,162,70,162,150,140);x.set_line_width(17);x.set_line_cap(C.LINE_CAP_ROUND);x.set_source_rgba(*cup);x.stroke();x.restore()
    for dx,h,w in((-46,1.,9),(2,1.25,11),(48,.9,9)): # para
        x.move_to(dx-34,-142);x.curve_to(dx-66,-142-34*h,dx-4,-142-52*h,dx-32,-142-92*h);x.set_line_width(w);x.set_source_rgba(*steam);x.stroke()
    x.restore()
def arc_text(im,t,f,cx,cy,r,mid,fill,sp=0,inv=False): # text po kružnici
    d=ImageDraw.Draw(im);W=[f.getlength(q)+sp for q in t];L=sum(W);a=mid-(L/r/2 if not inv else -L/r/2)
    for q,w in zip(t,W):
        a+=(w/2/r)*(1 if not inv else -1);S=int(f.size*2);g=Image.new('RGBA',(S,S),(0,0,0,0));ImageDraw.Draw(g).text((S/2,S/2),q,font=f,fill=fill,anchor='mm');ang=-math.degrees(a+math.pi/2) if not inv else -math.degrees(a-math.pi/2);g=g.rotate(ang,Image.BICUBIC);im.alpha_composite(g,(int(cx+r*math.cos(a)-S/2),int(cy+r*math.sin(a)-S/2)));a+=(w/2/r)*(1 if not inv else -1)
def tipsy(im,x,y,t,f,fill,sp=0,k=.05,amp=4.,sh=None): # písmená jemne pokývané ako po jednom pohári
    W=[f.getlength(q)+sp for q in t];x0=x-sum(W)/2
    for i,(q,w) in enumerate(zip(t,W)):
        S=int(f.size*2.2);a=math.degrees(k)*math.sin(i*1.9+.6);dy=amp*math.sin(i*2.3)
        for col,o in(((sh,(int(f.size*.035),int(f.size*.05))),) if sh else())+((fill,(0,0)),):g=Image.new('RGBA',(S,S),(0,0,0,0));ImageDraw.Draw(g).text((S/2,S/2+f.size*.33),q,font=f,fill=col,anchor='ms');im.alpha_composite(g.rotate(a,Image.BICUBIC),(int(x0+w/2-S/2+o[0]),int(y-S/2+dy+o[1])))
        x0+=w
def badge(N=1536):
    s,x=surf(N,N);x.scale(N/1024,N/1024)
    for r,c in((506,ESP),(488,ORG),(478,ESP),(338,CRM)):x.arc(512,512,r,0,7);x.set_source_rgba(*c1(c));x.fill()
    for i in range(72):a=i*math.pi/36;x.move_to(512+462*math.cos(a),512+462*math.sin(a));x.line_to(512+468*math.cos(a),512+468*math.sin(a))
    x.set_line_width(3);x.set_source_rgba(*c1(ORG,.8));x.stroke();x.arc(512,512,326,0,7);x.set_line_width(4);x.set_source_rgba(*c1(ESP));x.stroke()
    mark(x,506,556,1.36,c1(TEA),c1(CAR),c1(CRM),c1(ORG),c1(CRM));im=pil(s);q=N/1024
    arc_text(im,'H & M',FT('dms',int(150*q)),N/2,N/2,406*q,-math.pi/2,CRM+(255,),14*q);arc_text(im,'COFFEE HOUSE',FT('dms',int(94*q)),N/2,N/2,408*q,math.pi/2,ORG+(255,),13*q,True)
    for a in(-.42,math.pi+.42): # zrnká medzi textami
        s2,y=surf(N,N);y.scale(q,q);y.translate(512+408*math.cos(a),512+408*math.sin(a));y.rotate(a+.5);y.save();y.scale(27,19);y.arc(0,0,1,0,7);y.restore();y.set_source_rgba(*c1(ORG));y.fill();y.move_to(-26,2);y.curve_to(-8,-10,8,10,26,-2);y.set_line_width(4);y.set_source_rgba(*c1(ESP));y.stroke();im.alpha_composite(pil(s2))
    return im
def wide(w=2048,h=512,bg=ESP):
    s,x=surf(w,h);x.set_source_rgba(*c1(bg));x.paint();x.rectangle(16,16,w-32,h-32);x.set_line_width(7);x.set_source_rgba(*c1(ORG));x.stroke();mark(x,300,300,.98,c1(CRM),c1(ORG),c1(bg),c1(ORG),c1(bg));im=pil(s)
    tipsy(im,1235,190,'H&M',FT('dms',330),CRM+(255,),26,.0,0,(20,10,6,255));d=ImageDraw.Draw(im);f=FT('barl',62) if 1 else 0;t='C A F É    ·    E S T .  2 0 0 9    ·    B L A C K W O O D';d.text((1235,392),'COFFEE HOUSE',font=FT('dms',132),fill=ORG+(255,),anchor='mm');[d.line((a,190,b,190),fill=ORG+(255,),width=7) for a,b in((560,780),(1690,1910))];return im
if __name__=='__main__':
    b=badge();b.save('rt/cfbadge.png');wd=wide();wd.convert('RGB').save('rt/cfwide.png')
    o=Image.new('RGB',(1536,1100),(236,232,224));q=b.resize((640,640),Image.LANCZOS);o.paste(q,(60,40),q);k=Image.new('RGB',(720,640),(30,34,38));k.paste(q,(40,0),q);o.paste(k,(760,40));o.paste(wd.convert('RGB').resize((1416,354),Image.LANCZOS),(60,710));o.save('/tmp/hm-coffee-house-logo.png')
