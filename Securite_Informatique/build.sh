#!/usr/bin/env bash
# Compile les cours, les séries de TP et les diapositives.
# Usage : ./build.sh        -> fr, en, ar
#         ./build.sh ar     -> une seule langue
set -e
cd "$(dirname "$0")"
langs=${*:-"fr en ar"}
# histoires en bandes dessinées du cours (à partir des diapositives)
( cd Slides && python3 -B stories_course.py )
for l in $langs; do
  echo ">> cours $l";  ( cd Courses/$l && tectonic securite_informatique.tex 2>&1 | grep -E "^error|Writing" || true )
  echo ">> TP $l";     ( cd TP/$l && tectonic series_tp.tex 2>&1 | grep -E "^error|Writing" || true )
done
( cd Slides && ./build.sh $langs )
find . -name "*.log" -delete
rm -rf Slides/__pycache__
