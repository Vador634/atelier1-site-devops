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

## Les deux workflows

| Workflow | Déclencheur | Rôle |
|---|---|---|
| [`verification-postmortems.yml`](../.github/workflows/verification-postmortems.yml) | chaque pull request | Contrôle le modèle de post-mortem, les données sensibles et les secrets, puis vérifie que le site se construit. Détails : [`verification-automatique.md`](verification-automatique.md). |
| [`deploiement.yml`](../.github/workflows/deploiement.yml) | chaque push sur `main` (donc chaque merge), ou lancement manuel | Prépare l'environnement, génère le site et le place sur la branche `gh-pages`. |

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

## Reconstruire le site en local

Même enchaînement que la CI : voir [`generation-locale.md`](generation-locale.md)
ou lancer `bash scripts/construire-site.sh`.
