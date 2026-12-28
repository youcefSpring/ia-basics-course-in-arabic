"""Diapos animées : pont, définition, calcul ligne par ligne, figure, film d'images, devinette, mission, badge."""
import math
import re

from langue import LANG, nombres, tr, virgule  # noqa: E402
from gen import T, WARN, esc, md, vis  # noqa: E402

RENDUS = {}
f_ = lambda s: md(s, LANG)
AR = LANG == "ar"
vg = tr(", ", ", ", "، ")
RET = tr("À retenir", "Remember", "تذكّر")


def mt(s):
    """Des maths LaTeX ; en français, la virgule décimale."""
    return virgule(s)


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
        v(i, rf"$\displaystyle {mt(a)}$") + " & " + v(i, rf"$\displaystyle {mt(b)}$") + " & " + v(i, r"\normalsize\color{gris}" + mot(f_(r))) + (r"\rule[-5mm]{0pt}{11.8mm}" if "dfrac" in a + b else "") for i, (a, b, r) in enumerate(sl["L"], 1)) + r"\end{tabular}"
    b = toile(rf"\node[font=\large, text width=142mm, align=flush center] at (0,22.5) {{{para(f_(sl['q']), 142)}}};" + boite(-6.5, 142, 43, c, r"\large"))
    if sl["note"]:
        b += rf"\only<{n + 1}->{{\retenir{{{RET}}}{{{f_(sl['note'])}}}}}"
    return cadre(titre, b)


def FIG(titre, dessin, ret, h=50):
    """Une figure du cours, puis (clic 2) ce qu'il faut retenir."""
    return dict(k="FIG", title=T(titre), nom=dessin, ret=ret, h=h)


@genre("FIG")
def _fig(sl, titre):
    return cadre(titre, toile(boite(1, 142, sl["h"], r"\begin{tikzpicture}[x=1mm,y=1mm,cap=round]" + nombres(sl["nom"]) + r"\end{tikzpicture}", "")) + rf"\only<2->{{\retenir{{{RET}}}{{{f_(sl['ret'])}}}}}")


def FILM(titre, *vues, h=46):
    """Une image et une note par clic : (dessin TikZ, note)."""
    return dict(k="FILM", title=T(titre), v=vues, h=h)


@genre("FILM")
def _film(sl, titre):
    n = len(sl["v"])
    return pages(titre, [toile(boite(2.5, 142, sl["h"], r"\begin{tikzpicture}[x=1mm,y=1mm]" + nombres(d) + r"\end{tikzpicture}", "")) + note(i, n, t) for i, (d, t) in enumerate(sl["v"], 1)])


def zed(x, y, w, face="joie"):
    import art
    n = art.robot_sprite(face)
    art.flush()
    return rf"\node[inner sep=0pt] at ({x},{y}) {{\includegraphics[width={w}mm]{{{n}}}}};"


def bulle(x, y, t, sens=1, w=60):
    """Bulle du robot ; sens = 1 : le robot est à gauche."""
    b = rf"\node[draw=prune!45, fill=white, line width=.8pt, rounded corners=2.5mm, inner sep=2mm, font=\small, text width={w}mm, align=flush center] (bu) at ({x},{y}) {{{para(f_(t), w)}}};"
    c, s = ("west", -1) if sens == 1 else ("east", 1)
    return b + rf"\fill[white] ([yshift=1.4mm,xshift={-s * .3}mm]bu.{c}) -- ([xshift={s * 4}mm]bu.{c}) -- ([yshift=-1.4mm,xshift={-s * .3}mm]bu.{c}) -- cycle;\draw[prune!45, line width=.8pt] ([yshift=1.4mm]bu.{c}) -- ([xshift={s * 4}mm]bu.{c}) -- ([yshift=-1.4mm]bu.{c});"


def DEVINE(question, choix, bon, pourquoi, titre=tr("Devine !", "Guess!", "خمّن!")):
    """On vote d'abord ; clic 2 : la bonne case s'allume ; clic 3 : pourquoi."""
    return dict(k="DEVINE", title=T(titre), q=question, c=choix, b=bon, p=pourquoi)


@genre("DEVINE")
def _devine(sl, titre):
    u, n = -1 if AR else 1, len(sl["c"])
    w = 44 if n == 3 else 60
    s = rf"\node[font=\large, text width=140mm, align=flush center] at (0,18.5) {{{para(f_(sl['q']), 140)}}};"
    for i, c in enumerate(sl["c"]):
        x, col = u * (i - (n - 1) / 2) * (w + 5), ["prune", "soleil", "rose"][i]
        def b(coul, op):
            return (rf"\node[draw={coul}, fill={coul}!{14 if op else 5}, line width={1.8 if op else 1}pt, rounded corners=3mm, minimum width={w}mm, minimum height=19mm, inner sep=1.5mm, text width={w - 5}mm, align=flush center, font=\large\bfseries, text={'encre' if op else 'gris!60'}] at ({x},-1) {{{para(f_(c), w - 5)}}};"
                    rf"\node[circle, fill={coul}, text=white, font=\small\bfseries, minimum size=6.5mm, inner sep=0pt] at ({x},8.7) {{{'ABC'[i]}}};")
        s += rf"\only<1>{{{b(col, 1)}}}\only<2->{{{b('menthe', 1) if i == sl['b'] else b('gris', 0)}}}"
    s += rf"\only<1>{{{zed(-u * 38, -20.5, 14, 'pense')}{bulle(u * 6, -20, tr('Vote avec ta main, puis on calcule !', 'Vote with your hand, then we calculate!', 'صوّت بيدك، ثم نحسب!'), u, 66)}}}"
    s += rf"\only<2->{{{zed(-u * 38, -20.5, 14, 'wow')}{bulle(u * 6, -20, tr('La bonne réponse est ', 'The right answer is ', 'الجواب الصحيح هو ') + '**' + 'ABC'[sl['b']] + tr('** !', '**!', '**!') if LANG != 'en' else 'The right answer is **' + 'ABC'[sl['b']] + '**!', u, 66)}}}"
    return cadre(titre, toile(s) + rf"\only<3->{{\retenir{{{tr('Pourquoi', 'Why', 'لماذا')}}}{{{f_(sl['p'])}}}}}")


def TOI(q, r):
    """Mini-exercice : la question, on cherche, puis la réponse (clic 2)."""
    return dict(k="TOI", title=T(tr("À toi !", "Your turn!", "دورك!")), q=q, r=r)


@genre("TOI")
def _toi(sl, titre):
    u = -1 if AR else 1
    s = rf"\node[draw=prune!50, fill=lavande!55, line width=1pt, rounded corners=3mm, minimum width=106mm, minimum height=24mm, inner sep=0pt] at ({u * 17},12) {{}};\node[font=\large, inner sep=0pt, text width=98mm, align=flush center] at ({u * 17},12) {{{para(f_(sl['q']), 98)}}};"
    s += rf"\fill[lavande!55] ({-u * 35.7},14) -- ({-u * 40},11) -- ({-u * 35.7},8) -- cycle;\draw[prune!50, line width=1pt] ({-u * 36},14) -- ({-u * 40},11) -- ({-u * 36},8);"
    s += rf"\only<1>{{{zed(-u * 54, 6, 25, 'pense')}\node[text=gris, font=\normalsize] at ({u * 17},-14) {{{mot(tr('Une minute, papier et crayon…', 'One minute, pencil and paper…', 'دقيقة واحدة، ورقة وقلم…'))}}};}}"
    s += rf"\only<2->{{{zed(-u * 54, 6, 25, 'fier')}\node[draw=menthe!60, fill=menthe!8, line width=1pt, rounded corners=3mm, minimum width=106mm, minimum height=22mm] at ({u * 17},-15) {{}};\node[font=\large, inner sep=0pt, text width=98mm, align=flush center] at ({u * 17},-15) {{{para(f_(sl['r']), 98)}}};}}"
    return cadre(titre, toile(s))


def MISSION(n, buts):
    """La carte de la saison (10 niveaux) et les buts de l'épisode."""
    return dict(k="MISSION", title=T(tr("Ta mission", "Your mission", "مهمّتك")), n=n, buts=buts)


def niveaux(n, y, fini=False):
    u, s = -1 if AR else 1, rf"\draw[lavande!60!prune, line width=2.2pt, dash pattern=on 0pt off 4pt, line cap=round] (-62,{y}) -- (62,{y});"
    coche = r"{\footnotesize\faCheck}"
    for i in range(1, 11):
        x = u * (i - 5.5) * 13.6
        f = i < n or fini
        c, t, z = ("menthe", "white", 7.5) if f else ("rose", "white", 10.5) if i == n else ("lavande", "prune", 7.5)
        s += rf"\node[circle, fill={c}, draw=white, line width=1pt, text={t}, minimum size={z}mm, inner sep=0pt, font=\small\bfseries] at ({x:.1f},{y}) {{{coche if f else i}}};"
    return s


@genre("MISSION")
def _mission(sl, titre):
    u, n = -1 if AR else 1, sl["n"]
    s = niveaux(n, 9.5) + zed(u * (n - 5.5) * 13.6, 21, 11.5)
    ico = ["faBullseye", "faPuzzlePiece", "faTrophy"]
    for i, b in enumerate(sl["buts"]):
        y, c = -5 - 11.5 * i, ["prune", "rose", "menthe"][i]
        s += rf"\visible<{i + 1}->{{\node[draw={c}!55, fill={c}!7, line width=.9pt, rounded corners=2.5mm, minimum width=122mm, minimum height=9.5mm] at ({u * 6},{y}) {{}};\node[circle, fill={c}, text=white, minimum size=9.5mm, inner sep=0pt, font=\large] at ({-u * 62},{y}) {{\{ico[i]}}};\node[inner sep=0pt, font=\normalsize, text width=118mm, align=flush center] at ({u * 6},{y}) {{{para(f_(b), 118)}}};}}"
    return cadre(titre, toile(s))


def BADGE(n, nom, icone, acquis, suite):
    """Fin d'épisode : le badge gagné, ce que je sais faire, la suite."""
    return dict(k="BADGE", title=T(tr("Badge gagné !", "Badge unlocked!", "ربحت شارة!")), n=n, nom=nom, i=icone, a=acquis, s=suite)


@genre("BADGE")
def _badge(sl, titre):
    u, n = -1 if AR else 1, sl["n"]
    x = -u * 48
    ray = "".join(rf"\draw[soleil!55, line width=1.6pt, line cap=round] ({x + 17.5 * math.cos(a):.1f},{6 + 17.5 * math.sin(a):.1f}) -- ({x + 20.5 * math.cos(a):.1f},{6 + 20.5 * math.sin(a):.1f});" for a in (k * math.tau / 16 for k in range(16)))
    s = ray + rf"\shade[inner color=soleil!25, outer color=soleil!85] ({x},6) circle (15.5);\fill[white] ({x},6) circle (12.8);\node[text=prune, font=\fontsize{{30}}{{30}}\selectfont] at ({x},6) {{\{sl['i']}}};\node[fill=prune, text=white, rounded corners=1.5mm, font=\bfseries\small, inner xsep=3mm, inner ysep=1mm] at ({x},-14) {{{mot(sl['nom'])}}};"
    for i, b in enumerate(sl["a"]):
        y = 18.5 - 11.5 * i
        s += rf"\visible<{i + 2}->{{\node[draw=menthe!55, fill=menthe!7, rounded corners=2.5mm, minimum width=88mm, minimum height=9.5mm] at ({u * 27},{y}) {{}};\node[circle, fill=menthe, text=white, minimum size=6mm, inner sep=0pt, font=\footnotesize] at ({-u * 17},{y}) {{\faCheck}};\node[inner sep=0pt, font=\normalsize, text width=76mm, align=flush center] at ({u * 30},{y}) {{{para(f_(b), 76)}}};}}"
    k = len(sl["a"]) + 2
    s += rf"\visible<{k}->{{{zed(-u * 22, -27.5, 15, 'fier' if n == 10 else 'joie')}{bulle(u * 28, -27, sl['s'], u, 76)}}}"
    return cadre(titre, toile(s))
