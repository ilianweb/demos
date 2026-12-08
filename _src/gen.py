#!/usr/bin/env python3
"""Génère les sites clients (exemples et aperçus) à partir de _src/sites/*.json.

    python3 _src/gen.py            # tous
    python3 _src/gen.py slug       # un seul

mode "exemple" -> /exemples/<slug>/   mode "apercu" -> /pour/<slug>/
"""
import json, re, sys, colorsys
from html import escape as e
from pathlib import Path
from urllib.parse import quote, quote_plus

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_src" / "sites"

# ---------- Icônes (traits 1.8, grille 24) ----------
P = {
    "carton": '<path d="M3.5 7.5 12 3.5l8.5 4v9L12 20.5l-8.5-4z"/><path d="M3.5 7.5 12 11.5l8.5-4M12 11.5v9M7.7 5.5l8.5 4"/>',
    "camion": '<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7z"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "cle": '<circle cx="8" cy="14" r="4.5"/><path d="M11.2 10.8 20 2M16.5 5.5l2.5 2.5M14.5 7.5l2 2"/>',
    "maison": '<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.5v10h13v-10M10 19.5v-5h4v5"/>',
    "volant": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.2"/><path d="M3.8 10.5h6M14.2 10.5h6M12 14.2V20.5"/>',
    "calendrier": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "check": '<path d="M4.5 12.5l4.5 4.5 10.5-11"/>',
    "tel": '<path d="M5 3.5h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 6.8 6.8l1.4-2.2 4.3 1.7V19a1.5 1.5 0 0 1-1.6 1.5C10.6 20 4 13.4 3.5 5.1A1.5 1.5 0 0 1 5 3.5z"/>',
    "etoile": '<path d="M12 3.2l2.6 5.5 6 .7-4.4 4.1 1.2 5.9L12 16.5l-5.4 2.9 1.2-5.9L3.4 9.4l6-.7z"/>',
    "bouclier": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/><path d="M8.8 12l2.3 2.3 4.2-4.6"/>',
    "horloge": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "euro": '<path d="M17.5 6.5a6.5 6.5 0 1 0 0 11"/><path d="M4.5 10.5h9M4.5 13.5h9"/>',
    "brillant": '<path d="M12 3.5l1.8 5.2 5.2 1.8-5.2 1.8L12 17.5l-1.8-5.2L5 10.5l5.2-1.8z"/><path d="M18.5 15.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/>',
    "lit": '<path d="M3 18.5v-11M3 14.5h18v4M21 14.5v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11.5" r="1.8"/>',
    "voiture": '<path d="M4 15.5v-3l2-5h12l2 5v3"/><path d="M3 15.5h18v3H3z"/><circle cx="7.5" cy="18.5" r="1.5"/><circle cx="16.5" cy="18.5" r="1.5"/>',
    "repere": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "bulle": '<path d="M4 5.5h16v10H9l-5 4z"/>',
    "fleche": '<path d="M4 12h14M13 6.5l5.5 5.5-5.5 5.5"/>',
    "ext": '<path d="M14 4.5h5.5V10M19.5 4.5 11 13M18 14v5.5H4.5V6H10"/>',
    "outil": '<path d="M14.5 4.5a4.5 4.5 0 0 0 4.9 6l-8.6 8.6a2 2 0 0 1-2.9-2.9l8.6-8.6a4.5 4.5 0 0 0-2-3.1z"/>',
    "personnes": '<circle cx="9" cy="8" r="3.2"/><path d="M3 19.5c.5-3.5 3-5.5 6-5.5s5.5 2 6 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2c2.6.2 4.4 2 4.8 5.3"/>',
    "graphique": '<path d="M4 19.5h16M6.5 16V11M11 16V6.5M15.5 16v-7M20 16v-3"/>',
    "permis": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><circle cx="8.5" cy="11" r="2"/><path d="M5.8 15.5c.5-1.5 1.5-2.2 2.7-2.2s2.2.7 2.7 2.2M13.5 10h5M13.5 13.5h4"/>',
}


def ico(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P.get(name, P["check"])}</svg>'


# ---------- Couleurs ----------
def hx(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def tohex(c):
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02X}" for v in c)


def mix(a, b, t):
    return tuple(x * (1 - t) + y * t for x, y in zip(a, b))


def lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c); return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)


def palette(d):
    acc = hx(d["accent"])
    h, l, s = colorsys.rgb_to_hls(*acc)
    bg = hx(d["fond"]) if d.get("fond") else colorsys.hls_to_rgb(h, 0.075, min(0.35, s * 0.5))
    paper = colorsys.hls_to_rgb(h, 0.95, min(0.22, s * 0.3))
    ink = (0.067, 0.078, 0.09)
    on_bg = (0.93, 0.93, 0.91) if lum(bg) < 0.25 else ink
    acc_ink = ink if contrast(acc, ink) >= contrast(acc, (1, 1, 1)) else (1, 1, 1)
    mute = mix(ink, paper, 0.38)
    return {
        "--acc": tohex(acc), "--acc-ink": tohex(acc_ink), "--bg": tohex(bg), "--on-bg": tohex(on_bg),
        "--paper": tohex(paper), "--mute": tohex(mute),
        "--line": "rgba(17,20,23,.13)", "--line-2": "rgba(17,20,23,.22)",
    }


def tel_uri(t):
    d = re.sub(r"\D", "", t)
    return "+33" + d[1:] if d.startswith("0") else "+" + d


# ---------- Formulaires de devis par secteur ----------
FORMS = {
    "demenagement": [("Ville de départ", "text", "depart", None), ("Ville d'arrivée", "text", "arrivee", None),
                     ("Date souhaitée", "date", "date", None),
                     ("Logement", "select", "volume", ["Studio", "T2", "T3", "T4 ou plus", "Maison", "Bureaux"])],
    "auto-ecole": [("Formule", "select", "formule", ["Permis B", "Conduite accompagnée", "Boîte automatique", "Code seul", "Je ne sais pas encore"]),
                   ("Vos disponibilités", "text", "dispo", None)],
    "conciergerie": [("Ville du logement", "text", "ville", None),
                     ("Type de logement", "select", "type", ["Studio", "T2", "T3", "T4 ou plus", "Maison"]),
                     ("Déjà en location courte durée ?", "select", "deja", ["Oui", "Non, pas encore"])],
    "immobilier": [("Votre projet", "select", "projet", ["Vendre", "Acheter", "Louer", "Faire estimer mon bien"]),
                   ("Ville", "text", "ville", None)],
    "general": [("Votre demande", "textarea", "demande", None)],
}


def field(label, kind, name):
    return f'data-label="{e(label)}" name="{name}"'


def form_html(d):
    kind = d.get("devis", "general")
    rows = []
    for label, typ, name, opts in FORMS.get(kind, FORMS["general"]):
        attrs = f'name="{name}" data-label="{e(label)}"'
        if typ == "select":
            o = "".join(f"<option>{e(x)}</option>" for x in opts)
            ctl = f'<select {attrs}>{o}</select>'
        elif typ == "textarea":
            ctl = f'<textarea {attrs} rows="3"></textarea>'
        else:
            ctl = f'<input type="{typ}" {attrs}>'
        rows.append(f"<label>{e(label)}{ctl}</label>")
    pairs = "".join(f'<div class="row">{"".join(rows[i:i + 2])}</div>' if i + 1 < len(rows) else rows[i] for i in range(0, len(rows), 2))
    mode = "demo" if d["mode"] in ("apercu", "exemple") else "live"
    return f'''<form class="form rv" id="devis" data-devis="{mode}" data-to="{e(d["contact"].get("email", ""))}" novalidate>
  <div class="row"><label>Votre nom<input name="nom" data-label="Nom" autocomplete="name" required></label>
  <label>Téléphone<input name="tel" data-label="Téléphone" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
  {pairs}
  <button class="b" type="submit">{e(d.get("devis_bouton", "Recevoir mon devis gratuit"))}{ico("fleche")}</button>
  <p class="form__ok" role="status" hidden></p>
  <small>{e(d.get("devis_note", "Réponse rapide. Vos informations servent uniquement à vous recontacter."))}</small>
</form>'''


def render(d):
    pal = palette(d)
    style = ";".join(f"{k}:{v}" for k, v in pal.items())
    c = d["contact"]
    nom = d["nom"]
    tel = c.get("tel", "")
    initials = d.get("initiales") or "".join(w[0] for w in re.findall(r"[A-Za-zÀ-ÿ]+", nom)[:2]).upper()
    maps = "https://www.google.com/maps/search/?api=1&query=" + quote_plus(f'{nom} {c.get("adresse", d.get("ville", ""))}')
    apercu = d["mode"] == "apercu"
    exemple = d["mode"] == "exemple"

    preview = ""
    changes = ""
    if apercu:
        preview = f'''<div class="preview"><div class="wrap preview__in">
  <p><b>Aperçu</b> de votre nouveau site · Ilian Web Express</p>
  {f'<a href="{e(d["site_actuel"])}" target="_blank" rel="noopener nofollow">Site actuel ↗</a>' if d.get("site_actuel") else ''}
  <button type="button" data-changes aria-expanded="false" aria-controls="changes">Ce qui change</button>
</div></div>'''
        lis = "".join(f"<li>{e(x)}</li>" for x in d.get("changements", []))
        changes = f'''<aside class="changes-box" id="changes" hidden aria-label="Ce qui change">
  <button class="x" type="button" aria-label="Fermer"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2"/></svg></button>
  <h2>{e(d.get("changements_titre", "Ce qui change par rapport à votre site"))}</h2><ul>{lis}</ul>
  <p>{e(d.get("changements_note", "Vos textes, vos services et votre nom sont conservés. Aperçu non publié, visible uniquement avec ce lien."))}</p>
</aside>'''
    elif exemple:
        preview = '''<div class="preview"><div class="wrap preview__in">
  <p><b>Site exemple</b> · entreprise fictive</p>
  <a href="/">Ilian Web Express ↗</a>
</div></div>'''

    title_lines = d["titre"]
    h1 = "<br>".join(e(x) if i < len(title_lines) - 1 else f"<em>{e(x)}</em>" for i, x in enumerate(title_lines))
    facts = "".join(f"<li>{ico(f.get('icone', 'check'))}{e(f['t'])}</li>" for f in d.get("faits", []))
    if d.get("avis"):
        facts += f'<li>{ico("etoile")}<a href="{maps}" target="_blank" rel="noopener">Nos avis Google</a></li>'
    svcs = "".join(f'<li class="rv">{ico(s.get("icone", "check"))}<h3>{e(s["t"])}</h3><p>{e(s["d"])}</p></li>' for s in d["services"])
    pledges = "".join(f'<li class="rv">{ico(p.get("icone", "check"))}<span>{e(p["t"])}</span></li>' for p in d.get("engagements", []))
    steps = "".join(f'<li class="rv"><h3>{e(s["t"])}</h3><p>{e(s["d"])}</p></li>' for s in d.get("etapes", []))
    hours = "".join(f"<li><span>{e(j)}</span><span>{e(h)}</span></li>" for j, h in d["contact"].get("horaires", []))
    tel_btn = f'<a class="b b--sm b--ghost hd__tel" href="tel:{tel_uri(tel)}">{ico("tel")}{e(tel)}</a>' if tel else ""
    robots = '<meta name="robots" content="noindex, nofollow">' if (apercu or exemple) else ""

    sec_pledges = f'''<section class="sec dark" id="pourquoi"><div class="wrap">
  <h2 class="h2">{e(d.get("engagements_titre", "Pourquoi nous choisir"))}</h2>
  <p class="lead">{e(d.get("engagements_intro", ""))}</p>
  <ul class="pledges">{pledges}</ul></div></section>''' if pledges else ""
    sec_steps = f'''<section class="sec"><div class="wrap">
  <h2 class="h2">{e(d.get("etapes_titre", "Comment ça se passe"))}</h2>
  <ol class="steps">{steps}</ol></div></section>''' if steps else ""

    return f'''<!doctype html>
<html lang="fr" style="{style}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(nom)} · {e(d.get("titre_page", d.get("ville", "")))}</title>
<meta name="description" content="{e(d["accroche"])}">
{robots}
<meta name="theme-color" content="{pal["--bg"]}">
<link rel="icon" href="data:image/svg+xml,{quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="{pal["--acc"]}"/></svg>')}">
<link rel="preload" href="/_fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/_lib/site.css">
<script>document.documentElement.classList.add('js')</script>
<script type="module" src="/_lib/scene.js"></script>
<script type="module" src="/_lib/site.js"></script>
</head>
<body>
{preview}
<header class="hd"><div class="wrap hd__in">
  <a class="logo" href="#"><span class="logo__m">{e(initials)}</span><span class="logo__t">{e(d.get("nom_court", nom))}<small>{e(d.get("baseline", ""))}</small></span></a>
  <nav aria-label="Sections"><a href="#services">Services</a>{'<a href="#pourquoi">Pourquoi nous</a>' if pledges else ''}<a href="#contact">Contact</a></nav>
  {tel_btn}
  <a class="b b--sm" href="#devis">{e(d.get("cta_court", "Devis gratuit"))}</a>
</div></header>
<main>
<section class="hero" data-scene-host>
  <canvas data-scene="{e(d["motif"])}" data-accent="{pal["--acc"]}" data-bg="{pal["--bg"]}" data-ink="{pal["--on-bg"]}" aria-hidden="true"></canvas>
  <div class="wrap hero__in">
    <p class="hero__k rise"><i></i>{e(d.get("hero_etiquette", d.get("ville", "")))}</p>
    <h1 class="rise">{h1}</h1>
    <p class="hero__p rise">{e(d["accroche"])}</p>
    <div class="hero__cta rise"><a class="b" href="#devis">{e(d.get("cta", "Demander un devis gratuit"))}{ico("fleche")}</a>{f'<a class="b b--ghost" href="tel:{tel_uri(tel)}">{ico("tel")}Appeler</a>' if tel else ''}</div>
    <ul class="facts rise">{facts}</ul>
  </div>
</section>
<section class="sec" id="services"><div class="wrap">
  <h2 class="h2">{e(d.get("services_titre", "Nos services"))}</h2>
  <p class="lead">{e(d.get("services_intro", ""))}</p>
  <ul class="svc">{svcs}</ul></div></section>
{sec_pledges}
{sec_steps}
<section class="sec" style="padding-top:0"><div class="wrap quote">
  <div><h2 class="h2">{e(d.get("devis_titre", "Votre devis gratuit"))}</h2>
  <p class="lead">{e(d.get("devis_intro", "Quelques informations suffisent. On vous rappelle rapidement."))}</p>
  {f'<p><a class="big-tel" style="color:var(--ink)" href="tel:{tel_uri(tel)}">{e(tel)}</a></p>' if tel else ''}</div>
  {form_html(d)}
</div></section>
<section class="sec dark" id="contact"><div class="wrap">
  <h2 class="h2">{e(d.get("contact_titre", "Nous trouver"))}</h2>
  <div class="contact">
    <div><h3>Adresse</h3><p>{e(c.get("adresse", ""))}</p><p style="margin-top:10px"><a href="{maps}" target="_blank" rel="noopener">Itinéraire ↗</a></p></div>
    <div><h3>Contact</h3>{f'<p><a class="big-tel" href="tel:{tel_uri(tel)}">{e(tel)}</a></p>' if tel else ''}{f'<p style="margin-top:8px"><a href="mailto:{e(c["email"])}">{e(c["email"])}</a></p>' if c.get("email") else ''}</div>
    {f'<div><h3>Horaires</h3><ul>{hours}</ul></div>' if hours else ''}
  </div></div></section>
</main>
<footer class="ft"><div class="wrap">
  <p>© {e(nom)}{(" · " + e(c.get("adresse", ""))) if c.get("adresse") else ""}</p>
  <p>{'Aperçu préparé par Ilian Web Express, non publié.' if apercu else ('Site exemple, entreprise fictive. Réalisé par Ilian Web Express.' if exemple else 'Site réalisé par Ilian Web Express.')}</p>
</div></footer>
<nav class="dock" aria-label="Contact rapide">{f'<a class="b b--ghost" href="tel:{tel_uri(tel)}">{ico("tel")}Appeler</a>' if tel else '<span></span>'}<a class="b" href="#devis">{e(d.get("cta_court", "Devis gratuit"))}</a></nav>
{changes}
</body>
</html>
'''


def main():
    want = sys.argv[1:]
    for p in sorted(SRC.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        slug = d.get("slug", p.stem)
        if want and slug not in want:
            continue
        base = {"exemple": "exemples", "apercu": "pour"}.get(d["mode"], "sites")
        out = ROOT / base / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(d), encoding="utf-8")
        print("ok", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
