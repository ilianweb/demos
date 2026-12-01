/* Ilian Web Express — modèle « Pro ». Aucune donnée n'est envoyée depuis la démo :
   les formulaires sont vérifiés dans le navigateur puis affichent un récapitulatif.
   Le contenu saisi n'est jamais injecté en HTML (textContent uniquement). */
(function () {
  "use strict";
  var d = document;
  d.documentElement.classList.add("js");

  var cfg = {};
  try { cfg = JSON.parse((d.getElementById("cfg") || {}).textContent || "{}"); } catch (e) { cfg = {}; }

  /* Apparition au défilement */
  var rv = d.querySelectorAll(".rv");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } });
    }, { rootMargin: "0px 0px -6% 0px" });
    rv.forEach(function (el) {
      if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add("in"); else io.observe(el);
    });
    /* Filet de sécurité : tout s'affiche même si l'observateur ne se déclenche pas */
    setTimeout(function () { rv.forEach(function (el) { el.classList.add("in"); }); }, 2500);
  } else { rv.forEach(function (el) { el.classList.add("in"); }); }

  /* Horaires : ligne du jour */
  var jsDay = new Date().getDay(); // 0 = dimanche
  var row = d.querySelector('tr[data-d="' + ((jsDay + 6) % 7) + '"]');
  if (row) row.classList.add("today");

  function fmtEur(n) { return Math.round(n).toLocaleString("fr-FR") + " €"; }
  function clean(s, max) { return String(s || "").replace(/[\u0000-\u001f<>]/g, " ").trim().slice(0, max || 200); }
  function okPhone(s) { return /^(?:\+33\s?|0)[1-9](?:[\s.-]?\d{2}){4}$/.test(s.trim()); }
  function okMail(s) { return /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i.test(s.trim()); }

  /* Simulateur de mensualité */
  var sim = d.getElementById("sim");
  if (sim) {
    var M = sim.querySelector("[name=montant]"), D = sim.querySelector("[name=duree]"),
        T = sim.querySelector("[name=taux]"), A = sim.querySelector("[name=assu]");
    var calc = function () {
      var c = Math.min(Math.max(+M.value || 0, 0), 5e6), n = (+D.value || 20) * 12,
          t = Math.min(Math.max(+T.value || 0, 0), 15) / 100 / 12, a = Math.min(Math.max(+A.value || 0, 0), 2) / 100;
      var m = t ? c * t / (1 - Math.pow(1 + t, -n)) : c / n, ma = c * a / 12;
      d.getElementById("o-m").textContent = fmtEur(m + ma);
      d.getElementById("o-hors").textContent = fmtEur(m);
      d.getElementById("o-cout").textContent = fmtEur(m * n - c + ma * n);
      d.getElementById("v-montant").textContent = fmtEur(c);
      d.getElementById("v-duree").textContent = D.value + " ans";
      d.getElementById("v-taux").textContent = String(T.value).replace(".", ",") + " %";
    };
    [M, D, T, A].forEach(function (el) { el.addEventListener("input", calc); });
    calc();
  }

  /* Formulaires simples (estimation, devis) */
  d.querySelectorAll("form.simple").forEach(function (f) {
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var err = f.querySelector(".err"), hp = f.querySelector(".hp input");
      if (hp && hp.value) return; // robot
      var tel = f.querySelector("[name=tel]"), mail = f.querySelector("[name=email]"), ok = f.querySelector("[name=rgpd]");
      var msg = "";
      if (!clean(f.querySelector("[name=nom]").value, 80)) msg = "Indiquez votre nom.";
      else if (!(tel && okPhone(tel.value)) && !(mail && okMail(mail.value))) msg = "Indiquez un téléphone ou un e-mail valide.";
      else if (ok && !ok.checked) msg = "Merci de cocher la case de consentement.";
      err.textContent = msg;
      if (msg) return;
      f.hidden = true;
      var done = d.getElementById(f.getAttribute("data-done"));
      done.classList.add("on");
      done.querySelector(".who").textContent = clean(f.querySelector("[name=nom]").value, 80);
    });
  });

  /* Prise de rendez-vous */
  var bk = d.getElementById("rdv");
  if (bk) {
    var hours = cfg.h || ["9-19", "9-19", "9-19", "9-19", "9-19", "9-13", "F"];
    var daysEl = d.getElementById("days"), slotsEl = d.getElementById("slots");
    var state = { day: null, slot: null, mode: null };
    var J = ["dim", "lun", "mar", "mer", "jeu", "ven", "sam"];
    var MO = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];

    var hnum = function (s) { var q = String(s).split(":"); return (+q[0] || 0) + (+(q[1] || 0)) / 60; };
    var slotsFor = function (date) {
      var spec = hours[(date.getDay() + 6) % 7] || "F", out = [];
      if (spec === "F") return out;
      spec.split(",").forEach(function (r) {
        var p = r.split("-"), a = hnum(p[0]), b = hnum(p[1]);
        for (var h = Math.ceil(a); h + 1 <= b && out.length < 9; h += 1.5) {
          var hh = Math.floor(h), mm = Math.round((h - hh) * 60);
          out.push(hh + "h" + (mm ? String(mm).padStart(2, "0") : ""));
        }
      });
      return out;
    };

    var press = function (group, btn) {
      group.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
      btn.setAttribute("aria-pressed", "true");
    };

    var renderSlots = function (date) {
      slotsEl.textContent = "";
      var list = slotsFor(date);
      if (!list.length) { var p = d.createElement("p"); p.className = "note"; p.textContent = "Pas de rendez-vous ce jour-là."; slotsEl.appendChild(p); return; }
      list.forEach(function (s) {
        var b = d.createElement("button");
        b.type = "button"; b.className = "slot"; b.textContent = s; b.setAttribute("aria-pressed", "false");
        b.addEventListener("click", function () { state.slot = s; press(slotsEl, b); });
        slotsEl.appendChild(b);
      });
    };

    var now = new Date(), first = null;
    for (var i = 1, n = 0; n < 12 && i < 30; i++) {
      var dt = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i);
      var b = d.createElement("button");
      b.type = "button"; b.className = "day"; b.setAttribute("aria-pressed", "false");
      var s1 = d.createElement("small"); s1.textContent = J[dt.getDay()];
      var s2 = d.createElement("b"); s2.textContent = dt.getDate();
      var s3 = d.createElement("small"); s3.textContent = MO[dt.getMonth()];
      b.appendChild(s1); b.appendChild(s2); b.appendChild(s3);
      if (!slotsFor(dt).length) b.disabled = true; else if (!first) first = { b: b, dt: dt };
      (function (btn, date) {
        btn.addEventListener("click", function () {
          state.day = date; state.slot = null; press(daysEl, btn); renderSlots(date);
        });
      })(b, dt);
      daysEl.appendChild(b); n++;
    }
    if (first) { first.b.click(); }

    var modes = d.getElementById("modes");
    modes.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () { state.mode = b.textContent; press(modes, b); });
    });

    bk.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var err = bk.querySelector(".err");
      if (bk.querySelector(".hp input").value) return;
      var nom = clean(bk.nom.value, 80), tel = bk.tel.value, mail = bk.email.value, msg = "";
      if (!state.day || !state.slot) msg = "Choisissez un jour et un créneau.";
      else if (!state.mode) msg = "Choisissez la formule : visio, téléphone ou rendez-vous.";
      else if (nom.length < 2) msg = "Indiquez votre nom.";
      else if (!okPhone(tel)) msg = "Indiquez un numéro de téléphone valide (ex. 06 12 34 56 78).";
      else if (mail && !okMail(mail)) msg = "L'adresse e-mail semble incorrecte.";
      else if (!bk.rgpd.checked) msg = "Merci de cocher la case de consentement.";
      err.textContent = msg;
      if (msg) return;
      bk.hidden = true;
      var done = d.getElementById("rdv-ok");
      done.classList.add("on");
      done.querySelector(".who").textContent = nom;
      done.querySelector(".when").textContent =
        J[state.day.getDay()] + " " + state.day.getDate() + " " + MO[state.day.getMonth()] + " à " + state.slot + " · " + state.mode;
    });
  }
})();
