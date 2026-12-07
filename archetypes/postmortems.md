---
title: "{{ replace .Name "-" " " | humanize }}"
date: {{ .Date }}
draft: true
auteur: "Prénom I."
gravite: "mineure"
duree_incident: "2h"
technologies: []
tags: []
---

<!--
RAPPEL D'ANONYMISATION (obligatoire) :
aucun nom de client, aucune adresse IP, aucun secret (mot de passe, token, clé)
ni donnée interne. Remplace-les par des termes génériques (« le client A »,
« 10.x.x.x », « <secret> »).
Blameless : décris les faits et les causes, jamais des responsables.

CHAMPS DU FRONT MATTER :
- auteur : prénom + initiale du nom (ex. « Rawad Z. »)
- gravite : mineure, majeure ou critique
- duree_incident : de la détection de l'incident à sa résolution complète, service rétabli (ex. 30min, 45min, 3h)
- technologies : liste des outils concernés (ex. ["kubernetes", "postgresql"])
- tags : mots-clés libres
- draft : passe à false quand le post-mortem est prêt à être publié
-->

## Contexte

<!-- L'environnement et ce qui était en cours au moment de l'incident. -->

## Chronologie

<!-- Le déroulé, de la détection à la résolution, avec les heures.
- 09:12 : alerte reçue
- 09:20 : ... -->

## Impact

<!-- Services et utilisateurs touchés, durée, conséquences. -->

## Cause racine

<!-- Ce qui a réellement provoqué l'incident. -->

## Correctifs

<!-- À chaud (pour rétablir le service), puis à froid (pour que cela ne se reproduise pas). -->

## Leçons apprises

<!-- Ce que l'équipe retient et change. -->