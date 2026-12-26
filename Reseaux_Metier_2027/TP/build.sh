#!/bin/bash
# Construit les TP : ./build.sh [ar|en|fr] [--only N]   (sans argument : 11 TP x 3 langues)
# Il faut : python3 et tectonic. Les PDF arrivent dans ar/, en/ et fr/. JOBS=2 si ton PC est lent.
cd "$(dirname "$0")" || exit 1
mkdir -p ar en fr
un() {
  IFS='|' read -r tex pdf <<< "$1"
  if tectonic "$tex" > "$tex.log" 2>&1; then
    mv "${tex%.tex}.pdf" "$pdf"; grep "Overfull .hbox" "$tex.log" | sort -u | head -5; rm -f "$tex" "$tex.log"; echo "OK  $pdf"
  else echo "ERREUR $tex"; grep -A3 '^error' "$tex.log"; exit 1; fi
}
export -f un
python3 gen_tp.py "$@" | xargs -d '\n' -P "${JOBS:-5}" -I{} bash -c 'un "$1"' _ {}
