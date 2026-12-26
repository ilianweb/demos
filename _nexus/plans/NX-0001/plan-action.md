# NX-0001 · Plan d'action : visibilité IA locale pour TPE

Sélectionnée par l'utilisateur le 22/12/2026. Ce plan part de ce que l'agence a déjà : un fichier de
124 TPE prospectées, dont **33 déménageurs**, des aperçus de sites en ligne et un canal d'envoi par lots.
Les chiffres marqués [H] sont des hypothèses à confirmer sur le terrain.

## Le principe

Vendre **une mesure avant une promesse**. Le premier contact montre au déménageur, captures à l'appui,
qui les IA recommandent dans sa ville. S'il n'y est pas, l'abonnement corrige ce qui peut l'être et le
mesure chaque mois.

## Offre de lancement (premier métier : déménageurs)

| Élément | Contenu | Prix [H] |
|---|---|---|
| Audit « Êtes-vous recommandé par l'IA ? » | 20 questions × 4 IA, captures, score, 3 corrections prioritaires | Gratuit pour les 30 premiers |
| Abonnement Visibilité IA | Fiche Google, avis, cohérence des annuaires, page de questions-réponses, rapport mensuel | 99 €/mois, sans engagement |
| Pack site + visibilité IA | Le site de l'aperçu déjà envoyé + l'abonnement | Prix du site + 79 €/mois |

Règle : aucune garantie de position. On vend une méthode et une mesure honnête.

Mise à jour du 26/12 : Gemini permet désormais aux commerçants de gérer gratuitement leur fiche Google (réponses aux avis, publications, alertes). La valeur vendue doit donc être **la mesure dans ChatGPT, Perplexity et Gemini**, les contenus du site, la cohérence entre annuaires et le rapport mensuel, et non le simple entretien de la fiche.

## Calendrier

### Semaine 1 (avant le 31/12) : préparer
- Faire l'audit de **5 déménageurs** du fichier à la main, avec le modèle `audit-demenageurs.md`.
  Mesurer le temps passé.
- Choisir la présentation du rapport (une page, avec captures).
- Vérifier ce qui revient dans les réponses : quelles entreprises sont citées, et quelles sources les IA
  montrent (Google, PagesJaunes, sites d'avis, comparateurs).

### Semaines 2 à 4 (janvier) : tester la demande
- Envoyer l'audit gratuit aux **33 déménageurs** du fichier, en commençant par ceux qui ont déjà ouvert
  leur aperçu de site.
- Objectif : **5 rendez-vous et 2 abonnés** payants. Le seuil d'arrêt est ci-dessous.
- Pour chaque abonné : corriger la fiche Google, lancer une demande d'avis aux 20 derniers clients,
  publier une page de questions-réponses (prix, délais, assurance, garde-meubles, zone desservie).

### Mois 2 et 3 : prouver et automatiser
- Refaire l'audit des abonnés après 30 et 60 jours. **Ce cas chiffré avant/après est l'argument de vente.**
- Automatiser l'audit (voir « Automatisation » plus bas) dès que 3 clients paient.
- Étendre aux **conciergeries (15)** puis aux **auto-écoles (17)** du fichier, avec leurs propres questions.

## Seuils de décision

| Moment | Continuer si… | Sinon |
|---|---|---|
| Fin janvier | ≥ 2 abonnés sur 33 déménageurs contactés | Tester un autre métier ou passer à NX-0011 |
| Fin mars | ≥ 8 abonnés, moins de 2 résiliations | Revoir le prix ou l'offre |
| Fin juin | ≥ 20 abonnés (~2 000 €/mois) | Garder en complément de l'agence |

## Automatisation (à partir de 3 clients payants)

- L'audit peut être lancé par programme avec les interfaces des IA qui font une **recherche web** :
  OpenAI (outil de recherche web), Perplexity (API Sonar), Gemini (ancrage Google Search).
  Tarifs à vérifier au moment de la mise en place.
- Point de vigilance : les réponses par interface de programmation peuvent différer de ce que voit un
  particulier dans l'application. Garder une vérification manuelle d'une question sur cinq.
- Coût estimé [H] : quelques euros par audit et par mois.
- Il faudra une clé pour chaque service. Je ne peux pas les créer à ta place.

## Ce qui reste à décider de ton côté

- Prix définitif (99 € proposé).
- Nom de l'offre (par exemple « Recommandé par l'IA »).
- Capital et temps disponibles : à renseigner dans `profil.md` pour ajuster le rythme.
