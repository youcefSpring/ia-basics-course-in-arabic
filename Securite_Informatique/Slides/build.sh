#!/usr/bin/env bash
# Génère puis compile les diapositives (un seul PDF par langue, tous les chapitres).
# Usage : ./build.sh          -> fr, en, ar
#         ./build.sh en       -> une seule langue

set -e
cd "$(dirname "$0")"
langs=${*:-"fr en ar"}
PYTHONDONTWRITEBYTECODE=1 python3 gen.py $langs
for l in $langs; do
  echo ">> slides_$l.tex"
  tectonic "slides_$l.tex" 2>&1 | grep -E "^error|Writing" || true
done
