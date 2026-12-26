import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L19:
    anim.CL.update(anim.L19[w]);rig(w);clips(list(anim.L19[w]));print(w,'ok')
write('old/cfc.bin');pack('cfc')
start();bpy.ops.wm.open_mainfile(filepath='cafe.blend')
MC={}
for m in list(bpy.data.materials):
    b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
    if not b or m.name in('bulb','litw','glass','flo','brick','cfsg') or b.inputs['Base Color'].is_linked:continue
    if m.name=='glas1':m.name='glass_';continue
    c=b.inputs['Base Color'].default_value;MC[m.name]=[round(c[0],4),round(c[1],4),round(c[2],4),round(b.inputs['Roughness'].default_value,2)];m.name='c_'+m.name
for n in('cfA','cfF'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('mdC','mdD'):
    o=bpy.data.objects[n];mesh(o,['UVMap'])
write('old/caf.bin');pack('caf')
J=json.load(open('cafe.json'));J.pop('lt');J['mc']=MC;open('web/a/cfj.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]))
