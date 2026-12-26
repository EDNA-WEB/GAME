import sys;sys.argv=['x','none'];exec(open('export6.py').read())
import json
start();bpy.ops.wm.open_mainfile(filepath='pol_ok.blend')
for n in('ptG','ptX','ptA','ptB','ptC'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('plM','plN','plD','plH','plS','plT'):mesh(bpy.data.objects[n],['UVMap'])
write('old/pol.bin');pack('pol')
J=json.load(open('pol.json'));J.pop('lt');open('web/a/polj.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]));print(os.path.getsize('web/a/polj.json'))
