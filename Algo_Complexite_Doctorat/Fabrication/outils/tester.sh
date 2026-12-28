#!/usr/bin/env bash
# Compile et lance tous les tests (ou seulement ceux nommés) : outils/tester.sh [usthb setif ...]
cd "$(dirname "$0")/../../Programmes_C/tests"; T=$(mktemp -d); trap 'rm -r "$T"' EXIT
[ $# -gt 0 ] && F=("${@/#/test_}") || F=($(ls test_*.c | sed 's/\.c$//'))
printf '%s\n' "${F[@]}" | xargs -P3 -I{} bash -c 'if gcc -std=gnu11 -Wall -Wno-unused-function -g -fsanitize=address,undefined -o "$2/$1" "$1.c" -lm 2>"$2/$1.log" && ASAN_OPTIONS=detect_leaks=0 timeout 50 "$2/$1" >>"$2/$1.log" 2>&1; then echo "OK    $1 $(grep -c warning "$2/$1.log" | sed "s/^0$//;s/\(..*\)/(\1 avertissements)/")"; else echo "ERREUR $1"; head -15 "$2/$1.log"; fi' _ {} "$T"
