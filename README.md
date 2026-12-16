# OpsCafé

> *Les incidents de prod se racontent autour d'un café.*

**Site en ligne : <https://vador634.github.io/atelier1-site-devops/>**

[![Déploiement GitHub Pages](https://github.com/Vador634/atelier1-site-devops/actions/workflows/deploiement.yml/badge.svg)](https://github.com/Vador634/atelier1-site-devops/actions/workflows/deploiement.yml)
[![Vérification des post-mortems](https://github.com/Vador634/atelier1-site-devops/actions/workflows/verification-postmortems.yml/badge.svg)](https://github.com/Vador634/atelier1-site-devops/actions/workflows/verification-postmortems.yml)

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
et déployé automatiquement sur **GitHub Pages** à chaque merge sur `main` : GitHub Actions
construit le site, le place sur la branche dédiée `gh-pages`, que GitHub Pages publie.
Une vérification automatique (CI) contrôle chaque pull request : respect du modèle
de post-mortem et absence de données sensibles visibles. Le détail du pipeline est
décrit dans [`docs/pipeline.md`](docs/pipeline.md).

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
7. **Vérifier** le rendu en local et le respect du modèle : voir le guide
   [Générer et tester le site en local](docs/generation-locale.md), ou lancer
   `bash scripts/construire-site.sh` (même contrôle que la CI, puis construction du site).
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

> Ces commandes sont **documentées mais pas implémentées** (voir
> [pourquoi](#pourquoi-certaines-options-ne-sont-pas-implémentées)). Elles décrivent l'évolution
> prévue du processus : piloter la vie d'une contribution depuis un commentaire de pull request.

| Commande | Effet prévu |
|---|---|
| `/approve` | Approuve la contribution une fois la revue terminée. |
| `/publish` | Fusionne la PR approuvée et déclenche le déploiement. |
| `/label <nom>` | Ajoute un label (`à-corriger`, `anonymisation`, `prêt`…). |
| `/changes` | Demande des modifications et notifie l'auteur. |

L'implémentation pourrait reposer sur un workflow GitHub Actions déclenché par l'événement
`issue_comment`, réservé aux relecteurs de l'équipe.

## Modération des contributions

Un post-mortem mal anonymisé peut exposer une entreprise, et un récit qui désigne un coupable
trahit l'esprit du site. La modération doit donc **bloquer les risques graves** avant toute
publication, puis **faire gagner du temps aux relecteurs** quand les contributions affluent.

Les options sont classées **par priorité décroissante** :

1. d'abord ce qui empêche une fuite de données ou une publication sans relecture ;
2. ensuite ce qui accélère la relecture humaine ;
3. enfin ce qui ne devient utile qu'en cas d'afflux important.

| # | Option | État |
|---|---|---|
| 1 | [Vérification automatique du modèle](#1-vérification-automatique-du-modèle) | ✅ En place |
| 2 | [Détection des données sensibles](#2-détection-des-données-sensibles) | ✅ En place (IP, e-mails, secrets) ; extension non implémentée |
| 3 | [Protection de la branche `main`](#3-protection-de-la-branche-main) | ✅ En place |
| 4 | [Check-lists dans les modèles de PR et d'issue](#4-check-lists-dans-les-modèles-de-pr-et-dissue) | ✅ En place |
| 5 | [Étiquetage automatique](#5-étiquetage-automatique) | ✅ En place |
| 6 | [Pré-relecture assistée par IA](#6-pré-relecture-assistée-par-ia) | ❌ Non implémentée (remplacée par un skill) |
| 7 | [Score de qualité automatique](#7-score-de-qualité-automatique) | ❌ Non implémenté |
| 8 | [Filtrage anti-spam](#8-filtrage-anti-spam) | ✅ En place |
| 9 | [Signalement après publication](#9-signalement-après-publication) | ✅ En place |
| 10 | [Détection des doublons](#10-détection-des-doublons) | ❌ Non implémentée |

Les raisons des options non implémentées sont regroupées
[en fin de section](#pourquoi-certaines-options-ne-sont-pas-implémentées).

### 1. Vérification automatique du modèle

- **Description** : sur chaque pull request qui touche `content/postmortems/`, la CI vérifie
  les métadonnées obligatoires, la valeur de `gravite`, le format de l'auteur (« Prénom I. »),
  la présence et l'ordre des 6 sections, puis que le site se construit.
- **Valeur** : le relecteur n'a plus à contrôler la forme et se concentre sur le fond.
  Le contributeur reçoit un retour précis en quelques minutes, sans attendre un humain.
- **Faisabilité** : ✅ en place. Script `.github/scripts/verifier-postmortems.py`, lancé par le
  workflow `verification-postmortems.yml` (jobs « Respect du modèle » et « Construction du site »).
  Le même script peut être lancé en local avant de pousser. Détails dans
  [`docs/verification-automatique.md`](docs/verification-automatique.md).

### 2. Détection des données sensibles

- **Description** : la CI bloque une contribution qui contient une adresse IP, une adresse
  e-mail ou un secret (token, clé d'API, mot de passe).
- **Valeur** : c'est le risque le plus grave pour OpsCafé, car une fuite publiée reste dans
  l'historique Git et dans les caches des moteurs de recherche. La détection automatique
  rattrape les oublis humains, fréquents quand on copie des logs.
- **Faisabilité** : ✅ en place pour les IP et e-mails (expressions régulières du script de
  vérification) et pour les secrets ([gitleaks](https://github.com/gitleaks/gitleaks), job
  « Absence de secrets »). Extensions **non implémentées** à ce jour :
  - repérer les noms de domaine internes (`.local`, `.internal`, `.corp`) et les noms de machine ;
  - signaler les noms propres avec un modèle de reconnaissance d'entités en français
    (par exemple spaCy `fr_core_news_sm`), sous forme d'**avertissement** non bloquant,
    car les faux positifs sont fréquents.

### 3. Protection de la branche `main`

- **Description** : aucune modification n'arrive sur `main` sans pull request, sans
  vérifications réussies et sans approbation d'un relecteur.
- **Valeur** : comme chaque merge publie automatiquement le site, c'est le **verrou** qui
  garantit qu'aucun contenu n'est mis en ligne sans relecture humaine. Sans lui, les options 1
  et 2 ne sont que des alertes qu'on peut ignorer.
- **Faisabilité** : ✅ en place. Un *ruleset* GitHub « Protection de main »
  (*Settings > Rules > Rulesets*) impose sur `main` :
  - une pull request obligatoire, avec au moins **une approbation** ;
  - la réussite des jobs « Respect du modèle », « Absence de secrets » et
    « Construction du site » (la vérification se lance donc sur **toutes** les PR) ;
  - l'annulation des approbations quand de nouveaux commits sont poussés ;
  - l'interdiction des force-push et de la suppression de la branche.

  `.github/CODEOWNERS` liste les trois membres de l'équipe : chacun peut relire les PR des
  autres. Seul le propriétaire du dépôt peut contourner l'approbation, et uniquement en
  passant par une pull request (pour débloquer une urgence), jamais par un push direct.

  Ce contournement reste un point faible : il a déjà servi hors urgence. Le post-mortem
  [« La relecture obligatoire que personne n'obligeait »](content/postmortems/fusions-sans-relecture.md)
  raconte pourquoi la protection a été posée et ce qu'il reste à encadrer.

### 4. Check-lists dans les modèles de PR et d'issue

- **Description** : le modèle de pull request fait cocher au contributeur le respect du modèle
  et chaque règle d'anonymisation ; le modèle d'issue « Proposer un incident » rappelle les
  mêmes règles aux contributeurs sans Git.
- **Valeur** : le contributeur vérifie lui-même son texte **avant** la relecture, ce qui
  réduit les allers-retours. C'est aussi une trace : il a déclaré avoir anonymisé.
- **Faisabilité** : ✅ en place (`.github/PULL_REQUEST_TEMPLATE.md` et
  `.github/ISSUE_TEMPLATE/proposer-un-incident.md`). Le modèle « Signaler un post-mortem »
  est déjà un formulaire YAML (*issue form*) aux champs obligatoires. Piste : convertir aussi
  « Proposer un incident » pour rendre la gravité, la durée et la case d'anonymisation
  obligatoires.

### 5. Étiquetage automatique

- **Description** : chaque pull request reçoit automatiquement des labels tirés de ses
  métadonnées, par exemple `gravite:critique` ou `techno:kubernetes`, ainsi qu'un label de
  type (`nouveau-post-mortem`, `correction`, `site`).
- **Valeur** : les relecteurs filtrent la file d'attente en un clic et se répartissent les
  PR selon leurs compétences (un expert Kubernetes prend les incidents Kubernetes).
- **Faisabilité** : ✅ en place. Le workflow `.github/workflows/etiquetage-pr.yml` pose les
  labels de type avec [`actions/labeler`](https://github.com/actions/labeler)
  (`.github/labeler.yml`), puis le script `.github/scripts/etiqueter-pr.py` lit le front matter
  et ajoute les labels de gravité et de technologie. Le workflow utilise
  `pull_request_target` pour pouvoir étiqueter les PR venant de forks : il ne récupère que la
  branche `main` et **ne lance jamais** le code de la PR. Difficulté rencontrée : GitHub bloque cet événement par défaut sur un dépôt
  public ; une politique Actions l'autorise pour ce seul fichier.

### 6. Pré-relecture assistée par IA

- **Description** : une IA relit la contribution avant l'humain et commente ce que les
  règles automatiques ne savent pas juger : ton blameless, anonymisation fine (un nom de
  produit interne, un collègue cité), cohérence entre la chronologie et la cause racine,
  qualité des leçons.
- **Valeur** : le relecteur humain reçoit une PR déjà débroussaillée et une liste de points à
  vérifier. C'est le principal gain de temps en cas d'afflux.
- **Faisabilité** : moyenne. ❌ L'automatisation n'est **pas implémentée** (voir
  [pourquoi](#pourquoi-certaines-options-ne-sont-pas-implémentées)). À la place, le skill
  [`moderer-post-mortem`](skills/moderer-post-mortem/SKILL.md) décrit la procédure pour qu'un
  modérateur la lance lui-même avec son assistant IA. Pour l'automatiser, un workflow pourrait
  appeler l'API d'un modèle de langage et publier son avis en commentaire. L'avis resterait
  **consultatif**, et la clé d'API serait stockée dans les secrets GitHub, jamais exposée aux
  PR venant de forks.

### 7. Score de qualité automatique

- **Description** : la CI calcule une note sur 100 à partir de critères objectifs :
  longueur de chaque section, nombre d'étapes horodatées dans la chronologie, présence de
  correctifs à chaud **et** à froid, nombre de leçons, tags renseignés. La note est publiée en
  commentaire avec le détail des points perdus.
- **Valeur** : les relecteurs traitent d'abord les contributions les plus abouties, et les
  contributeurs savent exactement quoi améliorer sans attendre de retour humain.
- **Faisabilité** : simple, mais ❌ **pas implémenté** (voir
  [pourquoi](#pourquoi-certaines-options-ne-sont-pas-implémentées)). Il suffirait d'étendre
  `verifier-postmortems.py` (sortie dans le résumé du job, ou commentaire via
  `actions/github-script`). Un label `score:élevé` ou `score:à-enrichir`
  peut s'ajouter à l'étiquetage de l'option 5. Le score **classe** les PR, il ne les bloque pas.

### 8. Filtrage anti-spam

- **Description** : limiter les abus quand le site devient visible : PR publicitaires,
  contenus générés en masse, comptes jetables.
- **Valeur** : protège le temps des relecteurs et les minutes de CI. Peu utile tant que la
  communauté est petite, indispensable en cas d'afflux.
- **Faisabilité** : ✅ en place, en trois couches détaillées dans
  [`docs/anti-spam.md`](docs/anti-spam.md) :
  - *Settings > Actions* : la CI des PR de **premiers contributeurs** attend une approbation
    manuelle (réglage actif) ;
  - le workflow `.github/workflows/contributions-inactives.yml`
    ([`actions/stale`](https://github.com/actions/stale)) avertit les PR et issues inactives
    depuis 30 jours, puis les ferme 7 jours plus tard ;
  - *Settings > Moderation* : procédure de limites d'interaction temporaires en cas d'attaque.

### 9. Signalement après publication

- **Description** : un lecteur peut signaler un post-mortem déjà publié (donnée sensible
  oubliée, propos accusateur, erreur technique) via un modèle d'issue « Signaler un
  post-mortem ».
- **Valeur** : la relecture n'est jamais parfaite. Ce filet de sécurité permet de corriger
  ou retirer un contenu rapidement, ce qui rassure les contributeurs et les entreprises.
- **Faisabilité** : ✅ en place. Le formulaire `.github/ISSUE_TEMPLATE/signaler-un-post-mortem.yml`
  pose le label `signalement`, et un lien « Signaler ce post-mortem » apparaît en bas de chaque
  page. Le retrait passe par une PR qui repasse le post-mortem en `draft: true` ou annule son
  ajout avec `git revert` : le site est republié automatiquement. Si un secret a fuité, il faut
  en plus le **révoquer**, car il reste dans l'historique Git. Procédure complète dans
  [`docs/signalement.md`](docs/signalement.md).

### 10. Détection des doublons

- **Description** : signaler une contribution dont le titre ou les tags ressemblent fortement
  à un post-mortem existant.
- **Valeur** : faible tant que le site compte peu de récits ; utile à grande échelle pour
  éviter dix variantes du même incident et orienter le contributeur vers un enrichissement.
- **Faisabilité** : simple. Un script compare le titre (similarité de texte, par exemple
  `difflib` en Python) et les tags (indice de Jaccard) avec les post-mortems déjà publiés, puis
  publie un **avertissement** avec les liens des récits proches. ❌ **Pas implémentée** (voir
  ci-dessous).

### Pourquoi certaines options ne sont pas implémentées

Nous avons d'abord mis en place tout ce qui **bloque un risque** (options 1 à 4) et ce qui
rend la modération praticable (5, 8 et 9). Les options restantes ont été écartées ou reportées
pour des raisons de sécurité, de coût ou d'utilité.

| Option | Raison principale | Ce qui la remplace aujourd'hui |
|---|---|---|
| **2. Extension** (domaines internes, noms de machine, noms propres) | **Faux positifs** : `.local` ou un nom propre apparaissent aussi dans des récits légitimes. Il faudrait un **avertissement** non bloquant, à calibrer sur de vrais textes ; reporté faute de temps. | La relecture humaine, guidée par la check-list d'anonymisation du skill de modération. |
| **6. Pré-relecture IA automatique** | **Sécurité** : un post-mortem piégé peut contenir des consignes cachées adressées à l'IA (*injection de consignes*). Un workflow qui appelle une API avec un jeton en écriture sur des PR de forks élargit la surface d'attaque. S'y ajoutent le **coût** de l'API et la gestion de sa clé. | Le skill [`moderer-post-mortem`](skills/moderer-post-mortem/SKILL.md), lancé **par le modérateur** : l'IA reste consultative et n'agit jamais seule sur GitHub. |
| **7. Score de qualité** | **Utilité limitée** : un score fondé sur des critères de forme (longueur, nombre d'étapes) récompense les textes longs plutôt que les bons récits. Reporté faute de temps. | La note sur 100 de la [grille de relecture](skills/moderer-post-mortem/grille-de-relecture.md), attribuée par un humain. |
| **10. Doublons** | **Aucune utilité** à notre échelle : le site compte quelques récits, un relecteur repère un doublon d'un coup d'œil. À réévaluer au-delà d'une cinquantaine de post-mortems. | La relecture humaine. |
| **GitOps commands** (`/approve`, `/publish`…) | **Doublon et risque** : GitHub offre déjà l'approbation et la fusion en un clic. Un robot qui fusionne sur simple commentaire devient un **chemin privilégié** vers la production, à protéger autant que la branche `main`. | Les revues et la fusion natives de GitHub, encadrées par la [protection de `main`](#3-protection-de-la-branche-main). |

## Skills

Pour déléguer une partie du travail à un assistant IA (Claude Code, Copilot, Cursor…),
OpsCafé fournit des **skills** dans le dossier [`skills/`](skills/). Un skill est un fichier
`SKILL.md` qui décrit une procédure pas à pas, accompagné des documents dont l'IA a besoin
pour l'appliquer. Il reprend les processus décrits plus haut : un skill pour la
**contribution**, un skill pour la **modération**.

| Skill | Pour qui | Ce qu'il fait | Documents joints |
|---|---|---|---|
| [`rediger-post-mortem`](skills/rediger-post-mortem/SKILL.md) | Contributeur | Recueille les faits, anonymise dès la collecte, rédige un brouillon conforme au modèle, vérifie en local puis prépare la pull request (ou l'issue « Proposer un incident ») | modèle de post-mortem, check-list d'anonymisation, exemple rempli |
| [`moderer-post-mortem`](skills/moderer-post-mortem/SKILL.md) | Modérateur | Relit une PR ou une issue, repère les points bloquants, note la contribution sur 100 et rédige la réponse à l'auteur | grille de relecture, modèles de réponse, deux exemples de modération commentés |

### Utiliser un skill

1. Cloner le dépôt (voir [Contribuer](#contribuer)).
2. Donner le `SKILL.md` à son assistant IA : la plupart des outils le chargent depuis un
   dossier de skills, sinon il suffit de lui demander de lire le fichier.
3. Lui décrire la tâche, par exemple *« aide-moi à raconter la panne de notre base de
   données »* ou *« relis la pull request n°42 »*.

### Garde-fous

- **L'humain reste responsable.** Le contributeur relit et remanie le texte généré ; le
  modérateur prend seul la décision d'approuver et de fusionner. L'avis de l'IA est
  **consultatif**.
- **Les règles du site s'appliquent à l'IA** : anonymisation, esprit blameless, aucune
  invention de faits.
- Les skills sont maintenus comme le reste du site : toute amélioration passe par une
  pull request, vérifiée par la CI.

## Sommaire

- **Concept** : [voir ci-dessus](#concept)
- **Maquette** : [captures et sources Stitch](#maquette)
- **Contribuer** : [parcours avec et sans Git, GitOps commands](#contribuer)
- **Génération locale** : [construire et prévisualiser le site](docs/generation-locale.md)
- **Modération** : [10 options par priorité décroissante](#modération-des-contributions),
  leur état et [pourquoi certaines ne sont pas implémentées](#pourquoi-certaines-options-ne-sont-pas-implémentées)
- **Skills** : [contribution et modération assistées par IA](#skills)

## Crédits

- Kilian C. ([Vador634](https://github.com/Vador634))
- Grégory S. ([salagreg](https://github.com/salagreg))
- Rawad Z. ([zrawad](https://github.com/zrawad))
