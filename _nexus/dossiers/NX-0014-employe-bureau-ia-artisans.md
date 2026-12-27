# NX-0014 · « Employé de bureau IA » pour artisans du bâtiment et du chauffage

- Découverte : 26/12/2026 · Analyse : 27/12/2026 · Dernière actualisation : 27/12/2026
- Statut : À consulter
- **Score NEXUS : 58/100 — à surveiller**
- Domaines : C (startups financées), G (artisanat du bâtiment), A (IA vocale et extraction de documents)
- Marché : France (modèle américain)

Légende : **[V]** vérifié · **[H]** hypothèse · **[S]** source vendeur.

---

## A. Présentation

**Concept.** Un assistant qui prend en charge le travail de bureau d'un artisan :
- **devis** dictés à la voix ou préparés à partir de photos ;
- **relances** de devis et d'impayés ;
- **planning** et confirmation des rendez-vous ;
- **réponse** aux demandes entrantes.

Deux façons de l'exploiter :
1. **éditer un logiciel**, comme les startups américaines ;
2. **installer et paramétrer** les outils existants chez l'artisan, avec ses modèles de devis, ses tarifs et ses messages de relance, et en assurer le suivi mensuel. C'est un service et non un logiciel.

**Problème résolu.** Le travail administratif pèse sur les artisans. Selon la CAPEB, il est une source de stress pour 42 % des chefs d'entreprise du bâtiment. 31 % des artisans seuls y consacrent plus d'un quart de leur temps, et c'est le cas de 78 % des patrons de 16 à 20 salariés ([CAPEB, baromètre ARTIsanté, mai 2026](https://www.capeb.fr/actualites/barometre-artisante-2025-la-capeb-alerte) ; [Batiweb](https://www.batiweb.com/actualites/etude/barometre-artisante-2025-sante-mentale-artisans-btp-48824)).

**Origine.** États-Unis, où les financements ont été importants en 2025-2026 :
- [V] Probook : 40 M$ (Sequoia, a16z, juin 2026) ;
- Netic : 20 M$ ;
- UpSmith : 10 M$ ;
- Cactus : 7 M$ (YC) ;
- WorkHero : 5 M$ ;
- Drillbit : 4,4 M$.

Sources : [Fox Business](https://foxbusiness.com/technology/wharton-grad-who-used-pressure-wash-homes-raises-40m-help-plumbers-electricians-run-businesses-ai), [PM Mag](https://www.pmmag.com/articles/107540-probook-raises-40m-from-andreessen-horowitz-and-sequoia), [Dealroom](https://dealroom.co/news/172736-drillbit-raises-4-4m-to-put-ai-office-workers-inside-home-services-firms/).

## B. Marché

- [H] Plusieurs centaines de milliers d'entreprises artisanales du bâtiment en France, dont une majorité de très petites structures.
- Demande : réelle (charge administrative, facture électronique obligatoire en émission au 01/09/2027, TVA trimestrielle en 2027), mais **les artisans paient déjà un logiciel de devis** : le besoin est en partie couvert.
- Maturité : la couche IA arrive maintenant dans les logiciels français.

## C. Concurrence (France)

| Acteur | Offre | Remarque |
|---|---|---|
| Obat | Devis et factures pour le bâtiment, **devis dicté à la voix par IA**, à partir de ~25-30 € HT/mois ([Obat](https://www.obat.fr/devis-factures/devis-vocal-ia/) [S] ; [Tool Advisor](https://tool-advisor.fr/logiciel-facturation/comparatif/logiciel-devis-facture-batiment/)) | Leader revendiqué, IA déjà intégrée |
| Tolteck, Batappli, Costructor, Extrabat… | Devis et factures, 19 à 39 €/mois | Costructor est partenaire de la CAPEB pour la facture électronique ([CAPEB](https://www.capeb.fr/partenaires-commerciaux/costructornat)) |
| Kompa (Paris) | Plateforme administrative pour artisans, 1,5 M€ d'amorçage en septembre 2026 ([FrenchWeb](https://www.frenchweb.fr/les-levees-de-fonds-de-la-french-tech-du-14-au-18-septembre-2026-422-millions-deuros-lia-capte-82-des-capitaux/463537)) [S, non recoupé] | Concurrent direct du modèle américain |
| Artisania (Paris) | « Assistant IA des artisans » : devis, relances, signature ([Les Pépites Tech](https://lespepitestech.com/startup-de-la-french-tech/artisania)) | Financement non confirmé |
| Plancraft (Allemagne) | Administration des artisans pilotée à la voix, 38 M€ en série B ([Plancraft](https://plancraft.com/en-gb/press/eu38-million-for-plancraft---series-b-to-lead-ai-transformation-in-european-construction)) | Pas de lancement français trouvé ; entrée possible |

**Lecture :** pour un nouvel éditeur de logiciel, la concurrence est forte. La place libre est le **service d'installation et de paramétrage** : les artisans achètent un logiciel mais en utilisent une petite partie, et personne ne vient le régler chez eux. [H]

## D. Business model (version service)

- **Mise en place** [H] : 490 à 990 €. Choix de l'outil, import du catalogue de prix, modèles de devis, relances automatiques, connexion à la facture électronique.
- **Suivi** [H] : 49 à 99 €/mois. Mises à jour des tarifs, nouveaux modèles, contrôle des relances.
- **Commissions d'apport** [H] : programmes partenaires des éditeurs, s'ils existent (à vérifier).
- **Synergies** : c'est la même cible et le même moment que NX-0002 (facture électronique). Le standard téléphonique IA (NX-0003) peut compléter l'offre.

## E. Analyse financière (hypothèses [H])

| Poste | Hypothèse |
|---|---|
| Panier première année | ~700 € de mise en place + 12 × 69 € ≈ 1 500 € |
| Temps de mise en place | 4 à 8 h |
| Clients la première année (1 personne) | 30 à 60 |
| Chiffre d'affaires la première année | 45 000 à 90 000 € |

Le revenu récurrent reste faible par client. Le modèle ne tient que **groupé** avec la facture électronique (NX-0002) et le site ou la visibilité (NX-0001).

## F. Stratégie d'entrée

1. **Ne pas créer de logiciel.** S'appuyer sur un ou deux outils existants (Obat, Costructor…) et vérifier s'ils ont un programme partenaire.
2. **Offre groupée « bureau 2027 »** pour les artisans de ton fichier : facture électronique, devis vocal, relances automatiques et TVA trimestrielle préparée.
3. **Mesurer le temps gagné** sur 3 artisans pilotes, en heures par semaine, pour en faire l'argument de vente.

## G. Risques

- **Les éditeurs font déjà l'IA** : devis vocal chez Obat, et d'autres suivront. La valeur d'un intégrateur baisse si les outils deviennent simples à prendre en main.
- **Arrivée possible de Plancraft** et de concurrents bien financés.
- **Sensibilité au prix** : les artisans paient déjà 20 à 40 €/mois de logiciel.
- **Recoupement avec NX-0002** : c'est en pratique la même offre de service. Il vaut mieux les traiter ensemble.

## H. Conclusion stratégique

Les financements américains confirment l'intérêt de l'IA pour les artisans. **En France, la place d'éditeur est déjà prise** : Obat a déjà le devis vocal, Kompa et Artisania sont financés ou lancés, et Plancraft est proche. Pour toi, le seul angle réaliste est le **service d'installation**. Il revient à **élargir NX-0002** (facture électronique) avec devis vocal et relances, plutôt qu'à créer une activité séparée. Recommandation : ne pas l'exploiter seule, mais l'intégrer comme option dans l'offre NX-0002 si tu la choisis un jour.

## Score détaillé

| Critère | Note | Justification |
|---|---|---|
| Potentiel de marché | 15/20 | Très nombreux artisans, charge administrative documentée |
| Croissance de la demande | 14/20 | IA + facture électronique + TVA 2027 |
| Faible concurrence | 5/15 | Éditeurs français déjà équipés en IA, startups financées |
| Rentabilité | 8/15 | Service à petit panier, viable seulement en offre groupée |
| Précocité | 7/15 | Les éditeurs ont déjà commencé |
| Facilité de lancement | 6/10 | Compétences numériques présentes, accès aux artisans via le fichier |
| Solidité des preuves | 3/5 | CAPEB et financements vérifiés ; consentement à payer un intégrateur non prouvé |
| **Total** | **58/100** | **À surveiller (à rattacher à NX-0002)** |

## Sources

- https://www.capeb.fr/actualites/barometre-artisante-2025-la-capeb-alerte
- https://www.batiweb.com/actualites/etude/barometre-artisante-2025-sante-mentale-artisans-btp-48824
- https://foxbusiness.com/technology/wharton-grad-who-used-pressure-wash-homes-raises-40m-help-plumbers-electricians-run-businesses-ai
- https://www.pmmag.com/articles/107540-probook-raises-40m-from-andreessen-horowitz-and-sequoia
- https://dealroom.co/news/172736-drillbit-raises-4-4m-to-put-ai-office-workers-inside-home-services-firms/
- https://www.obat.fr/devis-factures/devis-vocal-ia/
- https://tool-advisor.fr/logiciel-facturation/comparatif/logiciel-devis-facture-batiment/
- https://www.capeb.fr/partenaires-commerciaux/costructornat
- https://www.frenchweb.fr/les-levees-de-fonds-de-la-french-tech-du-14-au-18-septembre-2026-422-millions-deuros-lia-capte-82-des-capitaux/463537
- https://lespepitestech.com/startup-de-la-french-tech/artisania
- https://plancraft.com/en-gb/press/eu38-million-for-plancraft---series-b-to-lead-ai-transformation-in-european-construction
