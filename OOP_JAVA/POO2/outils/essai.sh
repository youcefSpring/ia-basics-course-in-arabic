#!/usr/bin/env bash
# Compile un seul chapitre ou TP traduit, sans toucher aux autres PDF : outils/essai.sh ch1 ar   |   outils/essai.sh tp1 en
# Résultat : Courses/<langue>/essai_ch1.pdf ou TP/<langue>/essai_tp1.pdf (avec corrigé)
cd "$(dirname "$0")/.."; export PYTHONDONTWRITEBYTECODE=1
q=$1; L=$2; python3 outils/gen.py "$L" || exit 1
if [[ $q = ch* ]]; then
    d=Courses/$L; f=$(basename "$d"/chapitres/"$q"_*.tex .tex)
    printf '\\documentclass[a4paper,11pt]{article}\n\\newcommand{\\coursLang}{%s}\n\\input{../style}\n\\begin{document}\n\\input{chapitres/%s}\n\\end{document}\n' "$L" "$f" > "$d/essai_$q.tex"
else
    d=TP/$L; printf '\\def\\coursLang{%s}\\def\\quoi{%s}\\def\\avec{1}\\input{../tp_style}\n' "$L" "$q" > "$d/essai_$q.tex"
fi
(cd "$d" && tectonic "essai_$q.tex" 2>&1 | grep -E "^error|Overfull|Missing character" | sort | uniq -c; rm -f "essai_$q.tex"; ls "$PWD/essai_$q.pdf")
