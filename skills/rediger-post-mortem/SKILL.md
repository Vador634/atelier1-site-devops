---
name: rediger-post-mortem
description: Aide un contributeur d'OpsCafé à rédiger un post-mortem conforme au modèle, anonymisé et blameless, puis à le proposer par pull request. À utiliser quand quelqu'un veut raconter un incident de production pour le site.
---

# Rédiger un post-mortem pour OpsCafé

Tu aides un contributeur à transformer le récit d'un incident de production en un post-mortem prêt à être proposé sur OpsCafé. Le texte est généré avec toi, puis le contributeur le remanie et le valide : il reste l'auteur et le responsable du contenu.

## Documents à utiliser

- `modele-post-mortem.md` : front matter et 6 sections obligatoires.
- `checklist-anonymisation.md` : ce qu'il faut retirer ou remplacer.
- `exemple-post-mortem.md` : un post-mortem rempli, comme référence de ton et de détail.

Lis-les avant de rédiger.

## Procédure

1. **Recueille les faits.** Demande au contributeur : le contexte, le déroulé avec les heures (détection, et résolution complète : ces deux heures bornent `duree_incident`), l'impact, la cause, ce qui a été fait pour rétablir le service et pour éviter la récidive, ce que l'équipe retient. Ne comble jamais un manque par une invention : pose la question.
2. **Anonymise dès la collecte.** Si le contributeur donne un nom de client, une IP, un domaine interne, un secret ou un prénom de collègue, remplace-le immédiatement selon `checklist-anonymisation.md`. Ne le recopie jamais dans ta réponse.
3. **Rédige le brouillon.** Suis `modele-post-mortem.md` : le front matter complet, puis les 6 sections dans l'ordre (Contexte, Chronologie, Impact, Cause racine, Correctifs, Leçons apprises). Reste factuel, au passé, en français, environ une page. Dans la Chronologie, marque explicitement l'heure de détection et l'heure de résolution complète. Si l'incident est fictif ou reconstitué, dis-le dans une courte note en début de texte, sous le front matter. Garde les `technologies` cohérentes avec le texte.
4. **Choisis la gravité et la durée avec le contributeur.** `gravite` vaut `mineure`, `majeure` ou `critique`. `duree_incident` va de la détection de l'incident à sa résolution complète, service rétabli (par exemple `30min`, `45min` ou `3h`), et non du début de l'impact. Laisse `draft: false` seulement quand le texte est prêt.
5. **Relève le ton.** Reformule tout ce qui désigne un coupable en cause liée au processus ou à l'outil (esprit blameless).
6. **Fais remanier par le contributeur.** Le texte généré est un point de départ : le contributeur vérifie chaque fait, corrige et réécrit le titre. Indique-lui les points à relire.
7. **Vérifie en local.** Le fichier se place dans `content/postmortems/`, nommé en kebab-case. Lance `python .github/scripts/verifier-postmortems.py content/postmortems` : c'est la même vérification que la CI. Corrige les erreurs signalées.
8. **Propose le post-mortem.** Avec Git : fork (ou branche pour les membres de l'équipe), commit en Conventional Commits en français, pull request avec le modèle fourni et ses deux check-lists. Sans Git : ouvre une issue avec le modèle « Proposer un incident ».

## Garde-fous

- N'invente aucun fait, chiffre, heure ou outil.
- N'inclus jamais de nom de client, d'adresse IP, d'e-mail, de secret ni de donnée interne.
- N'ouvre pas de pull request à la place du contributeur sans son accord explicite.
- Si une information essentielle manque (cause inconnue par exemple), écris-le clairement dans le texte plutôt que de deviner.
