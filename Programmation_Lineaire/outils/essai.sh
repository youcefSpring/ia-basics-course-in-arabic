#!/usr/bin/env bash
# Essai rapide : ./essai.sh [langue] [ch1 ch3 ...] -> Courses/<langue>/_t_chN.pdf (chapitres compilés en parallèle)
cd "$(dirname "$0")"; L=${1:-fr}; shift; C=("${@:-ch1 ch2 ch3 ch4}"); C=(${C[*]})
python3 -B gen.py $L; cd ../Courses/$L
for c in "${C[@]}"; do (
  f=$(basename chapitres/$c*.tex .tex)
  sed "s/\\\\begin{document}/\\\\begin{document}\\\\input{chapitres\/$f}\\\\end{document}/" cours.tex > _t_$c.tex
  tectonic _t_$c.tex 2>&1 | grep -E "^error|Overfull|Missing char" | sort | uniq -c; echo "$c $(pdfinfo _t_$c.pdf | grep Pages)") & done; wait
