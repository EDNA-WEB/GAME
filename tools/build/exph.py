import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L21:
    anim.CL.update(anim.L21[w]);rig(w);clips(list(anim.L21[w]));print(w,'ok')
write('old/thc.bin');pack('thc')
for nm,gs,dy,out in(('townhall',('thA','thF','thU','thC'),('hdL','hdR','hdT','hdD','hdS'),'hal'),):
    start();bpy.ops.wm.open_mainfile(filepath=nm+'.blend');MC={}
    for m in list(bpy.data.materials):
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if not b or m.name in('bulb','litw','glass','flo','brick','glw','cwd','terr','ston','thsg','marb','lino','tilc') or b.inputs['Base Color'].is_linked:continue
        c=b.inputs['Base Color'].default_value;k='c_'+m.name.replace('.001','_1');MC[k[2:]]=[round(c[0],4),round(c[1],4),round(c[2],4),round(b.inputs['Roughness'].default_value,2)];m.name=k
    for n in gs:mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in dy:mesh(bpy.data.objects[n],['UVMap'])
    write(f'old/{out}.bin');pack(out)
    J=json.load(open(nm+'.json'));J.pop('lt');J['mc']=MC;open(f'web/a/{out}j.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]));print(out,len(MC))
