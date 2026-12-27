"""Écrit ../figures/*.tex : dessins, tables de transition, lectures de mots, calculs. Rien n'est recopié à la main."""
import re
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from exemples import AF, AP, MT
from langue import tr
from machines import EPS

RACINE = OUT = Path(__file__).resolve().parent.parent / "figures"


def n(e):
    """Nom d'état en LaTeX."""
    if e == "∅":
        return r"$\emptyset$"
    if e.startswith("{"):
        return r"$\{" + ",".join(n(x)[1:-1] for x in e[1:-1].split(",")) + r"\}$"
    m = re.fullmatch(r"([a-z])(\w)", e)
    return f"${m[1]}_{m[2]}$" if m else f"${e}$" if len(e) == 1 else "$" + "".join(x + ("," if i < len(e) - 1 else "") for i, x in enumerate(e)) + "$"


def lettre(x):
    return {EPS: r"$\varepsilon$", "□": r"$\square$"}.get(x, x)


def dessin(nom, etats, init, finals, fleches, pos, opt):
    """fleches : {(p, q): [étiquettes]}"""
    s = [r"\begin{tikzpicture}[>={Stealth[length=2.4mm]}]"]
    for e, (x, y) in pos.items():
        st = "etat" + (", final" if e in finals else "") + (", depart" if e in init else "")
        s.append(rf"\node[{st}] ({ident(e)}) at ({x},{y}) {{{n(e)}}};")
    for (p, q), lab in fleches.items():
        o = opt.get((p, q))
        if o is None:
            o = "loop above" if p == q else "bend left=16" if (q, p) in fleches else ""
        elif p != q and not o:
            o = ""
        t = r"\\ ".join(rf"\ltr{{{z}}}" for z in lab)
        oo = [z.strip() for z in o.split(",") if z.strip()]
        et = [z for z in oo if z == "swap" or z.startswith("pos")]      # réglages de l'étiquette
        ar = [z for z in oo if z not in et]                             # réglages de la flèche
        s.append(rf"\draw[fleche] ({ident(p)}) edge[{','.join(ar)}] node[{','.join(['auto'] + et + ['align=center'])}] {{{t}}} ({ident(q)});")
    s.append(r"\end{tikzpicture}")
    (OUT / f"{nom}.tex").write_text("\n".join(s) + "%\n", encoding="utf-8")


def ident(e):
    return "n" + re.sub(r"\W", "x", e)


def tab(nom, entete, lignes):
    c = "|" + "c|" * len(entete)
    s = [r"\begin{tabular}{" + c + r"}\hline", " & ".join(rf"\ras{{{h}}}" for h in entete) + r" \\ \hline"]
    s += [" & ".join(l) + r" \\ \hline" for l in lignes]
    (OUT / f"{nom}.tex").write_text("\n".join(s) + "\n" + r"\end{tabular}" + "%\n", encoding="utf-8")


def marque(e, a):
    t = (r"$\to$ " if e in a.init else "") + (r"$*$ " if e in a.finals else "") + n(e)
    return tr(t, t, rf"\ltr{{{t}}}")


def tout():
    global OUT
    OUT = RACINE / tr("fr", "en", "ar")
    OUT.mkdir(parents=True, exist_ok=True)
    for nom, (a, pos, opt) in AF.items():
        f = {}
        for p, x, q in a.trans:
            f.setdefault((p, q), []).append(lettre(x))
        dessin(nom, a.etats, a.init, a.finals, {k: [", ".join(v)] for k, v in f.items()}, pos, opt)
        eps = [EPS] if any(x == EPS for _, x, _ in a.trans) else []
        cell = (lambda p, x: n(a.d(p, x)[0]) if a.d(p, x) else "--") if a.deterministe() else (lambda p, x: r"$\{" + ",".join(n(z)[1:-1] for z in a.d(p, x)) + r"\}$" if a.d(p, x) else r"$\emptyset$")
        tab(f"{nom}_t", [tr("état", "state", "الحالة")] + [lettre(x) for x in list(a.alph) + eps], [[marque(p, a)] + [cell(p, x) for x in list(a.alph) + eps] for p in a.etats])
        if not a.deterministe():
            _, l = a.determinise()
            tab(f"{nom}_d", [tr("ensemble", "set", "المجموعة")] + [lettre(x) for x in a.alph] + [tr("final ?", "final?", "نهائية؟")], [[n(e)] + [n(x) for x in li] + [tr("oui", "yes", "نعم") if fi else tr("non", "no", "لا")] for e, li, fi in l])
    for nom, (a, pos, opt) in AP.items():
        f = {}
        for p, x, s, q, y in a.trans:
            f.setdefault((p, q), []).append(f"{lettre(x)}, {s} / {lettre(y)}")
        dessin(nom, None, [a.init], a.finals, f, pos, opt)
    for nom, (a, pos, opt) in MT.items():
        f = {}
        for (p, x), (q, y, s) in a.trans.items():
            f.setdefault((p, q), []).append(f"{lettre(x)} / {lettre(y)}, {tr(s, *[{'D': 'R', 'G': 'L'}.get(s, s)] * 2)}")
        dessin(nom, None, [a.init], a.finals, f, pos, opt)


def lecture(nom, mot):
    a = AF[nom][0]
    e = a.trace(mot)
    s = n(e[0])[1:-1] + "".join(rf"\xrightarrow{{\texttt{{{x}}}}}" + n(q)[1:-1] for x, q in zip(mot, e[1:]))
    if len(e) <= len(mot):
        return f"${s}$ " + tr("puis", "then", "ثم") + f" \\textbf{{{tr('bloqué', 'stuck', 'توقّف')}}} " + tr("sur", "on", "عند") + f" \\texttt{{{mot[len(e) - 1]}}}"
    return f"${s}$" + tr(" : ", ": ", ": ") + (r"\oui" if e[-1] in a.finals else r"\non")


if __name__ == "__main__":
    tout()
