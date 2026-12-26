import sys;sys.argv=['x','none'];exec(open('export6.py').read())
import json
start();bpy.ops.wm.open_mainfile(filepath='camp_ok.blend')
for n in('kmG','kmX','kmL','kmS','kmW','kmE'):mesh(bpy.data.objects[n],['UVMap','LM'])
for n in('kmP','kmF','kmT','kmC','kmB'):mesh(bpy.data.objects[n],['UVMap'])
write('old/camp.bin');pack('camp')
J=json.load(open('camp.json'));J.pop('lt');open('web/a/campj.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]));print(os.path.getsize('web/a/campj.json'))
