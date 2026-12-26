#!/bin/bash
# Construit le livre : ./build.sh [ar|en|fr ...]   (sans argument : les trois langues, en même temps)
# Il faut : python3 et tectonic. Le PDF arrive dans ce dossier, dans ar/, en/ ou fr/.
cd "$(dirname "$0")" || exit 1
un() {
  IFS='|' read -r tex nom <<< "$1"; L=${tex#cours_}; L=${L%.tex}; mkdir -p "$L"
  if tectonic "$tex" > "$tex.log" 2>&1; then
    mv "${tex%.tex}.pdf" "$L/$nom"; grep -E "Overfull .hbox" "$tex.log" | sort -u | head -5; rm -f "$tex" "$tex.log"; echo "OK  $L/$nom"
  else echo "ERREUR $tex"; grep -A3 '^error' "$tex.log"; exit 1; fi
}
export -f un
python3 gen_cours.py "$@" | xargs -d '\n' -P 3 -I{} bash -c 'un "$1"' _ {}
