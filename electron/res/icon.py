from PIL import Image,ImageDraw
S=1024;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,S-1,S-1),200,fill=(24,44,68));
import random;random.seed(4)
for _ in range(46):
    x,y=random.randint(60,960),random.randint(60,960);r=random.choice((4,6,9));d.ellipse((x-r,y-r,x+r,y+r),fill=(255,236,200))
L=Image.new('RGBA',(S,S),(0,0,0,0));q=ImageDraw.Draw(L)
q.polygon([(440,790),(512,960),(584,790)],fill=(255,176,64));q.polygon([(475,790),(512,890),(549,790)],fill=(255,240,190))
q.polygon([(400,560),(270,800),(410,770)],fill=(195,57,31));q.polygon([(624,560),(754,800),(614,770)],fill=(195,57,31))
pts=[(400,790),(400,400)]+[(400+224*t/40,400-280*(1-abs(t/20-1)**1.9)) for t in range(41)]+[(624,400),(624,790)];q.polygon(pts,fill=(243,238,226))
q.polygon([(p[0],min(p[1],290)) for p in pts if p[1]<330],fill=(195,57,31));q.ellipse((447,415,577,545),fill=(31,100,114));q.ellipse((470,438,554,522),fill=(150,214,226));q.rectangle((400,650,624,690),fill=(224,161,63))
L=L.rotate(-28,Image.BICUBIC);im.alpha_composite(L);im.save('icon.png');im.resize((256,256),Image.LANCZOS).save('icon.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
