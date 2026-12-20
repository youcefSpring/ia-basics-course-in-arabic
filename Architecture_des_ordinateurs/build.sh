#!/usr/bin/env bash
# Compile le cours (un PDF par langue) et les séries d'exercices avec tectonic.
# Usage : ./build.sh            -> tout (fr, ar, en)
#         ./build.sh fr         -> une seule langue
#         ./build.sh fr series  -> seulement les séries d'une langue
set -e
racine="$(cd "$(dirname "$0")" && pwd)"
langs=${1:-"fr ar en"}
for l in $langs; do
  if [ "$2" != "series" ]; then
    echo ">> cours $l"
    (cd "$racine/Courses/$l" && tectonic architecture_des_ordinateurs.tex 2>&1 | grep -E "^error|Writing" || true)
  fi
  for f in "$racine"/Series/$l/serie*.tex; do
    [ -e "$f" ] || continue
    echo ">> $f"
    (cd "$racine/Series/$l" && tectonic "$(basename "$f")" 2>&1 | grep -E "^error|Writing" || true)
  done
done
# Un PDF unique par langue avec les 5 séries
for l in $langs; do
  if ls "$racine"/Series/$l/serie[0-9].pdf >/dev/null 2>&1; then
    pdfunite $(ls "$racine"/Series/$l/serie[0-9].pdf | sort -V) "$racine/Series/$l/series_$l.pdf"
    echo ">> Series/$l/series_$l.pdf"
  fi
done
