// Interactions de la vitrine Ilian Web Express. Le contenu reste lisible sans JavaScript.
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const WA = '33665470993';

// En-tête opaque après le hero
const top = $('[data-top]');
const hero = $('.hero');
if (top && hero) {
  new IntersectionObserver(([e]) => top.classList.toggle('is-solid', !e.isIntersecting), { rootMargin: '-68px 0px 0px 0px' }).observe(hero);
}

// Formulaire « avant/après » : ouvre WhatsApp avec le message prérempli
$$('[data-ask]').forEach((f) => f.addEventListener('submit', (e) => {
  e.preventDefault();
  const q = f.q.value.trim();
  if (!q) { f.q.focus(); return; }
  const msg = `Bonjour Ilian, je veux mon avant/après gratuit pour : ${q}`;
  location.href = `https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
}));

// Onglets accessibles (offres)
function tabs(list, onChange) {
  const ts = $$('[role=tab]', list);
  const select = (t, focus) => {
    ts.forEach((x) => {
      const on = x === t;
      x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
      const p = x.getAttribute('aria-controls'); if (p) $('#' + p).hidden = !on;
    });
    if (focus) t.focus();
    onChange && onChange(ts.indexOf(t));
  };
  ts.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', (e) => {
      const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); select(ts[(i + d + ts.length) % ts.length], true); }
    });
  });
  return select;
}
const pl = $('.paths__list'); if (pl) tabs(pl);

// Calculateur
const calc = $('[data-calc]');
if (calc) {
  const fmt = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 1 });
  const eur = (n) => new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 0 }).format(n) + ' €';
  const out = (k) => $(`[data-out=${k}]`, calc), res = (k) => $(`[data-res=${k}]`, calc);
  const fill = (i) => i.style.setProperty('--fill', ((i.value - i.min) / (i.max - i.min)) * 100 + '%');
  const run = () => {
    const v = Object.fromEntries($$('input', calc).map((i) => [i.name, +i.value]));
    $$('input', calc).forEach(fill);
    out('visits').textContent = fmt.format(v.visits);
    out('now').textContent = fmt.format(v.now);
    out('new').textContent = fmt.format(v.new);
    out('close').textContent = fmt.format(v.close);
    out('value').textContent = eur(v.value);
    const leads = v.visits * (v.new - v.now) / 100;
    const money = leads * (v.close / 10) * v.value;
    const L = Math.round(leads * 10) / 10;
    res('leads').textContent = (L > 0 ? '+' : '') + fmt.format(L);
    res('money').textContent = (money > 0 ? '+' : '') + eur(Math.round(money / 10) * 10);
    const pb = res('payback');
    if (money <= 0) pb.textContent = 'Avec ces chiffres, le site actuel fait déjà le travail : on peut en parler.';
    else {
      const days = 490 / money * 30;
      pb.textContent = days <= 10 ? 'Une refonte à 490 € serait remboursée en quelques jours.'
        : days <= 45 ? `Une refonte à 490 € serait remboursée en ${Math.max(2, Math.round(days / 7))} semaines environ.`
        : `Une refonte à 490 € serait remboursée en ${Math.round(days / 30)} mois environ.`;
    }
  };
  calc.addEventListener('input', run); run();
}

// Apparition des étapes
const rev = $$('.reveal');
if (rev.length && !REDUCE) {
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.style.transitionDelay = (rev.indexOf(e.target) % 5) * 70 + 'ms'; e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -12% 0px' });
  rev.forEach((r) => io.observe(r));
} else rev.forEach((r) => r.classList.add('in'));

// Avant / après
$$('[data-compare]').forEach((fig) => {
  const r = $('input', fig);
  const set = (v) => fig.style.setProperty('--pos', v + '%');
  r.addEventListener('input', () => set(r.value));
  // petite invitation au geste quand la figure arrive à l'écran
  if (!REDUCE) {
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return; io.disconnect();
      const t0 = performance.now();
      const step = (n) => {
        const k = Math.min(1, (n - t0) / 1400);
        const v = 50 + Math.sin(k * Math.PI * 2) * 18 * (1 - k);
        set(v); if (k < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, { threshold: 0.6 });
    io.observe(fig);
  }
});

// Démo de réponses aux avis
const demo = $('[data-reviews]');
if (demo) {
  const D = [
    { name: 'Inès', s: 5, txt: "Moniteur au top, patient et clair. J'ai eu mon permis du premier coup, merci à toute l'équipe !",
      ans: "Merci Inès, et bravo pour ce permis du premier coup ! Vous avez fait tout le travail, on n'a fait que vous accompagner. Bonne route, et prudence les premiers mois ! L'équipe Virage" },
    { name: 'Thomas', s: 3, txt: "Bonne école, moniteurs sympas, mais c'est compliqué d'avoir des créneaux le samedi.",
      ans: "Merci Thomas pour ce retour honnête. Vous avez raison, le samedi part très vite. Appelez le secrétariat : on regarde ensemble les créneaux en semaine qui collent à votre emploi du temps, pour que vous avanciez sans attendre. L'équipe Virage" },
    { name: 'Marc', s: 1, txt: "Leçon annulée la veille au soir, sans explication. Très déçu.",
      ans: "Bonjour Marc, vous avez raison d'être déçu : une annulation la veille sans explication, ce n'est pas le service que nous voulons offrir, et nous vous présentons nos excuses. Pouvez-vous appeler le secrétariat ? Nous voulons comprendre ce qui s'est passé et vous redonner un créneau en priorité. L'équipe Virage" },
  ];
  const star = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.8l2.5 5.3 5.8.7-4.3 4 1.1 5.7L10 14.7 4.9 17.5 6 11.8 1.7 7.8l5.8-.7z" fill="currentColor"/></svg>';
  const empty = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.8l2.5 5.3 5.8.7-4.3 4 1.1 5.7L10 14.7 4.9 17.5 6 11.8 1.7 7.8l5.8-.7z" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>';
  const f = (k) => $(`[data-rv=${k}]`, demo);
  let timer = null;
  const show = (i) => {
    const d = D[i];
    f('name').textContent = d.name; f('ini').textContent = d.name[0]; f('txt').textContent = d.txt;
    f('stars').innerHTML = star.repeat(d.s) + empty.repeat(5 - d.s);
    f('stars').setAttribute('aria-label', `${d.s} étoile${d.s > 1 ? 's' : ''} sur 5`);
    const a = f('ans'); clearInterval(timer);
    if (REDUCE) { a.textContent = d.ans; return; }
    a.textContent = ''; a.classList.add('typing');
    const chars = [...d.ans]; let n = 0;
    timer = setInterval(() => {
      n += 2; a.textContent = chars.slice(0, n).join('');
      if (n >= chars.length) { clearInterval(timer); a.classList.remove('typing'); }
    }, 18);
  };
  tabs($('.demo__tabs', demo), show);
  let started = false;
  new IntersectionObserver(([e]) => { if (e.isIntersecting && !started) { started = true; show(0); } }, { threshold: 0.4 }).observe(demo);
}
