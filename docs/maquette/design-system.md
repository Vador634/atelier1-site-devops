---
name: "OpsCafé"
description: "Système de design sombre et chaleureux pour OpsCafé, mêlant l'atmosphère d'un café de quartier à la lisibilité d'une console d'exploitation SRE."
---

## Overview

OpsCafé est un site communautaire francophone dédié au partage de post-mortems d'incidents de production (« Les incidents de prod se racontent autour d'un café »). L'interface s'adresse aux SRE, ingénieurs ops et développeurs sur desktop.

Le style marie un **minimalisme éditorial sombre** à une **console d'ops chaleureuse** : des surfaces brun espresso profondes, une typographie crème très lisible, des accents ambre pour les actions principales, et une hiérarchie stricte sans fioritures ni effets néon. Le rouge est strictement réservé aux badges de gravité critique (SEV1).

## Colors

La palette repose exclusivement sur un mode sombre chaleureux aux tons café torréfié et crème, avec un accent ambre caramel.

- **Primary & Accent :** L'ambre (`primary` `#FFB77D` et `primary-container` `#E08E45`) guide le regard vers les appels à l'action et les éléments interactifs clés.
- **Surfaces :** Le fond `surface` (`#19120D`) évoque un espresso sombre (jamais `#000000`), complété par `surface-container-low` (`#221A15`), `surface-container` (`#261E19`) et `surface-container-high` (`#312823`) pour structurer les cartes, encadrés et blocs de code.
- **Textes :** Le crème doux `on-surface` (`#EFDFD7`) et `on-surface-variant` (`#D9C2B3`) assurent une lecture confortable sur de longs récits techniques.
- **Sémantique & Gravité :** `error-container` (`#93000A`) / `on-error-container` (`#FFDAD6`) est strictement réservé au badge SEV1. `warning-container` / `on-warning-container` porte les badges SEV2 et les avertissements ambrés, tandis que `secondary-container` / `on-secondary-container` porte SEV3 et les tags technologiques neutres. `success-container` / `on-success-container` signale les vérifications réussies et les résolutions d'incidents.

```yaml
colors:
  primary: "#FFB77D"
  on-primary: "#4D2600"
  primary-container: "#E08E45"
  on-primary-container: "#2F1500"
  secondary: "#E8BF95"
  on-secondary: "#442B0D"
  secondary-container: "#3B2E23"
  on-secondary-container: "#E8BF95"
  tertiary: "#64D5EE"
  on-tertiary: "#00363F"
  error: "#FFB4AB"
  on-error: "#690005"
  error-container: "#93000A"
  on-error-container: "#FFDAD6"
  warning: "#FFB77D"
  on-warning: "#4D2600"
  warning-container: "#5E3200"
  on-warning-container: "#FFDCC3"
  success: "#9CD6A7"
  on-success: "#003919"
  success-container: "#1E462A"
  on-success-container: "#C8F5D0"
  background: "#19120D"
  on-background: "#EFDFD7"
  surface: "#19120D"
  surface-dim: "#140D08"
  surface-bright: "#413732"
  surface-container-lowest: "#140D08"
  surface-container-low: "#221A15"
  surface-container: "#261E19"
  surface-container-high: "#312823"
  surface-container-highest: "#3C332D"
  on-surface: "#EFDFD7"
  surface-variant: "#534438"
  on-surface-variant: "#D9C2B3"
  outline: "#A18D7F"
  outline-variant: "#4F453F"
  inverse-surface: "#EFDFD7"
  inverse-on-surface: "#382F29"
```

## Typography

La typographie associe **Red Hat Text** pour les titres (géométrique, franche et chaleureuse), **Radio Canada Big** pour le corps de texte (excellente lisibilité sur de longs récits techniques en français) et **Red Hat Mono** pour les commandes, horodatages de chronologie et identifiants d'incidents.

```yaml
typography:
  display-lg:
    fontFamily: "Red Hat Text"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 52px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Red Hat Text"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Red Hat Text"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Red Hat Text"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: 0px
  headline-sm:
    fontFamily: "Red Hat Text"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Radio Canada Big"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: "Radio Canada Big"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Radio Canada Big"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Red Hat Text"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Red Hat Text"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.3px
  mono-md:
    fontFamily: "Red Hat Mono"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Red Hat Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
```

## Layout & Spacing

La mise en page desktop s'appuie sur une grille centrée de largeur maximale `1200px` avec des marges latérales de `32px` et une échelle d'espacement stricte basée sur un pas de `8px` (`4px` pour les micro-ajustements).

- **Accueil :** Grille de 3 colonnes pour les cartes de post-mortems, barre de filtres horizontale compacte au-dessus.
- **Post-mortem :** Grille asymétrique à 2 colonnes (colonne de lecture `max-w-prose` à gauche/centre + encadré de métadonnées fixe de `320px` à droite).
- **Contribuer :** Frise horizontale en 5 étapes égales au-dessus d'une grille à 2 colonnes (Règles d'or + bloc de commande et actions).

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 32px
```

## Elevation & Depth

La profondeur est rendue par **superposition tonale** et **bordures discrètes** (`outline-variant` à faible contraste), sans ombres portées lourdes ni flou d'arrière-plan (`backdrop-blur` proscrit). Les cartes reposent sur `surface-container` au-dessus de `surface`, et les blocs de code ou encadrés de référence descendent sur `surface-container-lowest` pour rappeler un terminal intégré.

## Shapes

Les rayons d'angles restent sobres et précis, à mi-chemin entre un carnet éditorial et une console technique : `6px` (`DEFAULT`) pour les boutons et champs, `12px` (`md`) pour les cartes et encadrés, et `9999px` (`full`) pour les pilules de filtres et badges.

```yaml
rounded:
  sm: 4px
  DEFAULT: 6px
  md: 12px
  lg: 16px
  full: 9999px
```

## Motion & Micro-interaction

Les transitions sont sèches, rapides et silencieuses : `120ms` sur le survol des liens, filtres et cartes (changement de couleur de fond ou de bordure uniquement, jamais de décalage de mise en page). Aucune animation en boucle ni point clignotant décoratif.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 200ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

Tout le texte de l'interface est en **français**, sobre, technique et bienveillant.

- **Ton :** Direct, pragmatique et *blameless* (on parle de systèmes, de délais et de leçons apprises, jamais de coupables).
- **Casse :** Casse de phrase normale (*sentence case*) sur les titres, boutons et onglets (« Lire les post-mortems », « Raconter mon incident »).
- **Données et formats :** Durées écrites `3 h 20` ou `45 min`, heures en format `HH:MM UTC` avec `tabular-nums`, dates en français (`14 novembre 2026`).
