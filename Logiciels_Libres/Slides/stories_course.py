#!/usr/bin/env python3
"""Écrit les histoires des diapos pour le cours PDF : Courses/<langue>/histoires/<clé>.tex
(toutes les cases visibles). Dans le cours : \\histoire{clé}. Lancé par ../build.sh."""
import importlib
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402
from stories import strip  # noqa: E402

KEYS = {"Un logiciel, c'est comme un plat": "plat", "La recette du couscous": "couscous",
        "Richard Stallman et le projet GNU": "stallman", "Le copyleft": "copyleft",
        "C'est quoi une licence ?": "licence", "Exemple : le PC d'Amine": "amine",
        "Attention avant d'installer": "sauvegarde", "Un format ouvert": "format",
        "Git : la machine à remonter le temps": "git", "Gagner de l'argent avec le libre": "mecanicien"}
# Le cours dit « الكود » et « USB key » ; les diapos disent « الشفرة » et « USB stick ».
MOTS = {"en": [("USB stick", "USB key")],
        "ar": [("الشفرة المصدرية\\nهي", "الكود المصدري\\nهو"), ("الشفرة المصدرية", "الكود المصدري"),
               ("الشفرة **مخفية**", "الكود **مخفي**"), ("إنها **سر**", "إنه **سر**"), ("الشفرة", "الكود")]}


def main():
    tx0 = gen.tx
    import stories

    def tx(v, L):
        s = tx0(v, L)
        for a, b in MOTS.get(L, []) if isinstance(s, str) else []:
            s = s.replace(a, b)
        return s
    gen.tx = stories.tx = tx
    seen = set()
    for n in range(1, 7):
        for sl in importlib.import_module(f"content_ch{n}").SLIDES:
            if "story" not in sl:
                continue
            key = KEYS[sl["title"]["fr"]]
            seen.add(key)
            panels, note, decor = sl["story"]
            for L in gen.LANGS:
                d = HERE.parent / "Courses" / L / "histoires"
                d.mkdir(exist_ok=True)
                (d / f"{key}.tex").write_text("% Généré par Slides/stories_course.py : ne pas modifier ici\n"
                                              + strip(panels, note, static=True, decor=decor)(L) + "%\n", encoding="utf-8")
    assert seen == set(KEYS.values()), set(KEYS.values()) - seen


if __name__ == "__main__":
    main()
