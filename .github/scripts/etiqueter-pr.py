#!/usr/bin/env python3
"""Pose les labels gravite:* et techno:* sur une pull request.

Lancé par le workflow etiquetage-pr.yml (événement pull_request_target).
Sécurité : ce script lit le texte des post-mortems de la PR via l'API GitHub,
il ne l'exécute jamais et ne checkout jamais le code de la PR.
"""
import json
import os
import re
import subprocess
import sys

GRAVITES = {"mineure", "majeure", "critique"}
MAX_TECHNOS = 5
COULEURS = {"gravite": "d93f0b", "techno": "0e8a16"}


def gh(*args, entree=None):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, input=entree)
    if r.returncode != 0:
        print(f"::warning::gh {' '.join(args[:3])} a échoué : {r.stderr.strip()}")
    return r.stdout


def front_matter(texte):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", texte, re.DOTALL)
    return m.group(1) if m else ""


def valeur(fm, cle):
    m = re.search(rf"^{cle}:\s*(.+?)\s*$", fm, re.MULTILINE)
    return m.group(1) if m else ""


def nettoyer(mot):
    mot = re.sub(r"[^a-z0-9.+_-]", "", mot.strip().strip("\"'").lower())
    return mot[:40]


def etiquettes_depuis(texte):
    fm = front_matter(texte)
    labels = set()
    gravite = nettoyer(valeur(fm, "gravite"))
    if gravite in GRAVITES:
        labels.add(f"gravite:{gravite}")
    technos = [nettoyer(t) for t in valeur(fm, "technologies").strip("[]").split(",")]
    for t in [t for t in technos if t][:MAX_TECHNOS]:
        labels.add(f"techno:{t}")
    return labels


def main():
    repo, pr = os.environ["REPO"], os.environ["PR_NUMBER"]
    head_repo, head_sha = os.environ["HEAD_REPO"], os.environ["HEAD_SHA"]

    info = json.loads(gh("pr", "view", pr, "--repo", repo, "--json", "files,labels") or "{}")
    fichiers = [f["path"] for f in info.get("files", [])]
    existants = {l["name"] for l in info.get("labels", [])}

    voulus = set()
    for chemin in fichiers:
        if re.fullmatch(r"content/postmortems/[A-Za-z0-9._-]+\.md", chemin) and not chemin.endswith("_index.md"):
            texte = gh("api", f"repos/{head_repo}/contents/{chemin}?ref={head_sha}",
                       "-H", "Accept: application/vnd.github.raw")
            voulus |= etiquettes_depuis(texte)

    a_retirer = {l for l in existants if l.startswith(("gravite:", "techno:"))} - voulus
    a_ajouter = voulus - existants

    for label in sorted(a_ajouter):
        genre = label.split(":", 1)[0]
        gh("label", "create", label, "--repo", repo, "--color", COULEURS[genre],
           "--description", "Posé automatiquement depuis le front matter", "--force")
    if a_ajouter:
        gh("pr", "edit", pr, "--repo", repo, "--add-label", ",".join(sorted(a_ajouter)))
    if a_retirer:
        gh("pr", "edit", pr, "--repo", repo, "--remove-label", ",".join(sorted(a_retirer)))
    print(f"Ajoutés : {sorted(a_ajouter)} ; retirés : {sorted(a_retirer)}")


if __name__ == "__main__":
    sys.exit(main())
