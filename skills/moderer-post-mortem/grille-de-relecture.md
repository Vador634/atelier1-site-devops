# Grille de relecture d'un post-mortem

Cette grille sert à juger un post-mortem proposé sur OpsCafé. Elle a deux parties :

1. les **points bloquants** : un seul suffit pour que la contribution ne puisse pas être
   fusionnée en l'état, quelle que soit sa note ;
2. la **note de qualité sur 100** : elle classe les contributions et indique à l'auteur
   quoi améliorer.

La CI vérifie déjà la forme (métadonnées, sections, IP, e-mails, secrets). Cette grille
porte sur ce que la CI ne sait pas juger : le fond, le ton et l'anonymisation fine.

## 1. Points bloquants

| Code | Point bloquant | Comment le repérer |
|---|---|---|
| B1 | **CI en échec** | Un des jobs « Respect du modèle », « Absence de secrets » ou « Construction du site » est rouge. |
| B2 | **Donnée sensible** | Tout ce que liste [`../rediger-post-mortem/checklist-anonymisation.md`](../rediger-post-mortem/checklist-anonymisation.md) : nom de client ou d'entreprise identifiable, nom de machine ou de domaine interne, nom de produit interne, prénom d'un collègue, numéro de ticket interne, chiffre qui permet d'identifier l'entreprise. |
| B3 | **Ton accusateur** | Une personne est désignée comme responsable (« X a oublié », « le stagiaire a cassé »), ou le texte juge, se moque ou humilie. |
| B4 | **Hors sujet** | Ce n'est pas un incident de production : tutoriel, publicité, opinion, offre d'emploi, texte sans incident identifiable. |
| B5 | **Contenu douteux** | Récit incohérent au point de paraître inventé, ou texte recopié d'une source existante sans en être l'auteur. |

**Décision imposée :**

- B1, B2 ou B3 : **à corriger**. Si B2 concerne un **secret** (mot de passe, token, clé,
  certificat privé), utiliser en priorité le modèle « Donnée sensible détectée ».
- B4 ou B5 : **refusé**.

## 2. Note de qualité sur 100

Attribue les points critère par critère, en notant pour chaque point perdu la raison en une
phrase. C'est cette liste qui sera reprise dans le commentaire à l'auteur.

| Critère | Points | Ce qui donne tous les points |
|---|---|---|
| **Contexte** | 10 | Un lecteur extérieur comprend l'environnement (architecture, outils, taille de l'équipe en ordre de grandeur) et ce qui était en cours. |
| **Chronologie** | 15 | Au moins 5 étapes **horodatées**, de la cause à la clôture, avec le moment de la **détection** clairement identifié. Les heures sont cohérentes entre elles. |
| **Impact** | 10 | Services et utilisateurs touchés, durée, conséquences concrètes, en ordre de grandeur. Indique si des données ont été perdues ou exposées. |
| **Cause racine** | 20 | La cause **profonde** est identifiée, pas seulement le symptôme (« le disque était plein » n'est pas une cause racine, « aucune rotation des logs n'était configurée » l'est). Les facteurs aggravants sont cités. |
| **Correctifs** | 15 | Des correctifs **à chaud** (rétablir le service) **et à froid** (éviter la récidive). Les correctifs à froid traitent la cause racine, pas seulement le symptôme. |
| **Leçons apprises** | 20 | Au moins 2 leçons, **généralisables** (utiles à une autre équipe, sur une autre infrastructure) et reliées aux correctifs. Une leçon qui répète un correctif ne compte pas. |
| **Cohérence et clarté** | 10 | La `duree_incident` correspond à la chronologie et à l'impact ; la `gravite` est plausible au vu de l'impact ; le titre donne envie de lire sans tout dévoiler ; `technologies` et `tags` sont pertinents ; le texte se lit facilement. |
| **Total** | **100** | |

### Repères pour la gravité

Vérifie que la `gravite` déclarée correspond à l'impact décrit :

- `mineure` : gêne limitée, contournement possible, peu d'utilisateurs touchés ;
- `majeure` : service principal dégradé ou indisponible pour une partie importante des
  utilisateurs, pendant une durée limitée ;
- `critique` : indisponibilité totale **et prolongée**, perte ou exposition de données, ou
  impact financier ou légal **important**.

Presque toutes les pannes ont un coût : quelques commandes perdues pendant une indisponibilité
courte relèvent de `majeure`, pas de `critique`.

Une gravité mal choisie fait perdre des points en « Cohérence et clarté », sans être bloquante.

## 3. Décision

| Situation | Décision | Modèle de réponse |
|---|---|---|
| Aucun point bloquant et note **≥ 70** | **Accepté** | « Accepté » |
| Aucun point bloquant et note entre **40 et 69** | **À corriger** | « À corriger » |
| Point bloquant B1, B2 ou B3 | **À corriger** | « À corriger », ou « Donnée sensible détectée » pour un secret |
| Note **< 40**, ou point bloquant B4 ou B5 | **Refusé** | « Refusé » |

Quand plusieurs lignes s'appliquent, suis cet **ordre** :

1. **Secret détecté** : publie d'abord le modèle « Donnée sensible détectée », quelle que soit
   la suite. La révocation du secret ne peut pas attendre la relecture.
2. **B4 ou B5** : refusé.
3. **Note < 40** : refusé, en invitant l'auteur à retravailler son texte et à le reproposer.
4. **B1, B2 ou B3** : à corriger.
5. **Sinon** : selon la note (≥ 70 accepté, 40 à 69 à corriger).

La décision proposée reste un **avis** : c'est un modérateur humain qui approuve, demande des
modifications ou ferme la pull request.

## 4. Fiche de relecture à remplir

```markdown
**Post-mortem :** <titre> (<fichier>)
**CI :** <verte / rouge : job concerné>

**Points bloquants :** <aucun / B2 : description sans recopier la donnée sensible>

| Critère | Note | Points perdus |
|---|---|---|
| Contexte | /10 | |
| Chronologie | /15 | |
| Impact | /10 | |
| Cause racine | /20 | |
| Correctifs | /15 | |
| Leçons apprises | /20 | |
| Cohérence et clarté | /10 | |
| **Total** | **/100** | |

**Décision proposée :** <accepté / à corriger / refusé>
**Labels proposés :** <ex. gravite:majeure, techno:nginx>
```
