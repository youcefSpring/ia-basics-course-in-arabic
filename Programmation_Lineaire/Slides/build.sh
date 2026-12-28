#!/usr/bin/env bash
# Fabrique les diaporamas dans fr/, en/ et ar/ (un PDF par chapitre), compilés en parallèle.
# Usage : ./build.sh           -> les 3 langues, les 4 chapitres
#         ./build.sh ar        -> une langue
#         ./build.sh ar 2 3    -> cette langue, seulement les chapitres 2 et 3
#         JOBS=2 ./build.sh    -> 2 compilations à la fois (petit PC ; 4 par défaut)
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
l=(); n=(); for a in "$@"; do case $a in [1-4]) n+=("$a");; *) l+=("$a");; esac; done
[ ${#l[@]} = 0 ] && l=(fr en ar); [ ${#n[@]} = 0 ] && n=(1 2 3 4)
python3 ../outils/verifie.py || exit 1
for L in "${l[@]}"; do PL_LANG=$L python3 gen.py "${n[@]}" || exit 1; done
un() { L=$1; c=$2
  case $L in
    fr) nom=("" "Chapitre 1 - Introduction" "Chapitre 2 - Géométrie" "Chapitre 3 - Simplexe" "Chapitre 4 - Dualité");;
    en) nom=("" "Chapter 1 - Introduction" "Chapter 2 - Geometry" "Chapter 3 - Simplex" "Chapter 4 - Duality");;
    ar) nom=("" "الفصل 1 - مدخل" "الفصل 2 - الهندسة" "الفصل 3 - السمبلكس" "الفصل 4 - الثنائية");;
  esac
  b=diapos_${L}_ch$c; mkdir -p "$L"
  if tectonic $b.tex > $b.log 2>&1; then
    grep -E 'Overfull|Missing character|could not represent' $b.log | sort | uniq -c | sed "s/^/$L $c : /"
    mv $b.pdf "$L/${nom[$c]}.pdf"; rm -f $b.log $b.tex; echo "OK  $L/${nom[$c]}.pdf  $(pdfinfo "$L/${nom[$c]}.pdf" | grep Pages)"
  else echo "$L chapitre $c : ERREUR"; grep -m3 -A5 '^error' $b.log; fi; }
export -f un
for L in "${l[@]}"; do for c in "${n[@]}"; do echo "$L $c"; done; done | xargs -P "${JOBS:-4}" -L1 bash -c 'un $0 $1'
