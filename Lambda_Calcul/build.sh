#!/usr/bin/env bash
# Compile le cours de lambda-calcul (un seul PDF, en français) avec tectonic.
set -e
cd "$(dirname "$0")/Courses/fr"
tectonic lambda_calcul.tex 2>&1 | grep -E "^error|Writing" || true
