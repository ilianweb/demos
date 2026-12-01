#!/usr/bin/env python3
"""Génère les démos « Pro » (immobilier, crédit, assurance, conseil) dans pro/<slug>/.
Usage : python3 _outils/gen_pro.py _outils/pro1.py [ecraser]
Pages 100 % statiques : CSS et JS externes (/pro/_a/), aucune ressource tierce,
compatibles avec la politique de sécurité stricte définie dans /_headers."""
import json, runpy, sys
from html import escape as e
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pro"
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]

I = {  # icônes (traits, 24 px)
    "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "euro": '<path d="M17 6a7 7 0 1 0 0 12"/><path d="M4 10h9M4 14h9"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 13a8 8 0 0 0 14.5 4.5L20 16"/><path d="M4 4v4h4M20 20v-4h-4"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "car": '<path d="M5 16V11l2-5h10l2 5v5"/><path d="M3 16h18v3H3z"/><circle cx="7.5" cy="13" r="1"/><circle cx="16.5" cy="13" r="1"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}

def svg(name, size=22):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')

V = {
    "immo": dict(
        h1="Vendre, acheter, <em>sereinement</em>.",
        services=[("home", "Estimation offerte", "Un prix juste, appuyé sur les ventes récentes du quartier, remis sous 48 h."),
                  ("key", "Vente accompagnée", "Photos soignées, diffusion large, visites qualifiées et suivi jusqu'à l'acte."),
                  ("compass", "Recherche & achat", "Je cherche pour vous, je négocie et je sécurise chaque étape.")],
        steps=[("Estimation", "Visite du bien et avis de valeur détaillé."), ("Mise en valeur", "Photos, annonce, diffusion sur les grands portails."),
               ("Visites & offres", "Acheteurs filtrés, financement vérifié."), ("Signature", "Compromis puis acte chez le notaire : je reste à vos côtés.")],
        tool="estim", tool_kick="Estimation", tool_h="Combien vaut votre bien ?",
        tool_p="Décrivez-le en 30 secondes : je vous rappelle pour fixer la visite d'estimation, gratuite et sans engagement.",
        mention="Agent commercial en immobilier — n° RSAC et réseau à compléter. Honoraires consultables sur le site du réseau.",
        cta="Estimer mon bien"),
    "credit": dict(
        h1="Le bon crédit, <em>au bon taux</em>.",
        services=[("home", "Prêt immobilier", "Résidence principale, investissement locatif, primo-accédant : je compare les banques pour vous."),
                  ("refresh", "Renégociation & rachat", "Votre taux actuel est trop élevé ? On regarde ce que vous pouvez gagner."),
                  ("shield", "Assurance emprunteur", "Souvent plusieurs milliers d'euros d'économie avec la délégation d'assurance.")],
        steps=[("Simulation", "Un premier chiffrage de votre capacité d'emprunt."), ("Étude du dossier", "Je monte un dossier solide, pièce par pièce."),
               ("Négociation", "Je présente votre projet aux banques et négocie taux et frais."), ("Signature", "Offre de prêt, puis déblocage des fonds chez le notaire.")],
        tool="sim", tool_kick="Simulateur", tool_h="Votre mensualité en un coup d'œil",
        tool_p="Déplacez les curseurs : le calcul se fait sur votre téléphone, rien n'est enregistré.",
        mention="Intermédiaire en opérations de banque (IOBSP) — n° ORIAS à compléter (www.orias.fr). Aucun versement ne peut être exigé avant l'obtention d'un prêt.",
        cta="Faire étudier mon dossier"),
    "assurance": dict(
        h1="Bien assuré, <em>sans payer trop</em>.",
        services=[("shield", "Assurance emprunteur", "Changez d'assurance de prêt à tout moment et gardez les mêmes garanties."),
                  ("heart", "Santé & prévoyance", "Mutuelle, prévoyance, garanties adaptées à votre famille ou à votre activité."),
                  ("car", "Auto, habitation, pro", "Je compare les assureurs et je vous trouve la meilleure couverture au juste prix.")],
        steps=[("Échange", "On fait le point sur vos contrats actuels."), ("Comparaison", "J'interroge plusieurs compagnies partenaires."),
               ("Proposition", "Une recommandation claire, garanties et prix détaillés."), ("Suivi", "Résiliation, mise en place, sinistres : je m'occupe de tout.")],
        tool="devis", tool_kick="Devis", tool_h="Recevez votre devis sous 24 h",
        tool_p="Dites-moi ce que vous voulez assurer : je compare et je reviens vers vous rapidement.",
        mention="Courtier en assurance — n° ORIAS à compléter (www.orias.fr). Réclamations et médiateur : à compléter.",
        cta="Demander un devis"),
    "conseil": dict(
        h1="Un regard expert, <em>un plan clair</em>.",
        services=[("target", "Diagnostic", "On prend le temps de comprendre votre situation et vos objectifs."),
                  ("chart", "Stratégie sur mesure", "Des recommandations concrètes, chiffrées et adaptées à vous."),
                  ("users", "Accompagnement", "Je reste à vos côtés dans la durée pour ajuster et avancer.")],
        steps=[("Premier échange", "30 minutes offertes pour faire connaissance."), ("Analyse", "Étude de votre situation et de vos priorités."),
               ("Plan d'action", "Une feuille de route claire, étape par étape."), ("Suivi", "Des points réguliers pour mesurer vos progrès.")],
        tool=None, tool_kick="", tool_h="", tool_p="",
        mention="Statut professionnel et immatriculations (ORIAS, CIF, SIRET) à compléter.",
        cta="Réserver un premier échange"),
}

def initiales(nom):
    mots = [m for m in nom.replace("-", " ").split() if m[:1].isalpha()]
    return (mots[0][0] + (mots[1][0] if len(mots) > 1 else "")).upper()

def plage(s):
    if s == "F": return "Fermé"
    hh = lambda x: x.replace(":", "h") if ":" in x else x + "h"
    return " · ".join(" – ".join(hh(y) for y in x.split("-")) for x in s.split(","))

def tool_html(p, v):
    t = v["tool"]
    if t == "sim":
        return f'''<div class="panel" id="sim">
      <label class="field"><span>Montant emprunté : <b id="v-montant"></b></span>
        <input type="range" name="montant" min="50000" max="800000" step="5000" value="250000"></label>
      <label class="field"><span>Durée : <b id="v-duree"></b></span>
        <input type="range" name="duree" min="10" max="25" step="1" value="20"></label>
      <div class="row2">
        <label class="field"><span>Taux nominal (%)</span><input type="number" name="taux" min="0" max="15" step="0.05" value="3.30" inputmode="decimal"></label>
        <label class="field"><span>Assurance (% / an)</span><input type="number" name="assu" min="0" max="2" step="0.01" value="0.30" inputmode="decimal"></label>
      </div>
      <div class="out"><small>Mensualité estimée, assurance comprise</small><b id="o-m">—</b>
        <div class="sub"><div>Hors assurance<b id="o-hors">—</b></div><div>Coût total du crédit<b id="o-cout">—</b></div></div></div>
      <p class="note">Simulation indicative, hors frais de dossier et de garantie. Taux à ajuster : votre courtier vous donne le taux réel de votre profil.</p>
      <a class="btn main" href="#rendez-vous">{e(v["cta"])}</a>
    </div>'''
    if t in ("estim", "devis"):
        if t == "estim":
            champs = '''<div class="row2">
        <label class="field"><span>Type de bien</span><select name="type"><option>Appartement</option><option>Maison</option><option>Terrain</option><option>Local / commerce</option></select></label>
        <label class="field"><span>Surface (m²)</span><input name="surface" type="number" min="5" max="2000" inputmode="numeric" placeholder="65"></label>
      </div>
      <div class="row2">
        <label class="field"><span>Pièces</span><select name="pieces"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5 et +</option></select></label>
        <label class="field"><span>Votre projet</span><select name="delai"><option>Vendre sous 3 mois</option><option>Vendre cette année</option><option>Simple curiosité</option></select></label>
      </div>'''
            merci = "vous rappelle sous 24 h pour fixer la visite d'estimation."
        else:
            champs = '''<label class="field"><span>Vous souhaitez assurer</span><select name="type"><option>Mon prêt immobilier (assurance emprunteur)</option><option>Ma santé / ma famille</option><option>Ma voiture</option><option>Mon logement</option><option>Mon activité professionnelle</option></select></label>
      <label class="field"><span>Précisions (facultatif)</span><textarea name="msg" rows="3" maxlength="600" placeholder="Ex. prêt de 220 000 €, 2 emprunteurs, 34 et 36 ans"></textarea></label>'''
            merci = "vous envoie votre comparatif sous 24 h."
        return f'''<div class="panel">
    <form class="simple" data-done="{t}-ok" novalidate autocomplete="on">
      {champs}
      <label class="field"><span>Nom</span><input name="nom" maxlength="80" autocomplete="name" required></label>
      <div class="row2">
        <label class="field"><span>Téléphone</span><input name="tel" type="tel" maxlength="20" autocomplete="tel" inputmode="tel"></label>
        <label class="field"><span>E-mail</span><input name="email" type="email" maxlength="120" autocomplete="email"></label>
      </div>
      <div class="hp" aria-hidden="true"><label>Ne pas remplir <input name="site" tabindex="-1" autocomplete="off"></label></div>
      <label class="consent"><input type="checkbox" name="rgpd"><span>J'accepte que ces informations servent uniquement à répondre à ma demande. Elles ne sont ni revendues ni réutilisées.</span></label>
      <p class="err" role="alert"></p>
      <button class="btn main" type="submit">{e(v["cta"])}</button>
    </form>
    <div class="done" id="{t}-ok" role="status"><div class="tick">{svg("check", 30)}</div>
      <h3>Merci <span class="who"></span> !</h3><p>{e(p["prenom"])} {merci}</p>
      <p class="note">Démo : aucune donnée n'a été envoyée. Sur votre site, la demande arrive directement dans votre boîte mail.</p></div>
  </div>'''
    return ""

def render(p):
    v = V[p["v"]]
    nom, ville, tel = p["nom"], p["commune"], p["tel"]
    tel_uri = "+33" + tel.replace(" ", "")[1:]
    q = quote(f'{nom} {ville}')
    avis_url = (f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={p['place_id']}" if p.get("place_id")
                else f"https://www.google.com/maps/search/?api=1&query={q}")
    services = p.get("services", v["services"])
    cards = "".join(f'<article class="card rv"><div class="ico">{svg(i)}</div><h3>{e(t)}</h3><p>{e(x)}</p></article>' for i, t, x in services)
    steps = "".join(f'<div class="step"><div><h3>{e(t)}</h3><p>{e(x)}</p></div></div>' for t, x in p.get("steps", v["steps"]))
    rows = "".join(f'<tr data-d="{i}"><td>{j}</td><td>{e(plage(h))}</td></tr>' for i, (j, h) in enumerate(zip(JOURS, p["horaires"])))
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in p["themes"])
    note, nb = p.get("note"), p.get("avis")
    h1 = p.get("h1", v["h1"])
    tool = tool_html(p, v)
    tool_sec = f'''<section class="alt" id="outil"><div class="wrap tool">
  <div class="rv"><p class="kick">{e(v["tool_kick"])}</p><h2>{e(v["tool_h"])}</h2><p class="lead">{e(v["tool_p"])}</p>
</div>
  <div class="rv">{tool}</div></div></section>''' if tool else ""
    stats = (f'<div><b>★ {e(note)}</b><span>Note Google</span></div><div><b>{nb}</b><span>Avis clients</span></div>' if note else "")
    cfg = json.dumps({"h": p["horaires"]})
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(nom)} · {e(p["titre"])} à {e(ville)}</title>
<meta name="description" content="{e(nom)}, {e(p["titre"].lower())} à {e(ville)} et alentours. Prise de rendez-vous en ligne. Tél. {e(tel)}.">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#faf8f4">
<link rel="stylesheet" href="/pro/_a/pro.css">
<script type="application/json" id="cfg">{cfg}</script>
<script src="/pro/_a/pro.js" defer></script>
</head>
<body class="v-{p["v"]}">
<div class="demo">Aperçu préparé par Ilian Web Express à partir de votre fiche Google · rien de ce que vous saisissez ici n'est envoyé · <a href="#retrait">retirer cet aperçu</a></div>

<header class="top"><div class="wrap">
  <a class="brand" href="#"><span class="mono">{initiales(nom)}</span><span>{e(nom)}</span></a>
  <nav aria-label="Menu"><a href="#services">Services</a>{'<a href="#outil">' + e(v["tool_kick"]) + '</a>' if tool else ''}<a href="#avis">Avis</a><a href="#rendez-vous">Rendez-vous</a></nav>
  <a class="btn main sm" href="#rendez-vous">Rendez-vous</a>
</div></header>

<main>
<section class="hero"><div class="wrap grid">
  <div>
    {f'<span class="badge"><span class="stars">★★★★★</span> {e(note)}/5 · {nb} avis Google</span>' if note else ''}
    <h1>{h1}</h1>
    <p class="lead">{e(p["intro"])}</p>
    <div class="ctas"><a class="btn main" href="#rendez-vous">{svg("cal", 18)} Prendre rendez-vous</a><a class="btn line" href="tel:{tel_uri}">{svg("phone", 18)} {e(tel)}</a></div>
  </div>
  <div class="portrait" role="img" aria-label="Emplacement de votre photo">
    <div class="ini">{initiales(nom)}</div>
    <div class="ph"><b>{e(nom)}</b>{e(p["titre"])} · {e(ville)}</div>
  </div>
</div></section>

<div class="wrap"><div class="stats">
  {stats}<div><b>{e(ville)}</b><span>{e(p.get("zone", "et alentours"))}</span></div><div><b>24 h</b><span>Délai de réponse</span></div>
</div></div>

<section id="services"><div class="wrap">
  <p class="kick rv">Services</p><h2 class="rv">{e(p.get("services_h", "Ce que je fais pour vous"))}</h2>
  <div class="cards">{cards}</div>
  <div class="steps">{steps}</div>
</div></section>

{tool_sec}

<section id="avis"><div class="wrap rev">
  <div class="rv">{f'<div class="score">{e(note)}</div><div class="stars">★★★★★</div><p class="note">Note moyenne sur {nb} avis Google</p>' if note else '<h2>Vos clients</h2>'}</div>
  <div class="rv"><p class="kick">Ce que disent vos clients</p><h2>Ce qui revient dans les avis</h2>
    <div class="chips">{chips}</div>
    <a class="btn line" href="{e(avis_url)}" target="_blank" rel="noopener noreferrer">Lire tous les avis sur Google</a></div>
</div></section>

<section class="alt" id="rendez-vous"><div class="wrap book">
  <div class="rv"><p class="kick">Rendez-vous</p><h2>Choisissez votre créneau</h2>
    <p class="lead">Visio, téléphone ou rendez-vous : choisissez ce qui vous arrange. {e(p["prenom"])} confirme par SMS.</p>
    <div class="info">
      <a href="tel:{tel_uri}">{svg("phone")}<span><b>{e(tel)}</b><br><small>Appel ou SMS</small></span></a>
      <div>{svg("pin")}<span><b>{e(ville)}</b><br><small>{e(p.get("zone_long", "Déplacements dans tout le secteur"))}</small></span></div>
    </div></div>
  <div class="panel rv">
    <form id="rdv" novalidate autocomplete="on">
      <p class="lbl">1. Le jour</p><div class="days" id="days"></div>
      <p class="lbl">2. L'heure</p><div class="slots" id="slots"></div>
      <p class="lbl">3. La formule</p>
      <div class="modes" id="modes"><button type="button" class="mode" aria-pressed="false">Visio</button><button type="button" class="mode" aria-pressed="false">Téléphone</button><button type="button" class="mode" aria-pressed="false">Sur place</button></div>
      <label class="field"><span>Nom</span><input name="nom" maxlength="80" autocomplete="name" required></label>
      <div class="row2">
        <label class="field"><span>Téléphone</span><input name="tel" type="tel" maxlength="20" autocomplete="tel" inputmode="tel" required></label>
        <label class="field"><span>E-mail (facultatif)</span><input name="email" type="email" maxlength="120" autocomplete="email"></label>
      </div>
      <label class="field"><span>Votre projet en une phrase (facultatif)</span><textarea name="msg" rows="2" maxlength="500"></textarea></label>
      <div class="hp" aria-hidden="true"><label>Ne pas remplir <input name="site" tabindex="-1" autocomplete="off"></label></div>
      <label class="consent"><input type="checkbox" name="rgpd"><span>J'accepte que ces informations servent uniquement à organiser ce rendez-vous. Elles ne sont ni revendues ni réutilisées.</span></label>
      <p class="err" role="alert"></p>
      <button class="btn main" type="submit">Confirmer la demande</button>
    </form>
    <div class="done" id="rdv-ok" role="status"><div class="tick">{svg("check", 30)}</div>
      <h3>C'est noté, <span class="who"></span> !</h3>
      <div class="recap">{svg("cal", 18)} <span class="when"></span></div>
      <p>{e(p["prenom"])} vous confirme le rendez-vous par SMS.</p>
      <p class="note">Démo : aucune donnée n'a été envoyée. Sur votre site, chaque demande arrive dans votre boîte mail et dans votre agenda.</p></div>
  </div>
</div></section>

<section id="contact"><div class="wrap contact">
  <div class="rv"><p class="kick">Disponibilités</p><h2>Quand me joindre</h2><table>{rows}</table></div>
  <div class="rv"><p class="kick">Contact</p><h2>Parlons de votre projet</h2>
    <p class="lead">Un appel suffit pour faire le point, sans engagement.</p>
    <div class="ctas"><a class="btn main" href="tel:{tel_uri}">{svg("phone", 18)} {e(p.get("appel", "Appeler " + p["prenom"]))}</a><a class="btn line" href="sms:{tel_uri}">Envoyer un SMS</a></div></div>
</div></section>
</main>

<footer><div class="wrap">
  <p><b>{e(nom)}</b> — {e(p["titre"])} · {e(ville)} · {e(tel)}</p>
  <p>{e(p.get("mention", v["mention"]))}</p>
  <p>Données personnelles : les informations des formulaires servent uniquement à vous recontacter, ne sont jamais revendues et sont supprimées sur simple demande. Pas de cookies publicitaires ni de traceurs.</p>
  <p id="retrait">Cet aperçu a été préparé par Ilian Web Express (Ilian Sinseau, 06 65 47 09 93) à partir des informations publiques de votre fiche Google. Il n'est pas référencé sur les moteurs de recherche. Vous ne le souhaitez pas ? Écrivez à <a href="mailto:iliansinseau@gmail.com?subject=Retrait%20{quote(p['slug'])}">iliansinseau@gmail.com</a> ou répondez STOP : il est supprimé sous 24 h.</p>
</div></footer>

<nav class="bar" aria-label="Actions rapides"><a class="btn line" href="tel:{tel_uri}">Appeler</a><a class="btn main" href="#rendez-vous">Rendez-vous</a></nav>
</body>
</html>
'''

def main():
    data = runpy.run_path(sys.argv[1])["PROSPECTS"]
    ecraser = "ecraser" in sys.argv
    for p in data:
        p["horaires"] = ["9-19" if h == "24" else h for h in p["horaires"]]
        d = OUT / p["slug"]
        if d.exists() and not ecraser:
            print("· existe déjà :", p["slug"]); continue
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
        print("✔", p["slug"])

if __name__ == "__main__":
    main()
