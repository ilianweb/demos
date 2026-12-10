#!/usr/bin/env python3
"""Page privée « Envoi des mails » : un bouton Copier par prospect.

    python3 _src/liens.py

Lit _src/liens.json et écrit /<chemin>/index.html (+ icône écran d'accueil).
Pour un nouveau lot : ajouter un bloc dans "lots" avec "etat": "a_envoyer",
passer l'ancien lot en "envoye", relancer build.sh.
"""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "_src" / "liens.json").read_text(encoding="utf-8"))
out = ROOT / cfg["chemin"]
out.mkdir(exist_ok=True)

COPY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>'


SIGNATURE = ("Ilian Sinseau, Ilian Web Express\n06 65 47 09 93 · "
             + cfg["mon_site"] + " · Instagram @ilianwebexpress")


def carte(p, lot):
    url = cfg["base"] + p["slug"] + "/"
    return f'''<li class="card" data-id="{e(p["slug"])}">
  <div class="top"><span class="nom">{e(p["nom"])}</span><a class="voir" href="{e(url)}" target="_blank" rel="noopener">Voir</a></div>
  <button class="btn copy" type="button" data-url="{e(url)}">{COPY}<span>Copier le lien</span></button>
  <button class="reset" type="button">Remettre à envoyer</button>
</li>'''


sections = []
lots = sorted(cfg["lots"], key=lambda l: l["etat"] != "a_envoyer")
for lot in lots:
    items = "\n".join(carte(p, lot) for p in lot["prospects"])
    head = f'<span class="lt">{e(lot["titre"])}</span><span class="ld">{e(lot.get("date", ""))}</span>'
    body = f'<ul class="list">{items}</ul>'
    if lot["etat"] == "a_envoyer":
        sections.append(f'<section class="lot"><h2>{head}</h2><p class="count" data-count></p>{body}</section>')
    else:
        sections.append(f'<details class="lot old"><summary>{head}</summary>{body}</details>')

html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="referrer" content="no-referrer">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Envoi">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#0C100D">
<link rel="apple-touch-icon" href="icone.png">
<link rel="icon" href="/favicon.svg">
<title>Envoi des mails · Ilian Web Express</title>
<style>
@font-face{{font-family:"Archivo";src:url(/_fonts/archivo.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%;font-display:swap}}
:root{{--ink:#0C100D;--ink-2:#141A15;--ink-3:#222A23;--chalk:#E8EBE1;--fog:#A3AC9E;--lime:#C8F53A;--line:rgba(232,235,225,.12)}}
*{{box-sizing:border-box}}
html{{background:var(--ink);-webkit-text-size-adjust:100%}}
body{{margin:0;color:var(--chalk);font:400 17px/1.45 "Archivo",system-ui,sans-serif;-webkit-font-smoothing:antialiased;padding:calc(env(safe-area-inset-top) + 18px) 18px calc(env(safe-area-inset-bottom) + 110px)}}
main{{max-width:560px;margin:0 auto}}
h1{{font-stretch:125%;font-weight:800;font-size:2rem;letter-spacing:-.03em;line-height:1;margin:6px 0 10px}}
.how{{color:var(--fog);font-size:.95rem;margin:0 0 22px}}
.how b{{color:var(--chalk);font-weight:650}}
.mine{{position:sticky;top:calc(env(safe-area-inset-top) + 8px);z-index:5;display:flex;align-items:center;gap:12px;padding:12px 12px 12px 16px;margin:0 0 26px;border:1px solid var(--line);border-radius:18px;background:rgba(20,26,21,.92);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}}
.mine .lbl{{flex:1;min-width:0}}
.mine .t{{display:block;font-weight:650}}
.mine .s{{display:block;font-size:.8rem;color:var(--fog)}}
.lot h2,.lot summary{{display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin:0 0 6px;font-size:1rem}}
.lt{{font-stretch:112%;font-weight:700;text-transform:uppercase;letter-spacing:.1em;font-size:.8rem;color:var(--lime)}}
.ld{{font-size:.8rem;color:var(--fog);font-weight:400}}
.count{{margin:0 0 12px;color:var(--fog);font-size:.9rem}}
.old{{margin-top:34px;padding-top:18px;border-top:1px solid var(--line)}}
.old summary{{cursor:pointer;list-style:none;padding:6px 0}}
.old summary::-webkit-details-marker{{display:none}}
.old summary .lt{{color:var(--fog)}}
.old[open] summary{{margin-bottom:12px}}
.list{{list-style:none;margin:0;padding:0;display:grid;gap:12px}}
.card{{padding:16px;border:1px solid var(--line);border-radius:18px;background:var(--ink-2);transition:opacity .25s ease}}
.top{{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin-bottom:12px}}
.nom{{font-weight:650;font-size:1.08rem}}
.voir{{color:var(--fog);font-size:.85rem;text-underline-offset:.2em}}
.btn{{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:56px;padding:0 20px;border:0;border-radius:999px;background:var(--lime);color:var(--ink);font:inherit;font-stretch:112%;font-weight:700;font-size:.92rem;letter-spacing:.05em;text-transform:uppercase;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .15s ease,background-color .2s ease}}
.btn:active{{transform:scale(.97)}}
.btn svg{{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.mine .btn{{width:auto;min-height:48px;padding:0 18px;font-size:.82rem}}
.reset{{display:none;margin:10px auto 0;padding:6px 10px;border:0;background:none;color:var(--fog);font:inherit;font-size:.85rem;text-decoration:underline;text-underline-offset:.2em}}
.card.done{{opacity:.45}}
.card.done .btn{{background:var(--ink-3);color:var(--chalk)}}
.card.done .reset{{display:block}}
.toast{{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom) + 26px);transform:translate(-50%,20px);opacity:0;padding:14px 22px;border-radius:999px;background:var(--chalk);color:var(--ink);font-weight:650;font-size:.95rem;pointer-events:none;transition:opacity .2s ease,transform .25s ease;white-space:nowrap}}
.toast.on{{opacity:1;transform:translate(-50%,0)}}
.empty{{color:var(--fog);font-size:.95rem;padding:16px;border:1px dashed var(--line);border-radius:18px}}
</style>
</head>
<body>
<main>
<h1>Envoi des mails</h1>
<p class="how">Ouvre le brouillon dans Gmail. Ici, touche <b>Copier le lien</b>, puis dans Gmail touche deux fois la ligne « COLLER ICI » et <b>Coller</b>. Puis copie <b>Mon site</b> et colle-le sous ta signature.</p>
<div class="mine">
  <span class="lbl"><span class="t">Mon site</span><span class="s">à coller sous ta signature</span></span>
  <button class="btn copy" type="button" data-url="{e(cfg["mon_site"])}" data-keep>{COPY}<span>Copier</span></button>
</div>
{"".join(sections) if any(l["etat"] == "a_envoyer" for l in cfg["lots"]) else '<p class="empty">Aucun lot à envoyer pour l’instant. Le prochain apparaîtra ici.</p>' + "".join(sections)}
</main>
<div class="toast" role="status" aria-live="polite"></div>
<script>
(function(){{
  var KEY="envoi-faits", done={{}};
  try{{done=JSON.parse(localStorage.getItem(KEY)||"{{}}")}}catch(_){{}}
  function save(){{try{{localStorage.setItem(KEY,JSON.stringify(done))}}catch(_){{}}}}
  var toast=document.querySelector(".toast"),tt;
  function say(m){{toast.textContent=m;toast.classList.add("on");clearTimeout(tt);tt=setTimeout(function(){{toast.classList.remove("on")}},1600)}}
  function fallback(t){{var a=document.createElement("textarea");a.value=t;a.setAttribute("readonly","");a.style.position="fixed";a.style.opacity="0";document.body.appendChild(a);a.select();a.setSelectionRange(0,t.length);var ok=false;try{{ok=document.execCommand("copy")}}catch(_){{}}document.body.removeChild(a);return ok}}
  function copy(t){{if(navigator.clipboard&&window.isSecureContext){{return navigator.clipboard.writeText(t).then(function(){{return true}},function(){{return fallback(t)}})}}return Promise.resolve(fallback(t))}}
  function count(){{document.querySelectorAll("section.lot").forEach(function(s){{var c=s.querySelectorAll(".card"),n=0;c.forEach(function(x){{if(!x.classList.contains("done"))n++}});var p=s.querySelector("[data-count]");if(p)p.textContent=n?(n+(n>1?" liens à coller":" lien à coller")):"Tout est collé. Bravo.";}})}}
  document.querySelectorAll(".card").forEach(function(c){{if(done[c.dataset.id])c.classList.add("done")}});
  document.querySelectorAll(".old .card").forEach(function(c){{c.classList.add("done")}});
  count();
  document.addEventListener("click",function(ev){{
    var b=ev.target.closest(".copy");
    if(b){{copy(b.dataset.url).then(function(ok){{
      if(!ok){{say("Copie impossible, appuie longuement sur Voir");return}}
      if(navigator.vibrate)navigator.vibrate(15);
      var c=b.closest(".card");
      if(c&&!b.hasAttribute("data-keep")){{c.classList.add("done");done[c.dataset.id]=1;save();count();say("Lien copié : "+c.querySelector(".nom").textContent)}}
      else say("Ton site est copié");
    }});return}}
    var r=ev.target.closest(".reset");
    if(r){{var c=r.closest(".card");c.classList.remove("done");delete done[c.dataset.id];save();count()}}
  }});
}})();
</script>
</body>
</html>
'''
(out / "index.html").write_text(html, encoding="utf-8")

# Icône écran d'accueil (180 px), dessinée comme le favicon
try:
    from PIL import Image, ImageDraw
    s = 180; k = s / 32
    im = Image.new("RGB", (s, s), "#0C100D"); d = ImageDraw.Draw(im)
    r = 8.5 * k; cx, cy = 15 * k, 16 * k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline="#E8EBE1", width=round(2.6 * k))
    r2 = 3 * k; cx2 = 23.5 * k
    d.ellipse([cx2 - r2, cy - r2, cx2 + r2, cy + r2], fill="#C8F53A")
    im.save(out / "icone.png")
except Exception as ex:
    print("icône non générée :", ex)
print("page envoi :", "/" + cfg["chemin"] + "/")
