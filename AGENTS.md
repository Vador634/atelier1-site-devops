# Instructions pour les agents IA

Ce fichier s'adresse à tout agent IA (assistant de code, CLI, etc.) qui intervient sur ce dépôt.
Lis-le en entier avant toute modification.

## Contexte du projet

- Atelier EPSI B3 « Contributions communautaires en CI/CD », réalisé en équipe.
- But : un site communautaire **statique** sur le DevOps, dont le contenu arrive uniquement
  par des contributions Git (fork, branche, pull request, revue, merge, déploiement automatique),
  sur le modèle de Brown Bag Lunch.
- L'historique Git est évalué : régularité des commits et qualité des messages comptent autant
  que le contenu.

## Structure prévue

```
.
├── README.md          # présentation du projet et sommaire
├── AGENTS.md          # ce fichier
├── CLAUDE.md          # renvoie vers AGENTS.md
├── docs/              # documentation du projet (concept, maquette, contribution, modération)
├── content/           # contenu publié sur le site (articles, fiches, ressources)
└── skills/            # un dossier par skill, nommé en kebab-case
    └── nom-du-skill/
        └── SKILL.md   # un SKILL.md par skill
```

Ne crée pas d'autre dossier racine sans que ce soit demandé.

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
