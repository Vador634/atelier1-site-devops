# Exemples de modération

Deux relectures complètes, menées avec la procédure de `SKILL.md`, pour montrer la grille et
les modèles de réponse en action :

1. un **bon post-mortem**, réellement publié sur OpsCafé : décision « accepté » ;
2. un **contre-exemple fictif**, écrit pour ce skill : points bloquants, alerte « donnée
   sensible » et décision « à corriger ».

---

## Exemple 1 : « Le certificat qui expirait un samedi »

Fichier : `content/postmortems/certificat-tls-expire.md`, proposé par la pull request #23.

### Relecture

- **CI** : verte (« Respect du modèle », « Absence de secrets », « Construction du site »).
- **Anonymisation fine** : rien à signaler. L'entreprise est « une PME de services en ligne »,
  les personnes sont désignées par leur rôle (« l'ingénieur d'astreinte »), les chiffres sont
  des ordres de grandeur.
- **Ton** : blameless. La cause est attribuée au processus (« décrite nulle part […] ni dans la
  procédure de migration »), jamais à une personne.
- **Sujet et vraisemblance** : vrai incident de production ; les heures sont cohérentes
  (07:42 → 09:52 = 2h10 ; 07:42 → 09:25 ≈ 1h45 d'indisponibilité).

### Fiche

| Critère | Note | Points perdus |
|---|---|---|
| Contexte | 10/10 | |
| Chronologie | 15/15 | |
| Impact | 10/10 | |
| Cause racine | 20/20 | |
| Correctifs | 15/15 | |
| Leçons apprises | 20/20 | |
| Cohérence et clarté | 8/10 | `duree_incident` compte depuis l'expiration, alors que le modèle la définit « de la détection à la résolution ». |
| **Total** | **98/100** | |

**Décision proposée :** accepté (aucun point bloquant, note ≥ 70).
**Labels proposés :** `gravite:majeure`, `techno:nginx`, `techno:lets-encrypt`.

### Commentaire

```markdown
Merci Kilian pour ce post-mortem ☕

Il est clair, bien anonymisé et ses leçons serviront à d'autres équipes.
**Note de relecture : 98/100.**

Points forts :
- la chronologie, qui montre bien les 33 minutes entre l'expiration et le premier
  signalement, sans aucune alerte ;
- la leçon « surveiller le résultat, pas le mécanisme », applicable bien au-delà des certificats.

Une petite suggestion, non bloquante : `duree_incident` compte à partir de l'expiration,
alors que le modèle la définit « de la détection à la résolution ». Garde ta valeur si tu
préfères compter depuis le début de l'impact, mais précise-le dans la section Impact.

Je le valide. Il sera publié automatiquement sur OpsCafé dès la fusion de la pull request.
```

---

## Exemple 2 : « Le DROP DATABASE du lundi matin » (contre-exemple fictif)

Ce post-mortem n'a jamais été proposé : il a été écrit pour montrer les erreurs les plus
fréquentes. Le client « Fictiva » est inventé. Dans la version « proposée », un mot de passe
apparaissait en clair : il est **masqué** ici, comme le skill doit toujours le faire.

### Le texte proposé

```markdown
---
title: "Le DROP DATABASE du lundi matin"
date: 2026-12-04T10:00:00+01:00
draft: false
auteur: "Alex P."
gravite: "mineure"
duree_incident: "3h"
technologies: ["mysql"]
tags: ["base de données", "erreur humaine"]
---

## Contexte

L'application de réservation du client Fictiva tourne sur un serveur MySQL unique,
db-fictiva-prod.interne.lan. Les scripts de maintenance sont lancés à la main par l'équipe.

## Chronologie

- 09:02 : Thomas, le stagiaire, lance un script de nettoyage sur ce qu'il croit être la
  base de recette.
- 09:10 : les utilisateurs signalent des erreurs.
- 09:30 : on comprend que la base de prod a été supprimée.
- 10:15 : début de la restauration depuis la sauvegarde de la nuit :
  `mysql -u root -p[MOT DE PASSE EN CLAIR, MASQUÉ DANS CET EXEMPLE] < backup.sql`
- 12:05 : service rétabli.

## Impact

L'application était indisponible pendant 3h. Les réservations de la matinée ont été perdues.

## Cause racine

Thomas s'est trompé de base car il ne vérifie pas ce qu'il fait.

## Correctifs

À chaud : restauration de la sauvegarde.

À froid : les stagiaires n'ont plus accès à la prod. Les bases de prod et de recette ont
maintenant des mots de passe différents.

## Leçons apprises

- Toujours vérifier sur quelle base on est connecté.
- Tester les sauvegardes : la restauration a pris presque 2h.
```

### Relecture

- **CI** : supposons-la verte. Le format est respecté, et un mot de passe passé en argument
  de commande n'est pas toujours reconnu par gitleaks. C'est exactement le cas où la relecture
  fine est indispensable.
- **Anonymisation fine** : trois problèmes, tous bloquants (**B2**).
  - Contexte, ligne 1 : nom du client.
  - Contexte, ligne 2 : nom de machine et domaine interne.
  - Chronologie, étape de 10:15 : **mot de passe root en clair** → secret, alerte prioritaire.
- **Ton** : accusateur (**B3**). Chronologie (09:02) et cause racine désignent une personne
  (« Thomas, le stagiaire », « il ne vérifie pas ce qu'il fait ») ; un correctif à froid est
  une sanction (« les stagiaires n'ont plus accès à la prod »).
- **Sujet et vraisemblance** : vrai incident de production, récit cohérent.

### Fiche

| Critère | Note | Points perdus |
|---|---|---|
| Contexte | 7/10 | On ne sait pas pourquoi la recette et la prod étaient aussi faciles à confondre (même serveur ? mêmes identifiants ?). |
| Chronologie | 11/15 | Rien n'explique les 45 minutes entre 09:30 et 10:15 ; la détection (09:10) vient des utilisateurs, aucune alerte n'est mentionnée. |
| Impact | 6/10 | Aucun ordre de grandeur des utilisateurs touchés ni des réservations perdues ; on ne sait pas si elles ont pu être récupérées. |
| Cause racine | 6/20 | « Il ne vérifie pas ce qu'il fait » est un jugement, pas une cause. La cause profonde est l'absence de garde-fous : identifiants communs, scripts lancés à la main, aucune confirmation avant une suppression. |
| Correctifs | 9/15 | Des correctifs à chaud et à froid, mais l'un est une sanction ; aucun ne rend l'erreur impossible (confirmation, accès séparés, scripts automatisés). |
| Leçons apprises | 10/20 | La première repose sur la vigilance individuelle, donc n'est pas généralisable ; la seconde, sur les sauvegardes, est bonne. |
| Cohérence et clarté | 3/10 | `gravite: mineure` alors que le service était totalement indisponible pendant 3h avec perte de données : c'est `critique`. Le tag « erreur humaine » contredit l'esprit blameless. |
| **Total** | **52/100** | |

**Décision proposée**, en suivant l'ordre de la grille :

1. secret détecté → publier **d'abord** le modèle « Donnée sensible détectée » ;
2. pas de B4 ni de B5, note ≥ 40 ;
3. B2 et B3 → **à corriger**.

**Labels proposés :** `gravite:critique` (à confirmer avec l'auteur), `techno:mysql`.

### Commentaire 1 : donnée sensible détectée

```markdown
Merci Alex pour ce post-mortem. ⚠️ **Avant toute chose : une donnée sensible apparaît dans le
fichier**, section **Chronologie**, étape de 10:15. Je ne la recopie pas ici pour ne pas
l'exposer davantage.

À faire tout de suite :
1. Il s'agit d'un mot de passe : considère-le comme compromis et **change-le immédiatement**
   sur le serveur concerné. Le supprimer du fichier ne suffit pas : il reste visible dans
   l'historique Git de la pull request.
2. Remplace-le par `<secret>` en suivant la check-list d'anonymisation.
3. Pousse la correction sur la même branche.

Un modérateur va aussi demander la suppression de l'historique de la branche. La relecture du
fond reprendra une fois la correction faite. Merci de ta vigilance !
```

### Commentaire 2 : à corriger

```markdown
Le sujet est intéressant, et la leçon sur les sauvegardes mérite d'être partagée ;
quelques ajustements sont nécessaires avant de pouvoir le publier.
**Note de relecture : 52/100.**

### À corriger avant publication
- **Contexte** : le nom du client et le nom de la machine permettent d'identifier
  l'entreprise. Proposition : « L'application de réservation d'un client tourne sur un
  serveur MySQL unique. »
- **Chronologie (09:02) et Cause racine** : OpsCafé est blameless, on ne désigne personne.
  Proposition : « 09:02 : un script de nettoyage est lancé sur la base de production, prise
  pour la base de recette. »
- **Correctifs** : retirer l'accès des stagiaires est une sanction, pas un correctif. Qu'est-ce
  qui empêcherait **n'importe qui** de refaire la même erreur ?

### Pour enrichir le récit
- **Cause racine** (14 pts) : pourquoi la recette et la prod étaient-elles si faciles à
  confondre ? Mêmes identifiants, même serveur, aucune confirmation avant un `DROP` ?
- **Leçons apprises** (10 pts) : « toujours vérifier » repose sur la vigilance ; quelle leçon
  une autre équipe pourrait-elle appliquer à ses propres outils ?
- **Gravité** : une indisponibilité totale de 3h avec perte de données correspond à
  `critique` dans notre grille. Qu'en penses-tu ?
- **Impact** : peux-tu donner un ordre de grandeur des réservations perdues ?

Pousse simplement de nouveaux commits sur la même branche : la vérification automatique se
relancera et je relirai la pull request. N'hésite pas à répondre ici si un point n'est pas clair.
```

---

## Ce que ces tests ont permis d'améliorer

Le premier test a fait évoluer la grille :

- la gravité `critique` exige désormais un impact **important** ou une indisponibilité
  **prolongée**, pour ne pas classer « critique » toute panne qui a un coût ;
- un **ordre d'application** des règles de décision a été ajouté, pour le cas où un point
  bloquant et une note faible se cumulent.

Il a aussi mis en évidence une ambiguïté du modèle de post-mortem : `duree_incident` est définie
« de la détection à la résolution », mais certains auteurs comptent depuis le début de l'impact.
