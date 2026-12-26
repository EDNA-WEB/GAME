# bitka 3 na 1: prerobenie s8.js
import re
s=open('s8_v9.js').read()
def R(a,b,n=1):
    global s
    if s.count(a)<1:print('MISSING',a[:90]);return
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
i=s.index('function startFight(g, why)');j=s.index('const pSet = s =>')
s=s[:i]+'''// každý súper má svoj stav F; do FG sa načíta ten, s ktorým sa práve pracuje
const KF = ['oh', 'O', 'ot', 'oh2', 'nx', 'dz', 'kb', 'sl', 'taunt', 'am', 'cc'], ldF = g => { for (const k of KF) FG[k] = g.F[k]; FG.g = g; }, svF = () => { const g = FG.g; for (const k of KF) g.F[k] = FG[k]; };
const alive = g => g.F.oh > 0, foes = () => FG.E.filter(g => (g === FG.g ? FG.oh : g.F.oh) > 0);
function setMain(g) { if (!g || g === FG.g || FG.hold) return; svF(); ldF(g); $('fn').textContent = FNM[g.i]; }
const nextFoe = () => { const L = foes().filter(g => g !== FG.g); if (!L.length) return; L.sort((a, b) => hypot(a.T.x - TR.x, a.T.y - TR.y) - hypot(b.T.x - TR.x, b.T.y - TR.y)); setMain(L[0]); };
function startFight(g, why, gang = GN.m) { hideAsk(); if (!FT.ready) return; Object.assign(FG, { why, ph: 1, P: null, pt: 0, end: 0, dd: 0, c: 0, cq: null, stop: 0, hold: 0, lp: 0, x: 0, kn: 0, hb: null, ms: 0, fl: 0, run: 0, dn: 0, bt: 0, t: 0, E: gang.slice() }); if (G.st !== 'fight') go('fight', .2); gangSet('fight');
  const a0 = Math.atan2(g.T.x - TR.x, -(g.T.y - TR.y)); let n = 0; for (const e of FG.E) { e.gone = 0; e.fx = 'st'; e.ft = 0; e.bl = 0; e.x = 0; e.solo = 0; e.F = { oh: 1, O: 'st', ot: 0, oh2: 0, nx: e === g ? .9 : 1.8 + n * .8, dz: 0, kb: 0, sl: 1, taunt: 3 + n * 2, am: null, cc: 0, sd: 0 }; if (e !== g) { e.F.sd = n++ ? -1 : 1; if (hypot(e.T.x - TR.x, e.T.y - TR.y) > 7) for (const q of [e.F.sd * 1.0, -e.F.sd * 1.0, e.F.sd * 2, 0, PI]) { const X = TR.x + sin(a0 + q) * 5, Y = TR.y - cos(a0 + q) * 5; if (isFree(X, Y, .2) && zoneOf(X, Y) === zoneOf(TR.x, TR.y)) { e.T.x = X; e.T.y = Y; break; } } } }
  ldF(g); music('fight'); G.sp = 0; $('fhud').hidden = false; $('fn').textContent = FNM[g.i]; $('fe').innerHTML = FG.E.map(e => `<i data-i="${e.i}"><b></b></i>`).join(''); $('fe').hidden = FG.E.length < 2; $('fh').style.opacity = 1; setTimeout(() => { $('fh').style.opacity = .0; }, 12000); ui(); if (FG.E.length > 1) setTimeout(() => { if (G.st === 'fight') gsay(FG.E.find(e => e !== g).i, rnd1(LN.three)); }, TEST ? 5 : 1500); }
// špinavé triky: bomba z batoha na zem
function dirty() { if (G.st !== 'fight' || FG.end || FG.P && FG.P !== 'held') return; const k = have('fbomb') ? 'fbomb' : have('stink') ? 'stink' : null; if (!k) return subt('No bombs. Craft some in the shed or the basement lab.', 2.4); G.inv[k]--; if (FG.hb) freeP(); pSet('hurl'); const z = floorZ(TR.x, TR.y); cloud(TR.x + sin(TR.yaw) * .7, TR.y - cos(TR.yaw) * .7, z, k === 'fbomb' ? 0xe8e2d2 : 0x9db03a, 'show'); snd.noise(.5, 600, .6, .8, 0, .02); G.jolt = .4; svF(); const m = FG.g; for (const e of FG.E) { if (!alive(e) || hypot(e.T.x - TR.x, e.T.y - TR.y) > 3.2) continue; ldF(e); if (!/^(fall|down)$/.test(FG.O)) { oSet('dizzy', k === 'stink' ? 'cough' : 'dizzy'); FG.dz = k === 'stink' ? 4.6 : 3.8; FG.oh = max(.05, FG.oh - .06); } svF(); } ldF(m); gsay(m.i, rnd1(LN.bomb)); ui(); }
const freeP = () => { const h = FG.hb; FG.hb = null; if (FG.P === 'held') pSet(null); if (h) { const m = FG.g; svF(); ldF(h); oHurt(.05, 'gut', .8); svF(); ldF(m); } };
'''+s[j:]
R("const pSet = s => { FG.P = s;","const have = k => (G.inv && G.inv[k] || 0) > 0;\nconst pSet = s => { FG.P = s;")
R("if (G.st !== 'fight' || FG.end || a === 'block') return; if (FG.hold)","if (G.st !== 'fight' || FG.end || a === 'block') return; if (FG.P === 'held' || FG.P === 'down') { FG.ms++; snd.cloth(.08, .22); if (FG.P === 'held' && FG.ms > 6) { freeP(); kid(rnd1(LN.free)); } return; } if (FG.hold)")
R("G.stam -= cost; if (a === 'punch')","G.stam -= cost; if (a !== 'dodge') { let ix = joy.x + (keys.KeyD || keys.ArrowRight ? 1 : 0) - (keys.KeyA || keys.ArrowLeft ? 1 : 0), iy = joy.y + (keys.KeyW || keys.ArrowUp ? 1 : 0) - (keys.KeyS || keys.ArrowDown ? 1 : 0), w = null, bd = 9; const L = foes(), f = TR.yaw, up = g => !/^(fall|down|up)$/.test(g === FG.g ? FG.O : g.F.O); const dir = hypot(ix, iy) > .3 ? f - Math.atan2(ix, iy) : null; for (const g of L) { if (!up(g)) continue; const D = hypot(g.T.x - TR.x, g.T.y - TR.y), an = Math.atan2(g.T.x - TR.x, -(g.T.y - TR.y)), sc = D + (dir !== null ? abs(angD(dir, an)) * 1.4 : g === FG.g ? -.45 : abs(angD(f, an)) * .5); if (D < 2.4 && sc < bd) { bd = sc; w = g; } } if (w && w !== FG.g) setMain(w); } if (a === 'punch')")
# zásah hrdinu
i=s.index("function pHurt(d,");j=s.index("function oHurt(d,")
s=s[:i]+'''function pHurt(d, how = 'hitl', e = FG.g) { const low = FG.P === 'down' || FG.P === 'fall', held = FG.P === 'held'; if (held) d *= .8; if (low) d *= .45; FG.ph = max(0, FG.ph - d); G.jolt = min(1.3, .5 + d * 4); stop_(.04 + d * .2); thud(.7 + d * 2); grunt('kid', 1); at('head'); spark(vB.x, -vB.z, vB.y, 0xffe4cc, .22); FG.c = 0; if (FG.hold) { FG.hold = 0; if (FG.O === 'held') oSet('st'); } const b = FG.ph < .4 ? 2 : FG.ph < .75 ? 1 : 0; if (b > (G.bl || 0)) G.bl = b;
  if (FG.ph <= 0) { FG.hb = null; if (!low) pSet('fall'); FG.end = -1; FG.et = 0; FG.kn = low ? 0 : 1.6; G.jolt = 1.5; FG.stop = .14; gsay(e.i, rnd1(LN.win)); } else if (held) { FG.hh = (FG.hh || 0) + 1; if (FG.hh > 2) { FG.hb = null; pSet('fall'); FG.kn = .8; } } else if (low) {} else if (d > .17 && FG.E.length > 1 && Math.random() < .55) { pSet('fall'); FG.kn = 1.2; } else if (d > .15) { pSet('stum'); FG.kn = 1.1; } else { pSet(how); FG.kn = .7; } }
'''+s[j:]
R("const g = FG.g; if (FG.dz > 0) d *= 1.35;","const g = FG.g; if (FG.dz > 0) d *= 1.35; if (FG.E.length > 1) d *= FG.why === 'q' && g.i === 2 ? 2.0 : 1.3;")
R("if (FG.oh <= 0) { oSet('fall'); FG.kb = 1.9; FG.stop = .16; return; }","if (FG.oh <= 0) { oSet('fall'); FG.kb = 1.9; FG.stop = .16; if (foes().length) { const n = foes()[0]; setTimeout(() => { if (G.st === 'fight' && !FG.end) gsay(n.i, rnd1(LN.ko)); }, TEST ? 5 : 900); } return; }")
# rozdelenie tiku
a=s.index("function fightTick(dt0)");b=s.index("  // súper\n",a);c=s.index("  for (const o of GN.m) if (o !== g",b);e=s.index("const OM = {",c)
H=s[a:b];O=s[b:c];T=s[c:e]
H=H.replace("g.ft -= dt0 * .94; }","for (const q of FG.E) q.ft -= dt0 * .94; } FG.t += dt;")
H=H.replace("FG.dz = max(0, FG.dz - dt);","if (P0(FG)) {} ",1) if 0 else H
H=H.replace("refreshWalls(); FG.pt += dt; FG.ot += dt; FG.dz = max(0, FG.dz - dt);","refreshWalls(); FG.pt += dt;\n  if (!FG.end && !FG.hold && (/^(fall|down)$/.test(FG.O) || FG.oh <= 0) && FG.ot > .3) { const L = foes().filter(q => q !== g && !/^(fall|down)$/.test(q.F.O)); if (L.length) { L.sort((a, b) => hypot(a.T.x - TR.x, a.T.y - TR.y) - hypot(b.T.x - TR.x, b.T.y - TR.y)); setMain(L[0]); return fightTick(0); } }\n  [...$('fe').children].forEach((el, i) => { const q = FG.E[i]; el.className = q === g ? 'on' : ''; el.firstChild.style.width = (q === g ? FG.oh : q.F.oh) * 100 + '%'; });")
H=H.replace("blk = !FG.P && !FG.hold","blk = !FG.P && !FG.hold && !FG.run")
H=H.replace("if (!/^(fall|down)$/.test(FG.P || '')) TR.yaw += angD(TR.yaw, a) * min(1, dt * 12);","""const ix0 = joy.x + (keys.KeyD || keys.ArrowRight ? 1 : 0) - (keys.KeyA || keys.ArrowLeft ? 1 : 0), iy0 = joy.y + (keys.KeyW || keys.ArrowUp ? 1 : 0) - (keys.KeyS || keys.ArrowDown ? 1 : 0); const rn = !FG.P && !FG.hold && !FG.end && (keys.ShiftLeft || keys.ShiftRight || G.runT) && hypot(ix0, iy0) > .3 && G.stam > (FG.run ? .02 : .15);
  if (rn) { if (!FG.run) { FG.run = 1; } const cy = Math.atan2(cl.x - cam.position.x, cl.z - cam.position.z), y = cy - Math.atan2(ix0, iy0); TR.yaw += angD(TR.yaw, y) * min(1, dt * 9); const v = 3.25; mvP(sin(TR.yaw) * v * dt, -cos(TR.yaw) * v * dt); G.stam = max(0, G.stam - dt * .36); FG.rp = ((FG.rp || 0) + dt * v / 1.95) % .6; if (foes().every(q => hypot(q.T.x - TR.x, q.T.y - TR.y) > 3.0) && FG.t > 1.5) return fightFlee(); } else { FG.run = 0; if (!/^(fall|down|up|held)$/.test(FG.P || '')) TR.yaw += angD(TR.yaw, a) * min(1, dt * 12); }""")
H=H.replace("if (!FG.P && !FG.end && !FG.hold) { const ix","if (!FG.P && !FG.end && !FG.hold && !FG.run) { const ix")
H=H.replace("else if (!P) { sample(blk","else if (!P && FG.run) sample('f_flee', FG.rp, P1, TR); else if (P === 'held') { sample('f_held', (G.time || 0) % .8, P1, TR); if (!FG.hb) FG.P = null; } else if (!P) { sample(blk")
H=H.replace("if (was === 'up') return fightOut();","if (was === 'up' && FG.end) return fightOut();")
H=H.replace("if (P === 'fall' && FG.pt > e) { pSet('down');","if (P === 'down' && !FG.end && FG.pt > 1.5 - min(1, FG.ms * .16)) pSet('up'); if (P === 'fall' && FG.pt > e) { pSet('down'); FG.ms = 0;")
H=H.rstrip()+"\n  if (P === 'dodge' && FG.pt < .05) FG.ms = 0;\n  svF(); const M_ = g; FG.tok = FG.E.filter(q => q.F.O === 'atk').length; for (const q of FG.E) if (q !== M_) { ldF(q); oTick(dt, blk, 0); svF(); } ldF(M_); oTick(dt, blk, 1);\n  for (const q of FG.E) for (const w of FG.E) if (q.i < w.i) { const X = w.T.x - q.T.x, Y = w.T.y - q.T.y, D = hypot(X, Y) || .01; if (D < .62 && !/down|fall/.test(q.fx + w.fx)) { const k = (.62 - D) / 2; if (isFree(w.T.x + X / D * k, w.T.y + Y / D * k, .15)) { w.T.x += X / D * k; w.T.y += Y / D * k; } if (isFree(q.T.x - X / D * k, q.T.y - Y / D * k, .15)) { q.T.x -= X / D * k; q.T.y -= Y / D * k; } } }\n"
O=O.replace("  // súper\n","")
O="""// jeden súper: main = ten, na ktorého hrdina práve mieri
function oTick(dt, blk0, main) { const g = FG.g, T_ = g.T, dx = T_.x - TR.x, dy = T_.y - TR.y, d = hypot(dx, dy) || .01, a = Math.atan2(dx, -dy), S_ = sin(a), C_ = -cos(a), many = FG.E.length > 1, hard = [1.25, 1.2, 1.05][g.i] * (many ? .78 : 1), rel_ = abs(angD(TR.yaw, a)), blk = blk0 && rel_ < 1.15, P = FG.P, low = P === 'down' || P === 'fall'; FG.ot += dt; FG.dz = max(0, FG.dz - dt);
  const mvO = (x, y) => { if (isFree(T_.x + x, T_.y + y, .15)) { T_.x += x; T_.y += y; return true; } return false; };
  if (FG.O === 'hold') { if (FG.hb !== g) { oSet('st'); FG.nx = 1.2; } else { const X = TR.x - sin(TR.yaw) * .40, Y = TR.y + cos(TR.yaw) * .40; T_.x = lerp(T_.x, X, min(1, dt * 14)); T_.y = lerp(T_.y, Y, min(1, dt * 14)); T_.yaw = TR.yaw; g.fx = 'hold'; if (FG.ot > 3.2 || FG.end) { FG.hb = null; if (P === 'held' && !FG.end) pSet(null); oSet('st'); FG.nx = 1.6; } return; } }
"""+O.replace("  const O = FG.O, e = DUR","  const O = FG.O, e = DUR",1)
O=O.replace("far = d > (FG.nx < .3 ? .95 : 1.35);","far = d > (FG.nx < .3 ? .95 : main ? 1.35 : 1.6), go_ = main || !FG.end && FG.nx < .3 && (FG.tok < 2 || low);")
O=O.replace("else sx = cr * .55; const X","else sx = cr * .55; if (FG.run) { sy = d > .8 ? -[3.15, 2.95, 3.05][g.i] : 0; sx = 0; } else if (!main && !go_) { const w = angD(TR.yaw + g.F.sd * 2.2, a); sx = abs(w) > .25 ? -Math.sign(w) * 1.25 : 0; sy = d > 1.9 ? -1.9 : d > 1.55 ? -.6 : d < 1.2 ? .9 : 0; } else if (d > 2.4) sy = -2.6; const X")
O=O.replace("if ((FG.taunt -= dt) < 0 && d > .9)","if (FG.run && d < 1.0 && FG.nx < .5) { atk('shove'); FG.am[1] = 1.4; } else if (!main && !low && !FG.hb && !P && rel_ > 1.7 && d < 1.12 && FG.nx < .25 && Math.random() < dt * 3) { FG.hb = g; FG.hh = 0; FG.ms = 0; if (FG.hold) FG.hold = 0; oSet('hold'); pSet('held'); snd.cloth(.3, .4); gsay(g.i, rnd1(LN.hold)); for (const q of FG.E) if (q !== g) q.F.nx = min(q.F.nx, .35); FG.nxm = .3; } else if ((FG.taunt -= dt) < 0 && d > .9)")
O=O.replace("else if (MV[P] && FG.pt < .1","else if (main && MV[P] && FG.pt < .1")
O=O.replace("else if (FG.nx < 0 && d < 1.3) { const r","else if (FG.nx < 0 && d < 1.3 && low) { atk('kick'); } else if (FG.nx < 0 && d < 1.3 && (main || FG.tok < 2) && !(FG.hb && FG.hb === g)) { FG.tok++; const r")
O=O.replace("else if (P === 'dodge' && FG.pt","else if (P === 'up' && FG.pt < .3) {} else if (P === 'dodge' && FG.pt")
O=O.replace("pHurt(m[2] * hard, m[3]);","pHurt(m[2] * hard, m[3], g);")
O=O.replace("FG.nx = [.35, .6, .75][g.i] + Math.random() * .9;","FG.nx = ([.35, .6, .75][g.i] + Math.random() * .9) * (many ? main ? 1.35 : 1.9 : 1); if (FG.hb && FG.hb !== g) FG.nx = .22;")
O=O.replace("FG.cc === 1 && Math.random()","!many && FG.cc === 1 && Math.random()")
O=O.rstrip()+" }\n"
T=T.replace("for (const o of GN.m) if (o !== g","for (const o of GN.m) if (!FG.E.includes(o)")
T=T.replace("if (FG.oh <= 0 && !FG.end) { FG.end = 1; FG.et = 0; }","if (!FG.end) { const L = foes(), mk = FG.why === 'q' && FG.E.find(q => q.i === 2); if (!L.length || mk && (mk === g ? FG.oh : mk.F.oh) <= 0) { if (mk && mk !== g) { setMain(mk); } FG.end = 1; FG.et = 0; if (FG.hb) { FG.hb = null; FG.P = null; } } }")
T=T.replace("if (FG.end) { FG.et += dt0;","if (FG.end < 0) for (const q of FG.E) if (!/down|fall/.test(q.fx)) { q.fx = q.i ? 'laugh' : 'taunt'; if (q === FG.g) FG.O = 'taunt'; else q.F.O = 'taunt'; } if (FG.end) { FG.et += dt0;")
T=T.replace("if ((FG.cl = ","if (0 && (FG.cl = ")
s=s[:a]+H+T+O+'''function fightFlee() { $('fhud').hidden = true; $('stam').hidden = true; music(null); for (const g of GN.m) { g.fx = null; } go('walk', .2); G.camY = TR.yaw + PI; gangSet('chase'); GN.last = 0; kid(rnd1(LN.flee)); }
'''+s[e:]
R("q ? 'Thanks for keeping it warm, genius.' :","q ? 'Three against one, and I still got it back. Run!' :")
R("g.P = null; g.solo = 1; gangSet('idle'); }","g.P = null; if (FG.E.some(e => e !== g && e.F.oh > 0)) { for (const e of GN.m) e.fx = null; g.gone = 1; g.gd = G.day; gangSet('chase'); } else { g.solo = 1; gangSet('idle'); } }")
R("if (q) { G.q = 'won'","svF(); if (q) { G.q = 'won'")
# kamera
R("const RM = 2.25 + max(0, D - 1) * .6","let sx_ = 0, sy_ = 0, sn_ = 0; for (const e of FG.E) { const X = e.T.x - TR.x, Y = e.T.y - TR.y; if (hypot(X, Y) < 3.4) { sx_ += X; sy_ += Y; sn_++; } } sn_ = sn_ || 1; const many = FG.E.length > 1, RM = (many ? 2.9 : 2.25) + max(0, D - 1) * .6")
R("+ 1.14 + .30 * (RM - r)","+ (many ? 1.42 : 1.14) + .30 * (RM - r)")
R("toW(lerp(TR.x, g.T.x, .55), lerp(TR.y, g.T.y, .55),","toW(many ? TR.x + (g.T.x - TR.x) * .34 + sx_ / sn_ * .22 : lerp(TR.x, g.T.x, .55), many ? TR.y + (g.T.y - TR.y) * .34 + sy_ / sn_ * .22 : lerp(TR.y, g.T.y, .55),")
R("cf = 50 - 5 * FG.zr","cf = (many ? 56 : 50) - 5 * FG.zr")
R("const fAct = a => { if (","const fAct = a => { if (a === 'bomb') return dirty(); if (")
open('s8.js','w').write(s)
