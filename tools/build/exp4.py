import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
for nm,gs,dy,out in(('hosp',('i1A','i1F'),('xdD','xdW'),'hos'),('cine',('i2A','i2F'),('xdD',),'cin'),('libr',('i3A','i3F'),('xdD','xdB'),'lib'),('gara',('i4A','i4F'),('xdL','xdN'),'gar')):
    start();bpy.ops.wm.open_mainfile(filepath=nm+'.blend');MC={}
    for m in list(bpy.data.materials):
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if not b or m.name in('bulb','litw','glass','flo','brick','glw','cwd','terr','ston','i4sg','cink','concr','marb','lino','tilc') or b.inputs['Base Color'].is_linked:continue
        c=b.inputs['Base Color'].default_value;k='c_'+m.name.replace('.001','_1');MC[k[2:]]=[round(c[0],4),round(c[1],4),round(c[2],4),round(b.inputs['Roughness'].default_value,2)];m.name=k
    for n in gs:mesh(bpy.data.objects[n],['UVMap','LM'])
    for n in dy:mesh(bpy.data.objects[n],['UVMap'])
    write(f'old/{out}.bin');pack(out)
    J=json.load(open(nm+'.json'));J.pop('lt');J['mc']=MC;open(f'web/a/{out}j.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]));print(out,len(MC))

