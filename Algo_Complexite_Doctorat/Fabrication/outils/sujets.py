"""Inventaire des épreuves lues -> figures/themes.tex (graphique) et figures/sources.tex (tableau).
Thèmes : B boucles et Landau, R récurrences, T tris, C recherche et tableaux, D diviser pour régner, L listes piles files,
A arbres ABR tas, M matrices creuses, G graphes, N P/NP et heuristiques, P prog. dynamique ou retour arrière, E nombres (premiers, Fibonacci, chiffres)"""
S = """USTHB|2012|B T A N
USTHB|2013-14|B C M N P
USTHB|2014|B G N P
USTHB|2015-16|B T C
USTHB|2016 (IA)|B G C
USTHB|2016 (RSI)|B R T C D A
USTHB|2017 (IA)|B C
USTHB|2017 (RSI)|B R D A T
USTHB|2019 (2 variantes)|B R T C
USTHB|2026|B R L A T
M'sila|2017|B C T P
M'sila|2019|B R T C E
M'sila|2021|B R C T E
M'sila|2021 (épreuve 2)|N
M'sila|2022|L A C
M'sila|2023|B G A M T
Sétif 1|2013-14|L
Sétif 1|2017|B R C A L
Sétif 1|2018-19|B R C D T
Sétif 1|2019-20|B N L D R
Sétif 1|2020-21|B R G D P
Biskra|2017|B C G R
Biskra|2019|B R L
Biskra|2021|B C L R E
Biskra|2022|L D R C
Biskra|2022 (autre variante)|E M
Skikda|2015|B T C D
Skikda|2016-17|B E C
Skikda|2019-20|B T E C
Skikda|2020-21|B G E R M
Blida 1|2018-19|A B C D
Blida 1|2019-20|N T A
ESI|2019-20|A R N L
Béjaïa|2018|C D R
Béjaïa|2019|B C D R
Batna 2|2017|L M
Batna 2|2018|L A
Batna 2|2019|C L E
Oran 1|2019|E L A
Oran 1|2020-21|T A M
Oum El Bouaghi|2020-21|C M P
Tébessa|2019-20|B C
Tlemcen|2019|A B L
Khenchela|2018|T R L
Khenchela|2019|A R L
Khenchela|2021|T L
Khenchela|2022|C A
Guelma|2019|A L
Guelma|2021|A L M
Laghouat|2017-18|B N A C
Constantine 2|2022|L C
Tizi Ouzou|2020-21|B A
Tizi Ouzou|2022-23|A
Ouargla|2021|L A P
Saïda|2017-18|C R
Bordj Bou Arréridj|2021|C
Bordj Bou Arréridj|2023|C L T A D
El Tarf|2023|L A E B
Mila|2023|C A M L
Mascara|2019-20|E A
Mascara|2020-21|A L
Ghardaïa|2021-22|T N C B
El Oued|2022 (3 variantes)|M C L T R E"""
S = [l.split("|") for l in S.splitlines()]
NOMS = dict(B="Boucles et notations $O,\\Theta,\\Omega$", R="Récurrences", T="Tris", C="Recherche et tableaux", D="Diviser pour régner",
            L="Listes, piles, files", A="Arbres, ABR, tas", M="Matrices (dont creuses)", G="Graphes", N="P, NP, heuristiques",
            P="Prog. dynamique, retour arrière", E="Nombres (premiers, Fibonacci\\dots)")
if __name__ == "__main__":
    n = len(S); f = {k: sum(k in s[2].split() for s in S) for k in NOMS}
    o = sorted(f, key=f.get)
    y = ",".join("{%s}" % NOMS[k] for k in o)
    pts = " ".join("(%d,{%s})" % (f[k], NOMS[k]) for k in o)
    open("../figures/themes.tex", "w").write(r"""\begin{tikzpicture}\begin{axis}[xbar, width=10.5cm, height=9.2cm, xmin=0, xmax=%d, symbolic y coords={%s}, ytick=data,
 bar width=4.2mm, axis lines=left, y axis line style={draw=none}, x axis line style={draw=none}, xtick=\empty, tick style={draw=none},
 yticklabel style={font=\small}, nodes near coords, nodes near coords style={font=\small\bfseries, text=encre}]
\addplot[fill=prune!75, draw=none] coordinates {%s};
\end{axis}\end{tikzpicture}""" % (max(f.values()) + 5, y, pts))
    u = {}
    for a, b, _ in S: u.setdefault(a, []).append(b)
    L = ["%s & %s \\\\\\hline" % (a, ", ".join(b)) for a, b in u.items()]
    m = -(-len(L) // 2)
    T = lambda x: "\\begin{tabular}[t]{|L{2.5cm}|L{4.7cm}|}\\hline\n\\ras{Université} & \\ras{Sessions}\\\\\\hline\n" + "\n".join(x) + "\n\\end{tabular}"
    open("../figures/sources.tex", "w").write("{\\setstretch{1}\\footnotesize\\noindent " + T(L[:m]) + "\\hfill\n" + T(L[m:]) + "\\par}")
    open("../figures/nb.tex", "w").write("\\newcommand{\\nbepreuves}{%d}\\newcommand{\\nbuniv}{%d}%s" % (n, len(u), "".join("\\newcommand{\\nb%s}{%d}" % (k, v) for k, v in f.items())))
    print(n, len(u), f)
