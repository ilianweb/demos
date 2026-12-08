// Sites clients v2 : particules 3D au scroll, défilement fluide, titres mot à mot, récit épinglé, bandeau réactif.
import Lenis from 'lenis';
import { mount } from './morph.js';

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE = matchMedia('(hover: hover) and (pointer: fine)').matches;

const gl = $('canvas[data-morph]');
if (gl) mount(gl);

// Défilement fluide (souris uniquement, le tactile garde le défilement natif)
let lenis = null;
if (FINE && !REDUCE) {
  lenis = new Lenis({ lerp: 0.09 });
  const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); };
  requestAnimationFrame(raf);
  $$('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
    const id = a.getAttribute('href'); if (id.length < 2) return;
    const t = $(id); if (!t) return; e.preventDefault(); lenis.scrollTo(t, { offset: -80 });
  }));
}

// Titres découpés en mots
function split(el) {
  const walk = (node) => [...node.childNodes].forEach((n) => {
    if (n.nodeType === 3) {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach((p) => {
        if (!p) return;
        if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
        const w = document.createElement('span'); w.className = 'w';
        const i = document.createElement('span'); i.textContent = p; w.appendChild(i); frag.appendChild(w);
      });
      n.replaceWith(frag);
    } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
  });
  walk(el);
  $$('.w>span', el).forEach((s, i) => { s.style.transitionDelay = Math.min(i * 55, 700) + 'ms'; });
}
function fit() {
  $$('.h1, .h2').forEach((el) => {
    el.style.fontSize = '';
    const par = el.parentElement, cs = getComputedStyle(par);
    const avail = par.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const words = $$('.w', el);
    const widest = () => (words.length ? Math.max(...words.map((w) => w.getBoundingClientRect().width)) : el.scrollWidth);
    let size = parseFloat(getComputedStyle(el).fontSize), n = 0;
    while (widest() > avail + 1 && size > 22 && n++ < 40) { size -= 1; el.style.fontSize = size + 'px'; }
  });
}
$$('[data-split]').forEach(split);
fit();
if (document.fonts) { document.fonts.ready.then(fit); document.fonts.load('800 40px Archivo').then(fit).catch(() => {}); }
addEventListener('load', fit); setTimeout(fit, 600); setTimeout(fit, 1600);
let rw = innerWidth; addEventListener('resize', () => { if (innerWidth !== rw) { rw = innerWidth; fit(); } });

// Apparitions (décalées entre voisins)
const io = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  const el = e.target;
  if (el.classList.contains('reveal') && !el.style.transitionDelay) {
    const sib = [...el.parentElement.children].filter((c) => c.classList.contains('reveal'));
    el.style.transitionDelay = Math.min(5, sib.indexOf(el)) * 70 + 'ms';
  }
  el.classList.add('in'); io.unobserve(el);
  $$('[data-count]', el).forEach(count);
}), { rootMargin: '0px 0px -10% 0px' });
$$('[data-split], .reveal').forEach((el) => (REDUCE ? el.classList.add('in') : io.observe(el)));
// le hero apparaît en premier, sans attendre le scroll
requestAnimationFrame(() => $$('.hero [data-split], .hero .reveal').forEach((el, i) => { if (el.classList.contains('reveal')) el.style.transitionDelay ||= (250 + i * 110) + 'ms'; el.classList.add('in'); }));

function count(el) {
  if (REDUCE || el.dataset.done) return; el.dataset.done = 1;
  const n = +el.dataset.count, from = n > 1900 && n < 2100 ? n - 40 : 0, t0 = performance.now();
  const step = (t) => { const k = Math.min(1, (t - t0) / 1400); const v = Math.round(from + (n - from) * (1 - Math.pow(1 - k, 3))); el.textContent = n >= 10000 || (n >= 1000 && (n < 1900 || n > 2100)) ? v.toLocaleString('fr-FR') : v; if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}

// En-tête, bandeau
const hd = $('.hd');
const marq = $('.marq__t');
let lastY = scrollY, mx = 0, mv = 0, dir = 1;
const onScroll = () => {
  const y = scrollY;
  if (hd) { hd.classList.toggle('is-solid', y > 10); hd.classList.toggle('is-hidden', y > lastY && y > innerHeight * 0.9); }
  mv += Math.abs(y - lastY) * 0.06; if (y !== lastY) dir = y > lastY ? 1 : -1;
  lastY = y;
};
addEventListener('scroll', onScroll, { passive: true }); onScroll();

if (marq && !REDUCE) {
  let last = performance.now();
  const tick = (t) => {
    const dt = Math.min(0.05, (t - last) / 1000); last = t;
    mv *= Math.pow(0.04, dt);
    mx -= (40 + mv * 12) * dt * dir;
    const w = marq.scrollWidth / 2; if (w) { if (mx <= -w) mx += w; if (mx > 0) mx -= w; }
    marq.style.transform = `translate3d(${mx}px,0,0)`;
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

// Boutons aimantés (souris)
if (FINE && !REDUCE) $$('[data-magnet]').forEach((b) => {
  b.addEventListener('pointermove', (e) => {
    const r = b.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
    b.style.transform = `translate(${x * 0.18}px, ${y * 0.28}px)`;
  });
  b.addEventListener('pointerleave', () => { b.style.transform = ''; });
});

// Barre du bas masquée quand le formulaire est à l'écran
const dock = $('.dock'), form = $('#devis');
if (dock && form) new IntersectionObserver(([e]) => dock.classList.toggle('is-hidden', e.isIntersecting), { threshold: 0.15 }).observe(form);

// Formulaire de devis
const f = $('form[data-devis]');
if (f) f.addEventListener('submit', (e) => {
  e.preventDefault();
  if (!f.reportValidity()) return;
  const ok = $('.form__ok', f);
  if (f.dataset.devis === 'demo') {
    ok.hidden = false;
    ok.textContent = "Aperçu : sur le site en ligne, cette demande arrive directement dans votre boîte mail et sur votre téléphone.";
    return;
  }
  const lines = $$('input,select,textarea', f).filter((i) => i.name && i.value).map((i) => `${i.dataset.label || i.name} : ${i.value}`);
  location.href = `mailto:${f.dataset.to}?subject=${encodeURIComponent('Demande de devis')}&body=${encodeURIComponent(lines.join('\n'))}`;
});

// Encadré « ce qui change » (aperçus)
const box = $('.changes-box'), open = $('[data-changes]');
if (box && open) {
  const set = (v) => { box.hidden = !v; open.setAttribute('aria-expanded', v); if (v) $('.x', box).focus(); };
  open.addEventListener('click', () => set(box.hidden));
  $('.x', box).addEventListener('click', () => { set(false); open.focus(); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !box.hidden) { set(false); open.focus(); } });
}
