#!/usr/bin/env bash
# Vérifie les post-mortems puis construit le site Hugo en local (même enchaînement que la CI).
# Usage : bash scripts/construire-site.sh [--docker]
set -euo pipefail

cd "$(dirname "$0")/.."

HUGO_VERSION="0.171.0"
UTILISER_DOCKER=0
[ "${1:-}" = "--docker" ] && UTILISER_DOCKER=1

echo "==> Récupération du thème (sous-module)"
git submodule update --init

echo "==> Vérification des post-mortems"
python3 .github/scripts/verifier-postmortems.py content/postmortems

echo "==> Construction du site"
if [ "$UTILISER_DOCKER" -eq 1 ]; then
  docker run --rm -v "$PWD:/project" "ghcr.io/gohugoio/hugo:v${HUGO_VERSION}" build --gc --minify
elif command -v hugo >/dev/null 2>&1; then
  hugo build --gc --minify
else
  echo "Hugo est introuvable. Installez Hugo extended (0.158 ou plus) ou relancez avec --docker." >&2
  exit 1
fi

NB=$(find public/postmortems -name index.html 2>/dev/null | wc -l)
echo "==> Terminé : public/ contient ${NB} page(s) sous postmortems/ (liste et pages incluses)."
