"""Espaces insécables devant : ; ? ! » et après « dans les fichiers .tex donnés (on peut le relancer sans risque)."""
import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read()
    n = re.sub(r"(?<=[^\s\\]) ([:;?!»])(?=[\s.,)}~\\]|$)", r"~\1", t, flags=re.M)
    n = re.sub(r"« (?=\S)", "«~", n)
    if n != t:
        open(f, "w", encoding="utf-8").write(n)
