import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='dog18.blend')
for n in('dgB','dgH','dgT','dgF','dgR'):mesh(bpy.data.objects[n],['UVMap'])
write('old/dog.bin');pack('dog');import shutil;shutil.copy('web/a/dog.json','/home/claude/repo/game/a/dog.json')
