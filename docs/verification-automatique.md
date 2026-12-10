# Vérification automatique des pull requests

Première ligne de modération d'OpsCafé : chaque pull request qui ajoute ou modifie un
post-mortem est vérifiée automatiquement par GitHub Actions, **avant** la relecture humaine.
Une PR non conforme apparaît en rouge, avec un message qui indique quoi corriger et où.

Workflow : [`.github/workflows/verification-postmortems.yml`](../.github/workflows/verification-postmortems.yml)

## Quand se lance-t-elle ?

Sur **chaque** pull request vers `main`, quels que soient les fichiers modifiés. Les trois jobs
sont des vérifications **obligatoires** de la protection de `main` (voir l'option 3 de la
section Modération du README) : s'ils ne se lançaient que sur certains chemins, une PR qui ne
touche que le README attendrait indéfiniment des vérifications qui n'arrivent jamais.

## Ce qui est vérifié

La vérification tourne en trois jobs parallèles (modèle et données sensibles, secrets, construction).
Tous doivent passer au vert pour que la PR puisse être relue.

| Contrôle | Outil | Ce qui fait échouer la PR |
|---|---|---|
| **Respect du modèle** | script [`verifier-postmortems.py`](../.github/scripts/verifier-postmortems.py) | métadonnée obligatoire manquante (`title`, `date`, `draft`, `auteur`, `gravite`, `duree_incident`, `technologies`, `tags`) ; `gravite` autre que `mineure`, `majeure` ou `critique` ; `auteur` qui n'est pas au format « Prénom I. » ; section manquante ou dans le désordre (Contexte, Chronologie, Impact, Cause racine, Correctifs, Leçons apprises) |
| **Données sensibles** | même script | adresse IPv4 visible (sauf `127.0.0.1` et `0.0.0.0`) ; adresse e-mail visible (sauf `@example.com`, `.org`, `.net`) |
| **Absence de secrets** | [gitleaks](https://github.com/gitleaks/gitleaks) | token, clé d'API, mot de passe ou clé privée reconnus |
| **Construction du site** | Hugo (`hugo build --minify`) | le site ne se construit plus avec le nouveau contenu |

Un post-mortem encore en `draft: true` ne bloque pas la PR, mais un avertissement signale
qu'il ne sera pas publié.

Les commentaires HTML de l'archetype (`<!-- ... -->`) sont ignorés : les exemples qu'ils
contiennent ne déclenchent pas d'erreur.

## Lancer la vérification en local

Avant d'ouvrir sa PR, un contributeur peut lancer le contrôle du modèle sur son poste
(Python 3, sans dépendance) :

```bash
python .github/scripts/verifier-postmortems.py content/postmortems
```

## Limites

- Les contrôles repèrent les fuites **visibles** (IP, e-mails, secrets au format connu), pas
  un nom de client ou une donnée interne écrite en clair : la relecture humaine reste nécessaire.
- Une IP d'exemple doit être écrite sous forme générique (`10.x.x.x`) pour ne pas être signalée.
