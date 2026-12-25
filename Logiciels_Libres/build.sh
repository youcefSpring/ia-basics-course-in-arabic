#!/usr/bin/env bash
# Compile le cours (fr, en, ar) puis les diapositives (fr, en, ar).
# Usage : ./build.sh        -> les 3 langues
#         ./build.sh ar     -> une seule langue
set -e
cd "$(dirname "$0")"
langs=${*:-"fr en ar"}
python3 Slides/stories_course.py   # histoires en images (mêmes dessins que les diapos)
for l in $langs; do
  echo ">> cours $l"
  ( cd Courses/$l && tectonic logiciels_libres.tex 2>&1 | grep -E "^error|Writing" || true )
done
( cd Slides && ./build.sh $langs )
find . -name "*.log" -delete
