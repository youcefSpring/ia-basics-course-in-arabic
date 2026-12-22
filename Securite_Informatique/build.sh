#!/usr/bin/env bash
# Compile le cours puis les diapositives (français).
set -e
cd "$(dirname "$0")"
( cd Courses/fr && tectonic securite_informatique.tex 2>&1 | grep -E "^error|Writing" || true )
( cd Slides && ./build.sh )
find . -name "*.log" -delete
