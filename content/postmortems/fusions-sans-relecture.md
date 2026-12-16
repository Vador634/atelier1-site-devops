---
title: "La relecture obligatoire que personne n'obligeait"
date: 2026-12-14T11:00:00+01:00
draft: false
auteur: "Grégory S."
gravite: "mineure"
duree_incident: "8 jours"
technologies: ["github", "github-actions", "git"]
tags: ["sécurité", "revue de code", "protection de branche", "chaîne d'approvisionnement", "quasi-incident"]
---

> Quasi-incident : aucun contenu dangereux n'a été publié. Les chiffres et les heures
> proviennent de l'historique public des pull requests du dépôt.

## Contexte

Une équipe de trois personnes construit un site communautaire statique, généré par Hugo et
hébergé sur GitHub Pages. Tout passe par des pull requests : les contributions (des
post-mortems), la documentation, mais aussi les workflows GitHub Actions qui vérifient les
contributions et déploient le site. Chaque fusion sur `main` est **déployée en production
automatiquement**, en quelques minutes.

La documentation du projet promet qu'aucune contribution n'est publiée sans avoir été relue
et approuvée par un autre membre. Un fichier `CODEOWNERS` désigne un relecteur pour tout le
dépôt. Mais la branche `main` n'a **aucune règle de protection** : tout membre qui a les droits
d'écriture peut fusionner une pull request, y compris la sienne, sans approbation et même si la
vérification automatique est rouge.

## Chronologie

Heures de Paris.

- **01/12** : les premières pull requests sont fusionnées sans approbation, au rythme de la
  mise en place du projet.
- **02/12, après-midi** : **détection**. Un membre remarque que deux de ses pull requests
  ont été fusionnées sans relecture. L'équipe adopte une **règle orale** pendant la séance :
  « on approuve toujours avant de fusionner ».
- **02/12, 15:48** : première pull request fusionnée **avec** une approbation.
- **02/12, 16:42** : un correctif urgent est fusionné par son auteur sans approbation. La règle
  orale cède dès qu'on est pressé.
- **07/12, 18:17** : une modification du **workflow de vérification** (le contrôle de sécurité
  lui-même) est fusionnée par son auteur sans approbation.
- **10/12, 15:41** : la protection de `main`, classée en priorité haute (et notée
  « partielle ») dans les options de modération du projet, fait l'objet d'une tâche dédiée.
- **10/12, 18:24** : fusion de la configuration, puis activation d'un *ruleset* sur `main`.
  **Résolution** : une fusion sans approbation ou avec une vérification rouge est désormais
  refusée par GitHub.
- **14/12, 10:12** : une pull request est fusionnée sans approbation grâce au **contournement
  réservé aux administrateurs**, que le *ruleset* autorise.

## Impact

Aucun service n'a été interrompu et aucune donnée sensible n'a été publiée : les contenus
fusionnés sans relecture ont été relus après coup et étaient conformes.

L'exposition, elle, était réelle. Avant la protection de `main` :

- **16 pull requests sur 22** ont été fusionnées sans approbation, dont **11 par leur propre
  auteur** ;
- **5** d'entre elles modifiaient les **workflows GitHub Actions** de vérification ou de
  déploiement, et une autre le fichier `CODEOWNERS` ;
- **1** était un post-mortem, publié sans le contrôle d'anonymisation exigé des contributeurs
  extérieurs.

Pendant ces 8 jours, une seule personne pouvait donc affaiblir la vérification des
contributions puis publier sur le site, sans qu'aucun autre regard ne soit nécessaire.

## Cause racine

Le contrôle des « quatre yeux » existait **dans la documentation et dans les intentions**,
mais **aucun mécanisme technique ne l'imposait** : pas de règle de protection sur `main`, pas
de vérification obligatoire. Un `CODEOWNERS` désigne des relecteurs, mais il ne bloque rien
tant qu'une protection de branche n'exige pas leur approbation.

Facteurs aggravants :

- le **déploiement continu** : chaque fusion arrive en production sans étape intermédiaire ;
- les **workflows de CI** vivent dans le même dépôt et suivent le même circuit que le contenu :
  qui peut fusionner peut aussi modifier les contrôles ;
- le **rythme du projet** (beaucoup de pull requests en peu de temps) et le fait qu'un seul
  relecteur soit désigné, ce qui crée un goulot d'étranglement et pousse à fusionner soi-même ;
- une **règle orale** prise en remplacement d'un contrôle technique, qui n'a pas tenu sous la
  pression.

## Correctifs

À chaud :

- règle orale « on approuve toujours avant de fusionner », adoptée dès la détection ;
- relecture après coup des contenus déjà publiés sans approbation.

À froid :

- *ruleset* sur `main` : pull request obligatoire avec **1 approbation**, les **3 jobs** de
  vérification requis, approbations annulées après un nouveau push, force-push et suppression
  de la branche interdits ;
- vérification lancée sur **toutes** les pull requests, pour que les jobs requis ne bloquent
  pas les modifications qui ne touchent pas le contenu ;
- les **trois membres** déclarés dans `CODEOWNERS`, pour que chacun puisse relire les autres.

Action restante : le contournement par un administrateur est toujours possible et a déjà été
utilisé. Il reste à le limiter aux urgences et à justifier chaque usage dans la pull request.

## Leçons apprises

- **Un contrôle qui n'est pas imposé techniquement n'existe pas.** Une règle écrite ou orale
  cède dès qu'on est pressé ; une protection de branche, non. Activer la protection dès le
  premier commit coûte quelques minutes, la poser après coup coûte un audit.
- **La CI fait partie de la surface d'attaque.** Les fichiers de `.github/` méritent au moins
  la même relecture que le code ou le contenu : qui peut les modifier seul peut désactiver
  tous les autres contrôles.
- **Chaque contournement érode la règle.** Un accès administrateur qui passe outre la
  protection doit rester exceptionnel, tracé et justifié, sinon la règle redevient optionnelle.
- **Un relecteur unique devient un goulot d'étranglement**, et un goulot pousse à contourner.
  Répartir la relecture rend la règle plus facile à respecter.
