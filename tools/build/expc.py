import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L16:
    anim.CL.update(anim.L16[w]);rig(w);clips(list(anim.L16[w]));print(w,'ok')
write('old/cec.bin');pack('cec')
start();bpy.ops.wm.open_mainfile(filepath='cel_ok.blend')
for n in('ceA','ceB','ceX','ceG'):mesh(bpy.data.objects[n],['UVMap','LM'])
for o in sorted(o.name for o in bpy.data.objects if o.name.startswith('cd')):mesh(bpy.data.objects[o],['UVMap'])
write('old/cel.bin');pack('cel')
J=json.load(open('cel.json'));J.pop('lt');open('web/a/celj.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]));print(os.path.getsize('web/a/celj.json'))
