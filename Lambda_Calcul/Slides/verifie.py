"""Vérifie toutes les diapos. Le moindre pas faux arrête la construction (code de sortie différent de 0).

1. Importer les chapitres lance déjà les contrôles de calcul.py et anime.py (chaque pas, chaque ligne).
2. Chaque réduction montrée est relue ici d'une AUTRE façon : tous les noms sont dépliés, puis on compare
   avec toutes les réductions possibles données par le réducteur du cours (../verification/lam.py).
3. On vérifie que le contrôle marche : des pas faux exprès doivent être refusés.
4. On cherche dans les textes les mots qui sautent une étape."""
import re
import sys
from pathlib import Path

import gen
sys.modules.setdefault("gen", gen)
import calcul as c  # noqa: E402
from calcul import A, L, V, _db, deplie, lam  # noqa: E402

chapitres = gen.chapitres()
import content_court  # noqa: E402, F401  (le diaporama court)
erreurs = []


# ---------------------------------------------------------------- 2. deuxième lecture
def une_etape(t):
    """Tous les termes obtenus par UNE étape β, n'importe où dans t (substitution du cours)."""
    if isinstance(t, A):
        if isinstance(t.f, L):
            yield lam.subst(t.f.b, t.f.v, t.a)
        for x in une_etape(t.f):
            yield A(x, t.a)
        for x in une_etape(t.a):
            yield A(t.f, x)
    elif isinstance(t, L):
        for x in une_etape(t.b):
            yield L(t.v, x)


def une_eta(t):
    if isinstance(t, A):
        for x in une_eta(t.f):
            yield A(x, t.a)
        for x in une_eta(t.a):
            yield A(t.f, x)
    elif isinstance(t, L):
        if isinstance(t.b, A) and isinstance(t.b.a, V) and t.b.a.n == t.v and t.v not in lam.fv(t.b.f):
            yield t.b.f
        for x in une_eta(t.b):
            yield L(t.v, x)


def relit(op, a, b):
    if op == "+":                               # nombres de tous les jours : même valeur
        val = lambda t: re.sub(r"\d+", "N", c.ecrit(t)) if "λ" in c.ecrit(t) else sum(map(int, re.findall(r"#(\d+)", c.ecrit(t))))
        return "λ" in c.ecrit(a) or val(a) == val(b)
    if op == "β":
        return any(_db(x) == _db(b) for x in une_etape(a))
    if op == "η":
        return any(_db(x) == _db(b) for x in une_eta(a))
    return _db(a) == _db(b)                     # α, δ, = : même terme, aux noms près


relus = 0
for titre, termes, ops, defs, boucle in c.JOURNAL:
    for i, op in enumerate(ops):
        a, b = termes[i], termes[i + 1]
        if op != "+":
            a, b = deplie(c.ecrit(a), defs), deplie(c.ecrit(b), defs)
        relus += 1
        if not relit(op, a, b):
            erreurs.append(f"{titre}, pas {i + 1} ({op}) : {c.ecrit(termes[i])} -> {c.ecrit(termes[i + 1])}")

# ---------------------------------------------------------------- 3. des pas faux exprès
FAUX = [("β", "(λx. x x) a", "a", None, "une copie oubliée"),
        ("β", "(λx y. x) y", "λy. y", None, "une capture"),
        ("β", "(λx. z) ((λy. y) a)", "z", "applicative", "la mauvaise stratégie"),
        ("β", "(λx. x x) ((λy. y) z)", "(λx. x x) z", "normale", "la mauvaise stratégie"),
        ("β", "(λx. λx. x) a", "λx. a", None, "une variable liée remplacée"),
        ("α", "λx. x y", "λy. y y", None, "un mauvais renommage"),
        ("η", "λx. x x", "x", None, "une fausse η-réduction"),
        ("δ", "NOT TRUE", "(λb. b TRUE FALSE) TRUE", None, "une fausse définition")]
for op, a, b, strat, quoi in FAUX:
    try:
        c.pas(op, a, b, strat=strat)
        erreurs.append(f"le contrôle laisse passer {quoi} : {a} -> {b}")
    except c.Faux:
        pass
    if strat is None and relit(op, deplie(a), deplie(b)):
        erreurs.append(f"la deuxième lecture laisse passer {quoi} : {a} -> {b}")

# ---------------------------------------------------------------- 4. les mots interdits
for f in sorted(Path(__file__).resolve().parent.glob("content_c*.py")):
    for i, l in enumerate(f.read_text().split("\n"), 1):
        for mot in ("...", "…", "de même", "et ainsi de suite", "etc.", "\\dots", "\\ldots"):
            if mot in l:
                erreurs.append(f"{f.name}:{i} : « {mot} » saute une étape")

if erreurs:
    print("\n".join(["ERREURS :"] + erreurs))
    sys.exit(1)
n = c.COMPTE
print(f"Vérifié : {len(c.JOURNAL)} réductions ({relus} pas, lus deux fois), {n['lignes']} lignes de calcul, "
      f"{n['types']} types, {n['affirmations']} affirmations, {len(FAUX)} pas faux bien refusés.")
