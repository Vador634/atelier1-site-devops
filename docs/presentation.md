# Présentation orale du 17/12 : trame

Une dizaine de minutes, dans l'ordre imposé par l'énoncé (issue #45). Cette trame détaille les
passages de Kilian (points 1, 2 avec Git et 4). Grégory complète les siens.

| # | Point | Qui | Durée visée |
|---|---|---|---|
| 1 | Sujet du site communautaire | Kilian | 1 min 30 |
| 2a | Contribuer avec Git, démo | Kilian | 2 min |
| 2b | Contribuer sans Git, GitOps commands | Grégory | 1 min |
| 3 | Pré-traitement des contributions | Grégory | 3 min |
| 4 | Pipeline, difficultés et solutions | Kilian | 2 min 30 |

## 1. Sujet du site (Kilian)

- **OpsCafé** : des post-mortems d'incidents de production, racontés par celles et ceux qui les ont vécus.
- Public : SRE et ops, développeurs, étudiants et juniors.
- Esprit **blameless** : on cherche des causes, pas des coupables.
- Tout le contenu arrive par contribution Git, selon un modèle fixe en 6 sections.

**À montrer** : la page d'accueil, puis un post-mortem, sur <https://vador634.github.io/atelier1-site-devops/>.

## 2a. Contribuer avec Git (Kilian)

Fork → branche → `hugo new` → rédaction et anonymisation → pull request → CI → relecture → merge → en ligne.

**Démo**, avec des captures en secours :

1. Un post-mortem contient une adresse IP : `bash scripts/construire-site.sh` s'arrête avant Hugo.
2. La PR et ses trois jobs : Respect du modèle, Absence de secrets, Construction du site.
3. Le merge bloqué tant qu'il manque une approbation.
4. Le déploiement terminé et la page en ligne.

## 2b. Contribuer sans Git et GitOps commands (Grégory)

À compléter par Grégory. Source : section « Contribuer » du [README](../README.md#contribuer).

## 3. Pré-traitement des contributions (Grégory)

À compléter par Grégory. Source : section « Modération » du
[README](../README.md#modération-des-contributions).

## 4. Pipeline et technologie de génération (Kilian)

- **Hugo** génère le site depuis le Markdown ; **GitHub Actions** l'automatise ; **GitHub Pages** le publie.
- Chaque merge sur `main` construit le site et le place sur la branche `gh-pages`.
- Pourquoi `gh-pages` : le résultat est stocké dans le dépôt, `main` reste propre, chaque version est restaurable.

Difficultés à raconter (problème, cause, solution) :

1. **Un post-mortem fusionné mais invisible** : daté 2 minutes dans le futur, Hugo l'ignorait.
   Solution : `buildFuture = true` (#27).
2. **Un workflow fusionné dans la mauvaise branche** : une PR empilée sur une autre (#17).
   Solution : une nouvelle PR vers `main` (#18).
3. **L'étiquetage bloqué par GitHub** : `pull_request_target` est interdit par défaut sur les dépôts
   publics depuis le 2 décembre 2026. Solution : une politique limitée à un seul workflow (#53).

**À montrer** : le schéma de [`pipeline.md`](pipeline.md) et l'onglet Actions.

## Avant de passer

- [ ] Captures prêtes : site en ligne, CI rouge puis verte, merge bloqué, déploiement
- [ ] État de l'étiquetage (#53) vérifié, pour annoncer la bonne situation
- [ ] Répétition chronométrée
