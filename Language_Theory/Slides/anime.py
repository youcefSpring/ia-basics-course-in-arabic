"""Diapos animées des machines : un clic = une étape. Tout vient de ../outils (mêmes exemples vérifiés que le cours).
LEC (automate qui lit un mot), AUTO (dessin + table), DER (dérivation + arbre qui pousse), PILE, TUR (ruban),
DET (déterminisation case par case), MOORE (tour par tour), CALC (calcul ligne par ligne), ARBRES (deux arbres), GRAM, PROG (extrait de C)."""
import re
import sys
from pathlib import Path
RAC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAC / "outils"))
import detail  # noqa: E402
import figures  # noqa: E402
import langue  # noqa: E402
from exemples import AF, AP, MT  # noqa: E402
from figures import n, ident, lettre  # noqa: E402
from gen import T, tx, md, code, esc, vis, WARN  # noqa: E402

RENDUS = {}
tt = lambda s: rf"\texttt{{{s}}}" if s else r"$\eps$"
nu = lambda s: s[1:-1]


def _T(v):
    return T(v, v, v) if isinstance(v, str) else T(*v)


def diapo(genre):
    def deco(f):
        RENDUS[genre] = f
        return f
    return deco


def boite(corps, larg=144, haut=48):
    """Dessin centré, réduit s'il dépasse ; hauteur fixe pour que rien ne bouge entre deux clics."""
    return (rf"\noindent\begin{{minipage}}[c][{haut}mm][c]{{\textwidth}}\centering\LTRt{{\sensG\adjustbox{{max width={larg}mm, max totalheight={haut}mm}}{{{corps}}}}}\end{{minipage}}")


def cadres(titre, L, pics, notes, intro=None):
    """Une image par clic + la note de l'étape dessous."""
    from gen import kid
    N = len(pics)
    s = [rf"\begin{{frame}}[t]{{{titre}}}", kid([intro], L) if intro else ""]
    for i, (p, t) in enumerate(zip(pics, notes), 1):
        s.append(f"\\only<{i}>{{%\n{p}\n\\noteetape{{{i}}}{{{N}}}{{{t}}}}}")
    return "\n".join(s) + "\n\\end{frame}\n"


# ------------------------------------------------------------------ dessins
def tikz(etats, init, finals, fl, pos, opt, ici=(), arete=None):
    """Dessin d'automate ; ici : états actifs ; arete : flèche utilisée (p, q), ou un ensemble de flèches."""
    arete = arete if isinstance(arete, set) else {arete}
    s = [r"\begin{tikzpicture}[>={Stealth[length=2.4mm]}]"]
    for e, (x, y) in pos.items():
        st = "etat" + (", final" if e in finals else "") + (", depart" if e in init else "") + (", ici" if e in ici else "")
        s.append(rf"\node[{st}] ({ident(e)}) at ({x},{y}) {{{n(e)}}};")
    for (p, q), lab in fl.items():
        o = opt.get((p, q))
        if o is None:
            o = "loop above" if p == q else "bend left=16" if (q, p) in fl else ""
        oo = [z.strip() for z in o.split(",") if z.strip()]
        et = [z for z in oo if z == "swap" or z.startswith("pos")]
        ar = [z for z in oo if z not in et] + (["passe"] if (p, q) in arete else [])
        s.append(rf"\draw[fleche] ({ident(p)}) edge[{','.join(ar)}] node[{','.join(['auto'] + et + ['align=center'])}{', textepasse' if (p, q) in arete else ''}] {{{chr(92) * 2 + ' ' if 0 else ''}{(chr(92) * 2 + ' ').join(lab)}}} ({ident(q)});")
    return "\n".join(s) + r"\end{tikzpicture}"


def dessin(quoi, nom, ici=(), arete=None):
    a, pos, opt = {"AF": AF, "AP": AP, "MT": MT}[quoi][nom]
    f = {}
    if quoi == "AF":
        for p, x, q in a.trans:
            f.setdefault((p, q), []).append(lettre(x))
        f = {k: [", ".join(v)] for k, v in f.items()}
        return tikz(a.etats, a.init, a.finals, f, pos, opt, ici, arete)
    if quoi == "AP":
        for p, x, s, q, y in a.trans:
            f.setdefault((p, q), []).append(f"{lettre(x)}, {s} / {lettre(y)}")
        pass
    else:
        for (p, x), (q, y, s) in a.trans.items():
            f.setdefault((p, q), []).append(f"{lettre(x)} / {lettre(y)}, {langue.tr(s, *[{'D': 'R', 'G': 'L'}.get(s, s)] * 2)}")
    return tikz(None, [a.init], a.finals, f, pos, opt, ici, arete)


def cases(mot, k=None, lus=0, larg=7.5, haut=""):
    """Le mot dans des cases : lues (grises), case courante (rose)."""
    s = [r"\begin{tikzpicture}[x=1mm,y=1mm]", r"\path (0,-5) (0,8.5);"]
    for i, c in enumerate(mot or "ε"):
        st = "caseici" if i == k else "caselue" if i < lus else "casemot"
        s.append(rf"\node[{st}] at ({i * larg},0) {{{lettre(c)}}};")
    if k is not None:
        s.append(rf"\draw[-{{Stealth[length=2mm]}}, rose, thick] ({k * larg},8) -- ({k * larg},4.2);")
        if haut:
            s.append(rf"\node[anchor=west, font=\small, text=rose!80!black, inner sep=1pt] at ({k * larg + 1},7) {{{haut}}};")
    return "\n".join(s) + r"\end{tikzpicture}"


# ------------------------------------------------------------------ automate fini
def LEC(titre, nom, mot, ligne=None):
    return dict(k="LEC", title=_T(titre), nom=nom, mot=mot, ligne=_T(ligne) if ligne else None)


def _lec_afn(sl, L, titre):
    """AFN : on suit l'ensemble de tous les états actifs."""
    a, mot, tr = AF[sl["nom"]][0], sl["mot"], langue.tr
    ens = lambda E: r"$\{" + ",".join(nu(n(z)) for z in sorted(E)) + r"\}$" if E else r"$\emptyset$"
    pic = lambda ici, ar, k, lus: boite(cases(mot, k, lus), haut=13) + "\n\n" + boite(dessin("AF", sl["nom"], ici, ar), haut=36)
    E = a.cloture(a.init)
    pics = [pic(E, None, 0 if mot else None, 0)]
    notes = [tr(f"Je pars de {ens(E)}.", f"I start from {ens(E)}.", f"أبدأ من {ens(E)}.")]
    for i, x in enumerate(mot):
        F = a.pas(E, x)
        pics.append(pic(F, {(p, q) for p, l, q in a.trans if p in E and l == x}, i, i))
        notes.append(tr(f"De {ens(E)}, je lis {tt(x)} et je suis **toutes** les flèches {tt(x)} : {ens(F)}.", f"From {ens(E)}, I read {tt(x)} and I follow **all** the {tt(x)} arrows: {ens(F)}.",
                        f"من {ens(E)} أقرأ {tt(x)} وأتبع **كل** أسهم {tt(x)}: {ens(F)}.").replace("**", "§"))
        E = F
    notes = [re.sub("§(.+?)§", r"\\textbf{\1}", z) for z in notes]
    ok = sorted(E & a.finals)
    pics.append(pic(E, None, None, len(mot)))
    notes.append(tr(rf"Fin du mot : {ens(E)} contient {n(ok[0])}, qui est final : \oui.", rf"End of the word: {ens(E)} holds {n(ok[0])}, which is final: \oui.", rf"انتهت الكلمة: {ens(E)} فيها {n(ok[0])} وهي نهائية: \oui.") if ok else
                 tr(rf"Fin du mot : aucun état final dans {ens(E)} : \non.", rf"End of the word: no final state in {ens(E)}: \non.", rf"انتهت الكلمة: لا توجد حالة نهائية في {ens(E)}: \non."))
    return cadres(titre, L, pics, notes, sl["ligne"])


@diapo("LEC")
def _lec(sl, L, titre):
    a, mot = AF[sl["nom"]][0], sl["mot"]
    if not a.deterministe():
        return _lec_afn(sl, L, titre)
    e = a.trace(mot)
    tr = langue.tr
    pic = lambda ici, ar, k, lus: boite(cases(mot, k, lus), haut=13) + "\n\n" + boite(dessin("AF", sl["nom"], ici, ar), haut=36)
    q = nu(n(e[0]))
    pics = [pic((e[0],), None, 0 if mot else None, 0)]
    notes = [tr(f"Je pars de l'état initial : ${q}$.", f"I start from the initial state: ${q}$.", f"أبدأ من الحالة الابتدائية: ${q}$.")]
    for i, x in enumerate(mot):
        if i + 1 >= len(e):
            pics.append(pic((e[i],), None, i, i))
            notes.append(tr(rf"Je lis {tt(x)} : aucune flèche {tt(x)} ne part de {n(e[i])}. Bloqué : \non.", rf"I read {tt(x)}: no {tt(x)} arrow leaves {n(e[i])}. Stuck: \non.",
                            rf"أقرأ {tt(x)}: لا يخرج أي سهم {tt(x)} من {n(e[i])}. توقّفت: \non."))
            return cadres(titre, L, pics, notes, sl["ligne"])
        p, r = e[i], e[i + 1]
        pics.append(pic((r,), (p, r), i, i))
        f = rf"$\delta({nu(n(p))},{tt(x)})={nu(n(r))}$"
        notes.append(tr(f"J'étais dans {n(p)}, je lis {tt(x)} : {f}.", f"I was in {n(p)}, I read {tt(x)}: {f}.", f"كنت في {n(p)}، أقرأ {tt(x)}: {f}."))
    ok, q = e[-1] in a.finals, n(e[-1])
    pics.append(pic((e[-1],), None, None, len(mot)))
    notes.append((tr(rf"Fin du mot. {q} est final (double cercle) : \oui.", rf"End of the word. {q} is final (double circle): \oui.", rf"انتهت الكلمة. {q} نهائية (دائرتان): \oui.") if ok else
                  tr(rf"Fin du mot. {q} n'est pas final (simple cercle) : \non.", rf"End of the word. {q} is not final (single circle): \non.", rf"انتهت الكلمة. {q} ليست نهائية (دائرة واحدة): \non.")))
    return cadres(titre, L, pics, notes, sl["ligne"])


def AUTO(titre, nom, *lignes, table=False, quoi="AF"):
    """Un dessin fixe (et sa table à côté) + 1 à 3 lignes."""
    return dict(k="AUTO", title=_T(titre), nom=nom, lignes=[_T(l) for l in lignes], table=table, quoi=quoi)


def _table(nom, suf="_t"):
    s = (figures.OUT / f"{nom}{suf}.tex").read_text(encoding="utf-8")
    return s.replace(r"\begin{tabular}", r"{\renewcommand{\arraystretch}{1.3}\begin{tabular}").rstrip().rstrip("%") + "}"


@diapo("AUTO")
def _auto(sl, L, titre):
    from gen import kid
    h = 47 - 7 * max(0, len(sl["lignes"]) - 1)
    d = dessin(sl["quoi"], sl["nom"])
    if sl["table"]:
        d = (rf"\begin{{minipage}}[c]{{94mm}}\centering\LTRt{{\adjustbox{{max width=92mm, max totalheight={h}mm}}{{{d}}}}}\end{{minipage}}"
             rf"\begin{{minipage}}[c]{{48mm}}\centering\small\RTLt{{\sensD\adjustbox{{max width=47mm, max totalheight={h}mm}}{{{_table(sl['nom'])}}}}}\end{{minipage}}")
        corps = rf"\noindent\begin{{minipage}}[c][{h}mm][c]{{\textwidth}}\centering\LTRt{{{d}}}\end{{minipage}}"
    else:
        corps = boite(d, haut=h)
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + kid(sl["lignes"], L) + corps + "\n\\end{frame}\n"


# ------------------------------------------------------------------ dérivation + arbre
def DER(titre, mode, regles, regles_en=None, noms=False, arbre=True, ligne=None):
    """regles : « S>aSb S>ε » (une lettre) ; noms=True : « TYPE>int » (mots ; regles_en pour en et ar)."""
    r2 = regles_en or regles
    return dict(k="DER", title=_T(titre), mode=mode, r=T(regles, r2, r2), noms=noms, arbre=arbre, ligne=_T(ligne) if ligne else None)


@diapo("DER")
def _der(sl, L, titre):
    rs, noms, tr = tx(sl["r"], L).split(), sl["noms"], langue.tr
    if noms:
        pas = [(av, i, 1, [g], D, ap) for av, i, g, D, ap in detail.pas_derivation_c(sl["mode"], rs)]
        S = lambda z: " ".join(detail.symb(x) for x in z) or r"$\eps$"
        fl = lambda g, D: S(g) + r" $\fl$ " + S(D)
    else:
        pas = [(av, i, lg, list(G), list(D), ap) for av, i, lg, G, D, ap in detail.pas_derivation(sl["mode"], rs)]
        S = lambda z: "$" + (detail.sym(z) or r"\eps") + "$"
        fl = lambda g, D: "$" + detail.sym(g) + r"\fl " + (detail.sym(D) or r"\eps") + "$"
    # arbre : (id, texte, pas d'apparition, fils)
    rac = [0, pas[0][0][0], 1, []]
    ligne, k = [rac], 0
    if sl["arbre"]:
        for num, (av, i, lg, g, D, ap) in enumerate(pas, 2):
            fils = []
            for x in D or ["ε"]:
                k += 1
                fils.append([k, x, num, []])
            ligne[i][3] = fils
            ligne[i:i + 1] = fils if D else []
    feuille, noeuds = [0.0], []
    pasx = 1.55 if noms else .95

    def place(nd, prof):
        if nd[3]:
            xs = [place(f, prof + 1) for f in nd[3]]
            x = sum(xs) / len(xs)
        else:
            x = feuille[0]
            feuille[0] += pasx
        noeuds.append((nd, x, -prof * 1.05))
        return x
    place(rac, 0)
    N = len(pas) + 1
    pics, notes = [], []
    wL = 62 if sl["arbre"] else 140
    for e in range(1, N + 1):
        form = [S(pas[0][0])] + [S(p[5]) for p in pas]
        lig = []
        for j in range(N):
            c = form[j] if j < e else r"\phantom{" + form[j] + "}"
            if j == e - 1:
                c = r"\colorbox{rose!15}{" + c + "}"
            elif j == e - 2 and False:
                c = c
            lig.append((r"$\der$" if j and j < e else "") + " & " + c)
        inter = 1.45 if N <= 6 else 1.2 if N <= 8 else 1.0
        g = (rf"{{\renewcommand{{\arraystretch}}{{{inter}}}\begin{{tabular}}{{@{{}}r@{{\ \ }}l@{{}}}}" + r" \\ ".join(lig) + r"\end{tabular}}")
        gauche = rf"\begin{{minipage}}[c]{{{wL}mm}}\LTRt{{\adjustbox{{max width={wL - 2}mm, max totalheight=47mm}}{{{g}}}}}\end{{minipage}}"
        if sl["arbre"]:
            t = [r"\begin{tikzpicture}", *(rf"\path ({x:.2f},{y:.2f}) node[opacity=0] {{x}};" for _, x, y in noeuds)]
            pos = {nd[0]: (x, y) for nd, x, y in noeuds}
            for nd, x, y in sorted(noeuds, key=lambda z: z[0][2]):
                if nd[2] > e:
                    continue
                st = ("noeud" if nd[1][0].isupper() else "feuillet") + (", rectangle, rounded corners=1mm, inner xsep=3pt" if noms and nd[1][0].isupper() else "") + (", neuf" if nd[2] == e and e > 1 else "")
                lab = r"$\eps$" if nd[1] == "ε" else detail.symb(nd[1]) if noms else nd[1]
                t.append(rf"\node[{st}] (t{nd[0]}) at ({x:.2f},{y:.2f}) {{{lab}}};")
            for nd, x, y in noeuds:
                t += [rf"\draw[gris, thick] (t{nd[0]}) -- (t{f[0]});" for f in nd[3] if f[2] <= e]
            droite = rf"\begin{{minipage}}[c]{{80mm}}\centering\adjustbox{{max width=78mm, max totalheight=47mm}}{{{chr(10).join(t)}\end{{tikzpicture}}}}\end{{minipage}}"
        else:
            droite = ""
        pics.append(rf"\noindent\begin{{minipage}}[c][48mm][c]{{\textwidth}}\LTRt{{\sensG{{}}{gauche}{droite}}}\end{{minipage}}")
        if e == 1:
            notes.append(tr(f"Je pars de l'axiome : {S(pas[0][0])}.", f"I start from the axiom: {S(pas[0][0])}.", rf"أبدأ من رمز البداية: \ltr{{{S(pas[0][0])}}}."))
        else:
            av, i, lg, g_, D, ap = pas[e - 2]
            fin = "" if e < N or any(x[0].isupper() for x in ap) else tr(" Plus de majuscule : fini.", " No capital left: done.", " لم يبقَ حرف كبير: انتهينا.")
            notes.append((tr(rf"J'applique {fl(g_, D)} : j'efface {S(g_)}, j'écris {S(D)}.", rf"I apply {fl(g_, D)}: I erase {S(g_)}, I write {S(D)}.",
                             rf"أطبّق \ltr{{{fl(g_, D)}}}: أمحو \ltr{{{S(g_)}}} وأكتب \ltr{{{S(D)}}}.") if D else
                          tr(rf"J'applique {fl(g_, D)} : j'efface {S(g_)}, je n'écris rien.", rf"I apply {fl(g_, D)}: I erase {S(g_)}, I write nothing.",
                             rf"أطبّق \ltr{{{fl(g_, D)}}}: أمحو \ltr{{{S(g_)}}} ولا أكتب شيئًا.")) + fin)
    return cadres(titre, L, pics, notes, sl["ligne"])


def ARBRES(titre, g, d, cg, cd, ligne=None, noms=False):
    """Deux arbres côte à côte (notation S(a,b)), l'un après l'autre."""
    return dict(k="ARBRES", title=_T(titre), g=_T(g), d=_T(d), cg=_T(cg), cd=_T(cd), ligne=_T(ligne) if ligne else None, noms=noms)


@diapo("ARBRES")
def _arbres(sl, L, titre):
    from gen import kid
    from importlib.util import module_from_spec, spec_from_file_location
    sp = spec_from_file_location("gen_cours", RAC / "outils" / "gen.py")
    gc = module_from_spec(sp)
    sp.loader.exec_module(gc)
    s = [rf"\begin{{frame}}[t]{{{titre}}}", kid([sl["ligne"]], L) if sl["ligne"] else ""]
    m = []
    for k, (a, c) in enumerate(((sl["g"], sl["cg"]), (sl["d"], sl["cd"])), 1):
        t = gc.arbre(tx(a, L), 1.75 if sl["noms"] else .95, sl["noms"])
        m.append(rf"\begin{{minipage}}[c]{{70mm}}\centering\visible<{k}->{{\LTRt{{\adjustbox{{max width=68mm, max totalheight=40mm}}{{{t}}}}}\\[2mm]\RTLt{{\small {md(tx(c, L), L)}}}}}\end{{minipage}}")
    if L == "ar":
        m.reverse()
    s.append(r"\noindent\begin{minipage}[c][52mm][c]{\textwidth}\centering\LTRt{" + "".join(m) + r"}\end{minipage}")
    return "\n".join(s) + "\n\\end{frame}\n"


# ------------------------------------------------------------------ pile
def PILE(titre, nom, mot, ligne=None):
    return dict(k="PILE", title=_T(titre), nom=nom, mot=mot, ligne=_T(ligne) if ligne else None)


@diapo("PILE")
def _pile(sl, L, titre):
    nom, mot, tr = sl["nom"], sl["mot"], langue.tr
    a, ch, ok = detail.calcul_pile(nom, mot)
    act = detail.actions_pile(nom, ch)
    hmax = max(3, max(len(c[2]) for c in ch))
    pics, notes = [], []
    for i, ((q, m, g), t) in enumerate(zip(ch, act)):
        lus = len(mot) - len(m)
        av = ch[i - 1] if i else None
        lu = bool(av and len(av[1]) > len(m))
        k = lus - 1 if lu else None
        st = [r"\begin{tikzpicture}[x=1mm,y=1mm]", rf"\path (-14,-8) (14,{hmax * 7 + 4});",
              rf"\draw[gris, line width=1.2pt] (-7,{hmax * 7}) -- (-7,-.5) -- (7,-.5) -- (7,{hmax * 7});"]
        for j, x in enumerate(reversed(g)):
            haut = j == len(g) - 1
            st.append(rf"\node[draw=prune!70, fill={'rose!25' if haut else 'lavande'}, minimum width=12mm, minimum height=6.2mm, inner sep=0pt, font=\ttfamily] at (0,{j * 7 + 3.2}) {{{x}}};")
        if g:
            st.append(rf"\draw[-{{Stealth[length=2mm]}}, rose, thick] (14,{len(g) * 7 - 3.8}) -- (8,{len(g) * 7 - 3.8});")
        st.append(rf"\node[font=\footnotesize, text=gris] at (0,-4.5) {{\RTLt{{{tr('la pile', 'the stack', 'المكدّس')}}}}};")
        st.append(r"\end{tikzpicture}")
        ar = (av[0], q) if av else None
        gauche = (rf"\begin{{minipage}}[c]{{104mm}}\centering{cases(mot, k, lus - (1 if lu else 0))}\par\vspace{{2mm}}"
                  rf"\adjustbox{{max width=102mm, max totalheight=32mm}}{{{dessin('AP', nom, (q,), ar)}}}\end{{minipage}}")
        droite = rf"\begin{{minipage}}[c]{{36mm}}\centering\adjustbox{{max width=34mm, max totalheight=47mm}}{{{chr(10).join(st)}}}\end{{minipage}}"
        pics.append(rf"\noindent\begin{{minipage}}[c][48mm][c]{{\textwidth}}\LTRt{{\sensG{{}}{gauche}{droite}}}\end{{minipage}}")
        notes.append((t[0].upper() + t[1:] if t[0].isascii() else t) + ".")
    pics.append(pics[-1])
    notes.append(detail.verdict_pile(a, ch, ok).strip())
    return cadres(titre, L, pics, notes, sl["ligne"])


# ------------------------------------------------------------------ machine de Turing
def TUR(titre, nom, mot, ligne=None):
    return dict(k="TUR", title=_T(titre), nom=nom, mot=mot, ligne=_T(ligne) if ligne else None)


@diapo("TUR")
def _tur(sl, L, titre):
    a = MT[sl["nom"]][0]
    ch, ok = a.calcul(sl["mot"])
    pics, notes = [], []
    for i, (q, r, p) in enumerate(ch):
        t = a.trans.get((q, r[p]))
        f, e = detail.action_ruban(a, q, r[p])
        pics.append(boite(cases(r, p, 0, haut=n(q)), haut=14) + "\n\n" + boite(dessin("MT", sl["nom"], (q,), (q, t[0]) if t else None), haut=34))
        notes.append(((f + r"\ \ " if f else "") + e + ((r" \oui." if ok else r" \non.") if i == len(ch) - 1 else "")))
    return cadres(titre, L, pics, notes, sl["ligne"])


# ------------------------------------------------------------------ déterminisation, Moore
def DET(titre, nom, ligne=None):
    return dict(k="DET", title=_T(titre), nom=nom, ligne=_T(ligne) if ligne else None)


@diapo("DET")
def _det(sl, L, titre):
    a, tr = AF[sl["nom"]][0], langue.tr
    ens = detail.ens
    d0 = a.cloture(a.init)
    eps = any(x == "ε" for _, x, _ in a.trans)
    file, vus, ordre = [d0], [d0], []
    while file:
        e = file.pop(0)
        ordre.append(e)
        for x in a.alph:
            f = a.pas(e, x)
            if f not in vus:
                vus.append(f)
                file.append(f)
    tete = [tr("ensemble", "set", "المجموعة")] + [tt(x) for x in a.alph] + [tr("final ?", "final?", "نهائية؟")]
    val = {(e, x): a.pas(e, x) for e in ordre for x in a.alph}
    connus = [d0]

    def tab(rempli, cur, lignes):
        l = []
        for e in ordre:
            la = [ens(e) if e in lignes else r"\phantom{" + ens(e) + "}"]
            for x in a.alph:
                v = ens(val[e, x])
                c = v if (e, x) in rempli else r"\phantom{" + v + "}"
                la.append(r"\cellcolor{rose!18}" + c if cur == (e, x) else c)
            fait = all((e, x) in rempli for x in a.alph)
            v = tr("oui", "yes", "نعم") if e & a.finals else tr("non", "no", "لا")
            la.append(v if fait else r"\phantom{" + v + "}")
            l.append(" & ".join(la) + r" \\ \hline")
        return (r"{\small\renewcommand{\arraystretch}{1.35}\begin{tabular}{|" + "c|" * len(tete) + "}\\hline\n" + " & ".join(rf"\ras{{{t}}}" for t in tete) + r" \\ \hline" + "\n" + "\n".join(l) + r"\end{tabular}}")

    def pic(rempli, cur, lignes, calc=""):
        A = rf"\begin{{minipage}}[c]{{72mm}}\centering\RTLt{{\sensD\adjustbox{{max width=70mm, max totalheight=30mm}}{{{tab(rempli, cur, lignes)}}}}}\end{{minipage}}"
        B = rf"\begin{{minipage}}[c]{{70mm}}\centering\sensG\adjustbox{{max width=68mm}}{{{calc}}}\end{{minipage}}"
        return (boite(dessin("AF", sl["nom"], cur[0] if cur else d0), haut=19) + "\n\n"
                + rf"\noindent\begin{{minipage}}[c][30mm][c]{{\textwidth}}\centering\LTRt{{{A}{B}}}\end{{minipage}}")
    pics = [pic(set(), None, [d0])]
    notes = [tr(rf"Départ : {ens(d0)}" + (r", avec les flèches $\eps$." if eps else ", l'état initial."), rf"Start: {ens(d0)}" + (r", with the $\eps$ arrows." if eps else ", the initial state."),
                rf"البداية: {ens(d0)}" + (r" مع أسهم $\eps$." if eps else "، الحالة الابتدائية."))]
    rempli = set()
    for e in ordre:
        for x in a.alph:
            f = val[e, x]
            rempli.add((e, x))
            brut = {q for p in e for q in a.d(p, x)}
            U = lambda z: r"\cup ".join(z)
            eq = [rf"\delta({nu(ens(e))},{tt(x)})"]
            if len(e) > 1:
                eq += [U(rf"\delta({nu(n(p))},{tt(x)})" for p in sorted(e)), U(nu(ens(a.d(p, x))) for p in sorted(e))]
            eq.append(nu(ens(brut)))
            ls = [rf"${eq[0]}$ & $=$ & ${eq[1]}$"] + [rf" & $=$ & ${z}$" for z in eq[2:]]
            if eps and brut and f != brut:
                ls.append(rf"$\eps$ & $\fl$ & ${nu(ens(f))}$")
            calc = r"{\renewcommand{\arraystretch}{1.3}\begin{tabular}{r@{\ }c@{\ }l}" + r"\\ ".join(ls) + r"\end{tabular}}"
            nouv = f not in connus
            if nouv:
                connus.append(f)
            pics.append(pic(set(rempli), (e, x), list(connus), calc))
            notes.append(tr(rf"De {ens(e)}, avec {tt(x)} : {ens(f)}. ", rf"From {ens(e)}, with {tt(x)}: {ens(f)}. ", rf"من {ens(e)} مع {tt(x)}: {ens(f)}. ")
                         + (tr(r"\textbf{Nouveau} : j'ajoute une ligne.", r"\textbf{New}: I add a row.", r"\textbf{جديدة}: أضيف سطرًا.") if nouv else tr("Déjà dans la table.", "Already in the table.", "موجودة من قبل في الجدول.")))
    pics.append(pic(set(rempli), None, list(connus), rf"\begin{{minipage}}{{60mm}}\centering\RTLt{{{tr('Tout est rempli :', 'Everything is filled:', 'امتلأ الجدول:')}}}\\[1mm]\RTLt{{\textbf{{{tr(f'{len(ordre)} états', f'{len(ordre)} states', f'عدد الحالات {len(ordre)}')}}}}}\end{{minipage}}"))
    F = [e for e in ordre if e & a.finals]
    notes.append(tr("Fini. Final = l'ensemble contient un état final : ", "Done. Final = the set contains a final state: ", "انتهينا. النهائية هي كل مجموعة فيها حالة نهائية: ") + ", ".join(ens(e) for e in F) + ".")
    return cadres(titre, L, pics, notes, sl["ligne"])


def MOORE(titre, nom, tour, ligne=None):
    """Un tour de l'algorithme de Moore : une ligne par clic, puis la coupe."""
    return dict(k="MOORE", title=_T(titre), nom=nom, tour=tour, ligne=_T(ligne) if ligne else None)


@diapo("MOORE")
def _moore(sl, L, titre):
    a, tr, k = AF[sl["nom"]][0], langue.tr, sl["tour"]
    et = a.moore()
    et.append(et[-1])
    prem = lambda P: sorted(P, key=lambda c: (c[0] in a.finals, c))
    P, P2 = prem(et[k - 1]), prem(et[k])
    num = {e: i + 1 for i, c in enumerate(P) for e in c}
    G = lambda e: f"G_{{{num[e]}}}"
    g = lambda c: r"$\{" + ",".join(c) + r"\}$"
    cols = ["soleil", "menthe", "rose", "prune", "corail"]
    etats = [e for c in P for e in c]
    pics, notes = [], []
    noms = tr(", ", ", ", "، ").join(rf"$G_{{{i + 1}}}=\{{{','.join(c)}\}}$" for i, c in enumerate(P))
    for v in range(0, len(etats) + 1):
        l = []
        for i, e in enumerate(etats):
            w = [a.d(e, x)[0] for x in a.alph]
            c = [rf"\cellcolor{{{cols[num[e] - 1]}!15}}${e}$", rf"\cellcolor{{{cols[num[e] - 1]}!15}}${G(e)}$"]
            r = [rf"$\delta({e},{tt(x)})={z}\in {G(z)}$" for x, z in zip(a.alph, w)] + ["$(" + ",".join(G(z) for z in w) + ")$"]
            c += [z if i < v else r"\phantom{" + z + "}" for z in r]
            l.append(" & ".join(c) + r" \\ \hline")
        tete = [tr("état", "state", "الحالة"), tr("groupe", "group", "المجموعة")] + [tr("avec ", "with ", "مع ") + tt(x) for x in a.alph] + ["signature" if L != "ar" else "البصمة"]
        pics.append(rf"\noindent\begin{{minipage}}[c][48mm][c]{{\textwidth}}\centering\RTLt{{\adjustbox{{max width=140mm, max totalheight=47mm}}{{\renewcommand{{\arraystretch}}{{1.45}}\begin{{tabular}}{{|{'c|' * len(tete)}}}\hline "
                    + " & ".join(rf"\ras{{{t}}}" for t in tete) + r" \\ \hline" + "\n".join(l) + r"\end{tabular}}}\end{minipage}")
        if v:
            e = etats[v - 1]
            w = [a.d(e, x)[0] for x in a.alph]
            notes.append(tr(rf"État ${e}$ : ", rf"State ${e}$: ", rf"الحالة ${e}$: ") + tr(" ; ", "; ", "؛ ").join(tr(rf"avec {tt(x)}, je vais en ${z}$, groupe ${G(z)}$", rf"with {tt(x)}, I go to ${z}$, group ${G(z)}$", rf"مع {tt(x)} أذهب إلى ${z}$ من المجموعة ${G(z)}$") for x, z in zip(a.alph, w)) + ".")
        else:
            notes.append(tr("Je nomme les groupes : ", "I name the groups: ", "أسمّي المجموعات: ") + noms + ".")
    pics.append(pics[-1])
    if P2 == P:
        notes.append(tr(r"Dans chaque groupe, mêmes signatures : rien à couper. \textbf{Fini.}", r"In each group, same signatures: nothing to split. \textbf{Done.}", r"في كل مجموعة بصمات متشابهة: لا شيء للفصل. \textbf{انتهينا.}"))
    else:
        for c in P:
            sous = [d for d in P2 if set(d) < set(c)]
            if sous:
                notes.append(tr(rf"Dans {g(c)}, les signatures sont \textbf{{différentes}} : je coupe en ", rf"In {g(c)}, the signatures are \textbf{{different}}: I split into ", rf"في {g(c)} البصمات \textbf{{مختلفة}}: أقسم إلى ")
                             + tr(" et ", " and ", " و").join(g(d) for d in sous) + ".")
                break
    return cadres(titre, L, pics, notes, sl["ligne"])


# ------------------------------------------------------------------ calcul ligne par ligne
def CALC(titre, *lignes, ligne=None, note=None):
    """lignes : (gauche, droite, raison) en maths ; un clic par ligne. gauche peut être vide."""
    return dict(k="CALC", title=_T(titre), rows=lignes, ligne=_T(ligne) if ligne else None, note=_T(note) if note else None)


@diapo("CALC")
def _calc(sl, L, titre):
    from gen import kid, retenir
    l = []
    for i, r in enumerate(sl["rows"], 1):
        g, d, w = (r + ("",))[:3] if len(r) < 3 else r[:3]
        g, d = tx(_T(g), L), tx(_T(d), L)
        w = md(tx(_T(w), L), L) if w else ""
        rel = "=" if g or i > 1 else ""
        m = re.match(r"(<|>|\\in|\\notin|\\neq|\\le|\\ge|\\Rightarrow|:|\\subseteq|\\fl|\\der)(?![a-z])\s*", d)
        if m:
            rel, d = m[1], d[m.end():]
        c = lambda z: rf"\visible<{i}->{{\only<{i}>{{\color{{rose!75!black}}}}{z}}}"
        l.append(" & ".join([c(rf"$\displaystyle {g}$"), c(f"${rel}$"), c(rf"$\displaystyle {d}$") + (r"\rule[-3.6mm]{0pt}{9.6mm}" if "frac" in d else ""), rf"\visible<{i}->{{\small\color{{gris}}\RTLt{{{w}}}}}"]))
    N = len(l)
    t = rf"{{\renewcommand{{\arraystretch}}{{{1.9 if N <= 5 else 1.55}}}\begin{{tabular}}{{r@{{\ }}c@{{\ }}l@{{\hspace{{9mm}}}}l}}" + r"\\ ".join(l) + r"\end{tabular}}"
    h = 50 - (6 if sl["ligne"] else 0)
    return (rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + (kid([sl["ligne"]], L) if sl["ligne"] else "") + boite(t, haut=h)
            + (retenir(sl["note"], L, N + 1) if sl["note"] else "") + "\n\\end{frame}\n")


# ------------------------------------------------------------------ grammaire et programmes C
def GRAM(titre, ligne, fr, en=None, note=None):
    """Encadré de règles. « -> » devient une flèche ; les noms en majuscules sont colorés."""
    e = en or fr
    return dict(k="GRAM", title=_T(titre), ligne=[_T(z) for z in (ligne if isinstance(ligne, list) else [ligne])], src=T(fr, e, e), note=_T(note) if note else None)


@diapo("GRAM")
def _gram(sl, L, titre):
    from gen import kid, retenir
    lig = tx(sl["src"], L).strip("\n").split("\n")
    out = []
    for l in lig:
        g, _, d = l.partition("->")
        f = lambda z: re.sub(r"[^\s|]+", lambda m: m[0] if m[0] == "|" else r"$\eps$" if m[0] == "ε" else detail.symb(m[0]), z.strip()).replace("|", r"\ \ $\mid$\ \ ")
        out.append(f"{f(g)} & " + (r"$\fl$" if _ else "") + f" & {f(d)}")
    t = (r"\begin{tcolorbox}[enhanced, arc=2.5mm, boxrule=.6pt, colframe=rose!40, colback=blush, width=\linewidth, left=6mm, top=2mm, bottom=2mm]"
         rf"\LTRt{{\sensG\adjustbox{{max width=122mm, max totalheight={38 - 6 * (len(sl['ligne']) - 1)}mm}}{{\renewcommand{{\arraystretch}}{{1.35}}\begin{{tabular}}{{@{{}}l@{{\ \ }}c@{{\ \ }}l@{{}}}}" + r"\\ ".join(out) + r"\end{tabular}}}\end{tcolorbox}")
    return (rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + kid(sl["ligne"], L) + "\\vspace{2mm}\n" + t + (retenir(sl["note"], L, 1) if sl["note"] else "") + "\n\\end{frame}\n")


_SORTIES = {}


def _source(nom, L):
    return (RAC / ("c_examples" if L == "fr" else "c_examples_en") / f"{nom}.c").read_text(encoding="utf-8").rstrip().split("\n")


def _sortie(nom, L):
    import subprocess
    import tempfile
    if (nom, L == "fr") not in _SORTIES:
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["gcc", "-Wall", "-Wextra", "-Werror", "-o", f"{d}/x", str(RAC / ("c_examples" if L == "fr" else "c_examples_en") / f"{nom}.c")], check=True)
            _SORTIES[nom, L == "fr"] = subprocess.run([f"{d}/x"], capture_output=True, text=True, timeout=5).stdout.rstrip()
    return _SORTIES[nom, L == "fr"]


def PROG(titre, nom, a=None, b=None, ligne=None, sortie=None, nom_en=None):
    """Lignes a à b d'un vrai programme ; sortie=True : sa vraie sortie ; sortie=(i, j) : les lignes i à j de la sortie."""
    src, out = {}, {}
    for L, f in (("fr", nom), ("en", nom_en or nom), ("ar", nom_en or nom)):
        s = [] if a is None else _source(f, L)[a - 1:b]
        marge = min((len(z) - len(z.lstrip()) for z in s if z.strip()), default=0)
        s = [z[marge:] for z in s]
        k = max((len(z.split("// ")[0].rstrip()) for z in s if "// " in z), default=0) + 2      # commentaires rapprochés
        src[L] = "\n".join(z.split("// ")[0].rstrip().ljust(k) + "// " + z.split("// ", 1)[1] if "// " in z else z for z in s)
        o = _sortie(f, L).split("\n") if sortie else []
        out[L] = "\n".join(o[sortie[0] - 1:sortie[1]] if isinstance(sortie, tuple) else o)
    return code(_T(titre), [_T(ligne)] if ligne else [], src, out if sortie else "", badge="C")


def rendre(sl, L, titre):
    langue.fixe(L)
    figures.OUT = figures.RACINE / L
    return RENDUS[sl["k"]](sl, L, titre)
