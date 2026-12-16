# Pipeline CI/CD d'OpsCafé

Le site est généré et publié automatiquement par GitHub Actions : personne ne construit ni ne
dépose le site à la main. Ce document décrit le chemin complet d'une contribution, de la pull
request jusqu'à la page en ligne.

## Vue d'ensemble

```mermaid
flowchart LR
    A[Pull request] --> B[Vérification<br/>3 jobs obligatoires]
    B -->|vert| C[Relecture<br/>1 approbation]
    C --> D[Merge sur main]
    D --> E[Construction Hugo<br/>dans public/]
    E --> F[Publication sur<br/>la branche gh-pages]
    F --> G[GitHub Pages<br/>site en ligne]
    B -->|rouge| A
```

## Les quatre workflows

| Workflow | Déclencheur | Rôle |
|---|---|---|
| [`verification-postmortems.yml`](../.github/workflows/verification-postmortems.yml) | chaque pull request | Contrôle le modèle de post-mortem, les données sensibles et les secrets, puis vérifie que le site se construit. Détails : [`verification-automatique.md`](verification-automatique.md). |
| [`deploiement.yml`](../.github/workflows/deploiement.yml) | chaque push sur `main` (donc chaque merge), ou lancement manuel | Prépare l'environnement, génère le site et le place sur la branche `gh-pages`. |
| [`etiquetage-pr.yml`](../.github/workflows/etiquetage-pr.yml) | chaque pull request (`pull_request_target`) | Pose les labels de type, de gravité et de technologie, sans jamais exécuter le code de la PR. Nécessite une politique Actions (voir [les difficultés](#difficultés-rencontrées-et-solutions)). |
| [`contributions-inactives.yml`](../.github/workflows/contributions-inactives.yml) | chaque nuit, ou lancement manuel | Avertit puis ferme les PR et issues inactives. Détails : [`anti-spam.md`](anti-spam.md). |

## Étapes du déploiement

1. **Préparer l'environnement** : installation de Hugo extended, version figée
   (`HUGO_VERSION`) pour que la CI et les postes locaux construisent le même site.
2. **Récupérer le dépôt** avec le thème PaperMod, qui est un sous-module Git.
3. **Générer le site** : `hugo build --gc --minify` écrit le site statique dans `public/`.
4. **Placer le résultat dans le dépôt** : l'action
   [`peaceiris/actions-gh-pages`](https://github.com/peaceiris/actions-gh-pages) publie le
   contenu de `public/` sur la branche dédiée **`gh-pages`**, avec un commit
   `deploy: publie le site construit depuis <sha>` qui renvoie au commit de `main` d'origine.
5. **Servir le site** : GitHub Pages est configuré sur *Deploy from a branch*, branche
   `gh-pages`, dossier racine. Il republie le site à chaque nouveau commit sur cette branche.

## Pourquoi une branche `gh-pages` ?

- Le site généré est bien **stocké dans le dépôt**, dans un emplacement dédié, et GitHub
  Pages pointe directement sur ce résultat de l'intégration continue.
- `main` reste propre : aucun fichier généré ne se mêle à l'historique du code et du contenu.
- Chaque publication laisse un commit sur `gh-pages` : on peut retrouver, et au besoin
  restaurer, n'importe quelle version publiée du site.
- La protection de `main` ne gêne pas le déploiement, car seule `main` est protégée.

L'alternative étudiée (publier un artefact avec `actions/deploy-pages`, sans rien stocker
dans le dépôt) était plus simple, mais ne laissait aucune trace du site généré dans le
dépôt. Le choix est discuté dans l'issue #37.

## Difficultés rencontrées et solutions

| Difficulté | Cause | Solution |
|---|---|---|
| Le workflow de déploiement fusionné n'était pas sur `main` (#17) | La PR visait la branche d'une autre PR, fusionnée juste avant | Nouvelle PR vers `main` (#18) |
| Un post-mortem fusionné n'apparaissait pas en ligne (#25) | Hugo ignore par défaut les contenus datés dans le futur : fusion à 15 h 48, date à 15 h 50 | `buildFuture = true` dans `hugo.toml` (#27) |
| Des jobs obligatoires auraient bloqué certaines PR | Avec un filtre de chemins, un job jamais lancé reste en attente | Vérification lancée sur toutes les PR (#47) |
| Le site généré n'était pas stocké dans le dépôt | `actions/deploy-pages` publie un artefact temporaire | Publication sur la branche `gh-pages` (#49) |
| L'étiquetage échoue au démarrage (« Startup failure ») | Depuis le 2 décembre 2026, GitHub bloque `pull_request_target` par défaut sur les dépôts publics | Politique Actions limitée à `etiquetage-pr.yml`, créée le 16/12/2026 (*Settings > Actions > Policies*, #53) |

## Reconstruire le site en local

Même enchaînement que la CI : voir [`generation-locale.md`](generation-locale.md)
ou lancer `bash scripts/construire-site.sh`.
