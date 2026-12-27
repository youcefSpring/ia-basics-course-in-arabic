#!/usr/bin/env bash
# Génère puis compile les diapositives : un PDF par chapitre et par langue (plusieurs à la fois).
# Usage : ./build.sh              -> français (tous les chapitres)
#         ./build.sh fr           -> une seule langue
#         ./build.sh fr --only 3  -> un seul chapitre
#         JOBS=2 ./build.sh       -> 2 compilations à la fois (petit PC)
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
files=$(python3 gen.py "$@") || exit 1
un() {
  t=${1%%|*}; nom=${1#*|}; b=${t%.tex}; l=${b##*_}; mkdir -p "$l"
  if tectonic "$t" > "$b.build.log" 2>&1; then
    mv "$b.pdf" "$l/$nom"; rm "$t" "$b.build.log"; echo "OK  $l/$nom"
  else
    echo "ERREUR $t (voir $b.build.log)"; grep -m2 -A2 '^error' "$b.build.log"; exit 1
  fi
}
export -f un
printf '%s\n' "$files" | xargs -P "${JOBS:-$(( ($(nproc) + 1) / 2 ))}" -I{} bash -c 'un "$1"' _ {}
