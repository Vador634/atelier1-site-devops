# Filtrage anti-spam

OpsCafé accepte des contributions de n'importe quel compte GitHub. Quand le site deviendra visible,
il faudra se protéger des PR publicitaires, des contenus générés en masse et des comptes jetables.
La protection repose sur trois couches, de la plus préventive à la plus réactive.

## 1. Approbation des premiers contributeurs (réglage GitHub)

Par défaut, la CI d'une PR venant d'un compte inconnu peut consommer des minutes d'Actions. Le réglage
suivant demande une approbation manuelle avant de lancer les workflows de ces PR :

*Settings > Actions > General > Fork pull request workflows from outside collaborators*, puis
**Require approval for first-time contributors** (ou **Require approval for all outside collaborators**).

Ce réglage est réservé aux administrateurs du dépôt. Il est actif sur **Require approval for first-time
contributors** (vérifié le 16/12/2026).

## 2. Fermeture des contributions inactives (workflow)

Le workflow `.github/workflows/contributions-inactives.yml` utilise l'action
[`actions/stale`](https://github.com/actions/stale), chaque nuit :

- après **30 jours** sans activité, une PR ou une issue reçoit le label `inactive` et un message d'avertissement ;
- sans nouvelle activité pendant **7 jours**, elle est fermée (et peut être rouverte) ;
- les issues rattachées à un jalon, les PR en brouillon et les `signalement` sont ignorés.

Le workflow peut aussi être lancé à la main (*Actions > Contributions inactives > Run workflow*).

## 3. Limites d'interaction (procédure en cas d'attaque)

Si le dépôt reçoit soudain beaucoup de PR ou de commentaires indésirables :

1. Ouvrir *Settings > Moderation options > Interaction limits*.
2. Limiter les interactions aux utilisateurs existants, ou aux contributeurs, pour une durée de 24 heures à 6 mois.
3. Fermer les PR indésirables, bloquer les comptes en cause, puis lever la limite une fois l'attaque terminée.

La limite expire toute seule à la fin de la durée choisie. Ce réglage est réservé aux administrateurs.

## Ce qui ne change pas

Même sans spam, aucune contribution n'arrive sur `main` sans vérifications réussies et sans approbation
d'un relecteur (voir la protection de la branche `main`).
