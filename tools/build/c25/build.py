import re,os,subprocess
p='/home/claude/repo/game/game.js';s=open(p).read();D='/home/claude/g/c25/';A='/home/claude/repo/game/a/'
mod=''.join(open(D+f).read().rstrip()+'\n' for f in('a.js','b.js','c.js','d.js','z.js'))
if '//CH25A' in s:
    a=s.index('//CH25A');b=s.index('//CH25E\n')+len('//CH25E\n');s=s[:a]+s[b:]
j=s.index('//CH23E\n')+len('//CH23E\n');s=s[:j]+mod+s[j:]
def r(a,b,c=1):
    global s
    if b in s:return
    assert s.count(a)==c,(s.count(a),a[:80]);s=s.replace(a,b)
s=re.sub(r"loadPack\('kst', \w+,",f"loadPack('kst', {os.path.getsize(A+'kst.json')},",s);s=re.sub(r"'probeks.json', \w+\)",f"'probeks.json', {os.path.getsize(A+'probeks.json')})",s)
r("  if (c23On() && TX23()) return TX23();\n","  if (c23On() && TX23()) return TX23();\n  if (c25On() && TX25()) return TX25();\n")
r("  if (c23On()) return TX23();\n","  if (c23On()) return TX23();\n  if (c25On()) return TX25();\n")
r("    if (c23On()) return MK23();\n","    if (c23On()) return MK23();\n    if (c25On()) return MK25();\n")
if '? mk25()' not in s:
    s,n=re.subn(r"(\? mk23\(\)\s*:)",r"\1 c25On() ? mk25() :",s);assert n==1,n
r("  c23Tick(dt);\n","  c23Tick(dt);\n  c25Tick(dt);\n")
r("  c23Tick(0);\n","  c23Tick(0);\n  c25Tick(0);\n")
r("  c23Late(dt);\n","  c23Late(dt);\n  c25Late(dt);\n")
r("  'ty23',\n];","  'ty23',\n  'it25',\n];")
r("    ty23: 0,\n","    ty23: 0,\n    it25: 0,\n")
r("  mric: 'Michaela Richardson',\n","  mric: 'Michaela Richardson',\n  gbk: 'Girl',\n  grd5: 'Guard',\n")
r("const floorZ = (x, y) =>\n  x < -40","const floorZ = (x, y) =>\n  G.rf && x > 40 ? G.rf : x < -40") if 'G.rf && x > 40' not in s else 0
r("  if (p.x > 40) return schCol(p, r);\n","  if (p.x > 40) return G.rf ? rf25(p, r) : schCol(p, r);\n")
r("  const X = x - SX;\n  return SIN_.some((r) => rin(r, X, y)) ? 'sch' : 'sco';","  const X = x - SX;\n  return !G.rf && SIN_.some((r) => rin(r, X, y)) ? 'sch' : 'sco';")
r("  P1.h.z += h[4] || 0;\n","  P1.h.z += h[4] || 0;\n  if (h[5]) ptc25(h[5]);\n")
r("i ? m.color.setHex(m.userData.c0) : m.color.set(0x2a303a);","i ? m.color.setHex(m.userData.c0) : m.color.set(G.c4 >= 237 ? 0x86241d : 0x2a303a);")
s=re.sub(r"  c25Ad = async \(n.*?\n  \},\n(?=  c2[35]Ad = )","",s,flags=re.S)
s=re.sub(r"  \[\n    'Kapitola 14',.*?\n  \],\n(?=  \[\n    '(Mesto a miesta|Kapitola 14)',)","",s,flags=re.S)
r("  c23Ad = async (n, o = {}) => {","""  c25Ad = async (n, o = {}) => {
    // kapitola 14 v zadanom kroku
    await c6Ad(n, 2.4, -21.2, 0, 0);
    Object.assign(G, { day: 20, clk: 505, euro: max(G.euro || 0, 120), dp21: 1, hl21: 2, ro21: 6, it23: 63, ty23: 0, it25: n > 230 ? 31 : 0, ...o });
    C25.sn = C25.tw = C25.fm = C25.drp = 0;
    if (n === 232) G.it25 = 15;
    BU.trip = 20;
  },
  c23Ad = async (n, o = {}) => {""")
r("  [\n    'Mesto a miesta',","""  [
    'Kapitola 14',
    ['c25a', 'Ráno v posteli', 'Dom starej panej, zbaliť veci', () => c25Ad(230)],
    ['c25b', 'Odchod z domu', 'Muchy a zelená škvrna', () => c25Ad(231)],
    ['c25c', 'Dievča na bicykli', 'Cesta do školy', () => c25Ad(232)],
    ['c25d', 'Požiarny rebrík', 'Škola je zatvorená', () => c25Ad(233)],
    ['c25e', 'Strecha', 'Vetracia šachta a štyri skrutky', () => c25Ad(234)],
    ['c25f', 'Kreslo riaditeľa', 'Prázdna škola, kamery', () => c25Ad(235)],
    ['c25g', 'Nová tvár', 'Strojček na vlasy a červená mikina', () => c25Ad(236)],
  ],
  [
    'Mesto a miesta',""")
open(p,'w').write(s)
print(subprocess.run('cd /home/claude/repo && npx prettier --write --print-width 140 --single-quote game/game.js >/dev/null; cp game/game.js /tmp/g.mjs; node --check /tmp/g.mjs',shell=True,capture_output=True,text=True).stderr[-900:])
