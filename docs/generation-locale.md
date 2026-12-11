# Générer et tester le site en local

Ce guide décrit comment reconstruire OpsCafé sur son poste, avec le même enchaînement que la CI :
vérification des post-mortems, puis construction avec Hugo.

## Prérequis

- [Git](https://git-scm.com)
- [Python 3](https://www.python.org) (pour le script de vérification)
- [Hugo](https://gohugo.io) en version **extended, 0.158 ou plus** (exigence du thème), **ou** Docker

Sous Windows, une installation avec `winget` fonctionne : `winget install Git.Git`, `winget install Python.Python.3.12` et `winget install Hugo.Hugo.Extended`. Ouvrir ensuite un nouveau terminal. Pour vérifier la version extended, `hugo version` n'affiche pas toujours `extended` : utiliser `winget list hugo`, qui doit montrer `Hugo.Hugo.Extended`.

## Pas à pas

1. Cloner le dépôt : `git clone https://github.com/Vador634/atelier1-site-devops.git`
2. Récupérer le thème, qui est un sous-module : `git submodule update --init`
3. Vérifier les post-mortems : `python .github/scripts/verifier-postmortems.py content/postmortems`
4. Prévisualiser avec rechargement automatique : `hugo server`, puis ouvrir l'adresse affichée sur la ligne « Web Server is available at … », soit <http://localhost:1313/atelier1-site-devops/> (le `baseURL` de `hugo.toml` contient un sous-chemin : la racine `http://localhost:1313/` renvoie une erreur 404). Pour servir le site à la racine : `hugo server --baseURL http://localhost:1313/`.
5. Construire le site : `hugo build`. Le résultat est écrit dans `public/` (dossier ignoré par Git).
6. Contrôler que `public/postmortems/` contient une page par post-mortem publié.

## Avec Docker (sans installer Hugo)

`docker run --rm -v "${PWD}:/project" ghcr.io/gohugoio/hugo:v0.171.0 build --gc --minify`

Pour la prévisualisation, remplacer `build --gc --minify` par `server --bind 0.0.0.0` et publier le port 1313.

## Tout enchaîner avec le script

`bash scripts/construire-site.sh` met à jour le sous-module, lance la vérification, puis construit le site.
L'option `--docker` utilise l'image Hugo plutôt qu'une installation locale.

Le script s'arrête avant la construction si la vérification détecte une erreur (par exemple une adresse IP visible dans un post-mortem) : le message indique le fichier, la ligne et la correction attendue.

## Problèmes fréquents

- **404 sur `localhost:1313/`** : le site est servi sous `/atelier1-site-devops/`. Utiliser l'adresse affichée par `hugo server`.
- **Thème introuvable ou page blanche** : le sous-module n'a pas été récupéré. Lancer `git submodule update --init`.
- **Erreur de version de Hugo** : le thème demande la version *extended* 0.158 ou plus. Vérifier avec `hugo version`.
- **Un post-mortem n'apparaît pas** : vérifier `draft: false` dans son front matter. Une date future est publiée grâce à `buildFuture = true` dans `hugo.toml`.
- **Sous Windows** : lancer le script depuis Git Bash ou WSL ; sinon exécuter les commandes une à une.
- **« python3 : command not found »** : installer Python 3 ou utiliser un terminal où `python3` existe. Git Bash avec une installation Python récente convient.
