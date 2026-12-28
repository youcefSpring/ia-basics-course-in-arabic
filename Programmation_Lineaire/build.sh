#!/usr/bin/env bash
# Vérifie tous les calculs, régénère figures et chapitres, puis compile le livre, les séries et l'examen.
# Usage : ./build.sh            -> les 3 langues (fr en ar), l'une après l'autre
#         ./build.sh ar         -> une seule langue (on peut en donner plusieurs)
# Les diapositives : Slides/build.sh
set -e
cd "$(dirname "$0")"
declare -A nom=([fr]="Cours Programmation linéaire" [en]="Linear Programming Course" [ar]="درس البرمجة الخطية")
un() { ( cd "$1"; tectonic "$2.tex" 2>&1 | grep -E "^error|Overfull|Missing character|could not represent" | sort | uniq -c | sed "s/^/$2 : /"; echo "$2 $(pdfinfo "$2.pdf" | grep Pages)" ) }
(cd outils; python3 -B verifie.py)
for L in "${@:-fr en ar}"; do for L in $L; do
  export PL_LANG=$L; mkdir -p Series/$L
  (cd outils; python3 -B figures.py; python3 -B comics.py; python3 -B gen.py $L)
  un Courses/$L cours & for s in serie1 serie2 serie3 serie4 examen; do un Series/$L $s & done; wait
  mv Courses/$L/cours.pdf "Courses/${nom[$L]}.pdf"
  ( cd Series/$L && pdfunite serie1.pdf serie2.pdf serie3.pdf serie4.pdf examen.pdf series_$L.pdf )
  echo "OK  Courses/${nom[$L]}.pdf  et  Series/$L/"
done; done
