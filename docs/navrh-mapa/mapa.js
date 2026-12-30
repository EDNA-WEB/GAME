// NÁVRH novej mapy (klávesa M). Hra ho zatiaľ nenačítava. Pri zapracovaní nahradí mapOpen + bigDraw a kreslenie bodov vo wtMini.
// Skúšobne sa púšťa cez ukazka.py, ktorý ho vloží do bežiacej hry.
(() => {
  // ---- značky: vlastné kresby v mriežke 24 x 24; prvé písmeno f = výplň, s = čiara
  const IC = {
    home: 'fM12 3 2.5 11.5H5V20h5v-5h4v5h5v-8.500h2.500z',
    school: 'fM12 4 1 9l11 5 8-3.600V17h2V9zM5 13v4c2 2.400 12 2.400 14 0v-4l-7 3.200z',
    police: 'fM12 2 4 5v6.500c0 5 3.400 8.600 8 10.500 4.600-1.900 8-5.500 8-10.500V5z',
    camp: 'fM12 4 2 20h7.500L12 14.500 14.500 20H22z',
    rocket: 'fM12 1.500c3.500 3 4.500 7 4 11.500l3 3.500V20l-4.500-2h-5L5 20v-3.500L8 13C7.500 8.500 8.500 4.500 12 1.500zM10.500 19h3L12 23z',
    hospital: 'fM9 3h6v6h6v6h-6v6H9v-6H3V9h6z',
    fire: 'fM12.500 2c.5 4 5.500 6 5.500 12a6 6 0 0 1-12 0c0-2.500 1.200-4 2.300-5 .2 1.600.9 2.400 1.700 2.700C9.500 8 10.500 4.500 12.500 2z',
    clock: 'sM12 3.500a8.500 8.500 0 1 0 .01 0zM12 7.500V12l3.500 2.500',
    cart: 'fM2 4h3l1 3h15l-2.500 8H8L5 6H2zM9 17a2 2 0 1 0 .01 0zM17 17a2 2 0 1 0 .01 0z',
    tool: 'fM21 6.500l-3.500 3.500-3-.5-.5-3L17.500 3C14 1.800 10.300 4.500 11 8.500L3 16.500 7.500 21l8-8c4 .7 6.700-3 5.500-6.500z',
    car: 'fM5 11 7 5.500h10L19 11l2 1.500V18h-2.500v2h-3v-2h-7v2h-3v-2H3v-5.500zM8.300 7.300 7.200 11h9.600l-1.100-3.700z',
    warn: 'fM12 2 1.500 21h21zM11 9h2v6h-2zM11 16.500h2v2h-2z',
    target: 'sM12 4a8 8 0 1 0 .01 0zM12 1v6M12 17v6M1 12h6M17 12h6',
    cane: 'sM9 21V8a3.500 3.500 0 0 1 7 0v1.500',
    church: 'fM11 1h2v3h3v2h-3v3l7 5v8h-5.500v-4a2.500 2.500 0 0 0-5 0v4H4v-8l7-5V6H8V4h3z',
    fuel: 'fM4 3h10v8h1.500c1 0 1.500.6 1.500 1.500V17c0 1 1.500 1 1.500 0V9l-2.500-2.500L17.200 5 21 9v8.500c0 3.400-5.500 3.400-5.500 0V13H14v8H4zM6 5v4h6V5z',
    film: 'fM3 5h18v14H3zM5 7v2h2V7zM5 11v2h2v-2zM5 15v2h2v-2zM17 7v2h2V7zM17 11v2h2v-2zM17 15v2h2v-2zM9 8v8l6-4z',
    hall: 'fM12 2 2 8v2h20V8zM4 11h3v7H4zM10.500 11h3v7h-3zM17 11h3v7h-3zM2 19h20v3H2z',
    law: 'sM12 3v18M7 21h10M4 6h16M5.500 6 2.500 14h6zM18.500 6l-3 8h6z',
    book: 'fM2 4c4-1 7 0 9 2v15c-2-2-5-3-9-2zM22 4c-4-1-7 0-9 2v15c2-2 5-3 9-2z',
    news: 'fM3 4h14v16H5a2 2 0 0 1-2-2zM18 8h3v10a2 2 0 0 1-3 0zM5 6.500v4h10v-4zM5 12.500v1.700h10v-1.700zM5 16v1.700h7V16z',
    coffin: 'fM8 2h8l4 7-4 13H8L4 9zM11 6v2.500H8.500v2H11V17h2v-6.500h2.500v-2H13V6z',
    tree: 'fM12 1 5 10h3l-4.500 7H11v5h2v-5h7.500L16 10h3z',
    ball: 'sM12 3.500a8.500 8.500 0 1 0 .01 0zM12 8l4 3-1.500 4.500h-5L8 11zM12 3.500V8M16 11l4-1.500M14.500 15.500l2.500 4M9.500 15.500 7 19.500M8 11 4 9.500',
    wave: 'sM2 8c3-3 5 3 8 0s5 3 8 0c1.500-1.500 3-1 4 0M2 15c3-3 5 3 8 0s5 3 8 0c1.500-1.500 3-1 4 0',
    trailer: 'fM2 6h17a2 2 0 0 1 2 2v7h2v2H11a3 3 0 0 0-6 0H2zM5 8.500v3.500h4V8.500zM12 8.500V15h4V8.500zM8 15.500a2 2 0 1 0 .01 0z',
    bed: 'fM2 5h2.500v7H11V8h7a4 4 0 0 1 4 4v7h-2.500v-3h-15v3H2zM7.700 7.500a1.900 1.900 0 1 0 .01 0z',
    kid: 'fM12 2.500a3.300 3.300 0 1 0 .01 0zM7 10.500h10l1.500 6H16V22h-3v-4.500h-2V22H8v-5.500H5.500z',
    bars: 'fM3 3h18v3H3zM3 18h18v3H3zM4.500 6h2.500v12H4.500zM10.700 6h2.600v12h-2.600zM17 6h2.500v12H17z',
    eye: 'fM12 5C6.500 5 3 9 1.500 12 3 15 6.500 19 12 19s9-4 10.500-7C21 9 17.500 5 12 5zM12 8a4 4 0 1 1-.01 0zM12 10a2 2 0 1 0 .01 0z',
    toy: 'fM12 1.500 14 7l5.500-2L17 10.500l5.500 1.500-5.500 2L19.500 19 14 17l-2 5.500L10 17l-5.500 2L7 14l-5.500-2L7 10.500 4.500 5 10 7z',
    boat: 'fM11 2v11H3zM13 5l7 8h-7zM2 15h20l-3.500 6h-13z',
    radio: 'sM12 9.500 7.500 22M12 9.500 16.500 22M9.500 17h5M8.500 10.500a4.500 4.500 0 0 1 0-6M15.500 10.500a4.500 4.500 0 0 0 0-6M5.500 13a9 9 0 0 1 0-11M18.500 13a9 9 0 0 0 0-11',
    cup: 'fM3 7h14v2h1.500a3.500 3.500 0 0 1 0 7H16a5 5 0 0 1-4 3H8a5 5 0 0 1-5-5zM17 11v3h1.300a1.500 1.500 0 0 0 0-3zM6 2h1.700v3.500H6zM11 2h1.700v3.500H11z',
    bus: 'fM5 3h14a2 2 0 0 1 2 2v13h-2v2.500h-3V18H8v2.500H5V18H3V5a2 2 0 0 1 2-2zM5 6v5.500h14V6zM6.500 13.500a1.300 1.300 0 1 0 .01 0zM17.500 13.500a1.300 1.300 0 1 0 .01 0z',
    house: 'sM3.500 11.500 12 4l8.500 7.500M6 10v10h12V10M10.500 20v-5h3v5',
  };
  const CAT = {
    you: ['Edward', '#ffc428'],
    law: ['Services', '#6fa8ff'],
    shop: ['Shops and food', '#5fd08a'],
    fun: ['Town and free time', '#ff9ac0'],
    dark: ['Outskirts', '#ff8a5c'],
    ppl: ['People', '#d9c7ff'],
    bus: ['Bus stops', '#e8e6df'],
  };
  // názov v hre: [druh, značka, dá sa dnu, poznámka, dôležitosť 1 až 3 (1 vidno názov vždy)]
  const PT = {
    Home: ['you', 'home', 1, 'A closet under the stairs. It has a door. Mostly.', 1],
    School: ['you', 'school', 1, 'Eight hours a day. Good behaviour does not shorten it.', 1],
    'Launch field': ['you', 'target', 0, 'One day the whole town will look up. From right here.', 1],
    "Derek's garage": ['shop', 'tool', 1, 'Derek fixes cars. He does not ask whose.', 2],
    Police: ['law', 'police', 1, 'They have questions. I have a backpack.', 1],
    Hospital: ['law', 'hospital', 1, 'Pyjamas are enough to get in.', 1],
    'Fire station': ['law', 'fire', 0, 'They know the way to the church now.', 2],
    'Town Hall': ['law', 'hall', 1, 'Stamps, forms and a very long corridor.', 2],
    Courthouse: ['law', 'law', 0, 'I plan to see it only from outside.', 3],
    'Youth detention': ['law', 'bars', 0, 'Plan B. Nobody asked me.', 2],
    "Children's home": ['law', 'kid', 0, 'I had a bed here. Now I have a closet.', 2],
    Freshway: ['shop', 'cart', 1, 'Food, bicycles and a guard who counts children.', 1],
    'H&M Coffee House': ['shop', 'cup', 1, 'Ann makes cocoa. The window faces the whole street.', 1],
    'Gas station': ['shop', 'fuel', 0, 'Smells like a rocket. Is not a rocket.', 2],
    Motel: ['shop', 'bed', 0, 'Nobody here uses a real name.', 2],
    'Clock Square': ['fun', 'clock', 0, 'You can wait here until the night.', 1],
    'Space Museum': ['fun', 'rocket', 1, 'Sixteen metres. Mine will be bigger.', 1],
    Church: ['fun', 'church', 1, 'Every Sunday. In a suit.', 1],
    Cinema: ['fun', 'film', 1, 'Dark and warm. Two hours of peace.', 2],
    Library: ['fun', 'book', 1, 'The only quiet place that is quiet on purpose.', 2],
    Gazette: ['fun', 'news', 0, 'Today it is news. Tomorrow it wraps a fish.', 3],
    'Funeral home': ['fun', 'coffin', 0, 'The only business in town that never closes.', 3],
    'City park': ['fun', 'tree', 0, 'Benches, ducks and older boys.', 2],
    Stadium: ['fun', 'ball', 0, 'I was picked last here too.', 2],
    'Old pool': ['fun', 'wave', 0, 'Closed. Nobody says why.', 3],
    'Camp Blackpine': ['dark', 'camp', 1, 'Summer camp. The forest is bigger than the brochure.', 1],
    Scrapyard: ['dark', 'car', 1, 'The crane can lift a car. Good to know.', 1],
    'Crazy Hill': ['dark', 'warn', 0, 'Nope. Nope. Absolutely nope.', 1],
    'Trailer park': ['dark', 'trailer', 0, 'The dogs are not on a chain.', 2],
    'Toy factory': ['dark', 'toy', 0, 'It stopped making toys a long time ago.', 2],
    Boathouse: ['dark', 'boat', 0, 'One boat. No oars.', 3],
    'Radio tower': ['dark', 'radio', 0, 'The highest place in town. The red light never sleeps.', 2],
    'Old lady': ['ppl', 'cane', 0, 'She still wants her clock back.', 2],
    'Walter Grey': ['ppl', 'eye', 0, 'The whole town talks about him. Nobody talks to him.', 2],
    "Micky's house": ['ppl', 'house', 0, 'I know the way. I wish I did not.', 2],
  };
  const PTS = WMK.map((q) => ({ n: q[1], x: q[2], y: q[3] }))
    .concat({ n: "Micky's house", x: D5[0], y: D5[1] })
    .filter((p) => PT[p.n])
    .map((p) => {
      const [k, i, inn, t, pr] = PT[p.n];
      return { ...p, k, i, inn, t, pr };
    })
    .concat(BST.map((b) => ({ n: 'Bus: ' + b[0], x: b[1], y: b[2], k: 'bus', i: 'bus', t: 'The bus takes you to any other stop.', pr: 4 })));
  const ST = [
    ['Main Street', 0, 0, 0], ['Main Street', -520, -20.5, -0.09], ['Oak Avenue', -230, 45, 1], ['Clock Avenue', -145, 45, 1],
    ['Church Street', -62, -150, 1], ['Museum Avenue', 62, 125, 1], ['Pine Avenue', 150, 45, 1], ['School Lane', 265, -60, 1],
    ['School Street', -10, -206.6, 0], ['Mid Street', 60, -95, 0], ['North Street', 0, 85, 0], ['River Road', 0, 165, 0], ['Maple Street', -276.7, -160, 1],
    ['West Loop', -400, -110, 1], ['West Loop', -200, -300, 0], ['Birch Lane', -320, -56, 0], ['Rail Road', 335, -60, 1], ['Oak Avenue', -230, -150, 1],
  ];
  // ---- lesné cesty do navigácie
  if (!RG_.f) {
    RG_.f = 1;
    const nr = (x, y) => RG_.reduce((b, n, i) => (hypot(n[0] - x, n[1] - y) < hypot(RG_[b][0] - x, RG_[b][1] - y) ? i : b), 0),
      way = (from, L) => {
        let a = from;
        for (const [x, y] of L) {
          RG_.push([x, y, [a]]);
          RG_[a][2].push(RG_.length - 1);
          a = RG_.length - 1;
        }
        return a;
      };
    const on = (x, y) => {
      // nová križovatka uprostred cesty
      let B = [1e9];
      RG_.forEach((n, i) => n[2].forEach((k) => {
        if (k < i) return;
        const m = RG_[k], dx = m[0] - n[0], dy = m[1] - n[1], t = clamp(((x - n[0]) * dx + (y - n[1]) * dy) / (dx * dx + dy * dy || 1)),
          X = n[0] + dx * t, Y = n[1] + dy * t, d = hypot(X - x, Y - y);
        if (d < B[0]) B = [d, X, Y, i, k];
      }));
      const [, X, Y, i, k] = B, c = RG_.length;
      RG_[i][2].splice(RG_[i][2].indexOf(k), 1);
      RG_[k][2].splice(RG_[k][2].indexOf(i), 1);
      RG_.push([X, Y, [i, k]]);
      RG_[i][2].push(c);
      RG_[k][2].push(c);
      return c;
    };
    const cp = way(nr(-462, 100), [[-440, 145]]);
    way(cp, [[-400, 150], [-364, 150], [-330, 152], [-290, 172], [-236, 168], [-230, 165]]);
    let e = RG_.length - 1, o = nr(-229, 165.1);
    if (o === e) o = RG_.findIndex((n) => n[0] === -230 && n[1] === 165);
    if (o !== e) RG_[o][2].push(e), RG_[e][2].push(o);
    way(on(-292, -1), [[-292, 4], [-300, 60], [-330, 104], [-364, 118], [-440, 145]]);
    e = RG_.length - 1;
    RG_[cp][2].push(e), RG_[e][2].push(cp);
    way(on(-104, 165), [[-104, 176]]);
  }
  const IMG = {};
  const im = (n) => {
    if (!IMG[n]) (IMG[n] = new Image()).src = '/__mapa/map_' + n + '.jpg';
    return IMG[n];
  };
  const P2 = {};
  const icon = (x, id, X, Y, s, col, bg) => {
    const d = IC[id], q = (P2[id] ||= new Path2D(d.slice(1)));
    x.save();
    x.translate(X - s / 2, Y - s / 2);
    x.scale(s / 24, s / 24);
    x.fillStyle = x.strokeStyle = col;
    if (d[0] === 'f') x.fill(q, 'evenodd');
    else (x.lineWidth = 2.4), (x.lineJoin = x.lineCap = 'round'), x.stroke(q);
    x.restore();
  };
  // ---- jedna značka: tmavý krúžok s farebnou kresbou; vybraná je plná
  const pin = (x, p, X, Y, r, on, dk) => {
    const c = CAT[p.k][1];
    x.beginPath();
    if (p.k === 'bus') x.roundRect(X - r, Y - r, r * 2, r * 2, r * 0.45);
    else x.arc(X, Y, r, 0, 7);
    x.fillStyle = on ? c : '#14161a';
    x.fill();
    x.lineWidth = Math.max(1.5, r * 0.13);
    x.strokeStyle = on ? '#14161a' : c;
    x.stroke();
    icon(x, p.i, X, Y, r * 1.28, on ? '#14161a' : c);
  };
  const css = document.createElement('style');
  css.textContent = `#gm{position:fixed;inset:0;z-index:20;background:#1b1e21;color:#f2f0ea;font:500 15px/1.35 'Barlow Condensed','Oswald',system-ui,sans-serif;font-family:inherit;user-select:none;touch-action:none}
#gm[hidden]{display:none}#gm canvas{position:absolute;inset:0;width:100%;height:100%;cursor:grab}#gm canvas.dr{cursor:grabbing}#gm canvas.pt{cursor:pointer}
#gm .hd{position:absolute;left:28px;top:22px;pointer-events:none;background:#14161a;border-radius:10px;padding:13px 18px 12px;max-width:min(420px,60vw)}#gm .hd b{display:block;font:400 34px/1 Anton,Impact,sans-serif;letter-spacing:.5px;color:#fff}#gm .hd span{color:#ffc428;font-weight:600;font-size:15px;display:block;margin-top:7px}#gm .hd em{font-style:normal;color:#aeb2b8;margin-right:10px}
#gm .lg{position:absolute;right:0;top:0;bottom:0;width:286px;background:#14161a;display:flex;flex-direction:column}
#gm .lg h3{font:400 21px/1 Anton,Impact,sans-serif;margin:24px 20px 12px;letter-spacing:.3px}
#gm .ls{overflow:auto;flex:1;padding:0 10px 14px;scrollbar-width:thin;scrollbar-color:#4a4e55 transparent}
#gm .ct{display:flex;align-items:center;gap:9px;width:100%;background:none;border:0;color:inherit;font:inherit;font-weight:700;padding:10px 10px 5px;text-align:left;cursor:pointer}
#gm .ct i{width:9px;height:9px;border-radius:50%;flex:none}#gm .ct em{margin-left:auto;font-style:normal;font-weight:600;font-size:13px;color:#aeb2b8}#gm .ct.off{opacity:.45}
#gm .it{display:flex;align-items:center;gap:10px;width:100%;background:none;border:0;border-radius:6px;color:#dcdad4;font:inherit;padding:4px 10px;text-align:left;cursor:pointer}
#gm .it:hover{background:#2a2e34}#gm .it.on{background:#ffc428;color:#14161a;font-weight:700}#gm .it canvas{position:static;width:24px;height:24px;flex:none;cursor:pointer}
#gm button:focus-visible{outline:2px solid #ffc428;outline-offset:-2px}
#gm .cd{position:absolute;left:28px;bottom:66px;width:min(340px,calc(100vw - 40px));background:rgba(18,20,24,.95);border-radius:10px;padding:16px 18px}#gm .cd[hidden]{display:none}
#gm .cd b{display:block;font:400 25px/1.1 Anton,Impact,sans-serif;color:#fff}#gm .cd p{margin:7px 0 12px;color:#cfccc4}#gm .cd .ro{display:flex;gap:18px;font-weight:700;margin-bottom:13px}#gm .cd .ro span{color:#c98bff}#gm .cd .ro i{font-style:normal;color:#aeb2b8;font-weight:600}
#gm .cd button{border:0;border-radius:7px;font:inherit;font-weight:700;padding:9px 15px;cursor:pointer;background:#ffc428;color:#14161a;margin-right:8px}#gm .cd button+button{background:#33383f;color:#f2f0ea}
#gm .ky{position:absolute;left:0;right:286px;bottom:0;height:46px;padding:0 28px;display:flex;align-items:center;gap:20px;background:#14161a;font-size:14px;color:#cfccc4;white-space:nowrap;overflow:hidden}#gm kbd{display:inline-block;background:#33383f;color:#fff;border-radius:4px;padding:1px 7px;font:inherit;font-weight:700;margin-right:6px}
#gm .zm{position:absolute;right:306px;bottom:62px;display:grid;gap:6px}#gm .zm button{width:44px;height:44px;border:0;border-radius:8px;background:rgba(18,20,24,.93);color:#fff;font:700 22px/1 system-ui;cursor:pointer}
#gm .sc{position:absolute;left:50%;bottom:62px;display:none}`;
  document.head.append(css);
  const e = document.createElement('div');
  e.id = 'gm';
  e.hidden = true;
  e.innerHTML =
    '<canvas class="m"></canvas><div class="hd"><b>BLACKWOOD</b><span></span></div><aside class="lg"><h3>Places</h3><div class="ls"></div></aside><div class="cd" hidden></div><div class="zm"><button data-z="1" aria-label="Zoom in">+</button><button data-z="-1" aria-label="Zoom out">−</button><button data-z="0" aria-label="Center on Edward">◎</button></div><div class="ky"><span><kbd>Wheel</kbd>Zoom</span><span><kbd>Drag</kbd>Move</span><span><kbd>Click</kbd>Set the way</span><span><kbd>Right click</kbd>Clear</span><span><kbd>C</kbd>Edward</span><span><kbd>M</kbd>Close</span></div>';
  document.body.append(e);
  const cv = e.querySelector('.m'), x = cv.getContext('2d'), $q = (s) => e.querySelector(s);
  const M = { th: 'dark', cx: 0, cy: 0, z: 1, tx: 0, ty: 0, tz: 1, sel: null, off: {}, hv: null, an: 1, k: {} };
  const W = () => e.clientWidth, H = () => e.clientHeight, side = () => (W() > 760 ? 286 : 0),
    ox = () => (W() - side()) / 2, oy = () => (H() - 46) / 2,
    zmin = () => Math.min((W() - side()) / 1100, (H() - 46) / 820);
  const S = (X, Y) => [(X - M.cx) * M.z + ox(), -(Y - M.cy) * M.z + oy()], U = (a, b) => [(a - ox()) / M.z + M.cx, -(b - oy()) / M.z + M.cy];
  const mid = (v, a, b) => (a > b ? (a + b) / 2 : clamp(v, a, b)); // celé mesto na obrazovke = v strede
  const lim = () => {
    M.tz = clamp(M.tz, zmin(), 9);
    const a = ox() / M.tz, b = oy() / M.tz;
    M.tx = mid(M.tx, WX0 + a, WX1 - a);
    M.ty = mid(M.ty, WY0 + b, WY1 - b);
  };
  const len = (L) => L.reduce((s, q, i) => (i ? s + hypot(q[0] - L[i - 1][0], q[1] - L[i - 1][1]) : 0), 0);
  function route(p) {
    WT.wp = [p.x, p.y, p.n];
    WT.rt = wtRoute(wtP(), WT.wp);
    M.sel = p;
    M.an = 0;
    snd.tone(700, 0, 0.06, 0.05);
    const c = $q('.cd');
    c.hidden = false;
    c.innerHTML = `<b>${p.n}</b><p>${p.t || 'Your own marker.'}</p><div class="ro"><span>${Math.round(len(WT.rt) / 10) * 10} m</span><i>${p.inn ? 'You can go inside' : p.k === 'bus' ? 'Bus stop' : p.k ? 'Outside only' : 'Marker'}</i></div><button data-a="go">Go there</button><button data-a="cl">Clear the way</button>`;
    c.querySelector('[data-a=go]').onclick = () => open_(0);
    c.querySelector('[data-a=cl]').onclick = clear_;
    list();
  }
  function clear_() {
    WT.wp = WT.rt = null;
    M.sel = null;
    $q('.cd').hidden = true;
    list();
  }
  function list() {
    const L = $q('.ls');
    const sc = L.scrollTop;
    L.textContent = '';
    for (const k in CAT) {
      const P = PTS.filter((p) => p.k === k), b = document.createElement('button');
      b.className = 'ct' + (M.off[k] ? ' off' : '');
      b.innerHTML = `<i style="background:${CAT[k][1]}"></i>${CAT[k][0]}<em>${M.off[k] ? 'hidden' : P.length}</em>`;
      b.onclick = () => ((M.off[k] = !M.off[k]), list());
      L.append(b);
      if (M.off[k]) continue;
      for (const p of P) {
        const i = document.createElement('button'), c = document.createElement('canvas');
        c.width = c.height = 48;
        pin(c.getContext('2d'), p, 24, 24, 21, 0);
        i.className = 'it' + (M.sel === p ? ' on' : '');
        i.append(c, p.n.replace('Bus: ', ''));
        i.onclick = () => {
          M.tx = p.x;
          M.ty = p.y;
          M.tz = Math.max(M.tz, 2.4);
          lim();
          route(p);
        };
        L.append(i);
      }
    }
    L.scrollTop = sc;
  }
  function draw_() {
    const d = Math.min(2, devicePixelRatio || 1), w = W(), h = H();
    if (cv.width !== (w * d) | 0 || cv.height !== (h * d) | 0) (cv.width = w * d), (cv.height = h * d);
    x.setTransform(d, 0, 0, d, 0, 0);
    const dk = M.th === 'dark', I = im(M.th);
    x.fillStyle = dk ? '#303a35' : '#a0b48e';
    x.fillRect(0, 0, w, h);
    const [a, b] = S(WX0, WY1);
    x.imageSmoothingQuality = 'high';
    if (I.width) x.drawImage(I, a, b, 1100 * M.z, 820 * M.z);
    // názvy ulíc
    if (M.z > 1.9) {
      x.font = `600 ${clamp(M.z * 3.6, 11, 19)}px Oswald,'Barlow Condensed',system-ui,sans-serif`;
      x.textAlign = 'center';
      x.textBaseline = 'middle';
      x.fillStyle = dk ? '#15171a' : '#4a4438';
      for (const [n, X, Y, r] of ST) {
        const [p, q] = S(X, Y);
        x.save();
        x.translate(p, q);
        x.rotate(r === 1 ? -PI / 2 : r);
        x.fillText(n, 0, 1);
        x.restore();
      }
    }
    // cesta: nakreslí sa od Edwarda k cieľu
    if (WT.rt) {
      const L = WT.rt, T = len(L) * M.an;
      const ln = (upto) => {
        let s = 0;
        x.beginPath();
        x.moveTo(...S(...L[0]));
        for (let i = 1; i < L.length; i++) {
          const g = hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1]), f = clamp((upto - s) / (g || 1));
          x.lineTo(...S(L[i - 1][0] + (L[i][0] - L[i - 1][0]) * f, L[i - 1][1] + (L[i][1] - L[i - 1][1]) * f));
          s += g;
          if (s > upto) break;
        }
      };
      x.lineJoin = x.lineCap = 'round';
      const t = clamp(M.z * 4.4, 5, 15);
      ln(T);
      x.lineWidth = t + 4;
      x.strokeStyle = '#2a1040';
      x.stroke();
      x.lineWidth = t;
      x.strokeStyle = '#b45cff';
      x.stroke();
    }
    // body
    const V = PTS.filter((p) => !M.off[p.k] && (p.pr < 4 || M.z > 1.75 || p === M.sel)).sort((p, q) => (p === M.sel) - (q === M.sel) || (p === M.hv) - (q === M.hv) || q.pr - p.pr),
      R0 = clamp(10 + M.z * 3.2, 13, 21), box_ = [];
    M.V = [];
    for (const p of V) {
      const [X, Y] = S(p.x, p.y), on = p === M.sel, r = on ? R0 * 1.25 : p === M.hv ? R0 * 1.12 : p.pr === 4 ? R0 * 0.68 : p.pr === 3 ? R0 * 0.85 : R0;
      if (X < -60 || X > w + 60 || Y < -60 || Y > h + 60) continue;
      p.s = [X, Y, r];
      M.V.push(p);
      box_.push([X - r, Y - r, X + r, Y + r]);
      pin(x, p, X, Y, r, on, dk);
    }
    // názvy: dôležité prvé, nikdy sa neprekrývajú
    for (const p of [...M.V].sort((p, q) => (q === M.sel) - (p === M.sel) || (q === M.hv) - (p === M.hv) || p.pr - q.pr)) {
      const big = p === M.sel || p === M.hv;
      if (!big && (p.pr === 4 || (p.pr === 3 && M.z < 2) || (p.pr === 2 && M.z < 1.35))) continue;
      const [X, Y, r] = p.s, f = big ? 19 : p.pr === 1 ? 17 : 15;
      x.font = `400 ${f}px Anton,Impact,sans-serif`;
      const tw = x.measureText(p.n).width / 2 + 4;
      const ok = [[X, Y + r + f * 0.75], [X, Y - r - f * 0.7], [X + r + tw + 2, Y], [X - r - tw - 2, Y]].find(([a, b]) => {
        const q = [a - tw, b - f * 0.6, a + tw, b + f * 0.6];
        return (big || !box_.some((o) => o[0] < q[2] && o[2] > q[0] && o[1] < q[3] && o[3] > q[1])) && (box_.push(q), 1);
      });
      if (!ok) continue;
      x.textAlign = 'center';
      x.textBaseline = 'middle';
      x.lineJoin = 'round';
      x.lineWidth = 5;
      x.strokeStyle = dk ? 'rgba(18,20,24,.92)' : 'rgba(255,253,246,.95)';
      x.strokeText(p.n, ...ok);
      x.fillStyle = dk ? (big ? CAT[p.k][1] : '#f2f0ea') : '#1b1a15';
      x.fillText(p.n, ...ok);
    }
    if (M.sel && !M.sel.k) {
      const [X, Y] = S(M.sel.x, M.sel.y);
      x.beginPath();
      x.arc(X, Y, 11, 0, 7);
      x.fillStyle = '#b45cff';
      x.fill();
      x.lineWidth = 4;
      x.strokeStyle = '#fff';
      x.stroke();
    }
    if (M.goal) {
      const [X, Y] = S(M.goal.x, M.goal.y), s = 13 + 2 * sin(performance.now() / 260);
      x.save();
      x.translate(X, Y - 33);
      x.rotate(PI / 4);
      x.lineWidth = 5;
      x.strokeStyle = '#14161a';
      x.fillStyle = '#ffc428';
      x.strokeRect(-s / 2 - 3, -s / 2 - 3, s + 6, s + 6);
      x.fillRect(-s / 2 - 3, -s / 2 - 3, s + 6, s + 6);
      x.restore();
    }
    // Edward
    {
      const [X, Y] = S(...wtP());
      x.save();
      x.translate(X, Y);
      x.beginPath();
      x.arc(0, 0, 26 + 5 * sin(performance.now() / 300), 0, 7);
      x.fillStyle = 'rgba(255,255,255,.22)';
      x.fill();
      x.rotate(PI - TR.yaw);
      x.beginPath();
      x.moveTo(0, -17);
      x.lineTo(12, 13);
      x.lineTo(0, 6);
      x.lineTo(-12, 13);
      x.closePath();
      x.fillStyle = '#fff';
      x.lineWidth = 5;
      x.strokeStyle = '#14161a';
      x.lineJoin = 'round';
      x.stroke();
      x.fill();
      x.restore();
    }
  }
  function loop() {
    if (e.hidden) return;
    const k = M.k, v = 13 / M.z;
    if (k.x || k.y || k.z) (M.tx += (k.x || 0) * v), (M.ty += (k.y || 0) * v), (M.tz *= 1 + (k.z || 0) * 0.03);
    lim();
    const q = M.dr ? 1 : 0.22;
    if (M.pv) {
      // priblíženie drží bod pod kurzorom
      M.z += (M.tz - M.z) * q;
      const [X, Y] = M.pv.w;
      M.cx = X - (M.pv.a - ox()) / M.z;
      M.cy = Y + (M.pv.b - oy()) / M.z;
      const a = ox() / M.z, b = oy() / M.z;
      M.cx = mid(M.cx, WX0 + a, WX1 - a);
      M.cy = mid(M.cy, WY0 + b, WY1 - b);
      M.tx = M.cx;
      M.ty = M.cy;
      if (abs(M.tz - M.z) < 0.002) M.pv = null;
    } else {
      M.z += (M.tz - M.z) * q;
      M.cx += (M.tx - M.cx) * q;
      M.cy += (M.ty - M.cy) * q;
    }
    M.an = min(1, M.an + 0.045);
    draw_();
    requestAnimationFrame(loop);
  }
  const hit = (a, b) => (M.V || []).filter((p) => hypot(p.s[0] - a, p.s[1] - b) < p.s[2] + 5).sort((p, q) => hypot(p.s[0] - a, p.s[1] - b) - hypot(q.s[0] - a, q.s[1] - b))[0];
  const zoom = (f, a = ox(), b = oy()) => {
    M.pv = { a, b, w: U(a, b) };
    M.tz = clamp(M.tz * f, zmin(), 9);
  };
  const PO_ = new Map();
  cv.onwheel = (v) => (v.preventDefault(), zoom(v.deltaY < 0 ? 1.28 : 1 / 1.28, v.clientX, v.clientY));
  cv.onpointerdown = (v) => {
    if (v.button === 2) return;
    try { cv.setPointerCapture(v.pointerId); } catch {}
    PO_.set(v.pointerId, [v.clientX, v.clientY]);
    M.mv = PO_.size > 1 ? 99 : 0;
    M.pv = null;
  };
  cv.onpointermove = (v) => {
    const o = PO_.get(v.pointerId);
    if (!o) {
      M.hv = hit(v.clientX, v.clientY) || null;
      cv.className = 'm' + (M.hv ? ' pt' : '');
      return;
    }
    const n = [v.clientX, v.clientY];
    if (PO_.size === 2) {
      const [p] = [...PO_].filter((q) => q[0] !== v.pointerId).map((q) => q[1]);
      M.tz = clamp((M.z * hypot(n[0] - p[0], n[1] - p[1])) / max(20, hypot(o[0] - p[0], o[1] - p[1])), zmin(), 9);
    }
    M.mv += hypot(n[0] - o[0], n[1] - o[1]);
    if (M.mv > 5) {
      M.dr = 1;
      cv.className = 'm dr';
      M.tx -= (n[0] - o[0]) / M.z / PO_.size;
      M.ty += (n[1] - o[1]) / M.z / PO_.size;
      lim();
    }
    PO_.set(v.pointerId, n);
  };
  cv.onpointerup = cv.onpointercancel = (v) => {
    if (!PO_.delete(v.pointerId)) return;
    M.dr = PO_.size ? 1 : 0;
    cv.className = 'm';
    if (M.mv > 5 || v.type === 'pointercancel') return;
    const p = hit(v.clientX, v.clientY), [X, Y] = U(v.clientX, v.clientY);
    if (p && p === M.sel) return clear_();
    route(p || { n: 'Marker', x: X, y: Y });
  };
  cv.oncontextmenu = (v) => (v.preventDefault(), clear_());
  const me = () => ([M.tx, M.ty] = wtP());
  for (const b of e.querySelectorAll('.zm button')) b.onclick = () => (+b.dataset.z ? zoom(+b.dataset.z > 0 ? 1.6 : 1 / 1.6) : ((M.pv = null), me()));
  const KM = { KeyW: ['y', 1], ArrowUp: ['y', 1], KeyS: ['y', -1], ArrowDown: ['y', -1], KeyA: ['x', -1], ArrowLeft: ['x', -1], KeyD: ['x', 1], ArrowRight: ['x', 1], Equal: ['z', 1], NumpadAdd: ['z', 1], Minus: ['z', -1], NumpadSubtract: ['z', -1] };
  const key = (v) => {
    if (e.hidden) return;
    const k = KM[v.code];
    v.stopImmediatePropagation();
    if (k) M.k[k[0]] = v.type === 'keydown' ? k[1] : 0;
    else if (v.type === 'keydown' && !v.repeat) {
      if (v.code === 'KeyC') (M.pv = null), me();
      if (v.code === 'KeyM' || v.code === 'Escape') open_(0);
    }
  };
  addEventListener('keydown', key, true);
  addEventListener('keyup', key, true);
  function open_(on) {
    e.hidden = !on;
    PCM.pau = !!on;
    if (!on) return lockM();
    unlockM();
    M.k = {};
    M.tz = M.z = Math.max(zmin(), 1.6);
    me();
    lim();
    M.cx = M.tx;
    M.cy = M.ty;
    M.an = 1;
    const t = ((G.clk % 1440) + 1440) % 1440 | 0;
    $q('.hd span').innerHTML = `<em>${(t / 60) | 0}:${String(t % 60).padStart(2, '0')}</em>`;
    $q('.hd span').append(M.goal ? M.goal.n : txGoal());
    list();
    if (!M.sel) $q('.cd').hidden = true;
    loop();
  }
  const txGoal = () => (WT.story ? $('goal').textContent : 'Free roam');
  // ---- minimapa s rovnakým podkladom a značkami (nahradí kreslenie vo wtMini)
  function mini(q, w, h) {
    const P = wtP(), r = G.camY, s = 1.75, cx = w / 2, cy = h * 0.58, dk = M.th === 'dark',
      T = (X, Y) => {
        const a = (X - P[0]) * s, b = -(Y - P[1]) * s;
        return [cx + a * cos(r) - b * sin(r), cy + a * sin(r) + b * cos(r)];
      };
    q.setTransform(1, 0, 0, 1, 0, 0);
    q.fillStyle = dk ? '#303a35' : '#a0b48e';
    q.fillRect(0, 0, w, h);
    q.save();
    q.translate(cx, cy);
    q.rotate(r);
    q.drawImage(im(M.th), (WX0 - P[0]) * s, (P[1] - WY1) * s, 1100 * s, 820 * s);
    q.restore();
    if (WT.rt) {
      q.beginPath();
      WT.rt.forEach((o, i) => (i ? q.lineTo(...T(...o)) : q.moveTo(...T(...o))));
      q.lineJoin = q.lineCap = 'round';
      q.lineWidth = 13;
      q.strokeStyle = '#2a1040';
      q.stroke();
      q.lineWidth = 9;
      q.strokeStyle = '#b45cff';
      q.stroke();
    }
    for (const p of PTS) {
      const goal = WT.wp && p.n === WT.wp[2], R_ = goal ? 21 : p.pr === 4 ? 11 : 17, m = R_ + 4;
      let [a, b] = T(p.x, p.y);
      if (a < m || a > w - m || b < m || b > h - m) {
        if (!goal && p.n !== 'Home') continue;
        const da = a - cx, db = b - cy, k = min((da > 0 ? w - m - cx : cx - m) / max(1e-3, abs(da)), (db > 0 ? h - m - cy : cy - m) / max(1e-3, abs(db)));
        a = cx + da * k;
        b = cy + db * k;
      }
      pin(q, p, a, b, R_, goal);
    }
    q.save();
    q.translate(cx, cy);
    q.rotate(PI - TR.yaw + r);
    q.beginPath();
    q.moveTo(0, -17);
    q.lineTo(12, 13);
    q.lineTo(0, 6);
    q.lineTo(-12, 13);
    q.closePath();
    q.lineWidth = 5;
    q.lineJoin = 'round';
    q.strokeStyle = '#14161a';
    q.stroke();
    q.fillStyle = '#fff';
    q.fill();
    q.restore();
  }
  window.MAPA = { mini, M, PTS, IC, CAT, open: open_, route, clear: clear_, zoom, draw: draw_, im, pin, len, icon, lim };
})()
