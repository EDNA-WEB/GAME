import sys;sys.argv=['x','none']
exec(open('export6.py').read())
start();bpy.ops.wm.open_mainfile(filepath='trie.blend')
for o in bpy.data.objects:
    for m in o.data.materials:m.name=m.name.split('.0')[0];m.name='lampshade' if m.name=='ht_lam' else m.name
mesh(bpy.data.objects['trie'],['UVMap','LM'])
write('old/trie.bin');pack('trie');import shutil;shutil.copy('web/a/trie.json','/home/claude/repo/game/a/trie.json')
for n in('brd','pap','crk'):shutil.copy(f'rt/tr_{n}.jpg','/home/claude/repo/game/a/tr_'+n+'.jpg')
