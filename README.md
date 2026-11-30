# Sites vitrines one-page — Ilian Web Express

HTML/CSS pur, mobile d'abord, **0 JavaScript**, CSS inline, aucune police ni librairie externe (~8 Ko par page).

## Créer un commerce
1. Copier `exemple-boulangerie/` vers `nom-du-commerce/`
2. Éditer `nom-du-commerce/data.json` et remplacer les photos dans `photos/`
3. `python3 build.py nom-du-commerce` (ou `python3 build.py` pour tout régénérer)
4. Publier : `nom-du-commerce/index.html` est le site (GitHub Pages, Netlify, etc.)

## Champs de data.json
- `apercu` : `true` = bandeau « Aperçu préparé par Ilian Web Express » + `noindex` ; `false` à la livraison.
- `google_place_id` ou `avis_google_url` : lien d'avis Google (sinon recherche Maps).
- `whatsapp` optionnel (sinon le téléphone). Numéros français au format `06 12 34 56 78`.
- Carte et itinéraire sont générés automatiquement depuis nom + adresse.

Structure : `_modele/` (template + CSS), `build.py` (générateur, stdlib Python).
