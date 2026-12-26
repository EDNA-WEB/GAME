import re,json,os,sys,subprocess,hashlib,gzip,base64
g=open('web/game.js').read();lab=open('web/lab.js').read()
lit=r"'((?:[^'\\]|\\.)*)'"
def bal(s,i): # i na '('
    d=0;q=None;k=i
    while k<len(s):
        c=s[k]
        if q:
            if c=='\\':k+=1
            elif c==q:q=None
        elif c in"'\"`":q=c
        elif c=='(':d+=1
        elif c==')':
            d-=1
            if d==0:return s[i+1:k]
        k+=1
def lits(x):return [t for t in re.findall(lit,x) if re.search(r'[A-Za-zÁ-ž]{2}',t) and (re.search(r'[ .!?…]',t))]
S=set();WH={'Mom':'mom','Mom downstairs':'mom','Dad':'dad','Firefighter':'fire','Fire dept':'dispatch'}
SK=re.compile(r'^ |: $|\+|WASD|Could not|One moment|Focusing|Drag|Tap where|zoom|respect|Craft|Find parts|slider|left button|Locked\. I can only')
def add(w,t):
    t=t.strip().replace("\\'","'")
    if SK.search(t) or len(t)<3 or re.match(r'^[a-z_ ]+$',t):return
    m=re.match(r'^([^:„]{2,16}): „(.+)“$',t)
    if m:w=WH.get(m[1],w);t=m[2]
    if '„' in t or '€' in t:return
    S.add((w,re.sub('[„“”"]','',t).strip()))
for src in(g,lab):
    for m in re.finditer(r"(?<![\w.])(say|kid)\(",src):
        x=bal(src,m.end()-1) or ''
        if len(x)<900:[add('kid',t) for t in lits(x)]
for m in re.finditer(r"(?<![\w.])V\('(\w+)',",g):
    x=bal(g,m.start()+1)[len(m[1])+3:]
    [add(m[1],t) for t in lits(x)]
for m in re.finditer(r"(?<!\w)gsay\(",g):
    x=bal(g,m.end()-1) or '';h=x.split(',')[0]
    for t in lits(x):
        for k in([int(h)+1] if h.isdigit() else [1,2,3]):add('b%d'%k,t)
i=g.index("const DLG = {");d=g[i:g.index("// ---- ulica: partia")];j=d.index("\n  mom() {")
for w,x in(('dad',d[:j]),('mom',d[j:])):
    for m in re.finditer(r"\bt: "+lit,x):add(w,m[1])
    [add(w,t) for t in lits(x[x.index('const hi ='):x.index('const o = [];')])]
    for m in re.finditer(r"\["+lit+r", \(\) =>",x):add('kid',m[1])
add('kid',"Nothing, I'm going.");add('kid','Let go of me!')
x=g[g.index("const JL = {"):];x=x[:x.index('};')]
for m in re.finditer(r"(\w+): \[([^\]]*)\]",x):[add('mom' if m[1] in('cook','fold','gard','read','clean') else 'dad',t) for t in lits(m[2])]
for m in re.finditer(r"buy\(",g):
    x=bal(g,m.end()-1)
    L=lits(x or '')
    if L:add('evka',L[-1])
for t in('That rocket is mine now!','That ball is mine now!'):add('mom',t)
for nm in('const NO = {','}, YES = {'):
    x=g[g.index(nm)+len(nm):];x=x[:x.index('}')]
    for m in re.finditer(r"(\w+): \[([^\]]*)\]",x):[add(m[1],t) for t in re.findall(lit,m[2])]
x=g[g.index("DLG.drv = ()"):];x=x[:x.index("// ---- škola")]
for m in re.finditer(r"\bt: "+lit,x):add('drv',m[1])
for m in re.finditer(r"\["+lit+r", \(\) =>",x):add('kid',m[1])
S={(w,t) for w,t in S if not t.startswith('E  ')}
for l in open('lines8.txt'):
    _,w,a,b=l.rstrip('\n').split('|');[S.add((q,a)) for q in(['b1','b2','b3'] if w=='b' else [w])]
_G={'b':['b1','b2','b3'],'g':['vg1','vg2'],'k':['vk1','vb3']}
for l in open('lines9.txt'):
    _,w,a,b=l.rstrip('\n').split('|');[S.add((q,a)) for q in _G.get(w,[w])]
S.add(('kid','Thanks, Mom!'))
if __name__=='__main__':
    for w,t in sorted(S):print(w,'|',t)
    print(len(S),sum(len(t) for _,t in S))
