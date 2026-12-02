# Exemple de post-mortem rempli

Cet exemple est une copie du post-mortem publié dans `content/postmortems/panne-disque-serveur-logs.md`. Il est conforme au modèle et passe la vérification automatique. Il sert de référence de ton et de niveau de détail.

## Ce qu'il illustre

- Un titre factuel, sans nom de client.
- Une chaîne de causes : changement de verbosité, rétention non bornée, seuil d'alerte trop tardif.
- Une chronologie avec des heures, du premier signal à la résolution.
- Un impact chiffré (3 heures, environ 20 minutes de données perdues), sans surenchère.
- Des correctifs séparés en « à chaud » et « à froid ».
- Un ton blameless : on parle de seuils, de processus et d'outils, jamais de personnes.

## Le post-mortem

````markdown
---
title: "Saturation disque sur le serveur de logs"
date: 2026-12-02T15:50:00+01:00
draft: false
auteur: "Rawad Z."
gravite: "majeure"
duree_incident: "3h"
technologies: ["elasticsearch", "logrotate", "linux", "grafana"]
tags: ["disque", "logs", "supervision", "retention"]
---

## Contexte

Le serveur de logs centralise les journaux d'une trentaine de services applicatifs d'une PME. Il repose sur une stack Elasticsearch avec un seul volume de 500 Go, supervisé par Grafana. Quelques jours plus tôt, une nouvelle application avait été déployée en mode `debug` pour une phase de recette, sans que la volumétrie attendue soit réévaluée.

## Chronologie

- 08:40 : le volume dépasse 90 % d'occupation, sans alerte car le seuil configuré est à 95 %.
- 09:05 : Elasticsearch passe les index en lecture seule (seuil « flood stage » atteint).
- 09:12 : les équipes applicatives signalent que les journaux n'arrivent plus dans l'outil de recherche.
- 09:20 : l'astreinte confirme la saturation du disque et identifie l'application en mode `debug` comme source principale.
- 09:45 : passage de l'application en niveau `info` et suppression des plus anciens index de recette.
- 10:30 : de l'espace est libéré, le blocage en lecture seule est levé manuellement.
- 11:50 : l'ingestion est rétablie et les journaux manquants sont rejoués depuis les tampons des agents.

## Impact

La recherche de journaux et les tableaux de bord ont été indisponibles ou incomplets pendant environ 3 heures. Aucun service applicatif n'a été interrompu. Une partie des journaux de la matinée a été rejouée, mais environ 20 minutes de données n'ont pas pu être récupérées.

## Cause racine

La rétention des index n'était pas bornée par la taille du volume : elle était fixée à 30 jours pour tous les services. Le passage d'une application en mode `debug` a multiplié par cinq le volume quotidien. Le seuil d'alerte à 95 % laissait trop peu de temps pour réagir avant le blocage automatique à environ 95 % d'occupation.

## Correctifs

À chaud :

- Repasser l'application en niveau `info`.
- Supprimer les index les plus anciens et lever le blocage en lecture seule.
- Rejouer les journaux depuis les tampons des agents.

À froid :

- Ajouter des alertes à 75 % et 85 % d'occupation du volume, avec une alerte de prévision de saturation sous 48 h.
- Définir une rétention par service, avec une durée plus courte pour les journaux de recette.
- Ajouter un contrôle du niveau de journalisation dans la check-list de mise en production.

## Leçons apprises

- Un seuil d'alerte doit laisser du temps pour agir, pas seulement signaler que c'est déjà trop tard.
- Un changement de verbosité est un changement de capacité : il doit être annoncé et mesuré.
- Les tampons des agents ont limité la perte de données : à conserver et à documenter.
````
