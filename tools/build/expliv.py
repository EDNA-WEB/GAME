import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json;from PIL import Image
start();bpy.ops.wm.open_mainfile(filepath='liv.blend');D={};done={}
def imgof(sock):
    s=[l.from_node for l in sock.links];
    while s:
        q=s.pop(0)
        if q.type=='TEX_IMAGE':return q.image
        s+=[l.from_node for j in q.inputs for l in j.links]
def sv(im,name,mode,mx):
    key=(im.name,mode)
    if key in done:return done[key]
    w,h=im.size;a=np.array(im.pixels[:],np.float32).reshape(h,w,4)[::-1];a=np.clip(a*255+.5,0,255).astype(np.uint8)
    if mode=='a':
        # farba pod priehladnym -> rozsirit, aby okraj nebol cierny
        import cv2;m=(a[...,3]>100).astype(np.uint8);c=a[...,:3].copy();_,lab=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.where(m>0);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[yy,xx]]=c[yy,xx];c=lut[lab];p=Image.fromarray(np.dstack([c,a[...,3]]));f=name+'.webp';p.resize((mx,mx),Image.LANCZOS).save('web/a/'+f,quality=86,alpha_quality=92)
    else:
        p=Image.fromarray(a[...,:3]);f=name+'.jpg'
        if max(p.size)>mx:p=p.resize((mx,mx),Image.LANCZOS)
        p.save('web/a/'+f,quality=86 if mode!='n' else 88,subsampling=0 if mode=='n' else 2)
    done[key]=f;return f
for m in list(bpy.data.objects['liv'].data.materials):
    if not m.name.startswith('q_'):continue
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs;e={}
    if not I['Base Color'].is_linked:
        c=I['Base Color'].default_value;D[m.name]=dict(c=[round(v,4) for v in c[:3]],r=round(I['Roughness'].default_value,2));continue
    a=I['Alpha'].is_linked;n='lx_'+m.name[2:]
    e['m']=sv(imgof(I['Base Color']),n,'a' if a else 'c',1024)
    if I['Normal'].is_linked:e['n']=sv(imgof(I['Normal']),n+'_n','n',1024 if any(k in m.name for k in('sofa','chair','cabinet')) else 512)
    if I['Roughness'].is_linked:e['r']=sv(imgof(I['Roughness']),n+'_r','r',512)
    else:e['ro']=round(I['Roughness'].default_value,2)
    if a:e['a']=1
    if 'brass' in m.name:e['me']=1
    D[m.name]=e
mesh(bpy.data.objects['liv'],['UVMap','LM']);write('old/liv.bin');pack('liv')
for n in('floor','floor_n','floor_r','wal','wal_n','wal_r','plas','plas_n','ceil','wpp','wpp_n','wpp_r','rug','rug_n','curt','lin_n','plaid','plaid_n','news'):
    import shutil;shutil.copy(f'rt/lv_{n}.jpg',f'web/a/lv_{n}.jpg')
json.dump(D,open('livmat.json','w'),indent=1);print(json.dumps(D)[:3000])
