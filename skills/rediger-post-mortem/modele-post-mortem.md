# Modèle de post-mortem OpsCafé

Ce modèle reprend l'archetype `archetypes/postmortems.md`. Pour créer un fichier prêt à remplir :

```
hugo new postmortems/mon-incident.md
```

Le fichier est créé dans `content/postmortems/`, avec un nom en kebab-case.

## Front matter

Toutes les métadonnées sont obligatoires :

```yaml
---
title: "Titre court et factuel de l'incident"
date: 2026-01-01T10:00:00+01:00
draft: false
auteur: "Prénom I."
gravite: "mineure"
duree_incident: "2h"
technologies: ["outil1", "outil2"]
tags: ["mot-cle1", "mot-cle2"]
---
```

| Champ | Règle |
|---|---|
| `title` | Court, factuel, sans nom de client |
| `date` | Date de rédaction |
| `draft` | `false` quand le post-mortem est prêt à être publié |
| `auteur` | Prénom + initiale du nom, par exemple « Rawad Z. » (la valeur « Prénom I. » est refusée) |
| `gravite` | `mineure`, `majeure` ou `critique` |
| `duree_incident` | De la détection de l'incident à sa résolution complète, service rétabli, par exemple `30min`, `45min` ou `3h` |
| `technologies` | Liste des outils concernés |
| `tags` | Mots-clés libres |

## Sections obligatoires, dans cet ordre

```markdown
## Contexte

## Chronologie

## Impact

## Cause racine

## Correctifs

## Leçons apprises
```

| Section | Contenu attendu |
|---|---|
| Contexte | L'environnement et ce qui était en cours au moment de l'incident |
| Chronologie | Le déroulé de la détection à la résolution, avec les heures (`- 09:12 : alerte reçue`) |
| Impact | Services et utilisateurs touchés, durée, conséquences |
| Cause racine | Ce qui a réellement provoqué l'incident, pas seulement le symptôme |
| Correctifs | Les actions « à chaud » (rétablir le service), puis « à froid » (éviter la récidive) |
| Leçons apprises | Ce que l'équipe retient et change |

## Règles de rédaction

- Anonymisation obligatoire : voir `checklist-anonymisation.md`.
- Esprit blameless : des causes, pas des coupables.
- Écris en français, au passé, avec des faits vérifiables.
- Garde le texte concis : environ une page.
