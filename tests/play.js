// automatický hráč: používa len to, čo má hráč (chôdza, E, medzerník, tlačidlá); beží v stránke s ?test=1
(() => {
  const q = (s) => XE(s),
    B = (window.BOT = {
      log: [],
      t: 0,
      key: '',
      kt: 0,
      path: null,
      pk: '',
      used: {},
      skip: 1,
      mini: {},
      last: '',
      bt: 0,
      n: 0,
      stop: 0,
      seen: {},
      pu: {},
      nob: {},
    }),
    tourOn = () => q('!!(G.tour&&G.tour.s<4)');
  // herný čas beží rýchlejšie ako skutočný, preto aj časovače hry idú podľa herného času
  const rT = window.setTimeout.bind(window),
    TQ = [];
  let tid = 1e6;
  window.setTimeout = (f, ms = 0, ...a) => (
    TQ.push({ id: ++tid, t: B.t + Math.max(0, ms) / 1000, f: () => (typeof f === 'function' ? f(...a) : 0) }),
    tid
  );
  window.setInterval = (f, ms, ...a) => {
    const o = { id: ++tid, t: B.t + ms / 1000, f: () => f(...a), e: Math.max(0.01, ms / 1000) };
    TQ.push(o);
    return o.id;
  };
  const cT = window.clearTimeout.bind(window);
  window.clearTimeout = window.clearInterval = (i) => {
    const k = TQ.findIndex((o) => o.id === i);
    if (k >= 0) TQ.splice(k, 1);
    else cT(i);
  };
  const timers = () => {
    for (let n = 0; n < 200; n++) {
      let k = -1;
      for (let i = 0; i < TQ.length; i++) if (TQ[i].t <= B.t && (k < 0 || TQ[i].t < TQ[k].t)) k = i;
      if (k < 0) return;
      const o = TQ[k];
      if (o.e) o.t += o.e;
      else TQ.splice(k, 1);
      try {
        o.f();
      } catch (e) {
        say('CASOVAC', String(e.stack || e).slice(0, 300));
      }
    }
  };
  const TK = () => {
    // plížením sa netestuje zručnosť, ale či sa dá pokračovať
    if (B.god) q('C1.nz=0,C4.sus=0,0');
    q('tick')(1 / 30);
    B.t += 1 / 30;
    timers();
  };
  const W = (ms) => new Promise((r) => rT(r, ms)),
    say = (k, o = '') => {
      const s = `${B.t.toFixed(0)}s ${k} ${typeof o === 'string' ? o : JSON.stringify(o)}`;
      if (s.replace(/^\d+s/, '') !== B.last) B.log.push(s);
      B.last = s.replace(/^\d+s/, '');
    };
  const vis = (e) =>
    e && !e.hidden && e.offsetParent !== null && getComputedStyle(e).visibility !== 'hidden' && +getComputedStyle(e).opacity > 0.05;
  B.state = () =>
    q(
      `({c1:G.c1,c2:G.c2,sq:G.sq,c4:G.c4,st:G.st,z:zoneOf(TR.x,TR.y),x:+TR.x.toFixed(2),y:+TR.y.toFixed(2),fl:SH.fl,si:!!SH.in,wt:!!WT.on,fw:!!FW.on,mg:CE.mg&&CE.mg.title||'',bz:C4.bz,fm:FM_.S?FM_.i:-1,cb:CE.busy,goal:$('goal').textContent,clk:Math.round(G.clk),sb:C1.sub,lq:G.lq,d19:!!C19.on_})`,
    );
  B.mark = () =>
    q(
      `(()=>{ if(SH.in){const p=SH.mp||MKQ();return p&&{x:p[0]+SX,y:p[1],f:p[2],k:'s'}} const o=c4Mrk(); if(o&&o.visible&&o.parent)return {x:o.position.x,y:o.position.y,z:o.position.z,k:'4'}; if(C1.mk&&C1.mk.visible)return {x:C1.mk.position.x,y:C1.mk.position.y,z:C1.mk.position.z,k:'1'}; if(C1.mp)return {x:C1.mp[0],y:C1.mp[1],z:C1.mp[2],k:'m'}; return null})()`,
    );
  B.acts = () =>
    q(
      `(()=>{const tz=zoneOf(TR.x,TR.y),L=[];for(const a of acts){try{if(!a.z.split(' ').includes(tz)||(BS.on&&!BSOK.test(a.id))||!!C19.on_!==!!a.d19||(c6On()&&!c6Act(a))||!a.ok())continue;const p=a.pos();L.push({id:a.id,x:p[0],y:p[1],z:p[2],d:Math.hypot(p[0]-TR.x,p[1]-TR.y),t:typeof a.text==='function'?a.text():a.text})}catch(e){L.push({id:a.id,err:String(e),d:99,x:0,y:0})}}return L})()`,
    );
  const fr = (x, y, r = 0.168) => {
    const p = { x, y };
    q('collide')(p, r);
    return Math.hypot(p.x - x, p.y - y) < 0.004;
  };
  // A* po mriežke priamo nad kolíziami hry
  function astar(x0, y0, x1, y1, s, M) {
    const a0 = Math.min(x0, x1) - M,
      b0 = Math.min(y0, y1) - M,
      w = Math.ceil((Math.abs(x1 - x0) + 2 * M) / s) + 1,
      h = Math.ceil((Math.abs(y1 - y0) + 2 * M) / s) + 1;
    if (w * h > 9e5) return null;
    const F = new Int8Array(w * h),
      C = new Float32Array(w * h).fill(1e9),
      P = new Int32Array(w * h).fill(-1),
      X = (i) => a0 + i * s,
      Y = (j) => b0 + j * s,
      f = (k) => F[k] || (F[k] = fr(X(k % w), Y((k / w) | 0)) ? 1 : -1),
      H = [],
      pu = (c, k) => {
        H.push([c, k]);
        let i = H.length - 1;
        while (i && H[(i - 1) >> 1][0] > H[i][0]) {
          const j = (i - 1) >> 1;
          [H[i], H[j]] = [H[j], H[i]];
          i = j;
        }
      },
      po = () => {
        const r = H[0],
          l = H.pop();
        if (H.length) {
          H[0] = l;
          let i = 0;
          for (;;) {
            let c = 2 * i + 1;
            if (c >= H.length) break;
            if (c + 1 < H.length && H[c + 1][0] < H[c][0]) c++;
            if (H[c][0] >= H[i][0]) break;
            [H[i], H[c]] = [H[c], H[i]];
            i = c;
          }
        }
        return r;
      };
    const S = Math.round((y0 - b0) / s) * w + Math.round((x0 - a0) / s),
      ti = (x1 - a0) / s,
      tj = (y1 - b0) / s,
      hh = (k) => Math.hypot((k % w) - ti, ((k / w) | 0) - tj);
    C[S] = 0;
    pu(hh(S), S);
    let best = S,
      bh = hh(S),
      n = 0;
    while (H.length && n++ < 4e5) {
      const [c, k] = po(),
        g = C[k],
        e = hh(k);
      if (c > g + e + 1e-3) continue;
      if (e < bh) {
        bh = e;
        best = k;
      }
      if (e < 1) break;
      const i = k % w,
        j = (k / w) | 0;
      for (let v = -1; v < 2; v++)
        for (let u = -1; u < 2; u++) {
          if (!u && !v) continue;
          const a = i + u,
            b = j + v;
          if (a < 0 || b < 0 || a >= w || b >= h) continue;
          const m = b * w + a;
          if (f(m) < 0 || (u && v && (f(j * w + a) < 0 || f(b * w + i) < 0))) continue;
          const d = g + (u && v ? 1.4142 : 1);
          if (d < C[m] - 1e-4) {
            C[m] = d;
            P[m] = k;
            pu(d + hh(m), m);
          }
        }
    }
    const L = [];
    for (let k = best; k >= 0 && k !== S; k = P[k]) L.unshift([X(k % w), Y((k / w) | 0)]);
    L.miss = bh * s;
    return L;
  }
  B.astar = astar;
  function route(m) {
    const T = q('TR'),
      SX = 100;
    if (m.k === 's' && m.f !== undefined && m.f !== q('SH.fl') && zoneOf(T.x, T.y) === 'sch') {
      const up = m.f > 0,
        a = up ? [SX + 1.5, 2.4] : [SX - 1.5, 2.5],
        L = q('path')(T.x, T.y, a[0], a[1]) || [a];
      return L.concat(
        up
          ? [
              [SX + 1.5, 7.7],
              [SX - 1.5, 7.7],
              [SX - 1.5, 2.2],
            ]
          : [
              [SX - 1.5, 7.7],
              [SX + 1.5, 7.7],
              [SX + 1.5, 2.0],
            ],
      );
    }
    let L = null;
    if (T.x > -40 && !q('WT.on')) {
      L = q('path')(T.x, T.y, m.x, m.y);
      if (L && L.length) {
        const e = L[L.length - 1];
        L.miss = Math.hypot(e[0] - m.x, e[1] - m.y);
        if (L.miss < 1.6) return L;
      }
    }
    const D = Math.hypot(m.x - T.x, m.y - T.y);
    const A = D < 14 ? astar(T.x, T.y, m.x, m.y, 0.12, 6) : astar(T.x, T.y, m.x, m.y, D < 70 ? 0.25 : 0.5, 18);
    if (A && (!L || !L.length || A.miss < L.miss)) return A;
    return L;
  }
  const keyUp = () => {
    const k = q('keys');
    for (const c of ['KeyW', 'ShiftLeft', 'KeyC', 'Space', 'KeyE', 'KeyA', 'KeyD', 'KeyS']) k[c] = 0;
  };
  async function run(s) {
    for (let i = 0; i < s * 30; i++) {
      TK();
      if (i % 6 === 0) await W(0);
    }
  }
  // po použití veci počkaj, kým sa hrdina prestane sám hýbať
  async function calm() {
    const T = q('TR');
    for (let i = 0; i < 16; i++) {
      const x = T.x,
        y = T.y;
      await run(0.5);
      if (i > 0 && (q('G.st') !== 'walk' || Math.hypot(T.x - x, T.y - y) < 0.01)) break;
    }
  }
  const prog = () => {
    const s = B.state();
    if (s.goal) B.goal = s.goal;
    s.goal = s.goal || B.goal || '';
    return [s.c1, s.c2, s.sq, s.c4, s.sb, s.lq, s.goal.replace(/\d+:\d+/g, ''), s.mg, q('CE.s'), s.fm > -1 || s.cb ? 'f' : ''].join('|');
  };
  B.step = async () => {
    const s = B.state(),
      k = prog();
    if (k !== B.key) B.key = k;
    if (!B.seen[k]) {
      B.seen[k] = 1;
      B.kt = B.t;
      B.used = {};
      B.n++;
      say('STAV', s);
    }
    // otázka s odpoveďami
    const ask = document.getElementById('ask');
    if (!ask.hidden) {
      const b = [...ask.querySelectorAll('button')],
        id = 'ask' + document.getElementById('askt').textContent;
      if (b.length) {
        const n = (B.used[id] = (B.used[id] || 0) + 1);
        const c = b[(n - 1) % b.length];
        say('OTAZKA', id.slice(3, 60) + ' -> ' + c.textContent.slice(0, 40));
        c.click();
        return run(0.3);
      }
    }
    const cw = document.getElementById('cew');
    if (cw && !cw.hidden) {
      // okno v scéne: denník, zámok s číslami, telefón…
      const dg = cw.querySelectorAll('.dg > div');
      if (dg.length === 4) [1, 4, 0, 6].forEach((v, i) => [...Array(v)].forEach(() => dg[i].querySelector('button').click()));
      const b = [...cw.querySelectorAll('button')].filter((e) => !e.disabled && !/Back|Leave|Up|Down|▲|▼/.test(e.textContent)),
        u = (B.used.cew = (B.used.cew || 0) + 1),
        c = b.length && b[b.length - 1 - (u % 5 === 4 ? u % b.length : 0)];
      if (c) {
        say('OKNO', c.textContent.slice(0, 50));
        c.click();
      }
      return run(0.4);
    }
    if (/^(film|intro|wake)$/.test(s.st)) {
      if (B.skip) q('SKH').key = 1;
      await run(0.5);
      q('SKH').key = 0;
      return;
    }
    q('SKH').key = 0;
    if (s.mg) return miniG(s);
    if (s.st !== 'walk') {
      // okná a iné stavy: najprv viditeľné tlačidlá, potom medzerník
      const b = [...document.querySelectorAll('button')].filter(
        (e) => vis(e) && !/^(mnb|jmp|bagb|shb|snk|slb|run|eq|skh|zo|zi|adm)$/.test(e.id) && !e.closest('#menu,#pause,#adm'),
      );
      const u = (B.used['st' + s.st] = (B.used['st' + s.st] || 0) + 1);
      if (u % 4 === 0 && b.length) {
        const c = b[((u / 4) | 0) % b.length];
        say('TLACIDLO', s.st + ': ' + (c.id || '') + ' ' + c.textContent.slice(0, 40));
        c.click();
      }
      if (u % 4 === 2) {
        dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyE', key: 'e', bubbles: true }));
        await run(0.1);
        dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyE', key: 'e', bubbles: true }));
      }
      return run(0.5);
    }
    // chôdza
    const T = q('TR'),
      m = B.mark(),
      A = B.acts().filter((a) => !a.err),
      near = A.filter((a) => a.d < 2.2 && !/^Close/.test(a.t));
    // bez žltého bodu rozhodujú slová úlohy: „Take a basket“ → vec s textom basket
    const gw = (s.goal.toLowerCase().match(/[a-z]{4,}/g) || []).filter(
        (w) => !/^(with|from|into|your|back|then|that|this|them|here|there|have|find|take|look|open|down|said|three|home)$/.test(w),
      ),
      hit = (a) => gw.filter((w) => (a.id + ' ' + a.t).toLowerCase().includes(w.replace(/s$/, ''))).length,
      lv = (a) => (/^(Leave|Go back|Back to|Out|Exit)/.test(a.t) && !/leave|back|out/i.test(s.goal) ? 60 : 0);
    const sc = (a) =>
      m
        ? (B.used[a.id] || 0) * 0.9 + a.d * 0.2 + Math.hypot(a.x - m.x, a.y - m.y) * 2
        : (B.used[a.id] || 0) * 25 + a.d + lv(a) - 20 * hit(a);
    const dm = m ? Math.hypot(m.x - T.x, m.y - T.y) : 0,
      wait = B.t - B.kt;
    // učenie ovládania podľa úlohy
    B.sneak = !document.getElementById('snk').hidden || /sneak|quiet|wake/i.test(s.goal) ? 1 : 0;
    const ku = async (c) => {
      dispatchEvent(new KeyboardEvent('keydown', { code: c, key: c, bubbles: true }));
      await run(0.3);
      dispatchEvent(new KeyboardEvent('keyup', { code: c, key: c, bubbles: true }));
      await run(0.5);
    };
    if (!m && B.sneak && wait < 60) {
      q('G').camY = B.t * 0.7;
      q('keys').KeyC = q('keys').KeyW = 1;
      await run(1);
      return keyUp();
    }
    if (!m && /backpack|bag/i.test(s.goal) && wait < 20) return ku('KeyI');
    if (!m && /jump/i.test(s.goal) && wait < 20) return ku('Space');
    // v dosahu je vec pri žltom bode alebo nie je kam ísť
    near.sort((a, b) => sc(a) - sc(b));
    const c = near[0],
      atM = m && dm < 1.25;
    const op = m && A.find((a) => /^Close/.test(a.t) && Math.hypot(a.x - m.x, a.y - m.y) < 0.9),
      cn = c && m ? Math.hypot(c.x - m.x, c.y - m.y) : 0;
    if (m && atM && ((op && cn > 0.45) || (c && (B.used[c.id] || 0) % 3 === 2))) {
      // bod je v otvorených dverách: prejdi cez ne
      if (c) B.used[c.id] = (B.used[c.id] || 0) + 1;
      const g = Math.atan2(m.y - T.y, m.x - T.x);
      for (const e of [0, 1]) {
        q('G').camY = (e && Math.abs(Math.cos(g)) > 0.5 ? (Math.cos(g) > 0 ? 0 : Math.PI) : g) + Math.PI / 2 + Math.PI;
        q('keys').KeyW = 1;
        await run(0.7);
      }
      B.path = null;
      return keyUp();
    }
    B.nm = m ? B.t : B.nm || 0;
    if (!m && B.t - B.nm < 6) return run(0.5);
    if (!m && !tourOn() && !B.nob[s.goal]) ((B.nob[s.goal] = 1), say('BEZ_BODU', s.z + ': ' + s.goal));
    const tu = q('G.tour');
    if (!B.sneak && (!m || (tu && tu.s < 4)) && (B.wan = (B.wan || 0) + 1) % 6 < 3) {
      // obzri sa a prebehni kúsok
      for (let i = 0; i < 20; i++) {
        q('G').camY += 0.16;
        q('keys').KeyW = q('keys').ShiftLeft = 1;
        TK();
      }
      return keyUp();
    }
    if (c && (!m || Math.hypot(c.x - m.x, c.y - m.y) < 0.8 || (atM && wait > 12)) && (m || (B.used[c.id] || 0) < 4)) {
      keyUp();
      B.used[c.id] = (B.used[c.id] || 0) + 1;
      say('E', c.id + ' „' + c.t + '“');
      q(`acts.find(a=>a.id===${JSON.stringify(c.id)}).run()`);
      B.path = null;
      return calm();
    }
    // zavreté dvere v ceste
    const dr = near.find((a) => /^Open/.test(a.t) && a.d < 1.3 && (B.used[a.id] || 0) < 6);
    if (dr && B.st_ > 1) {
      keyUp();
      B.used[dr.id] = (B.used[dr.id] || 0) + 1;
      say('DVERE', dr.id);
      q(`acts.find(a=>a.id===${JSON.stringify(dr.id)}).run()`);
      B.path = null;
      return run(1.2);
    }
    let G_ = m;
    if (!m || (atM && wait > 25)) {
      // bez bodu: skús najbližšiu nepoužitú vec v zóne
      A.sort((a, b) => sc(a) - sc(b));
      const a = A.find((a) => (B.used[a.id] || 0) < 2 && !/^Close/.test(a.t));
      if (a) G_ = { x: a.x, y: a.y, k: 'a', id: a.id };
      else return run(0.5);
    }
    // bod je v inej miestnosti: cez dvere, schody, prechody
    if (B.zl !== s.z + s.fl) {
      B.zl = s.z + s.fl;
      B.por = null;
    }
    if (B.por) {
      const a = A.find((a) => a.id === B.por);
      if (!a || B.t - B.porT > 25) B.por = null;
      else if (a.d < 1.5) {
        keyUp();
        const k = 'P' + s.z + a.id;
        B.pu[k] = (B.pu[k] || 0) + 1;
        say('PRECHOD', a.id + ' „' + a.t + '“');
        q(`acts.find(a=>a.id===${JSON.stringify(a.id)}).run()`);
        B.por = B.path = null;
        return calm();
      } else G_ = { x: a.x, y: a.y, k: 'p' };
    }
    const pk = [G_.x.toFixed(1), G_.y.toFixed(1), s.z, s.fl].join();
    if (!B.path || B.pk !== pk || B.t - B.pt > 12) {
      B.path = route(G_);
      B.pk = pk;
      B.pt = B.t;
      B.pi = 0;
      B.ms = B.path ? (B.path.miss ?? 0) : 99;
      if (G_.k !== 'p' && B.ms > 1.6) {
        const e = B.path && B.path.length ? B.path[B.path.length - 1] : [T.x, T.y],
          P = A.filter(
            (a) =>
              /^(Go|Open|Enter|Back|Out|Leave|Climb|Down|Up|To |Into|Exit|Through|Basement|Hide in)|door|stairs|room/i.test(a.t) &&
              !/^Close/.test(a.t),
          ),
          w = (a) =>
            (B.pu['P' + s.z + a.id] || 0) * 30 + a.d * 0.3 + Math.hypot(a.x - e[0], a.y - e[1]) + Math.hypot(a.x - G_.x, a.y - G_.y) * 0.3;
        P.sort((a, b) => w(a) - w(b));
        if (P[0]) {
          B.por = P[0].id;
          B.porT = B.t;
          B.path = null;
          return;
        }
        say('CESTA', `chýba ${B.ms.toFixed(1)} m k bodu ${pk}`);
      }
    }
    const L = B.path || [];
    const K = q('keys');
    const x0 = T.x,
      y0 = T.y;
    for (let i = 0; i < 24; i++) {
      while (B.pi < L.length && Math.hypot(L[B.pi][0] - T.x, L[B.pi][1] - T.y) < 0.28) B.pi++;
      const g = L[B.pi] || (Math.hypot(G_.x - T.x, G_.y - T.y) > 0.5 ? [G_.x, G_.y] : null);
      if (!g || q('G.st') !== 'walk') break;
      q('G').camY = Math.atan2(g[1] - T.y, g[0] - T.x) + Math.PI / 2 + Math.PI;
      K.KeyW = 1;
      K.ShiftLeft = B.slow || B.sneak ? 0 : 1;
      K.KeyC = B.sneak ? 1 : 0;
      TK();
    }
    keyUp();
    await W(1);
    if (Math.hypot(T.x - x0, T.y - y0) < 0.06) {
      B.st_ = (B.st_ || 0) + 1;
      if (B.st_ > 4) {
        // trochu do strany
        q('G').camY += Math.random() * 6;
        K.KeyW = 1;
        await run(0.35);
        keyUp();
        B.path = null;
        B.st_ = 0;
      } else await run(0.15);
    } else B.st_ = 0;
  };
  // minihry: striedavo držať a ťukať všetky vstupy
  async function miniG(s) {
    const k = (B.mini[s.mg] = B.mini[s.mg] || { t: 0 }),
      C = q('CE');
    for (let i = 0; i < 30; i++) {
      const ph = (k.t * 1.0) | 0;
      C.k = C.k || {};
      if (!C.mg) break;
      const o = ['a', 'r', 'l', 'u', 'd'];
      for (const c of o) C.k[c] = 0;
      if (ph % 3 === 0) C.k.a = 1;
      else if (ph % 3 === 1) {
        if (i % 6 === 0) C.kp[['a', 'r', 'a', 'l', 'a', 'd', 'a', 'u'][((k.t * 2) | 0) % 8]] = 1;
      } else if (i % 5 === 0) C.kp.a = 1;
      TK();
      k.t += 1 / 30;
      if (i % 10 === 0) await W(1);
    }
    C.k && (C.k.a = 0);
  }
  B.go = async (ms, lim) => {
    const t0 = performance.now();
    while (performance.now() - t0 < ms) {
      await B.step();
      if (B.n !== B.nr) ((B.nr = B.n), (B.rt = performance.now()));
      if (B.t - B.kt > lim && performance.now() - B.rt > 25000) return 'STOJI';
      if (B.n !== B.n0) {
        B.n0 = B.n;
        return 'NOVE';
      }
    }
    return 'IDE';
  };
})();
