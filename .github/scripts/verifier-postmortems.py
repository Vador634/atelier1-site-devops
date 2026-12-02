#!/usr/bin/env python3
"""Vérifie que les post-mortems respectent le modèle d'OpsCafé.

Contrôles effectués sur chaque fichier de content/postmortems/ (hors _index.md) :
- présence des métadonnées obligatoires du front matter ;
- valeur de `gravite` et format de `auteur` ;
- présence des sections obligatoires, dans l'ordre du modèle ;
- absence de données sensibles visibles : adresses IP et adresses e-mail.

Les secrets (tokens, clés, mots de passe) sont détectés à part par gitleaks.

Usage : python verifier-postmortems.py [dossier]   (par défaut : content/postmortems)
Code de sortie : 0 si tout est conforme, 1 sinon.
"""

import os
import re
import sys
from pathlib import Path

CHAMPS_OBLIGATOIRES = [
    "title",
    "date",
    "draft",
    "auteur",
    "gravite",
    "duree_incident",
    "technologies",
    "tags",
]
GRAVITES = ["mineure", "majeure", "critique"]
SECTIONS = [
    "Contexte",
    "Chronologie",
    "Impact",
    "Cause racine",
    "Correctifs",
    "Leçons apprises",
]

# « Prénom I. » : un prénom (éventuellement composé) puis l'initiale du nom.
AUTEUR = re.compile(r"^[A-ZÀ-Ý][\w'-]+(?:[ -][A-ZÀ-Ý][\w'-]+)* [A-ZÀ-Ý]\.$")
IPV4 = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# Adresses génériques tolérées (exemples sans risque).
IP_AUTORISEES = {"0.0.0.0", "127.0.0.1"}
DOMAINES_EMAIL_AUTORISES = ("example.com", "example.org", "example.net")

EN_CI = os.environ.get("GITHUB_ACTIONS") == "true"


class Rapport:
    def __init__(self):
        self.erreurs = 0

    def erreur(self, fichier, message, ligne=None):
        self.erreurs += 1
        self._afficher("error", fichier, message, ligne)

    def avertissement(self, fichier, message, ligne=None):
        self._afficher("warning", fichier, message, ligne)

    @staticmethod
    def _afficher(niveau, fichier, message, ligne):
        if EN_CI:
            # Annotation GitHub : le message s'affiche directement sur la PR.
            position = f",line={ligne}" if ligne else ""
            print(f"::{niveau} file={fichier}{position}::{message}")
        else:
            libelle = "ERREUR" if niveau == "error" else "AVERTISSEMENT"
            position = f":{ligne}" if ligne else ""
            print(f"{libelle} {fichier}{position} : {message}")


def lire_front_matter(lignes):
    """Renvoie (champs, numéro de la ligne de fin) ou (None, 0) si absent."""
    if not lignes or lignes[0].strip() != "---":
        return None, 0
    champs = {}
    for numero, ligne in enumerate(lignes[1:], start=2):
        if ligne.strip() == "---":
            return champs, numero
        cle = re.match(r"^([A-Za-z_]+)\s*:\s*(.*)$", ligne)
        if cle:
            champs[cle.group(1)] = (cle.group(2).strip().strip("\"'"), numero)
    return None, 0


def sans_commentaires(lignes):
    """Remplace le contenu des commentaires HTML par du vide, en gardant les numéros de ligne."""
    texte = "\n".join(lignes)
    texte = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texte, flags=re.S)
    return texte.split("\n")


def verifier(fichier, rapport):
    lignes = fichier.read_text(encoding="utf-8").splitlines()

    champs, fin = lire_front_matter(lignes)
    if champs is None:
        rapport.erreur(fichier, "front matter absent ou mal fermé (il doit commencer et finir par ---)", 1)
        return

    for champ in CHAMPS_OBLIGATOIRES:
        if champ not in champs:
            rapport.erreur(fichier, f"métadonnée obligatoire manquante : {champ}", 1)

    if "gravite" in champs:
        valeur, ligne = champs["gravite"]
        if valeur not in GRAVITES:
            rapport.erreur(fichier, f"gravite « {valeur} » invalide, valeurs possibles : {', '.join(GRAVITES)}", ligne)

    if "auteur" in champs:
        valeur, ligne = champs["auteur"]
        if valeur == "Prénom I." or not AUTEUR.match(valeur):
            rapport.erreur(fichier, f"auteur « {valeur} » invalide, format attendu : prénom + initiale du nom (ex. « Rawad Z. »)", ligne)

    if "draft" in champs and champs["draft"][0] == "true":
        rapport.avertissement(fichier, "draft: true, le post-mortem ne sera pas publié sur le site", champs["draft"][1])

    corps = sans_commentaires(lignes)
    titres = [(re.sub(r"^##\s+", "", l).strip(), n) for n, l in enumerate(corps, start=1) if n > fin and re.match(r"^##\s+\S", l)]
    noms = [t for t, _ in titres]
    for section in SECTIONS:
        if section not in noms:
            rapport.erreur(fichier, f"section obligatoire manquante : « ## {section} »")
    presentes = [t for t in noms if t in SECTIONS]
    attendues = [s for s in SECTIONS if s in presentes]
    if presentes != attendues:
        rapport.erreur(fichier, f"sections dans le désordre, ordre attendu : {', '.join(SECTIONS)}")

    for numero, ligne in enumerate(corps, start=1):
        for ip in IPV4.findall(ligne):
            if ip not in IP_AUTORISEES and all(0 <= int(o) <= 255 for o in ip.split(".")):
                rapport.erreur(fichier, f"adresse IP visible ({ip}) : remplace-la par un terme générique (ex. 10.x.x.x)", numero)
        for email in EMAIL.findall(ligne):
            if not email.lower().endswith(DOMAINES_EMAIL_AUTORISES):
                rapport.erreur(fichier, f"adresse e-mail visible ({email}) : retire-la ou utilise une adresse @example.com", numero)


def main():
    dossier = Path(sys.argv[1] if len(sys.argv) > 1 else "content/postmortems")
    fichiers = sorted(f for f in dossier.glob("*.md") if f.name != "_index.md")
    if not fichiers:
        print(f"Aucun post-mortem à vérifier dans {dossier}.")
        return 0

    rapport = Rapport()
    for fichier in fichiers:
        verifier(fichier, rapport)

    if rapport.erreurs:
        print(f"\n{rapport.erreurs} erreur(s) sur {len(fichiers)} post-mortem(s). Corrige-les puis pousse à nouveau.")
        return 1
    print(f"{len(fichiers)} post-mortem(s) conforme(s) au modèle.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
