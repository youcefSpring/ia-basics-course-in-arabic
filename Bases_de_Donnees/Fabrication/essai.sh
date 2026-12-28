#!/usr/bin/env bash
# ./essai.sh ch1 [langues] : un seul chapitre du livre, vite. -> Courses/<langue>/_t.pdf
cd "$(dirname "$0")"; c=$1; shift
un() { export PL_LANG=$1; (cd outils; python3 -B comics.py; python3 -B gen.py $2) || exit 1; cd Courses/$1
printf '%s\n' '\documentclass[a4paper,11pt]{article}' "\\newcommand{\\coursLang}{$1}" '\input{../style}' '\begin{document}' "\\input{chapitres/$2}" '\end{document}' > _t.tex
rm -f _t.pdf; tectonic _t.tex 2>&1 | grep -E "^error|Overfull|Missing character|could not represent" | sort | uniq -c | head -20; pdfinfo _t.pdf | grep Pages | sed "s/^/$1 /"; }
export -f un; for L in "${@:-fr}"; do echo "$L $c"; done | xargs -P3 -L1 bash -c 'un $0 $1'
