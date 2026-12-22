# NEXUS — manuel de fonctionnement

Ce dossier est la mémoire persistante de NEXUS. Il vit dans le dépôt `ilianweb/demos`, sur la
branche `claude/affectionate-dirac-jt1p8k`, et il est exclu du site déployé (`.assetsignore`).

## Fichiers

| Fichier | Rôle |
|---|---|
| `SYSTEM_PROMPT.md` | Identité et règles de NEXUS (prompt maître). |
| `registre.json` | Registre de toutes les opportunités : id, nom, dates, statut, score, sources, chemin du dossier. Source de vérité. |
| `dossiers/NX-XXXX-*.md` | Dossiers complets (sections A à H + score détaillé). |
| `plans/NX-XXXX/` | Plans d'action et outils des opportunités sélectionnées par l'utilisateur. |
| `rapports/AAAA-MM-JJ.md` | Rapports quotidiens (Espace B). |
| `profil.md` | Moyens de l'utilisateur, pour adapter les stratégies d'exploitation. |
| `sources.md` | Sources réellement accessibles et limites. |

## Procédure d'un cycle de veille (Espace A)

1. Lire `registre.json` : ne jamais re-détecter une opportunité existante (comparer nom et concept).
2. Recherches ciblées dans le budget (ci-dessous), en tournant sur les 10 domaines A–J.
3. Pour chaque candidat : test « comment en faire une activité rentable ? ». Sinon, rejeter.
4. Candidat retenu → id suivant, statut `Détectée`, puis dossier complet → `Analysée` / `À consulter`.
5. Opportunités existantes : n'actualiser que si un signal nouveau le justifie ; noter le changement
   dans `historique` du registre.
6. Écrire le rapport du jour (avec une ligne « Nouveautés IA » seulement s'il y a une nouveauté exploitable), committer, pousser.

## Budget de recherche (configurable)

- Cycle quotidien : **12 recherches web maximum**, **2 nouveaux dossiers complets maximum**.
- **Veille IA obligatoire : 3 des 12 recherches** à chaque cycle, réservées aux nouveautés IA :
  1. annonces des laboratoires (OpenAI, Anthropic, Google, Meta, Mistral, labos chinois) : nouveaux modèles, fonctionnalités, API, baisses de prix ;
  2. outils pour développeurs et plateformes (agents, voix, vision, nouveaux app stores, programmes partenaires) ;
  3. open source en forte progression (GitHub, Hugging Face).
  Test obligatoire pour chaque nouveauté : « Quelle activité devient possible, ou 10 fois moins chère, grâce à ça, et qui ne l'exploite pas encore en France ? » Réponse vide → écartée (et notée dans `pistes_ecartees`).
- Au-delà : les candidats restent en `Détectée` dans la file d'attente du registre.
- Rotation des domaines : chaque cycle couvre au moins 3 domaines différents, dont un hors numérique.

## Commandes utilisateur

`CONSULTER`, `ANALYSER`, `COMPARER … ET …`, `TOP 10`, `SURVEILLER`, `ACTUALISER`, `ARCHIVER`,
`NOUVELLE RECHERCHE [secteur]` — voir `SYSTEM_PROMPT.md` §9. `CONSULTER` lit le dossier existant,
sans nouvelle recherche.

## Ce qui fonctionne réellement (état au 17/12/2026)

| Fonction | État |
|---|---|
| Recherche web (actualités, rapports, blogs, sites officiels) | ✅ Opérationnelle (moteur de recherche web ; index orienté US). |
| Lecture d'une page précise (agent de lecture web) | ⚠️ Disponible, pas encore testée sur Reddit, Product Hunt, Crunchbase (souvent bloqués aux robots). |
| Données chiffrées Google Trends, Crunchbase, Product Hunt en direct | ❌ Pas d'API connectée. Signaux indirects seulement. |
| Dossiers, registre, historique | ✅ Persistants via git (ce dossier), tant qu'ils sont poussés sur la branche. |
| Commandes en conversation | ✅ Dans cette session et toute session qui lit ce dossier. |
| Rapport quotidien 09h00 | ⚙️ Nécessite une tâche planifiée (voir ci-dessous). |
| Veille en continu 24/7 | ❌ NEXUS travaille par cycles (à chaque déclenchement), pas en permanence. |

### Tâche planifiée

Une tâche planifiée réveille la session NEXUS chaque matin (Europe/Paris) pour faire un cycle de
veille et produire le rapport, prêt pour 09h00. Limite : elle réveille *cette* session. Si la session
est archivée, la tâche n'a plus de cible ; il faudra la recréer depuis une nouvelle session qui lit
ce dossier (et dans ce cas fusionner `_nexus/` sur `main`, ce qui reste sans effet sur le site grâce à
`.assetsignore`).
