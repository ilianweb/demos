#!/usr/bin/env python3
"""Génère <commerce>/index.html à partir de <commerce>/data.json.

Usage:  python3 build.py            # tous les dossiers contenant data.json
        python3 build.py mon-salon  # un seul commerce
Aucune dépendance (bibliothèque standard). Le HTML produit est 100 % statique :
CSS inline, zéro JavaScript, zéro police externe -> chargement quasi instantané.
"""
import json, re, sys
from html import escape as e
from pathlib import Path
from urllib.parse import quote, quote_plus

ROOT = Path(__file__).parent
TPL = (ROOT / "_modele/index.template.html").read_text(encoding="utf-8")
CSS = re.sub(r"\s*\n\s*", "", (ROOT / "_modele/style.css").read_text(encoding="utf-8"))


def digits(t):
    return re.sub(r"\D", "", t)


def intl(tel, indicatif="33"):
    """06 12 34 56 78 -> 33612345678"""
    d = digits(tel)
    if tel.strip().startswith("+"):
        return d
    return indicatif + d.lstrip("0")


def render(d):
    nom = d["nom"]
    adr = d["adresse"]
    adresse_complete = f'{adr["rue"]}, {adr["code_postal"]} {adr["ville"]}'
    q = quote_plus(f"{nom} {adresse_complete}")
    tel_uri = "+" + intl(d["telephone"])
    wa_num = intl(d.get("whatsapp") or d["telephone"])
    wa_msg = quote(d.get("whatsapp_message", f"Bonjour, je vous contacte depuis votre site."))
    avis = d.get("avis_google_url") or (
        f'https://search.google.com/local/writereview?placeid={quote(d["google_place_id"])}'
        if d.get("google_place_id") else f"https://www.google.com/maps/search/?api=1&query={q}")

    services = "\n".join(
        f'<li><div><b>{e(s["nom"])}</b>'
        + (f'<small>{e(s["description"])}</small>' if s.get("description") else "")
        + f'</div><span class="p">{e(s["prix"])}</span></li>'
        for s in d["services"])

    photos = d.get("photos", [])
    photos_section = ""
    if photos:
        imgs = "\n".join(
            f'<img src="{e(p["fichier"])}" alt="{e(p.get("alt", nom))}" width="800" height="600" loading="{"eager" if i == 0 else "lazy"}" decoding="async">'
            for i, p in enumerate(photos))
        photos_section = f'<section id="photos"><div class="w"><h2>En images</h2><div class="photos">\n{imgs}\n</div></div></section>'

    horaires = "\n".join(
        f'<tr><td>{e(h["jour"])}</td><td>{e(h["horaires"])}</td></tr>' for h in d["horaires"])

    m = d.get("mentions", {})
    lignes = [f'<p><b>{e(m.get("raison_sociale", nom))}</b>'
              + (f' — {e(m["forme_juridique"])}' if m.get("forme_juridique") else "") + "</p>",
              f"<p>Siège : {e(adresse_complete)}</p>"]
    for label, k in (("SIRET", "siret"), ("TVA", "tva"), ("Responsable de publication", "responsable")):
        if m.get(k):
            lignes.append(f"<p>{label} : {e(m[k])}</p>")
    lignes.append(f'<p>Contact : {e(d["telephone"])}' + (f' — {e(d["email"])}' if d.get("email") else "") + "</p>")
    lignes.append(f'<p>Hébergeur : {e(m.get("hebergeur", "à compléter"))}</p>')
    lignes.append("<p>Ce site ne dépose aucun cookie et ne collecte aucune donnée personnelle. "
                  "Textes et photos : © " + e(nom) + ", tous droits réservés.</p>")
    if d.get("apercu", True):
        lignes.append("<p>Site de démonstration conçu par Ilian Web Express.</p>")

    jsonld = {
        "@context": "https://schema.org", "@type": d.get("schema_type", "LocalBusiness"),
        "name": nom, "telephone": tel_uri, "description": d["accroche"],
        "address": {"@type": "PostalAddress", "streetAddress": adr["rue"],
                    "postalCode": adr["code_postal"], "addressLocality": adr["ville"], "addressCountry": "FR"},
    }
    if d.get("email"):
        jsonld["email"] = d["email"]
    if photos:
        jsonld["image"] = photos[0]["fichier"]

    apercu = ('<div class="apercu">Aperçu préparé par Ilian Web Express</div>'
              if d.get("apercu", True) else "")
    # Un aperçu n'a pas vocation à être indexé ; la version livrée (apercu:false) oui.
    robots = '<meta name="robots" content="noindex">' if d.get("apercu", True) else ""
    og = f'<meta property="og:image" content="{e(photos[0]["fichier"])}">' if photos else ""

    vals = {
        "titre": e(d.get("titre") or f'{nom} — {d["categorie"]} à {adr["ville"]}'),
        "description": e(d.get("description") or d["accroche"]),
        "couleur": e(d.get("couleur", "#c2410c")), "css": CSS,
        "og_image": og, "robots": robots, "apercu": apercu,
        "jsonld": json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/"),
        "categorie": e(d["categorie"]), "ville": e(adr["ville"]), "nom": e(nom), "accroche": e(d["accroche"]),
        "tel_uri": tel_uri, "wa_url": f"https://wa.me/{wa_num}?text={wa_msg}",
        "itineraire_url": f"https://www.google.com/maps/dir/?api=1&destination={q}",
        "services": services, "photos_section": photos_section, "horaires": horaires,
        "adresse_complete": e(adresse_complete),
        "map_url": f"https://www.google.com/maps?q={q}&output=embed",
        "avis_url": e(avis), "mentions": "\n".join(lignes),
    }
    return re.sub(r"\{\{(\w+)\}\}", lambda mo: vals[mo.group(1)], TPL)


def main():
    cibles = [ROOT / a for a in sys.argv[1:]] or sorted(p.parent for p in ROOT.glob("*/data.json"))
    for dossier in cibles:
        d = json.loads((dossier / "data.json").read_text(encoding="utf-8"))
        out = dossier / "index.html"
        out.write_text(render(d), encoding="utf-8")
        print(f"✔ {out.relative_to(ROOT)} ({out.stat().st_size/1024:.1f} Ko)")


if __name__ == "__main__":
    main()
