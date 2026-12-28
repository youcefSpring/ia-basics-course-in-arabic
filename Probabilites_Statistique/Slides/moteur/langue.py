"""La langue en cours (PL_LANG = fr, en ou ar), le texte trilingue ⟦français¦anglais¦arabe⟧ et les nombres."""
import os
import re
LANG = os.environ.get("PL_LANG", "fr")
# noms français des programmes C -> anglais (utilisés aussi en arabe)
MOTS = dict(w.split(":") for w in """moyenne:mean somme:sum bleu:blue gris:grey vert:green mot:word attente:waiting dedans:inside essais:trials nombre:number""".split())


def noms(s):
    return s if LANG == "fr" else re.sub(r"[A-Za-z_]\w*", lambda m: MOTS.get(m[0], m[0]), s)


def choisir(s):
    def f(m):
        p = m[1].split("¦")
        if len(p) not in (2, 3):
            raise SystemExit("2 ou 3 langues : " + m[0][:80])
        return p[min({"fr": 0, "en": 1, "ar": 2}[LANG], len(p) - 1)]
    s = re.sub(r"⟦([^⟦⟧]*)⟧", f, s)
    if "⟦" in s or "⟧" in s:
        raise SystemExit("⟦⟧ mal fermé près de : " + re.search(r".{0,60}[⟦⟧].{0,60}", s)[0])
    return s


def tr(fr, en, ar):
    return {"fr": fr, "en": en, "ar": ar}[LANG]


def virgule(s):
    """Dans une formule : 0.5 -> 0{,}5 en français."""
    return re.sub(r"(?<=\d)\.(?=\d)", "{,}", s) if LANG == "fr" else s


def nombres(s):
    r"""Dans un dessin : \nb{0.5} -> $0{,}5$."""
    return re.sub(r"\\nb\{([^}]*)\}", lambda m: "$" + virgule(m[1]) + "$", s)
