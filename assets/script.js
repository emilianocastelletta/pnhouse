{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)');

// Menu, lingua, anno
const burger = $('.burger'), nav = $('#menu'), lang = $('.lang');
const toggle = open => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
burger.addEventListener('click', () => toggle(!nav.classList.contains('open')));
nav.addEventListener('click', ev => { if (ev.target.closest('a')) toggle(false); });
document.addEventListener('click', ev => { if (!lang.contains(ev.target)) lang.open = false; });
document.addEventListener('keydown', ev => { if (ev.key === 'Escape') { toggle(false); lang.open = false; } });
$('#year').textContent = new Date().getFullYear();

// Ingresso: la capanna si apre con lo scorrimento
const enter = $('.enter'), float = $('.float');
if (enter) {
  const gable = $('.gable'), book = $('#prenota');
  let queued = false;
  const paint = () => {
    queued = false;
    const run = enter.offsetHeight - innerHeight + 68, p = Math.min(1, Math.max(0, scrollY / (run * .85)));
    if (!calm.matches) gable.style.setProperty('--p', (p * p * (3 - 2 * p)).toFixed(4));
    const b = book.getBoundingClientRect();
    float.classList.toggle('show', scrollY > innerHeight * .8 && b.top > innerHeight * .8);
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); paint();
}

// Galleria a schermo intero
const box = $('#lightbox');
if (box) {
  const shots = $$('.shot'), big = $('img', box); let at = 0;
  const show = i => { at = (i + shots.length) % shots.length; big.src = shots[at].dataset.full; big.alt = $('img', shots[at]).alt; };
  shots.forEach((s, i) => s.addEventListener('click', () => { show(i); box.showModal(); }));
  $('.x', box).addEventListener('click', () => box.close());
  $('.prev', box).addEventListener('click', () => show(at - 1));
  $('.next', box).addEventListener('click', () => show(at + 1));
  box.addEventListener('keydown', ev => { if (ev.key === 'ArrowLeft') show(at - 1); if (ev.key === 'ArrowRight') show(at + 1); });
}

// Luce reale di San Gemini: altezza del sole dall'ora locale
const land = $('[data-land]');
if (land) {
  const LAT = 42.61, LON = 12.55, R = Math.PI / 180;
  const parts = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Rome', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, +x.value]));
  const now = new Date(), utcMin = now.getUTCHours() * 60 + now.getUTCMinutes();
  const local = parts.hour * 60 + parts.minute, off = ((local - utcMin + 2160) % 1440) - 720;
  const day = (Date.UTC(parts.year, parts.month - 1, parts.day) - Date.UTC(parts.year, 0, 0)) / 864e5;
  const B = 2 * Math.PI * (day - 81) / 365, eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B);
  const dec = 23.45 * R * Math.sin(B), noon = 720 - 4 * LON - eot + off;
  const alt = m => Math.asin(Math.sin(LAT * R) * Math.sin(dec) + Math.cos(LAT * R) * Math.cos(dec) * Math.cos((m - noon) / 4 * R)) / R;
  const half = Math.acos((Math.sin(-.833 * R) - Math.sin(LAT * R) * Math.sin(dec)) / (Math.cos(LAT * R) * Math.cos(dec))) / R * 4;
  const hm = m => { m = Math.round(m); return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); };
  const keys = ['s1', 's2', 'sun', 'h1', 'h2', 'h3', 'h4', 'h5', 'wall', 'roof'];
  const looks = [ // [altezza del sole, colori]
    [-14, '0b1230 26345f f4f1e0 1c2748 172039 121a2c 0d1420 070b12 3c3f5a 262338'],
    [-5, '1f2a5c b0587a ffd9a0 5a4674 443a5c 33334a 232a34 12181d 8a6478 553040'],
    [1, '33407c f08a4b ffe2a0 8a5a7c 6d4a5e 4f4a3c 38402c 1f281b e0a06a 8c3b1e'],
    [10, '2f6595 e2a878 fff0c4 8d8fa0 7d8468 66743f 4c5c30 26371f ecc795 a54c28'],
    [28, '1f6098 74aeca fffbe6 7fa0ae 86a06c 6c8c44 4a6d31 26431f f1dcb8 b4552d']
  ].map(([a, c]) => [a, c.split(' ').map(h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)))]);
  const sun = $('.sun', land), light = m => {
    const a = Math.max(-14, Math.min(28, alt(m)));
    let i = 0; while (i < looks.length - 2 && a > looks[i + 1][0]) i++;
    const [a0, c0] = looks[i], [a1, c1] = looks[i + 1], t = (a - a0) / (a1 - a0);
    keys.forEach((k, n) => land.style.setProperty('--' + k, `rgb(${c0[n].map((v, j) => Math.round(v + (c1[n][j] - v) * t))})`));
    const x = 800 + (m - noon) / half * 620, y = 440 - alt(m) * 6;
    sun.style.transform = `translate(${x}px,${Math.max(110, y)}px)`;
    sun.style.opacity = alt(m) < -6 ? 0 : 1;
    const dark = Math.min(1, Math.max(0, (1 - a) / 9));
    $('.stars', land).style.opacity = dark * .6; $('.wins', land).style.opacity = dark;
  };
  light(local);
  const range = $('#ore');
  if (range) {
    const out = $('#ora'), set = m => { out.textContent = hm(m); light(m); };
    $('#alba').textContent = hm(noon - half); $('#tramonto').textContent = hm(noon + half);
    range.value = local; set(local);
    range.addEventListener('input', () => { set(+range.value); $('#adesso').style.visibility = 'hidden'; range.setAttribute('aria-valuetext', hm(+range.value)); });
  }
}

// Date e ospiti riportati su Booking.com e nel messaggio WhatsApp
const stay = $('#stay');
if (stay) {
  const from = $('#arrivo'), to = $('#partenza'), who = $('#ospiti'), bk = $('#go-booking'), wa = $('#go-wa');
  const bk0 = bk.href, wa0 = new URL(wa.href).searchParams.get('text');
  const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const next = s => { const [y, m, d] = s.split('-').map(Number); return iso(new Date(y, m - 1, d + 1)); };
  const nice = s => { if (!s) return '…'; const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString(document.documentElement.lang, { day: 'numeric', month: 'long', year: 'numeric' }); };
  from.min = iso(new Date()); to.min = next(from.min);
  const sync = () => {
    if (from.value) { to.min = next(from.value); if (to.value && to.value <= from.value) to.value = to.min; }
    const u = new URL(bk0);
    if (from.value && to.value) { u.searchParams.set('checkin', from.value); u.searchParams.set('checkout', to.value); }
    u.searchParams.set('group_adults', who.value); bk.href = u;
    const vals = [nice(from.value), nice(to.value), who.value]; let i = 0;
    wa.href = 'https://wa.me/393479417502?text=' + encodeURIComponent(wa0.replace(/…/g, () => vals[i++] ?? '…'));
  };
  stay.addEventListener('change', sync); stay.addEventListener('submit', ev => ev.preventDefault()); sync();
}

// Atlante: direzione e distanza reali, raggio regolabile
const map = $('#map');
if (map) {
  const NS = 'http://www.w3.org/2000/svg', CX = 500, CY = 400, RAD = 310, far = km => Math.sqrt(km / 80) * RAD;
  const el = (tag, at, parent, text) => { const n = document.createElementNS(NS, tag); for (const k in at) n.setAttribute(k, at[k]); if (text != null) n.textContent = text; parent.append(n); return n; };
  const items = $$('#list li').map((li, i) => { const km = +li.dataset.km, t = +li.dataset.b * Math.PI / 180; return { li, i, km, x: CX + Math.sin(t) * far(km), y: CY - Math.cos(t) * far(km), name: $('strong', li).textContent, url: $('a', li).href }; });
  const narrow = matchMedia('(max-width: 700px)'), slider = $('#raggio'), out = $('#km span');
  let ring;
  const draw = () => {
    map.replaceChildren();
    const small = narrow.matches; map.setAttribute('viewBox', small ? '145 45 710 720' : '0 0 1000 800');
    for (const km of [10, 25, 50, 80]) { el('circle', { class: 'ring', cx: CX, cy: CY, r: far(km) }, map); el('text', { x: CX + 5, y: CY + far(km) - 7, 'font-size': small ? 21 : 14, opacity: .75 }, map, km + ' km'); }
    ring = el('circle', { class: 'on', cx: CX, cy: CY, r: far(+slider.value) }, map);
    const [n, e, s, w] = map.dataset.card.split(' ');
    [[n, CX, 78], [e, CX + 332, CY + 7], [s, CX, 754], [w, CX - 332, CY + 7]].forEach(([c, x, y]) => el('text', { x, y, 'text-anchor': 'middle', 'font-size': 24, 'font-weight': 600 }, map, c));
    el('path', { d: `M${CX - 17} ${CY + 14}v-18l17-13 17 13v18z`, fill: '#fff' }, map);
    if (small) { // allontana i numeri che si toccano
      items.forEach(p => { p.px = p.x; p.py = p.y; });
      for (let k = 0; k < 120; k++) for (const a of items) { for (const b of items) if (a.i < b.i) { const dx = b.px - a.px, dy = b.py - a.py, d = Math.hypot(dx, dy) || 1; if (d < 48) { const m = (48 - d) / 2 / d; a.px -= dx * m; a.py -= dy * m; b.px += dx * m; b.py += dy * m; } } const hx = a.px - CX, hy = a.py - CY, h = Math.hypot(hx, hy) || 1; if (h < 50) { a.px = CX + hx / h * 50; a.py = CY + hy / h * 50; } }
    }
    for (const side of [0, 1]) {
      const col = items.filter(p => (p.x >= CX) === !!side).sort((a, b) => a.y - b.y);
      const gap = Math.min(64, 700 / Math.max(1, col.length - 1)), mid = col.reduce((t, p) => t + p.y, 0) / col.length;
      const top = Math.max(40, Math.min(760 - gap * (col.length - 1), mid - gap * (col.length - 1) / 2));
      col.forEach((p, k) => {
        const g = el('g', { class: 'pl' }, map); p.g = g;
        if (small) { el('circle', { cx: p.px, cy: p.py, r: 22 }, g); el('text', { class: 'num', x: p.px, y: p.py + 8, 'font-size': 22 }, g, p.i + 1); }
        else {
          const ly = top + gap * k, lx = side ? 845 : 155;
          el('path', { d: `M${p.x} ${p.y}L${side ? lx - 34 : lx + 34} ${ly}H${side ? lx - 6 : lx + 6}` }, g);
          el('circle', { cx: p.x, cy: p.y, r: 8 }, g);
          const words = p.name.split(' '), lines = ['']; words.forEach(q => { const c = lines.at(-1); if ((c + ' ' + q).trim().length > 14 && c) lines.push(q); else lines[lines.length - 1] = (c + ' ' + q).trim(); });
          lines.forEach((t, j) => el('text', { class: 'nm', x: lx, y: ly + 6 + (j - (lines.length - 1) / 2) * 19, 'font-size': 17, 'font-weight': 600, 'text-anchor': side ? 'start' : 'end' }, g, t));
        }
        g.addEventListener('click', () => open(p.url, '_blank', 'noopener'));
      });
    }
    range();
  };
  const range = () => { const v = +slider.value; out.textContent = v; ring.setAttribute('r', far(v)); for (const p of items) { const off = p.km > v; p.g.classList.toggle('off', off); p.li.classList.toggle('off', off); } };
  items.forEach(p => { for (const [on, f] of [['pointerenter', true], ['pointerleave', false], ['focusin', true], ['focusout', false]]) p.li.addEventListener(on, () => p.g.classList.toggle('hot', f)); });
  slider.addEventListener('input', range); narrow.addEventListener('change', draw); draw();
}
}
