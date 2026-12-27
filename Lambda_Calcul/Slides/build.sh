#!/usr/bin/env bash
# Fabrique « Lambda-calcul - diapositives.pdf » : 1) vérifie tous les calculs, 2) écrit le LaTeX, 3) compile.
# Usage : ./build.sh        -> tout
#         ./build.sh court  -> le diaporama court (règles, exemples, examen)
#         ./build.sh 2      -> seulement le chapitre 2 (essai rapide, fichier essai.pdf)
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 verifie.py          # un pas de réduction faux arrête tout ici
python3 gen.py "$@"
if ! tectonic diapos.tex > diapos.build.log 2>&1; then
  grep -m3 -A4 '^error' diapos.build.log; exit 1
fi
if grep -E 'Overfull|Missing character|could not represent' diapos.build.log; then echo "ATTENTION : voir ci-dessus"; fi
nom="Lambda-calcul - diapositives.pdf"; [ $# -gt 0 ] && nom="essai.pdf"
[ "${1:-}" = court ] && nom="Lambda-calcul - règles, exemples et examen.pdf"
mv diapos.pdf "$nom"; rm -f diapos.tex diapos.build.log
echo "OK  $PWD/$nom"
