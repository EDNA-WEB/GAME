import re,subprocess
p='/home/claude/repo/game/game.js';s=open(p).read()
D='/home/claude/g/trav/'
def r(a,b,n=1):
    global s
    if b in s:return
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
L=open(D+'lawn.js').read();M=open(D+'mow.js').read()
if '//LAWN-A' in s:s=s[:s.index('//LAWN-A')]+L.rstrip()+s[s.index('//LAWN-E')+8:]
else:s=s.replace('// ---- doma: otčim a kosačka\n',L+'// ---- doma: otčim a kosačka\n',1)
N=open(D+'zah.js').read()
if '//ZAH-A' in s:s=s[:s.index('//ZAH-A')]+N.rstrip()+s[s.index('//ZAH-E')+7:]
else:s=s.replace('// ---- doma: otčim a kosačka\n',N+'// ---- doma: otčim a kosačka\n',1)
if '//MOW-A' in s:s=s[:s.index('//MOW-A')]+M.rstrip()+s[s.index('//MOW-E')+7:]
else:
    a=s.index('async function c14Mow() {');b=s.index('// ---- televízia\n',a);s=s[:a]+M+s[b:]
# lawn14: už len kôš a zberný kôš
if 'if (C14.lw) return C14.lw;' in s:
    a=s.index('  if (C14.lw) return C14.lw;');b=s.index('  // zelený kôš na trávu\n',a);s=s[:a]+'  if (C14.bn) return;\n'+s[b:]
    a=s.index('  W.add(C14.mb);\n  return o;\n');s=s.replace('  W.add(C14.mb);\n  return o;\n','  W.add(C14.mb);\n',1)
    s=re.sub(r"  LW14 = \{[^\n]*\n  LN14 = \[[^\n]*\n",'',s,1);s=s.replace('    LW14,\n','',1)
r("  LF.mower.position.set(MOW.x, MOW.y, -2.67);\n","  LF.mower.position.set(MOW.x, MOW.y, -2.67);\n  lwTick();\n")
r("    if (!(DAD.job && DAD.job.mow && DAD.st === 'do')) WD.push([MOW.x","    if (!C14.mo && !(DAD.job && DAD.job.mow && DAD.st === 'do')) WD.push([MOW.x")
r("  MOW.y = T.y - cos(T.yaw) * 1.32;\n  MOW.yaw = T.yaw;\n  if (outz","  MOW.y = T.y - cos(T.yaw) * 1.32;\n  MOW.yaw = T.yaw;\n  if (LWN.on) lwCut(MOW.x, MOW.y, T.yaw, 0.43, 0.055);\n  if (outz")
r("    C21.tf = 1;\n","    C21.tf = 1;\n    lwHole(HO21[0], HO21[1], 1.5, 1.1);\n    lwHole(HO21[0], HO21[1] + 1.75, 0.9, 0.6);\n")
r("const SK = [\n","const SK = [\n  'lwn',\n")
r("""    run: c14Mow,
    toy: 1,
  }),
""","""    run: c14Mow,
    toy: 1,
  }),
  // voľné kosenie, keď tráva znova narastie
  mkAct({
    id: 'x14f',
    z: 'gar',
    text: () => 'Mow the lawn',
    ok: () => G.c4 >= 119 && !C4.bz && LWN.on && !DRK14() && lwAvg() > 0.1 && !(DAD.job && DAD.job.mow && DAD.st === 'do'),
    pos: () => [MOW.x, MOW.y + 0.1, -1.75],
    run: () => c14Mow(1),
    toy: 1,
  }),
""")
r("    ok: () => MA.ph === 'off' && !(DAD.job && DAD.job.mow","    ok: () => MA.ph === 'off' && !(G.c4 >= 117) && !(DAD.job && DAD.job.mow")
r("  MOW.y = -20.6;\n  MOW.yaw = 0;\n","  MOW.y = -20.6;\n  MOW.yaw = 0;\n  // film už ukáže vysokú trávu\n  C14.tl = 1;\n  lwTall();\n")
s=s.replace('    LN14,\n','').replace('    LW14,\n','')
open(p,'w').write(s)
print(subprocess.run('cd /home/claude/repo && npx prettier --write --print-width 140 --single-quote game/game.js 2>&1 | grep -i error; cp game/game.js /tmp/g.mjs; node --check /tmp/g.mjs',shell=True,capture_output=True,text=True))
