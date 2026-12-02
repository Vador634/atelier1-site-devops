---
title: "Le certificat qui expirait un samedi"
date: 2026-12-02T15:00:00+01:00
draft: false
auteur: "Kilian C."
gravite: "majeure"
duree_incident: "2h10"
technologies: ["nginx", "lets-encrypt", "certbot", "cron", "prometheus"]
tags: ["tls", "certificats", "renouvellement", "supervision"]
---

## Contexte

Une PME de services en ligne héberge son application web derrière un reverse proxy nginx,
sur une machine virtuelle unique. Le certificat TLS du domaine public est délivré par
Let's Encrypt et renouvelé automatiquement par certbot, lancé chaque nuit par une tâche cron.

Trois mois plus tôt, la machine virtuelle avait été recréée à partir d'une image plus récente,
lors d'une migration chez un nouvel hébergeur. Le site fonctionnait normalement depuis.

## Chronologie

Le samedi de l'incident (heures locales) :

- **07:42** : le certificat arrive à expiration. Aucune alerte ne se déclenche.
- **08:15** : premiers messages de clients sur le support : le navigateur affiche
  « Votre connexion n'est pas privée ».
- **08:40** : l'ingénieur d'astreinte voit les messages et reproduit l'erreur.
  La sonde de disponibilité reste au vert : elle vérifie seulement que le port 443 répond.
- **08:55** : la date d'expiration du certificat est identifiée comme la cause du problème.
- **09:05** : la tâche cron de renouvellement est introuvable sur la machine.
- **09:20** : renouvellement manuel avec certbot, puis rechargement de nginx.
- **09:25** : le site est de nouveau accessible en HTTPS sans erreur.
- **09:52** : fin de la surveillance renforcée, l'incident est clos.

## Impact

- Site public inaccessible pour la grande majorité des visiteurs pendant environ **1h45**
  (les navigateurs bloquent la page) ; l'incident complet, jusqu'à sa clôture, a duré 2h10.
- Une trentaine de messages au support, et des commandes du samedi matin perdues.
- Les appels de l'application mobile vers l'API ont échoué sur la même période.
- Aucune donnée n'a été exposée ni perdue.

## Cause racine

La tâche cron qui lançait le renouvellement n'existait plus depuis la migration.
Elle avait été ajoutée à la main sur l'ancienne machine et n'était décrite nulle part :
ni dans la configuration versionnée, ni dans la procédure de migration.

Le problème est resté invisible pendant trois mois, car un certificat Let's Encrypt est
valable 90 jours : il a simplement expiré à la fin de sa durée de vie.

Deux facteurs ont aggravé l'incident :

- aucune supervision ne surveillait la date d'expiration du certificat ;
- la sonde de disponibilité ne validait pas la chaîne TLS, elle est donc restée au vert
  pendant toute la panne.

## Correctifs

**À chaud :**

- renouvellement manuel du certificat et rechargement de nginx ;
- recréation de la tâche de renouvellement.

**À froid :**

- le renouvellement passe par un timer systemd décrit dans la configuration versionnée
  de la machine : il est recréé automatiquement à chaque reconstruction ;
- une alerte Prometheus se déclenche quand un certificat expire dans moins de 21 jours,
  puis une alerte critique à moins de 7 jours ;
- la sonde de disponibilité vérifie désormais une vraie connexion HTTPS, chaîne de
  certificats comprise ;
- la procédure de migration contient une étape « tâches planifiées » à vérifier avant
  de couper l'ancienne machine.

## Leçons apprises

- **Une configuration faite à la main finit par être perdue.** Tout ce qui fait tourner
  la production doit être versionné, même une simple ligne de cron.
- **L'automatisation a besoin d'être surveillée.** Un renouvellement automatique qui ne
  tourne plus ne prévient personne : il faut surveiller le résultat (la date d'expiration),
  pas seulement l'existence du mécanisme.
- **Une sonde trop simple rassure à tort.** « Le port répond » ne veut pas dire « le
  service fonctionne pour les utilisateurs ».
- **Une migration est un bon moment pour faire l'inventaire** de tout ce qui tourne sur
  l'ancienne machine, y compris ce qui n'est écrit nulle part.
