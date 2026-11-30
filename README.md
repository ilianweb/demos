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
