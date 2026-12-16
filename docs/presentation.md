# Présentation orale du 17/12 : trame

Une dizaine de minutes, dans l'ordre imposé par l'énoncé (issue #45). Cette trame détaille les
passages de Kilian (points 1, 2 avec Git et 4) et de Grégory (points 2 sans Git et 3).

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

Source : section « Contribuer » du [README](../README.md#contribuer). Une diapo, 1 minute.

- **Parcours sans Git** : tout le monde ne connaît pas Git. On ouvre une issue avec le modèle
  « Proposer un incident » et on raconte avec ses mots ; une check-list rappelle
  l'anonymisation.
- Un membre de l'équipe rédige le post-mortem et ouvre la pull request, en citant l'auteur
  s'il le souhaite. Le récit passe ensuite **par les mêmes contrôles** : CI, relecture, merge.
- **GitOps commands** (`/approve`, `/publish`, `/label`, `/changes`) : documentées dans le
  README, **pas implémentées, par choix** :
  - doublon avec l'approbation et la fusion en un clic de GitHub ;
  - un robot qui fusionne sur un simple commentaire devient un **chemin privilégié vers la
    production**, à protéger autant que la branche `main`.

**Transition vers le point 3** : « Justement, comment contrôle-t-on ce qui arrive ? »

## 3. Pré-traitement des contributions (Grégory)

Source : section « Modération » du [README](../README.md#modération-des-contributions).
Trois diapos, 3 minutes.

**Diapo « 10 options, classées par priorité »** (1 min)

- Logique de priorité : d'abord **bloquer les risques** (1 à 4 : modèle, données sensibles,
  protection de `main`, check-lists), puis **faciliter la relecture** (5, 8, 9). Le reste a
  été écarté par choix.
- Résultat : **7 options sur 10 en place**. Les options 1 et 2 tournent dans la CI sur chaque
  PR (script de vérification et gitleaks).
- Les options 5 (étiquetage), 8 (anti-spam) et 9 (signalement) ont été réalisées par
  **Rawad**, absent aujourd'hui.

**Diapo « 16 / 22 »** (1 min) : un incident vécu sur notre propre dépôt

- Avant la protection de `main`, **16 pull requests sur 22** ont été fusionnées sans
  approbation, dont 11 par leur propre auteur et 5 qui modifiaient la CI.
- La relecture était écrite dans le README, mais rien ne l'imposait : on en a fait un
  post-mortem, « La relecture obligatoire que personne n'obligeait ».
- Correctif le 10/12 : un *ruleset* sur `main` (PR, 1 approbation, 3 jobs requis). Point
  faible assumé : le contournement administrateur, déjà utilisé une fois hors urgence.
- **Leçon** : un contrôle qui n'est pas imposé techniquement n'existe pas ; la CI fait partie
  de la surface d'attaque.
- Si on demande d'où viennent les chiffres : de l'historique public des pull requests du dépôt.

**Diapo « Ce que nous n'avons pas fait, et pourquoi »** (1 min)

- **6, pré-relecture IA automatique** : un post-mortem est un texte écrit par un inconnu, il
  peut contenir des consignes cachées adressées à l'IA (*injection de consignes*) ; s'y
  ajoutent un jeton en écriture sur des PR de forks et le coût de l'API. L'IA reste donc côté
  modérateur, consultative, avec le skill `moderer-post-mortem`.
- **7, score de qualité** : un score de forme récompense la longueur, pas la qualité ; la
  grille de relecture humaine sur 100 fait ce travail.
- **2, domaines internes et noms propres** : trop de faux positifs, il faudrait un
  avertissement non bloquant à calibrer.
- **10, doublons** : inutile avec quelques récits.

**Transition vers le point 4** : « Une fois la contribution acceptée, comment arrive-t-elle
en ligne ? Kilian. »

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
