#!/usr/bin/env bash
# Compile tous les chapitres (ar, fr, en) en PDF avec tectonic.
# Usage : ./build.sh            -> tout
#         ./build.sh fr         -> une langue
#         ./build.sh fr ch3     -> un chapitre
set -e
cd "$(dirname "$0")/Courses"
langs=${1:-"ar fr en"}
for l in $langs; do
  for f in "$l"/${2:-ch}*.tex; do
    [ -e "$f" ] || continue
    echo ">> $f"
    (cd "$l" && tectonic "$(basename "$f")" 2>&1 | grep -E "^error|Writing" || true)
  done
done
