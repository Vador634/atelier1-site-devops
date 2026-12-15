# Signaler et retirer un post-mortem publié

La relecture n'est jamais parfaite. Ce document décrit comment un lecteur signale un problème
sur un post-mortem déjà publié, et comment l'équipe le traite.

## Signaler (lecteur)

1. Ouvrir le post-mortem sur le site et cliquer sur **Signaler ce post-mortem**, en bas de la page.
2. Remplir le formulaire : le motif, le détail et la confirmation. L'adresse de la page est déjà renseignée.
3. **Ne pas recopier la donnée sensible** dans l'issue, qui est publique : indiquer seulement où elle se trouve.

L'issue reçoit le label `signalement`. Si le label n'existe pas encore dans le dépôt, il faut le créer une fois
(*Issues > Labels > New label*).

## Traiter un signalement (équipe)

| Motif | Action |
|---|---|
| Donnée sensible visible | Retrait immédiat (voir ci-dessous), puis correction du texte |
| Propos accusateur | Retrait ou reformulation blameless, avec l'accord de l'auteur |
| Erreur technique | Correction par pull request |
| Autre | Discussion dans l'issue |

## Retirer rapidement un post-mortem

Trois solutions, de la plus rapide à la plus définitive :

1. **Masquer** : passer `draft: true` dans le front matter du post-mortem, par pull request. Au merge sur
   `main`, le site est reconstruit sans cette page.
2. **Annuler** l'ajout : `git revert <commit-du-merge>` puis pull request. Le contenu disparait du site.
3. **Supprimer** le fichier de `content/postmortems/` par pull request.

Le site est republié automatiquement après le merge. La pull request suit le circuit habituel
(vérifications, approbation).

## Si un secret a fuité

Retirer la page ne suffit pas : la donnée reste dans l'historique Git, dans les caches des moteurs de
recherche et dans les forks.

- **Révoquer ou changer le secret** (mot de passe, token, clé) immédiatement, auprès de son propriétaire.
- Prévenir l'auteur du post-mortem.
- Pour une IP ou un nom de client, juger de l'impact avec l'auteur ; la réécriture de l'historique n'est
  envisagée qu'en dernier recours, et seulement par le propriétaire du dépôt.
