#!/usr/bin/env bash
# Refait les histoires, le PDF du cours et les diapositives.  Usage : ./build.sh
set -e
cd "$(dirname "$0")"
( cd moteur && python3 -B histoires.py )
( cd cours && tectonic baridi_mob.tex 2>&1 | grep -E "^error|Writing.*pdf" )
( cd slides && python3 -B diapos.py && tectonic slides_ar.tex 2>&1 | grep -E "^error|Writing.*pdf" )
