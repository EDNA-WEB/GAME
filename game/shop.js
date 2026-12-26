// Obchod v počítači. Nič sa nepíše ručne: údaje sa prepíšu z hernej karty, takže sem nikto nezadá skutočnú.
import { CARD, drawCard } from './wallet.js';
const I = {
  // jednoduché vlastné obrázky tovaru
  m1: '<path d="M40 8c9 8 12 19 12 30v18H28V38c0-11 3-22 12-30z" fill="#e8e4da"/><path d="M40 8c5 5 8 10 10 16H30c2-6 5-11 10-16zM28 44l-10 16v6l10-6zM52 44l10 16v6l-10-6z" fill="#c3462f"/><circle cx="40" cy="35" r="5" fill="#2f6d78"/>',
  mot: '<rect x="16" y="22" width="12" height="42" rx="2" fill="#a9743c"/><rect x="34" y="16" width="12" height="48" rx="2" fill="#c08a4c"/><rect x="52" y="22" width="12" height="42" rx="2" fill="#a9743c"/><path d="M16 32h12v8H16zM34 28h12v8H34zM52 32h12v8H52z" fill="#c3462f"/>',
  ramp: '<path d="M14 66h52v5H14zM38 12h4v54h-4z" fill="#59636b"/><path d="M40 60L20 70h40z" fill="#8a949c"/><path d="M46 18c4 4 6 9 6 14v18H42V32c0-5 1-10 4-14z" fill="#e0a13f"/>',
  pad: '<path d="M10 38a30 26 0 0160 0c-6-5-14-5-20 0-6-5-14-5-20 0-6-5-14-5-20 0z" fill="#c3462f"/><path d="M30 38a30 26 0 0110-25 30 26 0 0110 25c-6-5-14-5-20 0z" fill="#efe9dc"/><path d="M10 38l28 30M70 38L42 68M30 38l9 30M50 38l-9 30" stroke="#59636b" stroke-width="1.6"/><rect x="35" y="66" width="10" height="8" fill="#2f6d78"/>',
  far: '<rect x="12" y="34" width="16" height="32" rx="3" fill="#c3462f"/><rect x="32" y="34" width="16" height="32" rx="3" fill="#2f6d78"/><rect x="52" y="34" width="16" height="32" rx="3" fill="#e0a13f"/><path d="M14 26h12v8H14zM34 26h12v8H34zM54 26h12v8H54z" fill="#59636b"/>',
  m2: '<path d="M40 4c7 7 9 14 9 22v40H31V26c0-8 2-15 9-22z" fill="#e8e4da"/><path d="M31 42h18v5H31z" fill="#26282c"/><path d="M40 4c4 4 6 8 8 13H32c2-5 4-9 8-13zM31 54L20 68v5l11-5zM49 54l11 14v5l-11-5z" fill="#2f6d78"/>',
  cam: '<rect x="14" y="26" width="52" height="36" rx="6" fill="#26282c"/><circle cx="40" cy="44" r="13" fill="#59636b"/><circle cx="40" cy="44" r="8" fill="#2f6d78"/><circle cx="37" cy="41" r="2.5" fill="#fff"/><rect x="50" y="20" width="10" height="7" fill="#26282c"/>',
  st: '<rect x="10" y="18" width="60" height="36" rx="4" fill="#26282c"/><path d="M15 23h50v26H15z" fill="#143b46"/><path d="M18 45c10-2 16-18 28-19 6 0 10-1 16-1" stroke="#e0a13f" stroke-width="2.5" fill="none"/><path d="M8 62h64l4 8H4z" fill="#8a949c"/>',
};
export const GOODS = [
  ['m1', 'Model 01 kit', 'Body, nose cone, three fins', 24],
  ['mot', 'Rocket motors', 'Pack of 3', 18],
  ['ramp', 'Launch pad', 'Adjustable angle', 45],
  ['pad', 'Large parachute', 'Soft landing', 15],
  ['far', 'Paint set', 'Red, blue, yellow', 12],
  ['m2', 'Model 02', 'Two-stage rocket', 79],
  ['cam', 'On-board camera', 'Films the whole flight', 129],
  ['st', 'Control station', 'Countdown and telemetry', 249],
];
export function createShop(root, api) {
  let cart = [],
    view = 'list',
    tick = 0;
  const $ = (q) => root.querySelector(q),
    sum = () => cart.reduce((a, i) => a + GOODS[i][3], 0),
    eur = (n) => n + ' €',
    pic = (k) => `<svg viewBox="0 0 80 80" aria-hidden="true">${I[k]}</svg>`;
  const head = () =>
    `<header><b>Rocketown</b><span>the shop for young engineers</span><button data-x aria-label="Turn off the computer">Turn off</button></header>`;
  const later = (f, ms) => {
    const t = tick;
    setTimeout(() => t === tick && f(), ms);
  };
  function draw() {
    tick++;
    const G = api.state();
    if (view === 'list')
      root.innerHTML =
        head() +
        `<main class="g">${GOODS.map(([k, n, d, p], i) => {
          const own = G.have.includes(i),
            inn = cart.includes(i);
          return `<article>${pic(k)}<h3>${n}</h3><p>${d}</p><div><b>${eur(p)}</b><button data-i="${i}" ${own ? 'disabled' : ''} class="${inn ? 'in' : ''}">${own ? 'Kúpené' : inn ? 'Vyhodiť' : 'Do košíka'}</button></div></article>`;
        }).join(
          '',
        )}</main><footer><span>${cart.length ? `In cart: ${cart.length}, total <b>${eur(sum())}</b>` : 'Your cart is empty'}</span><button data-pay ${cart.length ? '' : 'disabled'}>Pay</button></footer>`;
    else if (view === 'pay') {
      const t = sum(),
        lim = t > G.limit;
      root.innerHTML =
        head() +
        `<main class="p"><h2>Platba ${eur(t)}</h2><ul>${cart.map((i) => `<li>${GOODS[i][1]}<b>${eur(GOODS[i][3])}</b></li>`).join('')}</ul>
      <button class="w" data-card ${G.card && !lim ? '' : 'disabled'}><b>Otcova karta</b><small>${!G.card ? "You don't have it. Maybe it's in Dad's wallet." : lim ? 'The card only has ' + eur(G.limit) + '.' : 'Remaining: ' + eur(G.limit) + '.'}</small></button>
      <button class="w" data-cash ${G.euro >= t ? '' : 'disabled'}><b>Cash to the courier</b><small>${G.euro ? 'In your pocket: ' + eur(G.euro) + '.' : 'Your pocket is empty.'}</small></button></main><footer><button class="s" data-back>Back to the shop</button></footer>`;
    } else if (view === 'card') {
      root.innerHTML =
        head() +
        `<main class="p c"><canvas width="1024" height="646" aria-label="Dad's card"></canvas><div class="f"><label>Name on card<output></output></label><label>Card number<output></output></label><label>Expires<output></output></label><label>CVV<output></output></label></div></main><footer><button class="s" data-pay>Back</button><button data-type>Copy from the card</button></footer>`;
      drawCard($('canvas').getContext('2d'));
    } else if (view === 'wait') root.innerHTML = head() + `<main class="m"><i></i><h2>Banka overuje platbu…</h2></main>`;
    else
      root.innerHTML = head() + `<main class="m"><h2>Order placed!</h2><p>${api.last || ''}</p><button data-back>See more</button></main>`;
  }
  function type() {
    const o = [...root.querySelectorAll('output')],
      T = [CARD.name, CARD.num, CARD.exp, CARD.cvv],
      b = $('[data-type]');
    b.disabled = true;
    let f = 0,
      c = 0;
    const t = tick,
      step = () => {
        if (t !== tick) return;
        if (f > 3) {
          b.disabled = false;
          b.removeAttribute('data-type');
          b.setAttribute('data-go', '');
          b.textContent = 'Pay ' + eur(sum());
          return;
        }
        o[f].textContent = T[f].slice(0, ++c);
        api.key();
        if (c >= T[f].length) {
          f++;
          c = 0;
        }
        setTimeout(step, 48);
      };
    step();
  }
  function buy(how) {
    const t = sum(),
      L = cart.slice();
    view = 'wait';
    draw();
    later(
      () => {
        api.bought(how, t, L);
        cart = [];
        view = 'done';
        api.last =
          how === 'card'
            ? 'The courier is on the way. And Dad just got a text from the bank…'
            : 'The courier is on the way. Keep your cash ready.';
        draw();
      },
      how === 'card' ? 2200 : 900,
    );
  }
  root.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b || b.disabled) return;
    api.click();
    const d = b.dataset;
    if ('x' in d) {
      tick++;
      return api.close();
    }
    if ('i' in d) {
      const i = +d.i;
      cart = cart.includes(i) ? cart.filter((q) => q !== i) : [...cart, i];
      const y = $('main').scrollTop;
      draw();
      $('main').scrollTop = y;
      return;
    }
    if ('type' in d) return type();
    if ('go' in d) return buy('card');
    if ('cash' in d) return buy('cash');
    view = 'card' in d ? 'card' : 'pay' in d ? 'pay' : 'list';
    draw();
  });
  return {
    open() {
      view = 'list';
      root.hidden = false;
      draw();
    },
    close() {
      tick++;
      root.hidden = true;
    },
    reset() {
      cart = [];
      view = 'list';
    },
  };
}
