"""Diapos propres à ce module : pont, définition, calcul ligne par ligne, figure, tables animées (TABS), requête et son vrai résultat (REQ)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "outils"))
import base  # noqa: E402
from langue import LANG, alg, noms, tr  # noqa: E402
from gen import T, WARN, code_pic, esc, md, screen_pic, vis  # noqa: E402

RENDUS = {}
f_ = lambda s: md(s, LANG)
AR = LANG == "ar"
vg = tr(", ", ", ", "، ")
RET = tr("À retenir", "Remember", "تذكّر")


def mt(s):
    """§algèbre§ ou des maths LaTeX."""
    return re.sub(r"§([^§]+)§", lambda m: alg(m[1]), s)


def para(s, w):
    """Un texte centré dans un dessin ; en arabe il va de droite à gauche."""
    return rf"\begin{{minipage}}{{{w}mm}}\centering\setRTL {s}\end{{minipage}}" if AR else s


def mot(s):
    return rf"\RTLt{{{s}}}"


def genre(k):
    def deco(f):
        RENDUS[k] = f
        return f
    return deco


def rendre(sl, L, titre):
    return RENDUS[sl["k"]](sl, titre)


def toile(s):
    s = "\\begin{tikzpicture}[remember picture, overlay, x=1mm, y=1mm, shift={([yshift=-42.75mm]current page.north)}]\n" + s + "\n\\end{tikzpicture}"
    return "\\LTRt{\\sensG " + s + "}" if AR else s


def note(k, n, t):
    if vis(t) > 165:
        WARN.append(f"note trop longue ({vis(t)}) : {t}")
    return rf"\noteetape{{{k}}}{{{n}}}{{{f_(t)}}}"


def cadre(titre, corps):
    return rf"\begin{{frame}}[t]{{{titre}}}" + "\n" + corps + "\n\\end{frame}\n"


def pages(titre, corps):
    return cadre(titre, "\n".join(f"\\only<{i}>{{%\n{p}}}" for i, p in enumerate(corps, 1)))


def boite(y, w, h, corps, font=r"\normalsize"):
    return rf"\node[inner sep=0pt] at (0,{y}) {{\adjustbox{{max width={w}mm, max totalheight={h}mm}}{{{font}{corps}}}}};"


def PART(n, titre, sous):
    return dict(k="PART", title=T(titre), n=n, sous=sous)


@genre("PART")
def _part(sl, titre):
    s = (rf"\node[text=lavande!60!prune, font=\fontsize{{60}}{{60}}\selectfont\bfseries] at (0,14) {{{sl['n']}}};\node[text=prune, font=\huge\bfseries] at (0,-8) {{{mot(titre)}}};"
         rf"\node[text=gris, font=\large] at (0,-20) {{{mot(f_(sl['sous']))}}};")
    return "\\begin{frame}[plain]\n" + toile(s) + "\n\\end{frame}\n"


def couleurs(l):
    """[c:x] en rouge, [m:x] en vert, [b:x] en bleu : même couleur à gauche et à droite = même chose."""
    if l.isascii() and AR:
        return r"\LTRv{\ttfamily " + esc(l) + "}"
    out = ""
    for q in re.split(r"(\[[cmb]:[^\]]*\])", l):
        t = q[3:-1] if re.match(r"\[[cmb]:", q) else q
        t = t.replace("%", r"\%").replace("_", r"\_") if AR else esc(t).replace(" ", "~")
        out += rf"{{\color{{{dict(c='corail', m='menthe!70!black', b='bleu!85!black')[q[1]]}}}\bfseries {t}}}" if re.match(r"\[[cmb]:", q) else t
    return out


def PONT(titre, c, m, lien, gauche=tr("Je connais", "I know", "أعرف"), droite=tr("Le mot nouveau", "The new word", "الكلمة الجديدة")):
    """À gauche ce qui est connu, à droite la même chose en maths (clic 2), puis le lien (clic 3)."""
    return dict(k="PONT", title=T(titre), c=c, m=m, lien=lien, g=gauche, d=droite)


@genre("PONT")
def _pont(sl, titre):
    def bo(x, mot_, col, fond, corps):
        mot_ = mot(mot_)
        return (rf"\node[draw={col}!60, fill={fond}, line width=.9pt, rounded corners=2.5mm, minimum width=66mm, minimum height=42mm] at ({x},-1) {{\adjustbox{{max width=60mm, max totalheight=33mm}}{{{corps}}}}};"
                rf"\node[fill={col}, text=white, rounded corners=1.2mm, inner xsep=2.5mm, inner ysep=.8mm, font=\footnotesize\bfseries] at ({x},20) {{{mot_}}};")
    g = (r"\normalsize\begin{tabular}{@{}r@{}}" if AR and not all(l.isascii() for l in sl["c"]) else r"\ttfamily\normalsize\begin{tabular}{@{}l@{}}") + r"\\[1mm] ".join(mot(couleurs(l)) for l in sl["c"]) + r"\end{tabular}"
    d = r"\Large\renewcommand{\arraystretch}{1.35}\begin{tabular}{@{}c@{}}" + r"\\ ".join(f"$\\displaystyle {mt(l)}$" for l in sl["m"]) + r"\end{tabular}"
    u = -1 if AR else 1            # en arabe, on commence à droite
    s = bo(-39 * u, sl["g"], "gris", "white", g)
    s += rf"\visible<2->{{\draw[-{{Stealth[length=3.4mm]}}, line width=2pt, prune] ({-4.5 * u},-1) -- ({4.5 * u},-1);{bo(39 * u, sl['d'], 'prune', 'lavande!45', d)}}}"
    return cadre(titre, toile(s) + rf"\only<3->{{\retenir{{{tr('Le lien', 'The link', 'الرابط')}}}{{{f_(sl['lien'])}}}}}")


def DEF(titre, idee, formule, lire):
    """D'abord l'idée en mots, puis la règle (clic 2), puis comment la lire (clic 3)."""
    return dict(k="DEF", title=T(titre), i=idee, f=formule, r=lire)


@genre("DEF")
def _def(sl, titre):
    f = sl["f"] if isinstance(sl["f"], (list, tuple)) else [sl["f"]]
    b = r"\begin{tabular}{@{}l@{}}" + r"\\ ".join(f"$\\displaystyle {mt(x)}$" for x in f) + r"\end{tabular}"
    s = (rf"\node[font=\large, text width=138mm, align=flush center] at (0,17) {{{para(f_(sl['i']), 138)}}};"
         rf"\visible<2->{{\node[draw=prune!40, fill=lavande!45, rounded corners=2.5mm, minimum width=140mm, minimum height=28mm] at (0,-5) {{\adjustbox{{max width=132mm, max totalheight=23mm}}{{\LARGE\renewcommand{{\arraystretch}}{{1.25}}{b}}}}};}}"
         rf"\visible<3->{{\node[text=gris, font=\normalsize, text width=140mm, align=flush center] at (0,-28) {{{para(f_(sl['r']), 140)}}};}}")
    return cadre(titre, toile(s))


def SOL(titre, question, *L, note=None):
    """La question, puis une ligne de calcul par clic : (gauche, signe et droite, raison)."""
    if len(L) > 6:
        raise SystemExit(f"trop de lignes : {titre}")
    return dict(k="SOL", title=T(titre), q=question, L=L, note=note)


@genre("SOL")
def _sol(sl, titre):
    n = len(sl["L"])
    v = lambda i, t: rf"\visible<{i + 1}->{{{t}}}"
    c = r"\renewcommand{\arraystretch}{1.45}\begin{tabular}{@{}r@{\ }l@{\hspace{9mm}}l@{}}" + r"\\ ".join(
        v(i, rf"$\displaystyle {mt(a)}$") + " & " + v(i, rf"$\displaystyle {mt(b)}$") + " & " + v(i, r"\normalsize\color{gris}" + mot(f_(r))) for i, (a, b, r) in enumerate(sl["L"], 1)) + r"\end{tabular}"
    b = toile(rf"\node[font=\large, text width=142mm, align=flush center] at (0,22.5) {{{para(f_(sl['q']), 142)}}};" + boite(-6.5, 142, 43, c, r"\large"))
    if sl["note"]:
        b += rf"\only<{n + 1}->{{\retenir{{{RET}}}{{{f_(sl['note'])}}}}}"
    return cadre(titre, b)


def FIG(titre, dessin, ret, h=50):
    """Une figure du cours, puis (clic 2) ce qu'il faut retenir."""
    return dict(k="FIG", title=T(titre), nom=dessin, ret=ret, h=h)


@genre("FIG")
def _fig(sl, titre):
    return cadre(titre, toile(boite(1, 142, sl["h"], r"\begin{tikzpicture}[x=1mm,y=1mm,cap=round]" + re.sub(r"§([^§]+)§", lambda m: "$" + alg(m[1]) + "$", sl["nom"]) + r"\end{tikzpicture}", "")) + rf"\only<2->{{\retenir{{{RET}}}{{{f_(sl['ret'])}}}}}")


def TABS(titre, *etapes, h=48):
    """Des tables côte à côte (écriture de base.scene) ; une scène et une note par clic."""
    return dict(k="TABS", title=T(titre), e=etapes, h=h)


@genre("TABS")
def _tabs(sl, titre):
    p = []
    for i, (sc, t) in enumerate(sl["e"], 1):
        x = r"\hspace{4mm}".join(rf"\begin{{tabular}}{{@{{}}c@{{}}}}{y}\end{{tabular}}" for y in base.scene(sc))
        p.append(toile(boite(1.5, 142, sl["h"], x)) + note(i, len(sl["e"]), t))
    return pages(titre, p)


suite = [""]          # ce qui a déjà été exécuté dans ce diaporama (option suite=True)


def REQ(titre, sql, *notes, algebre=None, ret=None, avec=False, erreur=False, avant=""):
    """Une requête et son vrai résultat. notes : (ligne, texte), une par clic, puis le résultat au dernier clic.
    Sans note : le code (commenté), puis le résultat au clic 2, puis « à retenir ». avec : après les requêtes précédentes."""
    sql, avant = noms(sql.strip("\n")), noms(avant)
    r = base.executer(sql, suite[0] if avec else avant)
    if bool(r["err"]) != erreur:
        raise SystemExit(f"{titre} : {r['err']}\n{sql}")
    if not erreur:
        suite[0] = (suite[0] if avec else avant) + "\n" + sql
    return dict(k="REQ", title=T(titre), sql=sql, r=r, n=notes, alg=algebre, ret=ret)


def coupe(s, n):
    """Un long message d'erreur sur plusieurs lignes."""
    o = [""]
    for m in s.split(" "):
        if len(o[-1]) + len(m) >= n and o[-1]:
            o.append("  ")
        o[-1] += ("" if o[-1].strip() == "" else " ") + m
    return o


@genre("REQ")
def _req(sl, titre):
    L, r = sl["sql"].split("\n"), sl["r"]
    long, haut = max(map(len, L)), 47 if not sl["alg"] else 38
    y0 = 25 if not sl["alg"] else 16
    msg = [x for m in r["msg"] if m for x in m.split("\n")] + ([r["err"]] if r["err"] else [])
    tabs = r"\\[2mm]".join(base.tableau(t, taille=r"\small") for t in r["tables"][-2:])
    if len(L) > 12:
        raise SystemExit(f"code trop long : {titre}")
    if long > 78:
        WARN.append(f"ligne de code trop longue ({long}) : {titre}")
    larg = max((sum(max(len(l[j] or "NULL") for l in q) * 1.75 + 4.5 for j in range(len(q[0]))) for q in r["tables"]), default=0)
    cote = not r["err"] and long <= (46 if msg else 50) and larg <= 144 - long * 1.75 - 16 + 14          # résultat à droite, sinon en dessous
    if msg and not r["err"] and not cote:
        msg = list(dict.fromkeys(m for m in msg if not m.startswith("Records")))
    w = max(60, min(144, long * 1.75 + 12)) if cote else 144
    def page(cur, res):
        cp, ch = code_pic(L, -72, 0, w, cur=cur, badge="SQL")
        k = min(1, (haut if cote else haut - 17) / ch)
        s = rf"\begin{{scope}}[shift={{(0,{y0})}}, yscale={k:.3f}]{cp}\end{{scope}}"
        if sl["alg"]:
            s += rf"\node[draw=prune!40, fill=lavande!45, rounded corners=2mm, minimum width=144mm, minimum height=7.5mm, inner sep=0pt] at (0,21.7) {{\adjustbox{{max width=138mm}}{{$\displaystyle {alg(sl['alg'])}$}}}};"
        if res:
            hc = ch * k
            if cote:
                x, lw, yy, lh = -72 + w + (144 - w) / 2 + 1.5, 144 - w - 4, y0 - haut / 2, haut
            else:
                x, lw, yy, lh = 0, 142, (y0 - hc + y0 - haut) / 2 - 1, haut - hc - 3
            if r["tables"]:
                s += rf"\node[inner sep=0pt] at ({x:.1f},{yy:.1f}) {{\adjustbox{{max width={lw:.1f}mm, max totalheight={lh:.1f}mm}}{{\begin{{tabular}}{{@{{}}c@{{}}}}{tabs}\end{{tabular}}}}}};"
            else:
                q = [z for m in msg for z in coupe(m, int((lw - 8) / 1.9))]
                h = min(lh, 13 + 3.9 * len(q))
                s += screen_pic(q, x - lw / 2, yy + h / 2, lw, h)
        return toile(s)
    N = sl["n"]
    if N:
        p = [page(i, False) + note(a, len(N) + 1, t) for a, (i, t) in enumerate(N, 1)]
        p.append(page(None, True) + note(len(N) + 1, len(N) + 1, sl["ret"] or tr("Voici la vraie réponse de MySQL.", "Here is the real answer of MySQL.", "هذا هو جواب \\LTRv{MySQL} الحقيقي.")))
        return pages(titre, p)
    p = [page(None, False), page(None, True)]
    ret = rf"\retenir{{{RET}}}{{{f_(sl['ret'])}}}" if sl["ret"] else ""
    return cadre(titre, rf"\only<1>{{{p[0]}}}\only<2->{{{p[1]}}}" + (rf"\only<3->{{{ret}}}" if ret else ""))
