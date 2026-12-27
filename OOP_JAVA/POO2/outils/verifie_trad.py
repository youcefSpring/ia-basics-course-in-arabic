"""Compare une traduction au français : mêmes balises (@J, @OUT...), mêmes encadrés, mêmes tableaux, rien d'oublié.
python3 verifie_trad.py            -> tout ; python3 verifie_trad.py ch1 tp1 -> seulement ces fichiers"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
FR = re.compile(r"\b(?:le|les|une|des|est|dans|pour|avec|qui|vous|nous|sur|pas|et|ou|du|au|cette|chaque)\b", re.I)


def forme(s):
    s = re.sub(r"(?m)^%.*\n", "", s)
    return {"balises": re.findall(r"@((?:J|P|OUT|IMG) [^@\n]*)@", s), "encadrés": re.findall(r"\\begin\{(\w+)\}", s),
            "sections": len(re.findall(r"\\qism\{", s)), "sous-sections": len(re.findall(r"\\far\{", s)),
            "lignes de tableau": s.count("\\\\ \\hline"), "items": s.count("\\item"), "schémas": re.findall(r"\\(etapes|cartes|cartearbre|cartechemins|suite|capturein|Etape|fichetp|bd|unwan)\b", s)}


nb = 0
for base in ("sources", "TP/sources"):
    for f in sorted((ICI / base / "fr").glob("*.tex")):
        if sys.argv[1:] and not any(f.stem.startswith(a) for a in sys.argv[1:]):
            continue
        for L in ("en", "ar"):
            g = ICI / base / L / f.name
            nb += 1
            if not g.exists():
                print(f"MANQUE {g.relative_to(ICI)}")
                continue
            a, b = forme(f.read_text(encoding="utf-8")), forme(g.read_text(encoding="utf-8"))
            for k in a:
                if a[k] != b[k]:
                    if isinstance(a[k], int):
                        print(f"{L}/{f.name} : {k} : {a[k]} en français, {b[k]} ici")
                    else:
                        i = next((i for i, (x, y) in enumerate(zip(a[k], b[k])) if x != y), min(len(a[k]), len(b[k])))
                        print(f"{L}/{f.name} : {k} : {len(a[k])}/{len(b[k])}, écart au n° {i + 1} : {a[k][i:i + 1]} -> {b[k][i:i + 1]}")
            for i, l in enumerate(g.read_text(encoding="utf-8").split("\n"), 1):      # français oublié
                t = re.sub(r"@[^@]*@|\\(?:bd|unwan|begin|end)\{[^}]*\}", "", l)
                if len(FR.findall(t)) >= 2 or (L == "en" and re.search("[éèêàçùîô]", t)):
                    print(f"{L}/{f.name}:{i} : français ? {l.strip()[:90]}")
print(f"{nb} traductions comparées")
