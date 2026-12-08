// Vitrine v2 : défilement fluide, textes animés, récit épinglé, exemples horizontaux, calculateur, avis.
import Lenis from 'lenis';
import './story.js';

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const WA = '33665470993';

// Défilement fluide (ordinateur uniquement)
let lenis = null;
if (FINE && !REDUCE) {
  lenis = new Lenis({ lerp: 0.09, wheelMultiplier: 1 });
  const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); };
  requestAnimationFrame(raf);
  $$('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
    const id = a.getAttribute('href'); if (id.length < 2) return;
    const t = $(id); if (!t) return; e.preventDefault(); lenis.scrollTo(t, { offset: -70 });
  }));
}

// Titres découpés en mots
function split(el) {
  const walk = (node) => {
    [...node.childNodes].forEach((n) => {
      if (n.nodeType === 3) {
        const parts = n.textContent.split(/(\s+)/);
        const frag = document.createDocumentFragment();
        parts.forEach((p) => {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
          const w = document.createElement('span'); w.className = 'w';
          const i = document.createElement('span'); i.textContent = p; w.appendChild(i); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1) walk(n);
    });
  };
  walk(el);
  $$('.w>span', el).forEach((s, i) => { s.style.transitionDelay = Math.min(i * 45, 600) + 'ms'; });
}
$$('[data-split]').forEach(split);

// Apparitions
const io = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in'); io.unobserve(e.target);
  const c = e.target.querySelector && e.target.querySelector('[data-count]');
  if (c) count(c);
}), { rootMargin: '0px 0px -12% 0px' });
$$('[data-split], .reveal').forEach((el) => (REDUCE ? el.classList.add('in') : io.observe(el)));

function count(el) {
  const n = +el.dataset.count; if (REDUCE) return;
  const t0 = performance.now();
  const step = (t) => { const k = Math.min(1, (t - t0) / 1200), v = Math.round(n * (1 - Math.pow(1 - k, 3))); el.textContent = v + ' %'; if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}

// En-tête : opaque après le hero, se cache en descendant
const top = $('[data-top]');
let lastY = 0;
const onScroll = () => {
  const y = scrollY;
  top.classList.toggle('is-solid', y > innerHeight * 0.6);
  top.classList.toggle('is-hidden', y > lastY && y > innerHeight);
  lastY = y;
  story(); hscroll();
};
addEventListener('scroll', onScroll, { passive: true });

// Récit épinglé
const st = $('.story'), steps = $$('[data-story-steps] li'), bar = $('.story__bar span');
function story() {
  if (!st || REDUCE) return;
  const r = st.getBoundingClientRect(), total = r.height - innerHeight;
  const p = Math.min(1, Math.max(0, -r.top / total));
  const idx = Math.min(steps.length - 1, Math.floor(p * steps.length * 0.999));
  steps.forEach((s, i) => { s.classList.toggle('is-on', i === idx); s.classList.toggle('is-past', i < idx); });
  if (bar) bar.style.setProperty('--p', p * 100 + '%');
}

// Exemples : défilement horizontal épinglé sur grand écran
const hs = $('.hscroll'), track = $('[data-htrack]');
const wide = matchMedia('(min-width: 960px)');
function hsize() {
  if (!hs) return;
  if (!wide.matches || REDUCE) { hs.style.removeProperty('--hh'); track.style.transform = ''; return; }
  const dist = Math.max(0, track.scrollWidth - innerWidth);
  hs.style.setProperty('--hh', innerHeight + dist + 'px');
  hs.dataset.dist = dist;
}
function hscroll() {
  if (!hs || !wide.matches || REDUCE) return;
  const r = hs.getBoundingClientRect(), dist = +hs.dataset.dist || 0;
  const p = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
  track.style.transform = `translate3d(${-p * dist}px,0,0)`;
}
addEventListener('resize', () => { hsize(); hscroll(); });
addEventListener('load', () => { hsize(); hscroll(); });
hsize(); onScroll();

// Boutons aimantés
if (FINE && !REDUCE) $$('[data-magnet]').forEach((b) => {
  b.addEventListener('pointermove', (e) => {
    const r = b.getBoundingClientRect();
    b.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * 0.18}px,${(e.clientY - r.top - r.height / 2) * 0.28}px)`;
  });
  b.addEventListener('pointerleave', () => { b.style.transform = ''; });
});

// Formulaire « avant/après » : ouvre WhatsApp
$$('[data-ask]').forEach((f) => f.addEventListener('submit', (e) => {
  e.preventDefault();
  const q = f.q.value.trim(); if (!q) { f.q.focus(); return; }
  location.href = `https://wa.me/${WA}?text=${encodeURIComponent(`Bonjour Ilian, je veux mon avant/après gratuit pour : ${q}`)}`;
}));

// Calculateur
const calc = $('[data-calc]');
if (calc) {
  const fmt = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 });
  const eur = (n) => new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 }).format(n) + ' €';
  const out = (k) => $(`[data-out=${k}]`, calc), res = (k) => $(`[data-res=${k}]`, calc);
  const run = () => {
    const ins = $$('input', calc), v = Object.fromEntries(ins.map((i) => [i.name, +i.value]));
    ins.forEach((i) => i.style.setProperty('--fill', ((i.value - i.min) / (i.max - i.min)) * 100 + '%'));
    out('visits').textContent = fmt.format(v.visits); out('now').textContent = fmt.format(v.now);
    out('new').textContent = fmt.format(v.new); out('close').textContent = fmt.format(v.close); out('value').textContent = eur(v.value);
    const leads = v.visits * (v.new - v.now) / 100, money = leads * (v.close / 10) * v.value, L = Math.round(leads * 10) / 10;
    res('leads').textContent = (L > 0 ? '+' : '') + fmt.format(L);
    res('money').textContent = (money > 0 ? '+' : '') + eur(Math.round(money / 10) * 10);
    const pb = res('payback');
    if (money <= 0) pb.textContent = 'Avec ces chiffres, votre site fait déjà le travail : on peut en parler.';
    else { const d = 490 / money * 30; pb.textContent = d <= 10 ? 'Une refonte à 490 € serait remboursée en quelques jours.' : d <= 45 ? `Une refonte à 490 € serait remboursée en ${Math.max(2, Math.round(d / 7))} semaines environ.` : `Une refonte à 490 € serait remboursée en ${Math.round(d / 30)} mois environ.`; }
  };
  calc.addEventListener('input', run); run();
}

// Avant / après
$$('[data-compare]').forEach((fig) => {
  const r = $('input', fig), set = (v) => fig.style.setProperty('--pos', v + '%');
  r.addEventListener('input', () => set(r.value));
  if (REDUCE) return;
  const o = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return; o.disconnect();
    const t0 = performance.now();
    const step = (n) => { const k = Math.min(1, (n - t0) / 1600); set(50 + Math.sin(k * Math.PI * 2) * 22 * (1 - k)); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }, { threshold: 0.6 });
  o.observe(fig);
});

// Onglets accessibles
function tabs(list, onChange) {
  const ts = $$('[role=tab]', list);
  const select = (t, focus) => {
    ts.forEach((x) => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; });
    if (focus) t.focus(); onChange(ts.indexOf(t));
  };
  ts.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); select(ts[(i + d + ts.length) % ts.length], true); } });
  });
}

// Démo de réponses aux avis
const demo = $('[data-reviews]');
if (demo) {
  const D = [
    { name: 'Inès', s: 5, txt: "Moniteur au top, patient et clair. J'ai eu mon permis du premier coup, merci à toute l'équipe !", ans: "Merci Inès, et bravo pour ce permis du premier coup ! Vous avez fait tout le travail, on n'a fait que vous accompagner. Bonne route, et prudence les premiers mois ! L'équipe Virage" },
    { name: 'Thomas', s: 3, txt: "Bonne école, moniteurs sympas, mais c'est compliqué d'avoir des créneaux le samedi.", ans: "Merci Thomas pour ce retour honnête. Vous avez raison, le samedi part très vite. Appelez le secrétariat : on regarde ensemble les créneaux en semaine qui collent à votre emploi du temps, pour que vous avanciez sans attendre. L'équipe Virage" },
    { name: 'Marc', s: 1, txt: "Leçon annulée la veille au soir, sans explication. Très déçu.", ans: "Bonjour Marc, vous avez raison d'être déçu : une annulation la veille sans explication, ce n'est pas le service que nous voulons offrir, et nous vous présentons nos excuses. Pouvez-vous appeler le secrétariat ? Nous voulons comprendre ce qui s'est passé et vous redonner un créneau en priorité. L'équipe Virage" },
  ];
  const star = (f) => `<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.8l2.5 5.3 5.8.7-4.3 4 1.1 5.7L10 14.7 4.9 17.5 6 11.8 1.7 7.8l5.8-.7z" fill="${f ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="1.4"/></svg>`;
  const f = (k) => $(`[data-rv=${k}]`, demo);
  let timer = null;
  const show = (i) => {
    const d = D[i];
    f('name').textContent = d.name; f('ini').textContent = d.name[0]; f('txt').textContent = d.txt;
    f('stars').innerHTML = star(1).repeat(d.s) + star(0).repeat(5 - d.s);
    f('stars').setAttribute('aria-label', `${d.s} étoile${d.s > 1 ? 's' : ''} sur 5`);
    const a = f('ans'); clearInterval(timer);
    if (REDUCE) { a.textContent = d.ans; return; }
    a.textContent = ''; a.classList.add('typing');
    const ch = [...d.ans]; let n = 0;
    timer = setInterval(() => { n += 2; a.textContent = ch.slice(0, n).join(''); if (n >= ch.length) { clearInterval(timer); a.classList.remove('typing'); } }, 18);
  };
  tabs($('.demo__tabs', demo), show);
  let on = false;
  new IntersectionObserver(([e]) => { if (e.isIntersecting && !on) { on = true; show(0); } }, { threshold: 0.4 }).observe(demo);
}
