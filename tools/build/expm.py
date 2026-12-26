import sys;sys.argv=['x','none']
exec(open('export6.py').read())
import json
start();hd['ch']={}
for w in anim.L17:
    anim.CL.update(anim.L17[w]);rig(w);clips(list(anim.L17[w]));print(w,'ok')
write('old/mkc.bin');pack('mkc')
start();bpy.ops.wm.open_mainfile(filepath='mkt.blend')
for n in('mkA','mkP','mkS'):mesh(bpy.data.objects[n],['UVMap','LM'])
for o in sorted(o.name for o in bpy.data.objects if o.name.startswith('md')):mesh(bpy.data.objects[o],['UVMap'])
write('old/mkt.bin');pack('mkt')
J=json.load(open('mkt.json'));J.pop('lt');open('web/a/mkj.json','w').write(json.dumps([base64.b64encode(gzip.compress(json.dumps(J,separators=(',',':')).encode(),9)).decode()]))
