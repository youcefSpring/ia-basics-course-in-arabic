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

KEYS = {"Le PFE de Yacine": "pfe", "Le rançongiciel": "rancongiciel", "Le SMS « Vous avez gagné »": "sms",
        "Le code WhatsApp à 6 chiffres": "code", "L'espion du Wi-Fi": "wifi",
        "Ali, Bilal et l'espion": "espion", "Le cadenas de Bilal": "cadenas", "Signer un diplôme": "diplome"}
# scènes de vie.py reprises dans le cours
VIE_COURS = ["concepts", "objectifs", "malwares", "etapes", "classer", "types", "defense",
             "familles", "symetrique", "hachage", "signature", "certificat", "pki"]
# Mots différents entre les diapos et le cours : {langue: [(diapo, cours)]}
MOTS = {"ar": [("**المفتاح العام**", "**المفتاح العمومي**"), ("بالمفتاح **العام**", "بالمفتاح **العمومي**"), ("المفتاح العام", "المفتاح العمومي"),
               ("الحماية المتعددة الطبقات", "الدفاع في العمق"), ("**التبديل**", "**الإبدال**"), ("**تحليل الشفرة**", "**تحليل الشفرات**")]}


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
    for n in (1, 2):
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
    # scènes de la vie de tous les jours : \\histoire{vie-<clé>}
    from vie import VIE
    for k in VIE_COURS:
        _, decor, note, cases = VIE[k]
        for L in gen.LANGS:
            (HERE.parent / "Courses" / L / "histoires" / f"vie-{k}.tex").write_text(
                "% Généré par Slides/stories_course.py : ne pas modifier ici\n"
                + strip(cases, note, cap_h=12, static=True, decor=decor)(L) + "%\n", encoding="utf-8")
    assert seen == set(KEYS.values()), set(KEYS.values()) - seen


if __name__ == "__main__":
    main()
