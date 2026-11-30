# Ilian Web Express

Sites vitrines one-page pour commerces locaux. HTML et CSS, aucune dépendance externe.

## Contenu
- `index.html` : page de présentation de l'offre (350 €, démo gratuite).
- `restaurant/` : démo complète d'un restaurant fictif (Maison Brindille).
- `favicon.svg`, `robots.txt` (les démos ne sont pas indexées par Google).

## Créer la démo d'un vrai commerce
1. Copier le dossier `restaurant/` vers `nom-du-commerce/`.
2. Dans `nom-du-commerce/index.html`, remplacer : nom, accroche, carte et prix, horaires (tableau **et** objet `H` du script), adresse, téléphone (format `+33…` dans les liens), liens d'itinéraire.
3. Remplacer les images de `img/` par les photos du commerce.
4. Pousser sur `main` : le site est en ligne sur `…workers.dev/nom-du-commerce/`.

## Livraison au client
- Retirer le bandeau « Démo » et la ligne `<meta name="robots" content="noindex">`.
- Remplacer les avis d'exemple par de vrais avis Google (ou supprimer la section).
- Retirer la ligne correspondante de `robots.txt`.

## Mise en ligne
Cloudflare Workers déploie automatiquement chaque push sur `main`.
Commande de déploiement : `npx wrangler deploy --assets=./ --name demos --compatibility-date=2026-11-30`

## Méthode data.json (générateur `build.py`)

HTML/CSS pur, mobile d'abord, **0 JavaScript**, CSS inline, aucune police ni librairie externe (~8 Ko par page).

### Créer un commerce
1. Copier `exemple-boulangerie/` vers `nom-du-commerce/`
2. Éditer `nom-du-commerce/data.json` et remplacer les photos dans `photos/`
3. `python3 build.py nom-du-commerce` (ou `python3 build.py` pour tout régénérer)
4. Publier : `nom-du-commerce/index.html` est le site (GitHub Pages, Netlify, etc.)

### Champs de data.json
- `apercu` : `true` = bandeau « Aperçu préparé par Ilian Web Express » + `noindex` ; `false` à la livraison.
- `google_place_id` ou `avis_google_url` : lien d'avis Google (sinon recherche Maps).
- `whatsapp` optionnel (sinon le téléphone). Numéros français au format `06 12 34 56 78`.
- Carte et itinéraire sont générés automatiquement depuis nom + adresse.

Structure : `_modele/` (template + CSS), `build.py` (générateur, stdlib Python).
