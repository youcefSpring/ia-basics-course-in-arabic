#!/usr/bin/env bash
# Compile les séries d'exercices (ar, fr, en) en PDF avec tectonic.
# Usage : ./build.sh            -> tout
#         ./build.sh fr         -> une langue
#         ./build.sh fr 3       -> une série
set -e
cd "$(dirname "$0")"
for l in ${1:-ar fr en}; do
  for f in "$l"/serie${2:-}*.tex; do
    [ -e "$f" ] || continue
    echo ">> $f"
    (cd "$l" && tectonic "$(basename "$f")" 2>&1 | grep -E "^error|Writing" || true)
  done
done
