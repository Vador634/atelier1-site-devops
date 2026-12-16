# Instructions pour les agents IA

Ce fichier s'adresse à tout agent IA (assistant de code, CLI, etc.) qui intervient sur ce dépôt.
Lis-le en entier avant toute modification.

## Contexte du projet

- Atelier EPSI B3 « Contributions communautaires en CI/CD », réalisé en équipe.
- But : un site communautaire **statique** de retours d'expérience DevOps (post-mortems
  d'incidents de production), dont le contenu arrive uniquement
  par des contributions Git (fork, branche, pull request, revue, merge, déploiement automatique),
  sur le modèle de Brown Bag Lunch.
- L'historique Git est évalué : régularité des commits et qualité des messages comptent autant
  que le contenu.
- Équipe de 3 : Kilian C. (Vador634, propriétaire du dépôt), Grégory S. (salagreg) et Rawad Z. (zrawad).
- **Livrable** : ce dépôt public GitHub, envoyé au formateur **avant le 14/12/2026**.
- **Énoncé de référence** : [`docs/consignes-atelier.md`](docs/consignes-atelier.md).
  Relis-le avant toute tâche liée à une étape de l'atelier, et ne le modifie pas.

## Avancement des étapes

Mets à jour cette liste quand une étape progresse (dans le même commit que le travail concerné).

| Étape | Attendu (résumé) | Où | État |
|---|---|---|---|
| 1. Objectif | Concept de site communautaire statique, ouvert aux contributions | `README.md` | Fait : concept post-mortems rédigé dans le README |
| 2. Dépôt | Nom du site, concept, crédits (prénom + initiale), maquette | `README.md`, `docs/` | Fait : nom, concept, crédits et maquette (`docs/maquette/`) |
| 3. Contribution | Processus de contribution basé sur Git (GitOps commands possibles) | `README.md` | Fait : processus avec et sans Git, GitOps commands documentées, premier post-mortem d'exemple |
| 4. Modération | Options classées par priorité décroissante : description, gain, faisabilité | `README.md` | Fait : 10 options classées dans le README (`docs/verification-automatique.md` pour le détail de la CI) |
| 5. Skills | Au moins 2 skills (contribution, modération) + documents annexes | `skills/` | Fait : `rediger-post-mortem` (contribution) et `moderer-post-mortem` (modération), avec leurs annexes |
| Atelier 2, 4. Pré-traitements | État de chaque option de modération, justification des options non implémentées | `README.md` | Fait : 7 options en place (1 à 5, 8, 9) ; 2 (extension), 6, 7, 10 et GitOps commands justifiées dans « Pourquoi certaines options ne sont pas implémentées » |

## Décisions prises

- **Angle du site** (01/12/2026) : retours d'expérience DevOps sous forme de **post-mortems**
  d'incidents de production. Chaque contribution suit un modèle fixe (contexte, chronologie,
  cause racine, correctifs, leçons) et doit être anonymisée : aucun nom de client, aucune IP,
  aucun secret ni donnée interne. Cet angle guide le processus de contribution, la modération
  et les skills.
- **Nom du site** (01/12/2026) : **OpsCafé**, avec l'accroche
  *« Les incidents de prod se racontent autour d'un café »*.
  Écris toujours « OpsCafé » dans les textes, et `opscafe` (sans accent ni majuscule) dans les
  URL, noms de fichiers et identifiants. Le dépôt garde son nom `atelier1-site-devops`.
- **Ambition technique** (01/12/2026) : un **site réellement déployé**, en plus de la
  documentation attendue :
  - site statique généré à partir des fichiers Markdown de `content/` ;
  - déploiement automatique sur GitHub Pages à chaque merge sur `main` ;
  - 2 ou 3 post-mortems d'exemple ;
  - une vérification automatique (CI) sur chaque pull request : respect du modèle de
    post-mortem et absence de données sensibles visibles (IP, secrets).

  Les GitOps commands (`/approve`, `/publish`…) sont **documentées** dans le README comme
  évolution prévue du processus, mais **ne sont pas implémentées**, sauf décision contraire
  de l'équipe si elle a de l'avance.
- **Générateur de site** (01/12/2026) : **Hugo**, déployé sur GitHub Pages via le workflow
  officiel GitHub Actions. Le modèle de post-mortem est fourni sous forme d'**archetype**
  (`archetypes/postmortems.md`) : un contributeur crée son fichier avec
  `hugo new postmortems/mon-incident.md`. Utilise un thème existant plutôt que d'écrire
  des gabarits HTML.
  - **Modèle de post-mortem** (02/12/2026) : fourni par l'archetype `archetypes/postmortems.md`
  (`hugo new postmortems/mon-incident.md`). Front matter obligatoire : `title`, `date`,
  `draft`, `auteur` (prénom + initiale), `gravite` (`mineure`, `majeure` ou `critique`),
  `duree_incident`, `technologies` et `tags`. Sections obligatoires, dans cet ordre :
  Contexte, Chronologie, Impact, Cause racine, Correctifs, Leçons apprises. Le contenu doit
  être anonymisé (aucun nom de client, IP, secret ni donnée interne) et rédigé sans
  chercher de coupable (blameless).

- **Publication du site** (14/12/2026, atelier 2) : le workflow `deploiement.yml` construit
  le site puis le place sur la branche dédiée **`gh-pages`**, sur laquelle GitHub Pages est
  configuré (*Deploy from a branch*). Option B proposée dans l'issue #37, retenue sans
  objection de l'équipe. Détails dans [`docs/pipeline.md`](docs/pipeline.md).

## Décisions ouvertes

Ces points ne sont pas encore tranchés par l'équipe. **Ne les tranche pas toi-même** :
signale-les et demande à l'utilisateur si une tâche en dépend.

- Aucune pour l'instant. Ajoute ici toute nouvelle question qui demande un choix de l'équipe.

## Structure prévue

```
.
├── README.md          # présentation du projet et sommaire
├── AGENTS.md          # ce fichier
├── CLAUDE.md          # renvoie vers AGENTS.md
├── hugo.toml          # configuration du site Hugo
├── .github/
│   └── workflows/     # CI : vérification des PR et déploiement GitHub Pages
├── archetypes/        # modèles Hugo (dont postmortems.md, le modèle de post-mortem)
├── themes/            # thème Hugo du site
├── docs/              # documentation du projet (consignes, maquette, pipeline, génération locale)
├── scripts/           # scripts utilitaires (construction locale du site)
├── content/           # contenu publié sur le site
│   └── postmortems/   # un fichier Markdown par post-mortem
└── skills/            # un dossier par skill, nommé en kebab-case
    └── nom-du-skill/
        └── SKILL.md   # un SKILL.md par skill
```

Ne crée pas d'autre dossier racine sans que ce soit demandé (les dossiers `public/` et
`resources/` générés par Hugo ne doivent pas être commités).

## Conventions

- **Langue** : tout est rédigé en français (contenu, documentation, messages de commit).
- **Nommage** : fichiers et dossiers en kebab-case (`ma-fiche-docker.md`, `skills/revue-de-code/`).
- **Commits** : [Conventional Commits](https://www.conventionalcommits.org/fr/) en français,
  par exemple :
  - `feat: ajoute la page de contribution`
  - `docs: décrit le processus de modération`
  - `fix: corrige le lien vers la maquette`
  - `chore: met à jour le .gitignore`
- **Un commit par étape logique** : ne mélange pas plusieurs changements sans rapport.
- **Petits commits réguliers** plutôt qu'un gros commit en fin de séance.
- **Jamais de secrets** : aucun token, mot de passe, clé d'API ou fichier `.env` dans le dépôt.

## Règle de validation

**Ne pousse jamais (`git push`) sans validation explicite de l'utilisateur.**
Tu peux préparer des commits en local, mais montre-les (`git log`, `git diff`) et attends
un accord avant tout push, création de branche distante ou ouverture de pull request.
