s=open('/home/claude/g/sheet2.py').read();s=s[:s.index("box((-2.07,-1.79,0)")]
exec(s)
import sys
for n in('handle','reach','run','runr','drawer','wash','teeth','combc'):
    e=anim.CL[n].end;shot(n,[e*i/6 for i in range(6)],(-2.6,-1.2,1.1),(0,-.1,.72),f'z_{n}.png',52,6)
bpy.ops.wm.open_mainfile(filepath='mom.blend');anim.REST.clear();mats.go();anim.init()
from PIL import Image
o=Image.new('RGB',(1800,2400))
for i,n in enumerate(('handle','reach','run','runr','drawer','wash','teeth','combc')):o.paste(Image.open(f'z_{n}.png'),(0,i*300))
o.save('q.png')
