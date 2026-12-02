# OpsCafé

> *Les incidents de prod se racontent autour d'un café.*

**Site en ligne : <https://vador634.github.io/atelier1-site-devops/>**

Site communautaire statique de retours d'expérience DevOps, alimenté par les contributions de sa communauté via Git.

## Contexte

Projet réalisé dans le cadre de l'atelier EPSI B3 **« Contributions communautaires en CI/CD »**.
L'objectif pédagogique est de mettre en pratique un workflow de contribution complet :
fork, branche, pull request, revue, merge puis déploiement automatique.

La régularité des commits et la qualité de leurs messages font partie intégrante du travail rendu.

## Objectif du projet

Concevoir un site statique de retours d'expérience DevOps dont **tout le contenu arrive par des
contributions Git**, à l'image de [Brown Bag Lunch](https://www.brownbaglunch.fr/) :

- chaque post-mortem est proposé par pull request ;
- il est vérifié automatiquement, puis relu et validé par un membre de l'équipe avant d'être fusionné ;
- chaque merge sur `main` déclenche la reconstruction et le déploiement du site.

## Concept

OpsCafé rassemble des **post-mortems d'incidents de production** : pannes, fausses manips,
déploiements ratés… racontés par celles et ceux qui les ont vécus, pour que tout le monde en tire des leçons.

### Pour qui ?

OpsCafé s'adresse aux professionnels francophones qui font tourner la production :

- **SRE, ops et ingénieurs plateforme**, qui vivent les incidents en première ligne ;
- **développeurs**, dont le code finit toujours par rencontrer la prod ;
- **étudiants et juniors**, qui apprennent plus vite des erreurs des autres que des leurs.

On y vient pour **lire** un incident qui ressemble au sien, ou pour **raconter** le sien
afin que d'autres ne le revivent pas.

### Le modèle de post-mortem

Chaque post-mortem suit le même modèle, fourni par l'archetype Hugo `archetypes/postmortems.md` :

1. **Contexte** : l'environnement et ce qui était en cours ;
2. **Chronologie** : le déroulé de l'incident, de la détection à la résolution ;
3. **Impact** : les services et utilisateurs touchés, la durée, les conséquences ;
4. **Cause racine** : ce qui a réellement provoqué l'incident ;
5. **Correctifs** : ce qui a été fait, à chaud puis à froid ;
6. **Leçons apprises** : ce que l'équipe retient et change.

Le front matter de chaque fichier renseigne : `title`, `date`, `draft`, `auteur`, `gravite`
(`mineure`, `majeure` ou `critique`), `duree_incident`, `technologies` et `tags`.

Les contributions doivent être **anonymisées** : aucun nom de client, aucune adresse IP,
aucun secret ni donnée interne.

### Un esprit blameless

Sur OpsCafé, on cherche **des causes, pas des coupables**. Un incident est presque toujours
le résultat d'un système (processus, outils, alertes, fatigue…) et rarement de la faute
d'une seule personne. Les post-mortems décrivent donc des faits et des décisions,
sans désigner ni juger personne.

C'est l'esprit de la machine à café : on y raconte sa pire mise en prod sans crainte,
parce que tout le monde en a une. Cette règle guide aussi la modération : une contribution
qui accuse ou humilie quelqu'un est refusée, même si elle est techniquement juste.

### Côté technique

Le site est généré avec **Hugo** à partir des fichiers Markdown de `content/`
et déployé automatiquement sur **GitHub Pages** à chaque merge sur `main`.
Une vérification automatique (CI) contrôle chaque pull request : respect du modèle
de post-mortem et absence de données sensibles visibles.

## Maquette

La maquette d'OpsCafé a été générée avec [Stitch](https://stitch.withgoogle.com/), puis
capturée en images. Elle montre le **rendu visé** : le site actuel utilise le thème Hugo
PaperMod, plus sobre. Tous les incidents, noms et chiffres affichés sont **fictifs**.

| Accueil | Post-mortem | Contribuer |
|---|---|---|
| [![Page d'accueil](docs/maquette/accueil.png)](docs/maquette/accueil.png) | [![Page d'un post-mortem](docs/maquette/post-mortem.png)](docs/maquette/post-mortem.png) | [![Page Contribuer](docs/maquette/contribuer.png)](docs/maquette/contribuer.png) |
| Accroche, filtres par gravité et technologie, cartes d'incidents avec leur leçon clé | Récit en sections, chronologie horodatée, fiche d'incident, bandeau blameless | Parcours en 5 étapes, règles d'or, commande `hugo new` |

Les sources se trouvent dans [`docs/maquette/`](docs/maquette/) :

- `accueil.html`, `post-mortem.html` et `contribuer.html` : les pages navigables générées par
  Stitch (à ouvrir dans un navigateur ; les filtres de l'accueil fonctionnent) ;
- `design-system.md` : le guide de style (couleurs, typographies, espacements, ton).

> **Écarts connus avec le modèle de post-mortem.** La maquette a été réalisée avant que le
> modèle ne soit fixé : elle affiche une gravité `SEV1` / `SEV2` / `SEV3` au lieu de
> `critique` / `majeure` / `mineure`, et la page post-mortem n'a pas de section **Impact**.
> C'est le modèle décrit plus haut qui fait foi.

## Contribuer

Tout le contenu d'OpsCafé arrive par contribution. Il existe deux parcours : un parcours
**avec Git**, pour proposer directement un post-mortem, et un parcours **sans Git**, pour
raconter un incident et laisser l'équipe le rédiger.

### Parcours avec Git

Prérequis : [Git](https://git-scm.com) et [Hugo](https://gohugo.io) (version extended,
**0.158 ou plus**, imposée par le thème). Si Hugo ne peut pas être installé ou lancé sur votre
poste, l'image Docker officielle fait la même chose :
`docker run --rm -v "${PWD}:/project" ghcr.io/gohugoio/hugo:v0.171.0 <commande>`.

Les membres de l'équipe, qui ont un accès en écriture au dépôt, sautent l'étape 1 :
ils clonent directement le dépôt principal et y poussent leur branche.

1. **Forker** le dépôt sur GitHub (bouton « Fork »).
2. **Cloner** son fork et récupérer le thème :
   `git clone https://github.com/<votre-compte>/atelier1-site-devops.git`, puis
   `git submodule update --init`.
3. **Créer une branche** dédiée : `git checkout -b post-mortem/mon-incident`.
4. **Générer le fichier** avec le modèle : `hugo new postmortems/mon-incident.md`
   (nom en kebab-case, sans accent).
5. **Rédiger** le post-mortem : remplir le front matter et les 6 sections, supprimer les
   commentaires d'aide, puis passer `draft: false`.
6. **Anonymiser** : aucun nom de client, aucune IP, aucun secret ni donnée interne ;
   ton blameless.
7. **Vérifier** le rendu en local avec `hugo server`, et le respect du modèle avec
   `python .github/scripts/verifier-postmortems.py content/postmortems`
   (le même contrôle que la CI).
8. **Commiter** avec un message en français au format Conventional Commits, par exemple
   `feat: ajoute le post-mortem « panne de disque sur le cluster de logs »`.
9. **Pousser** la branche vers son fork et **ouvrir une pull request** vers `main`.
   Le modèle de PR propose une check-list du modèle et de l'anonymisation à cocher.
10. **Vérification automatique** : la CI contrôle le modèle, les données sensibles et la
    construction du site, et signale les problèmes dans la PR.
11. **Revue** : un membre de l'équipe relit, demande des corrections si besoin, puis approuve.
12. **Merge et déploiement** : à la fusion sur `main`, le site est reconstruit et publié
    automatiquement sur GitHub Pages.

### Parcours sans Git

Vous n'êtes pas à l'aise avec Git ? Ouvrez une issue avec le modèle
**« Proposer un incident »** (onglet *Issues*, puis *New issue*) et racontez l'incident avec
vos mots, en respectant les règles d'anonymisation. Un membre de l'équipe le transformera en
post-mortem et ouvrira la pull request, en vous citant comme auteur si vous le souhaitez.

### GitOps commands (évolution prévue)

> Ces commandes sont **documentées mais pas encore implémentées**. Elles décrivent l'évolution
> prévue du processus : piloter la vie d'une contribution depuis un commentaire de pull request.

| Commande | Effet prévu |
|---|---|
| `/approve` | Approuve la contribution une fois la revue terminée. |
| `/publish` | Fusionne la PR approuvée et déclenche le déploiement. |
| `/label <nom>` | Ajoute un label (`à-corriger`, `anonymisation`, `prêt`…). |
| `/changes` | Demande des modifications et notifie l'auteur. |

L'implémentation pourrait reposer sur un workflow GitHub Actions déclenché par l'événement
`issue_comment`, réservé aux relecteurs de l'équipe.

## Sommaire

- **Concept** : [voir ci-dessus](#concept)
- **Maquette** : [captures et sources Stitch](#maquette)
- **Contribuer** : [parcours avec et sans Git, GitOps commands](#contribuer)
- **Modération** : *à venir*
- **Skills** : *à venir*

## Crédits

- Kilian C. ([Vador634](https://github.com/Vador634))
- Grégory S. ([salagreg](https://github.com/salagreg))
- Rawad Z. ([zrawad](https://github.com/zrawad))
