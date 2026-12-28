#!/usr/bin/env bash
# Fabrique tout : livre, séries et diaporamas dans ../fr, ../en et ../ar.
#   ./build.sh                 -> les 3 langues, tout
#   ./build.sh ar              -> une langue
#   ./build.sh fr livre        -> seulement le livre (ou : series, diapos)
#   JOBS=2 ./build.sh          -> 2 compilations à la fois (petit PC ; 3 par défaut)
# Il faut : python3 (avec Pillow), tectonic. MySQL n'est utile que si le SQL change (sinon cache/ suffit).
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
l=(); p=(); for a in "$@"; do case $a in fr|en|ar) l+=("$a");; *) p+=("$a");; esac; done
[ ${#l[@]} = 0 ] && l=(fr en ar); [ ${#p[@]} = 0 ] && p=(livre series diapos)
declare -A LIV=([fr]="Cours - Bases de données" [en]="Course - Databases" [ar]="درس - قواعد البيانات")
declare -A DS=([fr]="Séries" [en]="Exercises" [ar]="التمارين") DD=([fr]="Diapos" [en]="Slides" [ar]="الشرائح")
nom() { case $1$2 in
  frserie0) echo "Série 0 - Installer MySQL";; frserie1) echo "Série 1 - Fichiers et modèles";; frserie2) echo "Série 2 - Clés et normalisation";; frserie3) echo "Série 3 - Créer et remplir en SQL";; frserie4) echo "Série 4 - Algèbre et requêtes SQL";; frexamen) echo "Examen type";;
  enserie0) echo "Sheet 0 - Installing MySQL";; enserie1) echo "Sheet 1 - Files and models";; enserie2) echo "Sheet 2 - Keys and normalisation";; enserie3) echo "Sheet 3 - Create and fill in SQL";; enserie4) echo "Sheet 4 - Algebra and SQL queries";; enexamen) echo "Model exam";;
  arserie0) echo "السلسلة 0 - تثبيت MySQL";; arserie1) echo "السلسلة 1 - الملفات والنماذج";; arserie2) echo "السلسلة 2 - المفاتيح والتطبيع";; arserie3) echo "السلسلة 3 - الإنشاء والملء";; arserie4) echo "السلسلة 4 - الجبر والاستعلامات";; arexamen) echo "امتحان نموذجي";;
  fr1) echo "1 - Présentation";; fr2) echo "2A - Modèle relationnel et normalisation";; fr3) echo "2B - Installer MySQL, créer et remplir";; fr4) echo "3A - Une table - sélection, projection, statistiques";; fr5) echo "3B - Plusieurs tables - ensembles, jointures, division";;
  en1) echo "1 - Introduction";; en2) echo "2A - Relational model and normalisation";; en3) echo "2B - Install MySQL, create and fill";; en4) echo "3A - One table - selection, projection, statistics";; en5) echo "3B - Several tables - sets, joins, division";;
  ar1) echo "1 - مدخل";; ar2) echo "2A - النموذج العلائقي والتطبيع";; ar3) echo "2B - تثبيت MySQL والإنشاء والملء";; ar4) echo "3A - جدول واحد";; ar5) echo "3B - عدة جداول";;
esac; }
# 1) Python : tout le SQL est exécuté (ou relu dans cache/)
for L in "${l[@]}"; do export PL_LANG=$L
  python3 outils/comics.py && python3 outils/gen.py || exit 1
  [[ " ${p[*]} " == *" diapos "* ]] && { (cd Slides && python3 gen.py) || exit 1; }
done
# 2) LaTeX, en parallèle
un() { d=$1; f=$2; s=$3; cd "$d"; if tectonic "$f.tex" > "$f.log" 2>&1; then grep -E 'Missing character|could not represent' "$f.log" | sort -u | sed "s|^|$s : |"; mkdir -p "$(dirname "$s")"; mv "$f.pdf" "$s"; rm -f "$f.log"; echo "OK  ${s#"$R/"}  $(pdfinfo "$s" | grep Pages)"; else echo "ERREUR $d/$f"; grep -m3 -A5 '^error' "$f.log"; fi; }
export -f un; export R="$(cd .. && pwd)"
for L in "${l[@]}"; do for q in "${p[@]}"; do case $q in
  livre) printf '%s\0' "Courses/$L" cours "$R/$L/${LIV[$L]}.pdf";;
  series) for n in serie0 serie1 serie2 serie3 serie4 examen; do printf '%s\0' "Series/$L" $n "$R/$L/${DS[$L]}/$(nom $L $n).pdf"; done;;
  diapos) for n in 1 2 3 4 5; do printf '%s\0' Slides diapos_${L}_d$n "$R/$L/${DD[$L]}/$(nom $L $n).pdf"; done;;
esac; done; done | xargs -0 -P "${JOBS:-3}" -n3 bash -c 'un "$0" "$1" "$2"'
[[ " ${p[*]} " == *" diapos "* ]] && rm -f Slides/diapos_*.tex
exit 0
