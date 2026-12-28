#!/usr/bin/env bash
# Compile les livres 1 et 2 (un PDF par langue), les séries d'exercices et les diapos avec tectonic.
# Usage : ./build.sh            -> tout (fr, ar, en)
#         ./build.sh fr         -> une seule langue
#         ./build.sh fr series  -> seulement les séries d'une langue
#         ./build.sh fr diapos  -> seulement les 10 diaporamas d'une langue (module 2)
#         ./build.sh fr diapos 3 -> seulement l'épisode 3
set -e
racine="$(cd "$(dirname "$0")" && pwd)"
langs=${1:-"fr ar en"}

# nom du PDF : langue, numéro du livre (1 ou 2)
nom() {
  case "$1" in
    fr) echo "Probabilités et statistique $2.pdf" ;;
    en) echo "Probability and Statistics $2.pdf" ;;
    ar) [ "$2" = 1 ] && echo "‫اﻻﺣﺘﻤﺎﻻت‬ واﻹﺣﺼﺎء‬‫‪1‬‬.pdf" || echo "‫اﻻﺣﺘﻤﺎﻻت‬ واﻹﺣﺼﺎء‬‫‪2‬‬.pdf" ;;
  esac
}

# compile un fichier : dossier, fichier sans .tex, nom final du PDF
compile() {
  cd "$1"
  if tectonic "$2.tex" > "$2.log" 2>&1; then
    [ "$2.pdf" = "$3" ] || mv "$2.pdf" "$3"
    rm -f "$2.log"
    echo "OK      $3"
  else
    echo "ERREUR  $1/$2.tex"
    grep -A4 "^error" "$2.log" || true
    return 1
  fi
}
export -f compile

# Diaporamas : 10 épisodes par langue, dans Slides/<langue>
diapos() {
  local eps=${1:-"1 2 3 4 5 6 7 8 9 10"} m="$racine/Slides/moteur" l n
  for l in $langs; do mkdir -p "$racine/Slides/$l"; (cd "$m" && PL_LANG=$l python3 -B gen.py $eps); done
  for l in $langs; do
    mapfile -t titres < <(cd "$m" && PL_LANG=$l python3 -B titres.py)
    for n in $eps; do printf '%s\0' "$m" "diapos_${l}_$n" "../$l/${titres[$((n - 1))]}"; done
  done | xargs -0 -n3 -P3 bash -c 'compile "$@" && rm -f "$2.tex"' _
}
if [ "$2" = "diapos" ]; then diapos "$3"; echo "Terminé."; exit 0; fi

# Livre 2 : la source unique module2/sources donne les fichiers .tex des 3 langues
for l in $langs; do PL_LANG=$l python3 -B "$racine/module2/outils/gen.py"; done

# Liste des compilations, 3 à la fois
{
  for l in $langs; do
    if [ "$2" != "series" ]; then
      printf '%s\0' "$racine/Courses/$l" probabilites_statistique "$(nom "$l" 1)"
      printf '%s\0' "$racine/Courses/$l" probabilites_statistique_2 "$(nom "$l" 2)"
    fi
    for i in 1 2 3; do
      printf '%s\0' "$racine/Series/$l" serie$i serie$i.pdf
      printf '%s\0' "$racine/Series/$l" module2_serie$i module2_serie$i.pdf
    done
  done
} | xargs -0 -n3 -P3 bash -c 'compile "$@"' _

# Un PDF unique par langue et par module avec les 3 séries
for l in $langs; do
  cd "$racine/Series/$l"
  pdfunite serie1.pdf serie2.pdf serie3.pdf series_$l.pdf
  pdfunite module2_serie1.pdf module2_serie2.pdf module2_serie3.pdf module2_series_$l.pdf
done
[ "$2" = "series" ] || diapos
echo "Terminé."
