// Interactions des sites clients (exemples et aperçus).
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;

const hd = $('.hd');
if (hd) addEventListener('scroll', () => hd.classList.toggle('is-solid', scrollY > 8), { passive: true });

// Masque la barre du bas quand le formulaire de devis est à l'écran
const dock = $('.dock'), form = $('#devis');
if (dock && form) new IntersectionObserver(([e]) => dock.classList.toggle('is-hidden', e.isIntersecting), { threshold: 0.2 }).observe(form);

// Apparitions douces
const rv = $$('.rv');
if (!REDUCE && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    const sib = [...e.target.parentElement.children].filter((c) => c.classList.contains('rv'));
    e.target.style.transitionDelay = Math.min(4, sib.indexOf(e.target)) * 60 + 'ms';
    e.target.classList.add('in'); io.unobserve(e.target);
  }), { rootMargin: '0px 0px -10% 0px' });
  rv.forEach((r) => io.observe(r));
} else rv.forEach((r) => r.classList.add('in'));

// Formulaire de devis
const f = $('form[data-devis]');
if (f) f.addEventListener('submit', (e) => {
  e.preventDefault();
  if (!f.reportValidity()) return;
  const demo = f.dataset.devis === 'demo';
  const ok = $('.form__ok', f);
  if (demo) {
    ok.hidden = false;
    ok.textContent = "Aperçu : dans la version en ligne, cette demande arrive directement dans votre boîte mail et sur votre téléphone.";
    return;
  }
  const lines = $$('input,select,textarea', f).filter((i) => i.name && i.value).map((i) => `${i.dataset.label || i.name} : ${i.value}`);
  location.href = `mailto:${f.dataset.to}?subject=${encodeURIComponent('Demande de devis')}&body=${encodeURIComponent(lines.join('\n'))}`;
});

// Encadré « ce qui change » sur les aperçus
const box = $('.changes-box'), open = $('[data-changes]');
if (box && open) {
  const set = (v) => { box.hidden = !v; open.setAttribute('aria-expanded', v); if (v) $('.x', box).focus(); };
  open.addEventListener('click', () => set(box.hidden));
  $('.x', box).addEventListener('click', () => { set(false); open.focus(); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !box.hidden) { set(false); open.focus(); } });
  setTimeout(() => { if (box.hidden && scrollY < 200) set(true); }, 2600);
}
