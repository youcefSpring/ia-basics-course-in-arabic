#!/usr/bin/env bash
# Exécute les programmes modifiés, régénère les chapitres, puis compile les livres et les TP.
# Usage : ./build.sh                    -> tout (livres + TP, en français, anglais et arabe)
#         ./build.sh livre | tp         -> une seule sorte de document
#         ./build.sh livre ar           -> une seule langue (fr, en ou ar)
#         ./build.sh comics ...         -> redessine aussi les histoires (demande Playwright)
#         JOBS=2 ./build.sh             -> 2 compilations à la fois (petit PC ; 3 par défaut)
# Les diapositives : Slides/build.sh
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
[ "${1:-}" = comics ] && { shift; python3 outils/comics.py; }
quoi=livre,tp; case "${1:-}" in livre|tp) quoi=$1; shift;; esac
langues="${*:-fr en ar}"
python3 outils/java.py || exit 1
python3 outils/gen.py $langues || exit 1
un() { # dossier, fichier, PDF : montre seulement les problèmes
    (cd "$1" && tectonic "$2.tex" 2>&1 | grep -E "^error|Overfull|Missing character" | sort | uniq -c | sed "s|^|$3 : |"; mv "$2.pdf" "$3" && echo "OK  $1/$3"); }
export -f un
liste() { # une ligne par PDF : dossier|fichier|PDF
    for L in $langues; do
        case $L in
            fr) livre="Cours POO 2 en Java"; col=2; cor="corrigé";;
            en) livre="OOP 2 in Java Course"; col=3; cor="solution";;
            ar) livre="درس البرمجة كائنية التوجه 2 بلغة جافا"; col=4; cor="الحلّ";;
        esac
        [[ $quoi = *livre* ]] && echo "Courses/$L|cours|../$livre.pdf"
        [[ $quoi = *tp* ]] || continue
        mkdir -p "TP/$L/corriges"
        while IFS= read -r l; do # chaque TP : un PDF pour l'étudiant, un PDF avec corrigé pour l'enseignant
            f=${l%%|*}; nom=$(cut -d'|' -f$col <<< "$l")
            for a in 0 1; do
                printf '\\def\\coursLang{%s}\\def\\quoi{%s}\\def\\avec{%s}\\input{../tp_style}\n' "$L" "$f" "$a" > "TP/$L/_${f}_$a.tex"
                [ $a = 0 ] && echo "TP/$L|_${f}_$a|$nom.pdf" || echo "TP/$L|_${f}_$a|corriges/$nom - $cor.pdf"
            done
        done < TP/noms.txt
    done; }
liste | tr '\n' '\0' | xargs -0 -P "${JOBS:-3}" -I{} bash -c 'IFS="|" read -r d f p <<< "$1"; un "$d" "$f" "$p"' _ {}
rm -f TP/*/_*.tex
