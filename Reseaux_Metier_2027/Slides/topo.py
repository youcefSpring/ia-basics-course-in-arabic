"""Schémas de réseau (TikZ) : topo(noeuds, liens). Un numéro d'étape = le clic qui montre l'élément.

noeuds : {id: (x, y, genre, étiquette[, sous-étiquette[, étape]])}, en mm (0..144 ; y vers le bas, négatif).
liens  : (a, b, étiquette[, étape[, couleur[, style TikZ]]]). Étiquette : str (latin) ou T."""
from gen import T, md, tx, esc, _lab

ICO = {"router": ("faRoute", "prune"), "switch": ("faNetworkWired", "rose"), "pc": ("faDesktop", "gris"),
       "laptop": ("faLaptop", "gris"), "server": ("faServer", "menthe"), "cloud": ("faCloud", "soleil"),
       "ap": ("faWifi", "soleil"), "fw": ("faShield*", "corail"), "phone": ("faPhone", "gris"),
       "mobile": ("faMobile*", "gris"), "printer": ("faPrint", "gris"), "camera": ("faVideo", "gris"),
       "vm": ("faCube", "menthe"), "user": ("faUser", "gris"), "bad": ("faUserSecret", "corail"), "site": ("faBuilding", "prune")}


def topo(nodes, links, h=46, zones=()):
    """zones : (x1, y1, x2, y2, couleur, étiquette)."""
    def f(L):
        s = ["\\noindent\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]", f"\\useasboundingbox (0,0) rectangle (144,{-h});"]
        for x1, y1, x2, y2, c, lab in zones:
            s.append(f"\\draw[{c}, fill={c}!6, dashed, rounded corners=2mm] ({x1},{y1}) rectangle ({x2},{y2});")
            s.append(f"\\node[font=\\scriptsize\\bfseries, text={c}, anchor=north {'east' if x1 > 72 else 'west'}] at ({x2 - .5 if x1 > 72 else x1 + .5},{y1 - .5}) {{{_lab(lab, L)}}};")
        for ln in links:
            a, b, lab, st, col, sty = (list(ln) + [None, 1, "gris", ""][len(ln) - 2:])[:6]
            (xa, ya), (xb, yb) = nodes[a][:2], nodes[b][:2]
            s.append(f"\\draw[{col}, line width=1.2pt, {sty}{',' if sty else ''} visible on=<{st}->] ({xa},{ya}) -- ({xb},{yb});")
            if lab:
                s.append(f"\\node[fill=creme, inner sep=0.6mm, font=\\scriptsize\\bfseries, text={col if col != 'gris' else 'encre'}, visible on=<{st}->] at ({(xa + xb) / 2:.1f},{(ya + yb) / 2:.1f}) {{{_lab(lab, L)}}};")
        for n in nodes.values():
            x, y, kind, lab, sub, st = (list(n) + [None, 1][len(n) - 4:])[:6]
            fond = "" if any(x1 <= x <= x2 and y2 <= y <= y1 for x1, y1, x2, y2, *_ in zones) else "fill=creme, "
            ic, c = ICO[kind]
            s.append(f"\\node[circle, draw={c}, fill={c}!14, line width=1pt, minimum size=10mm, inner sep=0pt, text={c}, visible on=<{st}->, preaction={{fill=creme}}] at ({x},{y}) {{\\large\\{ic}}};")
            s.append(f"\\node[font=\\footnotesize\\bfseries, text=encre, anchor=north, inner sep=0.5mm, {fond}visible on=<{st}->] at ({x},{y - 5.8}) {{{_lab(lab, L)}}};")
            if sub:
                s.append(f"\\node[font=\\scriptsize{chr(92) + 'ttfamily' if isinstance(sub, str) else ''}, text=gris, anchor=north, visible on=<{st}->] at ({x},{y - 9.3}) {{{_lab(sub, L)}}};")
        s.append("\\end{tikzpicture}}")
        return "\n".join(s)
    return f
