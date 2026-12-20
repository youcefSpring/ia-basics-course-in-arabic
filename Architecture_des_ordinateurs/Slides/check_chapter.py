#!/usr/bin/env python3
"""Construit et compile un seul chapitre (avec ses exercices) dans les 3 langues.
Usage : python3 check_chapter.py N [fr en ar]
Produit _t_N_<langue>.pdf (fichiers de test : à supprimer ensuite)."""
import importlib
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402

n = sys.argv[1]
langs = sys.argv[2:] or ["fr", "en", "ar"]
chap = importlib.import_module(f"content_ch{n}")
if (HERE / f"exos_ch{n}.py").exists():
    gen.EXOS[int(n)] = importlib.import_module(f"exos_ch{n}")
for L in langs:
    name = f"_t_{n}_{L}.tex"
    (HERE / name).write_text(gen.build(L, [chap]), encoding="utf-8")
    r = subprocess.run(["tectonic", name], cwd=HERE, capture_output=True, text=True)
    errs = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith("error") or "Overfull" in l]
    print(name, "OK" if r.returncode == 0 else "ERREUR", *errs[:10], sep="\n  ")
for w in gen.WARN:
    print("ATTENTION", w)
