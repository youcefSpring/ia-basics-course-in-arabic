#!/usr/bin/env bash
# ./build.sh            : tests du code C, puis le livre et le recueil d'examens
# ./build.sh essai FICHIER.tex ... : un seul chapitre ou sujet -> Courses/fr/_t_NOM.pdf
cd "$(dirname "$0")"
python3 -B outils/espaces.py examens/*.tex sources/*.tex 2>/dev/null
un() { ( cd Courses/fr; tectonic "$1.tex" 2>&1 | grep -E "^error|Overfull|Missing character|could not represent" | sort | uniq -c | sed "s/^/$1 : /"; echo "$1 $(pdfinfo "$1.pdf" | grep Pages)" ) }
if [ "$1" = essai ]; then shift; export -f un
  for f in "$@"; do n=_t_$(basename "$f" .tex); printf '%s\n' '\documentclass[a4paper,11pt]{article}\newcommand{\coursLang}{fr}\input{../style}\begin{document}' "\\input{../../${f%.tex}}" '\end{document}' > "Courses/fr/$n.tex"; echo "$n"; done | xargs -P3 -I{} bash -c 'un {}'; exit; fi
export -f un
outils/tester.sh || exit 1
printf 'cours\nexamens\n' | xargs -P2 -I{} bash -c 'un {}'
mv Courses/fr/cours.pdf "../1 - Cours Algorithmique et complexité.pdf"
mv Courses/fr/examens.pdf "../2 - Examens de doctorat corrigés.pdf"
