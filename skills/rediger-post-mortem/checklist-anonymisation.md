# Check-list d'anonymisation

À appliquer avant toute pull request. La CI d'OpsCafé détecte les adresses IP, les e-mails et les secrets, mais pas le reste : la relecture humaine est indispensable.

## À retirer ou remplacer

| Élément | Exemple à éviter | Remplacer par |
|---|---|---|
| Nom de client ou de partenaire | « Société Dupont » | « le client A » |
| Nom d'entreprise ou d'équipe identifiable | nom réel de l'employeur | « une PME », « l'équipe plateforme » |
| Adresse IP | une IP réelle | `10.x.x.x` |
| Nom de machine ou de domaine interne | `srv-compta-01.interne.exemple` | « le serveur de logs » |
| Adresse e-mail | une adresse réelle | retirer, ou `@example.com` |
| Secret (mot de passe, token, clé, certificat) | toute valeur réelle | `<secret>` |
| Donnée personnelle ou interne | nom d'un collègue, ticket interne | rôle (« l'astreinte »), ou retirer |
| Chiffre permettant d'identifier l'entreprise | CA, nombre exact d'utilisateurs | un ordre de grandeur |

## Esprit blameless

- Décris les faits et les causes, jamais des responsables.
- Utilise des rôles (« l'astreinte »), pas des prénoms.
- Remplace « X a oublié de… » par « le processus ne prévoyait pas… ».

## Vérification finale

- [ ] Aucun nom de client, de partenaire ou d'entreprise identifiable
- [ ] Aucune adresse IP, aucun nom de machine ou de domaine interne
- [ ] Aucun secret
- [ ] Aucune donnée interne ou personnelle
- [ ] Texte blameless
- [ ] Vérification locale passée : `python .github/scripts/verifier-postmortems.py content/postmortems`
