#!/usr/bin/env python3
"""Affiche le nom du PDF de chaque épisode dans la langue PL_LANG, une ligne par épisode."""
import re
from pathlib import Path

from langue import choisir, tr

for f in sorted((Path(__file__).resolve().parent.parent / "contenu").glob("ep*.py")):
    titre = choisir(re.search(r'^TITLE = "(.*)"', f.read_text(encoding="utf-8"), re.M)[1])
    titre = re.sub(r"[\\/:*?؟\"<>|]", "", titre).strip()   # signes interdits dans un nom de fichier (Windows)
    titre = re.sub("[\u064b-\u0652]", "", titre)            # sans harakat
    print(f"{tr('Épisode', 'Episode', 'الحلقة')} {f.stem[2:]} - {titre}.pdf")
