# Modèles de réponse de modération

Quatre commentaires de pull request à adapter selon la décision prise avec
[`grille-de-relecture.md`](grille-de-relecture.md).

Règles communes à toutes les réponses :

- **Remercie toujours l'auteur** : raconter un incident demande du courage.
- **Reste blameless** envers l'auteur aussi : on parle du texte, jamais de la personne.
- **Sois précis** : cite la section et la phrase concernées, propose une reformulation.
- **Ne recopie jamais une donnée sensible** dans un commentaire : désigne-la par sa section
  et sa ligne. Un commentaire de PR est public.
- Remplace tout ce qui est entre `<…>` et supprime les lignes inutiles.

---

## Accepté

```markdown
Merci <prénom> pour ce post-mortem ☕

Il est clair, bien anonymisé et ses leçons serviront à d'autres équipes.
**Note de relecture : <note>/100.**

Points forts :
- <ex. la chronologie précise, qui montre bien le délai entre l'expiration et la détection>
- <ex. la leçon « surveiller le résultat, pas le mécanisme », applicable bien au-delà des certificats>

<Facultatif : Une petite suggestion, non bloquante : <suggestion>.>

Je le valide. Il sera publié automatiquement sur OpsCafé dès la fusion de la pull request.
```

## À corriger

```markdown
Merci <prénom> pour ce post-mortem ☕ Le sujet est intéressant ; quelques ajustements sont
nécessaires avant de pouvoir le publier.
**Note de relecture : <note>/100.**

### À corriger avant publication
<Points bloquants uniquement, sinon supprimer cette partie.>
- **<Section>** : <problème, sans recopier de donnée sensible>.
  Proposition : « <reformulation> ».

### Pour enrichir le récit
- **<Section>** (<points perdus> pts) : <ce qui manque>. <Question qui aide l'auteur, ex.
  « Qu'est-ce qui a empêché de détecter le problème plus tôt ? »>

Pousse simplement de nouveaux commits sur la même branche : la vérification automatique se
relancera et je relirai la pull request. N'hésite pas à répondre ici si un point n'est pas clair.
```

## Refusé

```markdown
Merci <prénom> d'avoir pris le temps de proposer cette contribution.

Nous ne pouvons pas la publier sur OpsCafé, pour la raison suivante :
<Une seule raison, factuelle, par exemple :>
- <OpsCafé publie uniquement des retours d'expérience sur des incidents de production ; ce
  texte est un tutoriel.>
- <Le récit manque des éléments essentiels d'un post-mortem (chronologie, cause racine,
  leçons) : note de relecture <note>/100.>

<Si c'est pertinent : Si tu as vécu un incident de production, nous serions ravis de le
lire : le guide « Contribuer » du README et le modèle `hugo new postmortems/mon-incident.md`
t'accompagnent pas à pas. Si tu préfères ne pas utiliser Git, ouvre une issue
« Proposer un incident ».>

Je ferme cette pull request. Merci encore de ton intérêt pour OpsCafé.
```

## Donnée sensible détectée

À utiliser **en priorité** dès qu'un secret (mot de passe, token, clé, certificat privé) ou
une donnée très identifiante apparaît, avant toute autre remarque.

```markdown
Merci <prénom> pour ce post-mortem. ⚠️ **Avant toute chose : une donnée sensible apparaît
dans le fichier**, section **<section>**, ligne <numéro>. Je ne la recopie pas ici pour ne
pas l'exposer davantage.

À faire tout de suite :
1. **<Si c'est un secret>** : considère-le comme compromis et **révoque-le ou change-le
   immédiatement** dans le système concerné. Le supprimer du fichier ne suffit pas : il reste
   visible dans l'historique Git de la pull request.
2. Remplace la donnée par un terme générique (`<secret>`, « le client A », « le serveur de
   logs ») en suivant la check-list d'anonymisation.
3. Pousse la correction sur la même branche.

Un modérateur va aussi <masquer le commentaire concerné / demander la suppression de
l'historique de la branche si nécessaire>. La relecture du fond reprendra une fois la
correction faite. Merci de ta vigilance !
```
