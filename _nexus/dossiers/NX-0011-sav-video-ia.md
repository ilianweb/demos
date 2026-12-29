# NX-0011 · Assistance vidéo IA de premier niveau pour le SAV des installateurs (pompes à chaleur, chauffage, équipements)

- Découverte : 19/12/2026 · Analyse : 20/12/2026 · Dernière actualisation : 26/12/2026
- Statut : À consulter
- **Score NEXUS : 68/100 — à surveiller (haut de fourchette)**
- Domaines : A (IA voix et vidéo temps réel), G (bâtiment, énergie), J (SAV défaillant), H (manque de techniciens)
- Marché : France

Légende : **[V]** vérifié · **[H]** hypothèse · **[S]** source vendeur.

---

## A. Présentation

**Concept.** Quand un client appelle pour une panne, il est d'abord accueilli par un agent IA qui
**voit ce que filme son téléphone** et lui parle en temps réel. L'agent lit le code erreur, vérifie la
pression, le disjoncteur, le thermostat, les réglages, guide les gestes simples et sans danger
(réarmement, purge, remise en pression), puis :
- résout le problème sans déplacement ;
- ou crée une intervention **pré-diagnostiquée** (photos, code, modèle, pièce probable), pour que le technicien vienne une seule fois avec la bonne pièce.

Vendu aux installateurs, aux sociétés de maintenance et aux petits fabricants ou importateurs sous la
forme « numéro + lien vidéo » à leur marque.

**Problème résolu.** Des déplacements de techniciens rares et chers pour des pannes simples, et des
clients bloqués quand l'installateur est injoignable ou a disparu.

**Pourquoi maintenant (test « 10 fois moins cher » : réussi).**
- [V] OpenAI GPT-Live-1.2 : modèle vocal en duplex intégral **avec entrée vidéo en direct** (caméra ou partage d'écran) dans l'API. Prix affiché : **0,07 $/min avec vidéo**, 0,05 $/min en audio seul, hors coûts des outils (documentation officielle OpenAI). Une session de 10 minutes coûte moins de 1 $, contre un déplacement de technicien facturé plusieurs dizaines à plus de cent euros [H].
- [V] 55 % des réparations de l'atelier Fnac Darty se font sans changer de pièce (baromètre SAV de l'enseigne) → une grande part des pannes relève du diagnostic et du réglage.
- [V] Fnac Darty a déjà ajouté la visio (avec des humains) à son service de réparation → le canal vidéo est accepté par les clients.
- [V] Pompes à chaleur : témoignages d'installateurs injoignables, fabricant (Ochsner) dont les propriétaires réclament un SAV durable en France ; l'ADEME note que certaines informations ne sont pas bien transmises aux installateurs et mainteneurs.
- [V] Depuis septembre 2026, MaPrimeRénov' ne finance plus en geste isolé que les pompes à chaleur → parc en croissance, SAV sous tension [H].

## B. Marché

- Clientèle : installateurs et chauffagistes avec un parc sous contrat d'entretien, sociétés de maintenance, petits fabricants et importateurs (PAC, poêles à granulés, chauffe-eau thermodynamiques, bornes de recharge, piscines), bailleurs et gestionnaires de résidences.
- Taille [H] : des dizaines de milliers d'entreprises d'installation et de maintenance en France ; abonnement de 150 à 600 €/mois → marché de plusieurs dizaines de millions d'euros si 2 à 3 % s'équipent.
- Évolution : la technologie n'est disponible que depuis quelques jours ou semaines ; la demande est indirecte (pénurie de techniciens, coût des déplacements).
- Maturité : **vidéo humaine** mature (outils de réalité augmentée) ; **vidéo IA de premier niveau** : aucun acteur trouvé en France [V pour la recherche effectuée, H pour l'absence réelle].

## C. Concurrence

- **Indirects établis** [V] : TeamViewer Assist AR, Salesforce Visual Remote Assistant, Splashtop AR (assistance vidéo avec un technicien humain, outils pour grands comptes).
- **Internes** : SAV des grands fabricants et des enseignes (ex. Fnac Darty en visio).
- **Agents vocaux** (voir NX-0003) : prennent les appels mais ne voient pas l'équipement.
- **Faiblesses** : solutions coûteuses, centrées sur les grands comptes, qui mobilisent toujours un humain.
- **Barrières** : base de connaissances par marque et par modèle (codes erreur, notices), confiance des installateurs, responsabilité.

## D. Business model

- Abonnement installateur : 149–449 €/mois selon le volume [H], minutes incluses.
- Mise en service : 300–900 € [H] (import des notices et codes erreur des marques posées par l'installateur, scripts, intégration au logiciel d'intervention).
- Offre fabricant ou importateur : licence annuelle par gamme [H].
- Acquisition : installateurs du fichier existant de l'agence ; groupements et réseaux d'installateurs ; distributeurs de matériel de chauffage ; fabricants qui ont besoin d'un SAV en France.

## E. Analyse financière (hypothèses [H])

| Poste | Estimation |
|---|---|
| Capital de départ | 8–25 k€ (intégration API, interface vidéo, base de connaissances, tests, assurance) |
| Coût variable | ~0,07 $/min + traitement ; ~1–2 € par session |
| Prix moyen | ~290 €/mois par installateur |
| Marge brute | 70–85 % |
| Seuil de rentabilité | ~15–20 clients |

Scénarios annuels : 20 clients → ~70 k€ ; 80 clients → ~280 k€ ; 1 accord fabricant ou distributeur peut doubler ces chiffres.

## F. Stratégie d'entrée

1. Choisir **une** famille d'équipements (pompes à chaleur air-eau) et 3 à 5 marques courantes.
2. Construire une base de connaissances par code erreur et une liste stricte des gestes autorisés.
3. Pilote gratuit de 60 jours avec 3 installateurs : mesurer les déplacements évités et le taux de résolution.
4. Vendre avec ces chiffres (« X déplacements évités par mois »).
5. Étendre aux fabricants et importateurs sans SAV solide en France.
6. Combiner avec NX-0003 (agent vocal) pour une offre complète d'accueil des appels.

## G. Risques

- **Sécurité et responsabilité (majeur)** : ne jamais guider d'opération sur le gaz, l'électricité sous tension ou le circuit frigorifique (les fluides frigorigènes demandent une attestation de capacité). Liste blanche de gestes, escalade systématique, avertissements, assurance responsabilité civile professionnelle.
- **Technique** : erreurs de lecture de l'image, hallucinations sur un modèle d'appareil ; nécessite une validation par la base de connaissances et des tests réels. Prix et capacités de l'API à confirmer en production.
- **Réglementaire** : transparence obligatoire de l'IA (AI Act, art. 50) ; RGPD sur la vidéo du domicile (pas d'enregistrement sans consentement).
- **Commercial** : installateurs peu outillés numériquement ; ils facturent parfois le déplacement et n'ont pas toujours intérêt à l'éviter → cibler ceux qui ont des **contrats d'entretien forfaitaires**.
- **Concurrentiel** : les grands fabricants et les outils de réalité augmentée ajouteront l'IA ; fenêtre de 12 à 24 mois [H].
- **Dépendance** : un seul fournisseur d'API vidéo temps réel identifié ; prévoir une alternative.

## H. Conclusion stratégique

- **Pourquoi maintenant** : la vidéo en temps réel par API vient d'arriver à un prix qui rend chaque session presque gratuite, alors que les techniciens manquent et que le parc de pompes à chaleur grossit.
- **Pourquoi ça peut réussir** : gain mesurable (déplacements évités), acheteur clair (installateur sous contrat forfaitaire), pas de concurrent IA-first trouvé en France.
- **Avantage obtenable** : base de connaissances par marque et données de pannes réelles, difficiles à copier une fois accumulées.
- **Meilleure stratégie** : verticale « pompes à chaleur » avec des installateurs pilotes, puis fabricants ; adossée à l'offre vocale NX-0003.
- **Moyens** : moyens en technique (intégration, interface vidéo) et en connaissance du chauffage ; un partenaire chauffagiste est fortement conseillé.

## Score détaillé

| Critère | Note | Justification |
|---|---|---|
| Potentiel du marché | 14/20 | Nombreux installateurs et fabricants ; ticket correct. |
| Croissance de la demande | 13/20 | Besoin réel mais documenté indirectement (pénurie, témoignages, 55 % sans pièce). |
| Faible concurrence | 10/15 | Vidéo humaine établie ; vidéo IA de premier niveau absente en France à ce jour. |
| Potentiel de rentabilité | 10/15 | Forte marge, récurrence. |
| Précocité | 13/15 | API disponible depuis quelques jours seulement. |
| Facilité de lancement | 6/10 | Développement et base de connaissances à construire ; enjeux de sécurité. |
| Solidité des preuves | 2/5 | Technologie vérifiée ; demande et consentement à payer non prouvés. |
| **Total** | **68/100** | |

## Actualisation du 26/12/2026

- [V] Parc de pompes à chaleur en France : environ 7 millions d'appareils et 528 000 vendues en un an. C'est le premier marché européen (EHPA, cité par [JeChange](https://www.jechange.fr/energie/electricite/news/france-achete-plus-pompes-a-chaleur-que-tout-pays-europe)). L'AFPAC demande de former davantage la filière d'installation et de maintenance ([plan d'action AFPAC, février 2026](https://www.afpac.org/wp-content/uploads/2026/02/Plan-daction-AFPAC-Deploiement-des-Pompes-a-Chaleur-FEV.2026-1.pdf)). C'est une base installée importante pour un premier niveau de SAV à distance.
- [V] Aux États-Unis, l'IA pour les artisans du chauffage et de la plomberie attire de gros financements : Probook a levé 40 M$ (Sequoia, a16z, juin 2026), ainsi que Netic, Cactus, WorkHero et Drillbit ([Fox Business](https://foxbusiness.com/technology/wharton-grad-who-used-pressure-wash-homes-raises-40m-help-plumbers-electricians-run-businesses-ai) ; [PM Mag](https://www.pmmag.com/articles/107540-probook-raises-40m-from-andreessen-horowitz-and-sequoia)). Ces sociétés font surtout du back-office et de la réservation, pas du diagnostic vidéo.
- Deuxième fournisseur de vidéo en direct par API (Gemini Live, noté le 24/12).

Score inchangé (68) : le marché est confirmé, mais aucune preuve directe de demande pour le diagnostic vidéo en France.

## Actualisation du 29/12/2026

- [V] **MaPrimeRénov' ne finance plus les pompes à chaleur air/eau et géothermiques.** L'arrêt est annoncé le 15/10/2026, effectif dès le 11/12/2026 selon Effy et Hellowatt, au 01/01/2027 selon d'autres sources. Une **prime CEE bonifiée** prend le relais, avec des montants proches ou supérieurs selon les sources ([Effy](https://www.effy.fr/communique-presse/maprimerenov-supprimee-sur-les-gestes-relais-immediat-les-cee-pour-les-pac) ; [Selectra](https://selectra.info/energie/actualites/marche/maprimerenov-pompe-a-chaleur-fin-1er-janvier-2027) ; [Les Énergies Renouvelables](https://www.les-energies-renouvelables.eu/article/actualites/reglementations/pompe-a-chaleur-maprimerenov-disparait-la-prime-cee-prend-le-relais-des-le-11-decembre-2927/)). Selon Selectra, les textes ne sont pas encore publiés.
- Effet sur NX-0011 : les aides à l'installation continuent sous une autre forme. Le parc (~7 millions de PAC) et le besoin de service après-vente restent intacts. Si les installations ralentissent, les installateurs chercheront des revenus d'entretien et de SAV, ce qui sert plutôt l'offre [H]. La ligne de la section B sur MaPrimeRénov' (septembre 2026) est dépassée.

Score inchangé (68).

## Sources

- OpenAI, modèle GPT-Live-1.2 (vidéo, prix) : https://developers.openai.com/api/docs/models/gpt-live-1.2
- OpenAI, page de tarifs : https://developers.openai.com/api/docs/pricing
- SiliconANGLE, sorties du 18/12/2026 : https://siliconangle.com/2026/12/18/google-openai-and-meta-release-new-ai-models
- Selectra, 55 % de réparations sans pièce (baromètre Fnac Darty) : https://selectra.info/telecom/actualites/marche/sav-reparation-sans-piece-gestes-avant-panne
- LSA, Fnac Darty ajoute la visio au SAV : https://www.lsa-conso.fr/fnac-darty-ajoute-de-la-visio-a-son-service-de-reparation-et-d-entretien-des-produits,411356
- Selectra, pannes de PAC et ADEME : https://selectra.info/energie/actualites/marche/pompe-a-chaleur-panne-entretien-ademe
- Forum Que Choisir, propriétaires Ochsner sans SAV : https://forum.quechoisir.org/ochsner-recherche-de-proprietaires-de-pompes-a-chaleur-ochsner-en-france-t382062.html
- TeamViewer Assist AR [S] : https://www.teamviewer.com/fr/products/tensor/solutions/ar-assistance
- Appvizer, diagnostic vidéo [S] : https://www.appvizer.fr/magazine/operations/gestion-des-interventions/optimiser-intervention-sur-site
- Kohen Avocats, MaPrimeRénov' 2026 : https://kohenavocats.fr/?p=2146722
