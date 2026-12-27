#!/usr/bin/env bash
# Compile UN chapitre dans UNE langue, pour relire : ./essai.sh ar ch3  ->  /…/Courses/ar/essai_ch3.pdf
set -e
cd "$(dirname "$0")"; l=$1; c=$2
(cd outils && python3 gen.py "$l" "$c")
f=$(basename "$(ls sources/$l/${c}_*.tex)" .tex)
cd Courses/$l
printf '%s\n' '\documentclass[a4paper,11pt]{article}' "\\newcommand{\\coursLang}{$l}" '\input{../style}' '\begin{document}' "\\input{chapitres/$f}" '\end{document}' > essai_$c.tex
tectonic essai_$c.tex 2>&1 | grep -E "^error|Overfull|Writing|Missing character|could not" | sort | uniq -c || true
rm -f essai_$c.tex
