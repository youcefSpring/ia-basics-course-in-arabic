#!/usr/bin/env bash
# Compile les chapitres du cours de Compilation en PDF avec tectonic.
# Usage : ./build.sh            -> tous les chapitres, toutes les langues
#         ./build.sh fr         -> une langue
#         ./build.sh fr ch3     -> un chapitre
set -e
cd "$(dirname "$0")/Courses"
langs=${1:-"ar fr en"}
for l in $langs; do
  for f in "$l"/${2:-ch}${2:+_}*.tex; do
    [ -e "$f" ] || continue
    echo ">> $f"
    (cd "$l" && tectonic "$(basename "$f")" 2>&1 | grep -E "^error|Writing|Overfull" || true)
  done
done
