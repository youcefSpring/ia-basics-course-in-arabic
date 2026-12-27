#!/usr/bin/env bash
# Vérifie les exemples, régénère les figures et les chapitres, puis compile les PDF.
# Usage : ./build.sh                 -> les 3 langues (fr en ar), en parallèle
#         ./build.sh ar              -> une seule langue (on peut en donner plusieurs)
#         ./build.sh comics [ar ...] -> redessine aussi les histoires (demande Slides/ et Playwright)
set -e
cd "$(dirname "$0")"
comics=0; [ "${1:-}" = comics ] && { comics=1; shift; }
langues=("${@:-fr en ar}"); langues=(${langues[*]})
declare -A nom=([fr]="Cours Théorie des langages" [en]="Theory of Languages Course" [ar]="درس نظرية اللغات")
cd outils
python3 verifie.py | tail -1
[ $comics = 1 ] && python3 comics.py "${langues[@]}"
python3 gen.py "${langues[@]}"
cd ../Courses
un() { # compile une langue, montre seulement les problèmes
    (cd "$1" && tectonic cours.tex 2>&1 | grep -E "^error|Overfull|Missing character" | sort | uniq -c | sed "s/^/$1 : /"; mv cours.pdf "../$2.pdf" && echo "OK  $2.pdf")
}
for l in "${langues[@]}"; do un "$l" "${nom[$l]}" & done
wait
