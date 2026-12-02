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

Chaque post-mortem suit le même modèle :

1. **Contexte** : l'environnement et ce qui était en cours ;
2. **Chronologie** : le déroulé de l'incident, de la détection à la résolution ;
3. **Cause racine** : ce qui a réellement provoqué l'incident ;
4. **Correctifs** : ce qui a été fait, à chaud puis à froid ;
5. **Leçons** : ce que l'équipe retient et change.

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

## Sommaire

- **Concept** : [voir ci-dessus](#concept)
- **Maquette** : *à venir*
- **Contribuer** : *à venir*
- **Modération** : *à venir*
- **Skills** : *à venir*

## Crédits

- Kilian C. ([Vador634](https://github.com/Vador634))
- Grégory S. ([salagreg](https://github.com/salagreg))
- Rawad Z. ([zrawad](https://github.com/zrawad))
