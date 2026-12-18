# NX-0009 · Conformité NIS2 pour PME et ETI nouvellement concernées, outillée par des tests de sécurité IA

- Découverte : 18/12/2026 · Dernière actualisation : 18/12/2026
- Statut : À consulter
- **Score NEXUS : 67/100 — à surveiller (haut de fourchette)**
- Domaines : F (réglementation), A (agents IA de test d'intrusion), J (offre cyber chère et peu lisible pour les PME)
- Marché : France

Légende : **[V]** vérifié · **[H]** hypothèse · **[S]** source vendeur.

---

## A. Présentation

**Concept.** Un accompagnement à prix fixe pour les organisations qui découvrent qu'elles entrent dans
NIS2 : vérification d'éligibilité, enregistrement, état des lieux selon le référentiel de l'ANSSI
(ReCyF), plan d'action priorisé, procédure de notification d'incident en 24 h, formation des
dirigeants (désormais responsables). La différence vient des **tests de sécurité continus effectués
par des agents IA** sur la surface exposée, validés par un humain. Le suivi mensuel coûte ainsi une
fraction d'un audit classique.

**Problème résolu.** Environ 15 000 organisations françaises, dont des PME de plus de 50 salariés qui
n'avaient jamais été régulées en cybersécurité, doivent désormais gérer leurs risques cyber, notifier
leurs incidents et engager la responsabilité de leurs dirigeants. Un test d'intrusion classique coûte
de 4 000 à 15 000 € HT, une somme hors de portée pour un suivi régulier.

**Pourquoi maintenant.**
- [V] La loi « Résilience », qui transpose NIS2, REC et la partie directive de DORA, a été **définitivement adoptée le 15 décembre 2026** (Sénat, 342 voix contre 1), après un accord en commission mixte paritaire le 10 décembre.
- [V] Environ 15 000 organisations sont concernées ; la presse cite des PME de plus de 50 salariés.
- [V] Notification d'un incident important à l'ANSSI en 24 h au plus ; modalités renvoyées à des décrets.
- [V] Délais flous : l'ANSSI annonce un temps d'adaptation, le gouvernement parle d'une conformité complète fin 2028, et aucun délai n'est inscrit dans la loi.
- [V] **Nouveauté IA** : YesWeHack a lancé en juin 2026 « Agentic Pentest », des agents IA autonomes qui testent la surface exposée et rendent des résultats le jour même. En open source, des agents d'attaque autonomes progressent très vite (ex. Decepticon, +2 600 étoiles sur GitHub en une journée en décembre 2026, selon un relevé tiers).
- [V] Des aides régionales et France Num prennent souvent en charge 30 à 50 % du coût d'un audit pour une PME [S, à vérifier par région].

## B. Marché

- Clientèle : entités « importantes » nouvellement visées (PME et ETI de l'industrie, des transports, de l'agroalimentaire, de la gestion des déchets, des services numériques, etc.) ; collectivités (accompagnement prévu par le Sénat) ; puis **leurs sous-traitants**, à qui elles imposeront des exigences par contrat [H].
- Taille [H] : 15 000 entités × 10 à 40 k€ la première année → de l'ordre de 150 à 600 M€ de dépenses de mise en conformité, réparties sur 2027-2028, plus un marché récurrent de suivi.
- Évolution : démarrage maintenant, accélération à la publication des décrets et aux premiers contrôles de l'ANSSI.
- Maturité : l'offre « grands comptes » est mature ; l'offre **PME à prix fixe avec tests continus** reste jeune.

## C. Concurrence

- **Directs** : cabinets de conseil cyber, ESN et prestataires de cybersécurité infogérée, Big Four ; prestataires d'audit qualifiés PASSI par l'ANSSI.
- **Plateformes de test automatisé** [V] : YesWeHack (Agentic Pentest), Patrowl (français, automatisé et validation humaine), Pentera, XBOW (version communautaire gratuite), RidgeBot (hébergé en France).
- **Prix** : test d'intrusion humain de 4 à 15 k€ HT pour une PME, jour d'auditeur de 900 à 1 500 € HT [S] ; la plupart des plateformes ne publient pas leurs prix.
- **Faiblesses** : offres pensées pour des entreprises qui ont un responsable sécurité ; jargon ; prix opaques ; peu d'accompagnement « de A à Z » pour une PME de 50 à 250 salariés.
- **Barrières** : compétence cyber réelle, crédibilité, qualification PASSI pour certains audits, responsabilité en cas d'incident.

## D. Business model

- Diagnostic d'éligibilité et état des lieux : 2 500 à 6 000 € [H].
- Plan d'action et documentation (politiques, procédure de notification, formation des dirigeants) : 4 000 à 12 000 € [H].
- **Abonnement de suivi** : 400 à 1 500 €/mois [H] (tests IA continus validés par un humain, tableau de bord, rapport trimestriel au conseil de direction, assistance en cas d'incident).
- Acquisition : fédérations professionnelles, experts-comptables et commissaires aux comptes, assureurs cyber, collectivités ; prescription par les grands donneurs d'ordre auprès de leurs sous-traitants.
- Développement : « pack sous-traitant » plus léger pour les fournisseurs de taille plus modeste.

## E. Analyse financière (hypothèses [H])

| Poste | Estimation |
|---|---|
| Capital de départ | 15 à 50 k€ (outils, assurance responsabilité professionnelle élevée, certifications, premiers mois de prospection) |
| Équipe minimale | 1 consultant cyber senior + 1 commercial ou associé |
| Prix moyen | ~12 k€ la première année + ~800 €/mois de suivi |
| Marge brute | 55 à 70 % (licences des plateformes de test + temps d'expert) |
| Seuil de rentabilité | ~10 à 12 clients la première année pour 2 personnes |

Scénarios annuels : 10 clients → ~120 k€ ; 30 clients → ~380 k€ (dont ~290 k€ récurrents en année 2) ; 80 clients → ~1 M€, avec une équipe de 6 à 8 personnes.

## F. Stratégie d'entrée

1. S'associer à un expert cyber crédible, voire à un prestataire PASSI pour les audits qui l'exigent.
2. Choisir une ou deux plateformes de test IA en partenariat ou en marque blanche plutôt que développer.
3. Cibler **un secteur** (ex. agroalimentaire ou transport régional) et produire un kit sectoriel.
4. Accroche : « Êtes-vous concerné par NIS2 ? », test d'éligibilité gratuit en 10 minutes, puis une première analyse de la surface exposée offerte.
5. Distribution par les assureurs cyber et les experts-comptables.
6. Récurrence : tout client de la mise en conformité passe au suivi mensuel.

## G. Risques

- **Réglementaire** : décrets et délais non publiés ; si l'ANSSI laisse jusqu'à fin 2028, l'urgence perçue reste faible en 2027.
- **Concurrentiel** : marché déjà très investi par les acteurs cyber ; les grandes plateformes peuvent descendre vers les PME.
- **Technique / juridique** : un test d'intrusion exige une **autorisation écrite préalable** ; un agent autonome mal maîtrisé peut causer une interruption chez le client ; faux positifs.
- **Responsabilité** : un incident chez un client accompagné engage la réputation ; assurance indispensable.
- **Financier** : cycles de vente de 2 à 6 mois ; besoin de trésorerie.
- **Demande** : durable (obligation permanente, menace croissante).

## H. Conclusion stratégique

- **Pourquoi maintenant** : la loi est adoptée depuis 3 jours, les décrets arrivent, et les agents IA de test rendent un suivi continu enfin abordable pour une PME.
- **Pourquoi ça peut réussir** : obligation durable, responsabilité des dirigeants, budgets cyber déjà reconnus, récurrence naturelle.
- **Avantage obtenable** : spécialiste sectoriel « NIS2 PME » avec un prix fixe et un suivi continu bon marché.
- **Meilleure stratégie** : intégrateur (conseil + plateformes de test IA en partenariat) centré sur un secteur.
- **Moyens** : élevés en compétence et en crédibilité. **Peu compatible avec le profil actuel** (agence web pour TPE) sans associé expert en cybersécurité. Variante plus accessible : apporteur d'affaires auprès d'un cabinet partenaire, ou un « kit d'hygiène cyber » pour TPE sous-traitantes.

## Score détaillé

| Critère | Note | Justification |
|---|---|---|
| Potentiel du marché | 16/20 | ~15 000 entités, budgets significatifs, sous-traitants en plus. |
| Croissance de la demande | 16/20 | Loi tout juste adoptée ; demande qui démarre, mais délais encore flous. |
| Faible concurrence | 6/15 | Nombreux acteurs cyber ; le créneau PME à prix fixe est seulement moins occupé. |
| Potentiel de rentabilité | 12/15 | Gros tickets et récurrence. |
| Précocité | 10/15 | Loi neuve et outils IA récents, mais acteurs préparés depuis 2023. |
| Facilité de lancement | 3/10 | Expertise, crédibilité, assurance, cycles de vente longs. |
| Solidité des preuves | 4/5 | Adoption confirmée par plusieurs médias et le Sénat ; délais encore à préciser. |
| **Total** | **67/100** | |

## Sources

- Banque des Territoires, adoption définitive : https://www.banquedesterritoires.fr/cybersecurite-le-parlement-enfin-adopte-le-projet-de-loi
- Le Monde Informatique, adoption et périmètre : https://www.lemondeinformatique.fr/it-direction/nis-2-la-france-adopte-enfin-son-projet-de-loi-sur-la-cybersecurite
- Clubic, notification en 24 h et délais : https://www.clubic.com/actualite-644665-loi-nis-2-adoptee-incident-anssi-24-heures-amendes.html
- Journal du Net, pas de délai inscrit dans la loi : https://www.journaldunet.com/cybersecurite/1557881-nis2-l-assemblee-adopte-enfin-la-transposition-et-la-reecrit-contre-l-avis-du-gouvernement/
- Next, référentiel ReCyF de l'ANSSI : https://next.ink/229605/nis-2-lanssi-publie-son-recyf-la-csnp-simpatiente-et-le-fait-savoir/
- YesWeHack, Agentic Pentest : https://www.yeswehack.com/news/yeswehack-agentic-pentest
- Help Net Security, Agentic Pentest : https://www.helpnetsecurity.com/2026/06/25/yeswehack-automates-penetration-testing-with-ai-powered-agents/
- La Fabrique du Net, plateformes de pentest automatisé : https://www.lafabriquedunet.fr/logiciels/tech/pentest-automatise
- Kolonell, prix d'un pentest PME [S] : https://kolonell.com/fr/blog/prix-pentest-application-web-pme-france-2026
- Relevé tiers des tendances open source IA (16/12/2026) : https://github.com/datnguyenquy94/news-radar/issues/1399
