# Consignes de l'atelier 1 : Contributions communautaires en CI/CD

> Énoncé fourni par le formateur, retranscrit tel quel. Ce fichier sert de référence :
> il ne doit pas être modifié, sauf pour corriger une erreur de retranscription.

Par groupe de 2 ou 3, vous définissez les objectifs et exigences d'un site technique communautaire
dont les contributions utilisent les mécanismes de Git.

**Le soin apporté à la régularité des commits et les commentaires associés compte autant que le
contenu du dépôt.**

## Étape 1 : Objectif

Imaginer un site communautaire anglophone ou francophone destiné aux professionnels de l'informatique
d'une spécialité (Cyber, data, dev, IA, infra, ...) ouvert, d'une façon ou d'une autre, aux
contributions : articles ou propositions de services, échange d'expérience ou ...

Penser le site pour qu'il soit statique, sachant que les contributions seront faites de manière
asynchrone par intégration continue, à l'image de [Brown Bag Lunch](https://www.brownbaglunch.fr/)
(cliquer sur « contribuer » tout en bas).

## Étape 2 : Dépôt

Trouver un nom pour ce site et créer un dépôt public GitHub ou GitLab dans le README duquel vous
décrivez votre concept.

Dans une rubrique **Crédits**, indiquer les prénoms et premières lettres du nom des membres de l'équipe.

Proposer une maquette de ce site (éventuellement générée, ex : <https://stitch.withgoogle.com/>).

Historiser (commit) le tout sur le dépôt.

## Étape 3 : Processus de contribution

Proposer un ou plusieurs processus de contribution s'appuyant sur les possibilités de Git et les
documenter dans le README.

Bien que la procédure de Brown Bag Lunch soit un bon exemple, n'hésitez pas à l'étendre pour l'adapter
aux cas de figure de votre site. Pourquoi ne pas utiliser des GitOps commands par exemple ?

Historiser (commit).

## Étape 4 : Modération des contributions

En cas d'afflux important des contributions, il peut être intéressant d'envisager des mécanismes de
sécurisation, présélection, annotation, scoring ou filtrage des contributions.

Dans une section dédiée du README, énumérer toutes les options possibles **par priorité décroissante**
en définissant pour chacune :

- une description ;
- la valeur ou le gain de temps apporté ;
- sa faisabilité, avec des pistes de solution d'implémentation technique.

Historiser (commit).

## Étape 5 : Skills

Pour faciliter la délégation à des IA des tâches de contribution et de modération du site, le site va
proposer et maintenir des skills (compétences pour harnais IA) pour les différentes interactions
possibles.

Dans un dossier `skills/`, créer autant de dossiers nommés en kebab-case en fonction des skills
envisagées (**au moins deux**, pour séparer contribution et modération).

Dans chacun, en vous aidant d'un modèle de langage, générer et remanier un `SKILL.md` décrivant la ou
les procédures décrites aux étapes 3 et 4. Penser à joindre les éventuels documents nécessaires à la
bonne mise en œuvre des procédures (ex : modèle de réponse pour la modération, ...).

## Livrable

Dépôt Git public (GitHub ou GitLab), à envoyer par mail au formateur **avant le 14/12**.
