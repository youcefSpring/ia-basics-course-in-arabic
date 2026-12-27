"""Explications complètes, sans étape sautée, dans les trois langues : lectures, dérivations, déterminisation, Moore, piles, rubans.
Arabe : toute suite de symboles se met dans \\ltr{...} (une ligne) ou \\suite{...} (peut se couper)."""
from exemples import AF, AP, MT
from figures import n, lettre
from langue import tr
from machines import EPS, Gram

oui, non = r"\oui", r"\non"
tt = lambda s: rf"\m{{{s}}}" if s else r"$\eps$"
nu = lambda s: s[1:-1]                       # $q_0$ -> q_0


def ens(e):
    return r"$\emptyset$" if not e else r"$\{" + ",".join(nu(n(x)) for x in sorted(e)) + r"\}$"


def table(cols, tete, lignes):
    return (r"\begin{center}\small\begin{tabular}{" + cols + "}\\hline\n" + " & ".join(rf"\ras{{{t}}}" for t in tete) + r" \\ \hline" + "\n"
            + "\n".join(" & ".join(l) + r" \\ \hline" for l in lignes) + "\n\\end{tabular}\\end{center}\n")


def lecture(nom, mot=""):
    a = AF[nom][0]
    if not mot:
        q = n(a.init[0])
        d = tr(rf"\textbf{{Lecture de $\eps$.}} Il n'y a aucune lettre. Je reste donc dans {q}. ",
               rf"\textbf{{Reading $\eps$.}} There is no letter. So I stay in {q}. ",
               rf"\textbf{{قراءة $\eps$.}} لا يوجد أي حرف. إذن أبقى في {q}. ")
        if a.init[0] in a.finals:
            return d + tr(rf"{q} est final : {oui}.", rf"{q} is final: {oui}.", rf"الحالة {q} نهائية: {oui}.") + "\n"
        return d + tr(rf"{q} n'est pas final : {non}.", rf"{q} is not final: {non}.", rf"الحالة {q} ليست نهائية: {non}.") + "\n"
    e, l = a.trace(mot), []
    for i, (p, x) in enumerate(zip(e, mot)):
        d = rf"\delta({nu(n(p))},{tt(x)})"
        if i + 1 == len(e):
            l.append([str(i + 1), n(p), tt(x), tr(f"${d}$ n'existe pas", f"${d}$ does not exist", f"${d}$ غير موجود"), tr("bloqué", "stuck", "توقّف")])
        else:
            q = e[i + 1]
            l.append([str(i + 1), n(p), tt(x), rf"${d}={nu(n(q))}$" + (tr(" (boucle)", " (loop)", " (حلقة)") if p == q else ""), n(q)])
    s = tr(rf"\textbf{{Lecture de {tt(mot)}, lettre par lettre.}} Je pars de l'état initial, {n(e[0])}.",
           rf"\textbf{{Reading {tt(mot)}, letter by letter.}} I start from the initial state, {n(e[0])}.",
           rf"\textbf{{قراءة {tt(mot)} حرفًا بحرف.}} أبدأ من الحالة الابتدائية {n(e[0])}.") + "\n"
    s += table("|c|c|c|l|c|", tr(["pas", "je suis dans", "je lis", "je calcule", "j'arrive dans"], ["step", "I am in", "I read", "I compute", "I arrive in"],
                                 ["الخطوة", "أنا في", "أقرأ", "أحسب", "أصل إلى"]), l)
    if len(e) <= len(mot):
        return s + tr(f"Je suis bloqué avant la fin du mot : {non}.", f"I am stuck before the end of the word: {non}.", f"توقّفت قبل نهاية الكلمة: {non}.") + "\n"
    q = n(e[-1])
    if e[-1] in a.finals:
        return s + tr(rf"Il n'y a plus de lettre. Je suis dans {q}. C'est un état final (double cercle) : ${nu(q)}\in F$, donc {tt(mot)} $\in L$. {oui}",
                      rf"There are no more letters. I am in {q}. It is a final state (double circle): ${nu(q)}\in F$, so {tt(mot)} $\in L$. {oui}",
                      rf"انتهت الحروف. أنا في {q}. هذه حالة نهائية (دائرتان): ${nu(q)}\in F$، إذن \ltr{{{tt(mot)} $\in L$}}. {oui}") + "\n"
    return s + tr(rf"Il n'y a plus de lettre. Je suis dans {q}. Ce n'est pas un état final (simple cercle) : ${nu(q)}\notin F$, donc {tt(mot)} $\notin L$. {non}",
                  rf"There are no more letters. I am in {q}. It is not a final state (single circle): ${nu(q)}\notin F$, so {tt(mot)} $\notin L$. {non}",
                  rf"انتهت الحروف. أنا في {q}. هذه ليست حالة نهائية (دائرة واحدة): ${nu(q)}\notin F$، إذن \ltr{{{tt(mot)} $\notin L$}}. {non}") + "\n"


def en_ligne(chaine, sep):
    return r"\par " + tr("En une ligne : ", "On one line: ", "في سطر واحد: ") + r"\nopagebreak\suite{" + sep.join(chaine) + "}\n\n"


def pas_derivation(mode, regles):
    """[(mot avant, position, longueur, G, D, mot après)] ; mode g (gauche), d (droite), c (contextuelle)."""
    mot, out = [regles[0].split(">")[0]], []
    for r in regles:
        g, d = r.split(">")
        G, D = Gram.coupe(g), Gram.coupe(d)
        ou = [i for i in range(len(mot)) if tuple(mot[i:i + len(G)]) == G]
        assert ou, (mot, r)
        i = ou[-1] if mode == "d" else ou[0]
        nt = [z for z, s in enumerate(mot) if s[0].isupper()]
        assert mode == "c" or i == (nt[-1] if mode == "d" else nt[0]), (mot, r)
        apres = mot[:i] + list(D) + mot[i + len(G):]
        out.append((list(mot), i, len(G), G, D, apres))
        mot = apres
    return out


sym = lambda z: "".join("{+}" if s == "+" else "{*}" if s == "*" else s[0] + "_" + s[1:] if s[1:].isdigit() else s for s in z)


def derive(mode, regles):
    l, chaine = [], []
    for k, (av, i, lg, G, D, ap) in enumerate(pas_derivation(mode, regles), 1):
        if k == 1:
            chaine.append(f"${sym(av)}$")
        avant = "$" + sym(av[:i]) + r"\underline{" + sym(G) + "}" + sym(av[i + lg:]) + "$"
        g, d = f"${sym(G)}$", f"${sym(D)}$"
        f = tr(f"j'efface {g}, j'écris {d} à la place", f"I erase {g}, I write {d} instead", f"أمحو {g} وأكتب {d} مكانه") if D else tr(f"j'efface {g}, je n'écris rien", f"I erase {g}, I write nothing", f"أمحو {g} ولا أكتب شيئًا")
        l.append([str(k), avant, rf"${sym(G)}\fl " + (sym(D) or r"\eps") + "$", f, "$" + (sym(ap) or r"\eps") + "$"])
        chaine.append(l[-1][-1])
    s = en_ligne(chaine, r" $\der$ ") + tr("Le détail :", "In detail:", "بالتفصيل:") + "\n"
    s += table("|c|c|c|l|c|", tr(["pas", "avant", "règle choisie", "ce que je fais", "après"], ["step", "before", "chosen rule", "what I do", "after"],
                                 ["الخطوة", "قبل", "القاعدة المختارة", "ماذا أفعل", "بعد"]), l)
    if any(x[0].isupper() for x in ap):
        return s
    w = tt("".join(ap))
    return s + tr(f"Il n'y a plus de majuscule : c'est fini. Le mot est {w}.", f"There is no capital letter left: it is finished. The word is {w}.", f"لم يبقَ أي حرف كبير: انتهينا. الكلمة هي {w}.") + "\n"


ALIAS = {"PO": "(", "PF": ")", "VIR": ",", "EGAL": "="}


def symb(x):
    """Un symbole avec un vrai nom : TYPE (non-terminal) ou int, ;, { (terminal)."""
    x = ALIAS.get(x, x)
    if x == "ε":
        return r"$\eps$"
    return rf"\NT{{{x}}}" if x[0].isupper() else r"\tok{" + x.replace("{", r"\{").replace("}", r"\}") + "}"


def pas_derivation_c(mode, regles, permises=None):
    mot, out = [regles[0].split(">")[0]], []
    for r in regles:
        g, d = r.split(">")
        D = [ALIAS.get(x, x) for x in d.split("_") if x != "ε"]
        assert permises is None or (g, tuple(D)) in permises, ("règle absente du chapitre", r)
        nt = [i for i, x in enumerate(mot) if x[0].isupper()]
        i = nt[-1] if mode == "d" else nt[0]
        assert mot[i] == g, (mot, r)
        apres = mot[:i] + D + mot[i + 1:]
        out.append((list(mot), i, g, D, apres))
        mot = apres
    assert not any(x[0].isupper() for x in mot), mot
    return out


def derive_c(mode, regles, permises):
    """Comme derive, mais les symboles sont des mots séparés par _ ; chaque règle doit exister dans le chapitre."""
    seq = lambda z: " ".join(symb(x) for x in z)
    l, chaine = [], []
    for k, (av, i, g, D, ap) in enumerate(pas_derivation_c(mode, regles, permises), 1):
        if k == 1:
            chaine.append(seq(av))
        avant = " ".join(rf"\underline{{{symb(x)}}}" if j == i else symb(x) for j, x in enumerate(av))
        apres = seq(ap) or r"$\eps$"
        chaine.append(apres)
        l.append([str(k), rf"\cell{{{avant}}}", rf"\cell{{\NT{{{g}}} $\fl$ " + (seq(D) or r"$\eps$") + "}", rf"\cell{{{apres}}}"])
    return (en_ligne(chaine, r" $\der$ ")
            + tr(r"À chaque pas, j'efface le nom \underline{souligné} et j'écris la droite de la règle à sa place.",
                 r"At each step, I erase the \underline{underlined} name and I write the right side of the rule instead.",
                 r"في كل خطوة، أمحو الاسم الذي \underline{تحته خط} وأكتب مكانه الطرف الأيمن من القاعدة.") + "\n"
            + table("|c|L{47mm}|L{47mm}|L{42mm}|", tr(["pas", "avant", "règle choisie", "après"], ["step", "before", "chosen rule", "after"], ["الخطوة", "قبل", "القاعدة المختارة", "بعد"]), l)
            + tr("Il n'y a plus de nom en majuscules : c'est fini. J'ai écrit ", "There is no name in capitals left: it is finished. I wrote ", "لم يبقَ أي اسم بحروف كبيرة: انتهينا. كتبت ") + rf"\ltr{{{seq(ap)}}}" + ".\n")


def determinise(nom):
    a = AF[nom][0]
    eps = any(x == EPS for _, x, _ in a.trans)
    d0, q0 = a.cloture(a.init), n(a.init[0])
    s = [tr(rf"\textbf{{Départ.}} L'état initial est {q0}. ", rf"\textbf{{Start.}} The initial state is {q0}. ", rf"\textbf{{البداية.}} الحالة الابتدائية هي {q0}. ")
         + (tr(rf"J'ajoute les états atteints par $\eps$ : le premier ensemble est {ens(d0)}.", rf"I add the states reached by $\eps$: the first set is {ens(d0)}.", rf"أضيف الحالات التي أصل إليها بالسهم $\eps$: المجموعة الأولى هي {ens(d0)}.") if eps
            else tr(rf"Le premier ensemble est donc {ens(d0)}.", rf"So the first set is {ens(d0)}.", rf"إذن المجموعة الأولى هي {ens(d0)}."))]
    file, vus = [d0], [d0]
    while file:
        e = file.pop(0)
        s.append(r"\par\smallskip\textbf{" + tr("Je traite", "I process", "أعالج") + rf" {ens(e)}.}}")
        if not e:
            s.append(tr(r"Il n'y a aucun état dedans. Donc, avec n'importe quelle lettre, on obtient encore $\emptyset$. C'est un \textbf{puits}.",
                        r"There is no state inside. So, with any letter, we get $\emptyset$ again. It is a \textbf{trap state}.",
                        r"لا توجد أي حالة بداخلها. إذن مع أي حرف نحصل على $\emptyset$ من جديد. هذه \textbf{حالة بئر}."))
            continue
        it = []
        for x in a.alph:
            brut = {q for p in e for q in a.d(p, x)}
            f = a.cloture(brut)
            sep = tr(" ; ", "; ", "؛ ")
            t = sep.join(tr(rf"{n(p)} va vers {ens(a.d(p, x))}", rf"{n(p)} goes to {ens(a.d(p, x))}", rf"{n(p)} تذهب إلى {ens(a.d(p, x))}") if a.d(p, x)
                         else tr(rf"{n(p)} n'a pas de flèche {tt(x)}", rf"{n(p)} has no {tt(x)} arrow", rf"{n(p)} ليس لها سهم {tt(x)}") for p in sorted(e))
            t += "."
            if len(e) > 1 or eps:
                t += tr(" Total : ", " Total: ", " المجموع: ") + ens(brut) + "."
            if eps and brut:
                t += tr(rf" Avec les flèches $\eps$ : {ens(f)}.", rf" With the $\eps$ arrows: {ens(f)}.", rf" مع أسهم $\eps$: {ens(f)}.") if f != brut else tr(r" Les flèches $\eps$ n'ajoutent rien.", r" The $\eps$ arrows add nothing.", r" أسهم $\eps$ لا تضيف شيئًا.")
            if f in vus:
                t += tr(rf" {ens(f)} est \textbf{{déjà}} dans ma liste.", rf" {ens(f)} is \textbf{{already}} in my list.", rf" المجموعة {ens(f)} موجودة \textbf{{من قبل}} في قائمتي.")
            else:
                t += tr(rf" {ens(f)} est \textbf{{nouveau}} : je l'ajoute à ma liste.", rf" {ens(f)} is \textbf{{new}}: I add it to my list.", rf" المجموعة {ens(f)} \textbf{{جديدة}}: أضيفها إلى قائمتي.")
                vus.append(f)
                file.append(f)
            U = lambda z: r"\cup ".join(z)
            eq = [rf"\delta({nu(ens(e))},{tt(x)})"]
            if len(e) > 1:
                eq += [U(rf"\delta({nu(n(p))},{tt(x)})" for p in sorted(e)), U(nu(ens(a.d(p, x))) for p in sorted(e))]
            eq.append(nu(ens(brut)))
            lignes = rf"{eq[0]} &= " + r" \\ &= ".join(eq[1:])
            if eps and brut:
                lignes += rf" \\ \fermeture({nu(ens(brut))}) &= {nu(ens(f))}"
            it.append(r"  \item " + tr("Avec", "With", "مع") + f" {tt(x)}" + tr(" : ", ": ", ": ") + t + "\n\\begin{calcul} " + lignes + " \\end{calcul}")
        fin = sorted(e & a.finals)
        it.append(r"  \item " + (tr(f"Final ? Oui, il contient {n(fin[0])}.", f"Final? Yes, it contains {n(fin[0])}.", f"هل هي نهائية؟ نعم، تحتوي على {n(fin[0])}.") if fin
                                 else tr("Final ? Non, il ne contient aucun état final.", "Final? No, it contains no final state.", "هل هي نهائية؟ لا، لا تحتوي على أي حالة نهائية.")))
        s.append("\\begin{itemize}\n" + "\n".join(it) + "\n\\end{itemize}")
    s.append(tr(r"Ma liste est vide : tout est traité. \textbf{Fini.} Voici le résumé dans une table :", r"My list is empty: everything is processed. \textbf{Finished.} Here is the summary in a table:",
                r"قائمتي فارغة: عالجت كل شيء. \textbf{انتهينا.} هذا هو الملخّص في جدول:"))
    return "\n".join(s) + "\n"


def moore(nom):
    a = AF[nom][0]
    et = a.moore()
    et.append(et[-1])                 # le dernier tour, où rien ne change
    g = lambda c: r"$\{" + ",".join(c) + r"\}$"
    premier = lambda P: sorted(P, key=lambda c: (c[0] in a.finals, c))
    P = premier(et[0])
    s = [tr(rf"\textbf{{Départ.}} Je regarde seulement : final ou pas final ? Non finaux : {g(P[0])}. Finaux : {g(P[1])}.",
            rf"\textbf{{Start.}} I only look at this: final or not final? Not final: {g(P[0])}. Final: {g(P[1])}.",
            rf"\textbf{{البداية.}} أنظر فقط: نهائية أم لا؟ غير نهائية: {g(P[0])}. نهائية: {g(P[1])}.")]
    vir = tr(", ", ", ", "، ")
    for k in range(1, len(et)):
        num = {e: i + 1 for i, c in enumerate(P) for e in c}
        G = lambda e: f"$G_{{{num[e]}}}$"
        noms = vir.join(rf"$G_{{{i + 1}}}=\{{{','.join(c)}\}}$" for i, c in enumerate(P))
        s.append(r"\par\smallskip" + tr(rf"\textbf{{Tour {k}.}} Je donne un nom à chaque groupe : {noms}. Puis je regarde où va chaque état.",
                                        rf"\textbf{{Round {k}.}} I give a name to each group: {noms}. Then I look at where each state goes.",
                                        rf"\textbf{{الدورة {k}.}} أعطي اسمًا لكل مجموعة: {noms}. ثم أنظر إلى أين تذهب كل حالة."))
        sig, l = {}, []
        for c in P:
            for e in c:
                v = [a.d(e, x)[0] for x in a.alph]
                sig[e] = tuple(num[z] for z in v)
                l.append([f"${e}$", G(e)] + [rf"$\delta({e},{tt(x)})={z}\in {nu(G(z))}$" for x, z in zip(a.alph, v)] + ["$(" + ", ".join(nu(G(z)) for z in v) + ")$"])
        s.append(table("|c|c|" + "l|" * len(a.alph) + "c|", tr(["état", "groupe"] + [f"avec {x}" for x in a.alph] + ["signature"], ["state", "group"] + [f"with {x}" for x in a.alph] + ["signature"],
                                                               ["الحالة", "المجموعة"] + [rf"مع \ltr{{{x}}}" for x in a.alph] + ["البصمة"]), l))
        it = []
        for c in P:
            sous = {}
            for e in c:
                sous.setdefault(sig[e], []).append(e)
            gi = G(c[0])
            if len(c) == 1:
                it.append(r"  \item " + tr(rf"{gi} a un seul état, ${c[0]}$ : il n'y a rien à séparer.", rf"{gi} has one single state, ${c[0]}$: there is nothing to split.", rf"{gi} فيها حالة واحدة، ${c[0]}$: لا شيء للفصل."))
            elif len(sous) == 1:
                it.append(r"  \item " + tr(rf"{gi} : les signatures sont toutes pareilles. {g(c)} \textbf{{reste ensemble}}.", rf"{gi}: all the signatures are the same. {g(c)} \textbf{{stays together}}.", rf"{gi}: كل البصمات متشابهة. {g(c)} \textbf{{تبقى معًا}}."))
            else:
                it.append(r"  \item " + tr(rf"{gi} : les signatures sont \textbf{{différentes}}. Je coupe en ", rf"{gi}: the signatures are \textbf{{different}}. I split into ", rf"{gi}: البصمات \textbf{{مختلفة}}. أقسمها إلى ")
                          + tr(" et ", " and ", " و").join(g(z) for z in sous.values()) + ".")
        s.append("\\begin{itemize}\n" + "\n".join(it) + "\n\\end{itemize}")
        nv = premier(et[k])
        s.append(tr(r"Aucun groupe n'a été coupé pendant ce tour : \textbf{c'est fini}.", r"No group was split during this round: \textbf{it is finished}.", r"لم تُقسَم أي مجموعة في هذه الدورة: \textbf{انتهينا}.") if nv == P
                 else tr(r"Un groupe a été coupé : je dois faire \textbf{un autre tour}.", r"A group was split: I must do \textbf{another round}.", r"قُسِمت مجموعة: يجب أن أقوم \textbf{بدورة أخرى}."))
        P = nv
    s.append(tr("Groupes à la fin : ", "Groups at the end: ", "المجموعات في النهاية: ") + vir.join(g(c) for c in P) + ".")
    return "\n".join(s) + "\n"


def actions_pile(nom, ch):
    """Une phrase par configuration."""
    out = [tr("départ : rien n'est lu", "start: nothing is read", "البداية: لم نقرأ شيئًا")]
    for i in range(1, len(ch)):
        (q, m, g), (p, m0, g0) = ch[i], ch[i - 1]
        X, lu, y = g0[0], m0[: len(m0) - len(m)], g[: len(g) - len(g0) + 1]
        t = tr(f"je lis {tt(lu)}", f"I read {tt(lu)}", f"أقرأ {tt(lu)}") if lu else tr(r"je ne lis rien ($\eps$)", r"I read nothing ($\eps$)", r"لا أقرأ شيئًا ($\eps$)")
        t += tr(f", le dessus est {tt(X)} : ", f", the top is {tt(X)}: ", f"، القمّة هي {tt(X)}: ")
        if not y:
            t += tr(f"j'enlève {tt(X)}", f"I remove {tt(X)}", f"أنزع {tt(X)}")
        elif y == X:
            t += tr(f"je laisse {tt(X)}", f"I leave {tt(X)}", f"أترك {tt(X)}")
        elif y[-1] == X and nom not in ("ap_gram", "ap_prefixe"):
            t += tr(f"je pose {tt(y[:-1])} dessus", f"I put {tt(y[:-1])} on top", f"أضع {tt(y[:-1])} فوقه")
        else:
            t += tr(f"je le remplace par {tt(y)}", f"I replace it with {tt(y)}", f"أستبدله بـ {tt(y)}")
        if p != q:
            t += tr(f", je passe dans {n(q)}", f", I go to {n(q)}", f"، أنتقل إلى {n(q)}")
        out.append(t)
    return out


def verdict_pile(a, ch, ok):
    q, m, g = ch[-1]
    if ok and a.mode == "final":
        return tr(f"Le mot est entièrement lu, et {n(q)} est final : {oui}.", f"The whole word is read, and {n(q)} is final: {oui}.", f"قرأنا الكلمة كلها، والحالة {n(q)} نهائية: {oui}.")
    if ok:
        return tr(f"Le mot est entièrement lu, et la pile est vide : {oui}.", f"The whole word is read, and the stack is empty: {oui}.", f"قرأنا الكلمة كلها، والمكدّس فارغ: {oui}.")
    d = tt(g[:1])
    if m:
        return tr(rf"Il reste {tt(m)} à lire, mais aucune flèche n'est possible depuis {n(q)} avec {d} au-dessus : {non}.", rf"{tt(m)} is still to read, but no arrow is possible from {n(q)} with {d} on top: {non}.",
                  rf"بقي {tt(m)} للقراءة، لكن لا يوجد سهم ممكن من {n(q)} والقمّة هي {d}: {non}.")
    return tr(rf"Le mot est lu, mais {n(q)} n'est pas final, et aucune flèche n'est possible avec {d} au-dessus : {non}.", rf"The word is read, but {n(q)} is not final, and no arrow is possible with {d} on top: {non}.",
              rf"قرأنا الكلمة، لكن {n(q)} ليست نهائية، ولا يوجد سهم ممكن والقمّة هي {d}: {non}.")


def calcul_pile(nom, mot):
    a = AP[nom][0]
    ch = a.calcul(mot)
    return a, ch or a.bloque(mot), ch is not None


def pile(nom, mot):
    a, ch, ok = calcul_pile(nom, mot)
    l = [[str(i), t, n(q), tt(m), tt(g)] for i, ((q, m, g), t) in enumerate(zip(ch, actions_pile(nom, ch)))]
    conf = lambda c: rf"$({nu(n(c[0]))},{tt(c[1]) if c[1] else 'EPSI'},{tt(c[2]) if c[2] else 'EPSI'})$".replace("EPSI", r"\eps")
    return (r"\Needspace*{8\baselineskip}" + table("|c|L{78mm}|c|c|c|", tr(["pas", "ce que je fais", "état", "reste à lire", "pile"], ["step", "what I do", "state", "still to read", "stack"],
                                                                         ["الخطوة", "ماذا أفعل", "الحالة", "الباقي للقراءة", "المكدّس"]), l)
            + r"\par " + tr("En notation : ", "In notation: ", "بالرموز: ") + r"\nopagebreak\suite{" + r" $\vdash$ ".join(conf(c) for c in ch) + "}\n\n" + verdict_pile(a, ch, ok) + "\n")


def action_ruban(a, q, x):
    v = lambda z: r"$\square$" if z == "□" else tt(z)
    w = lambda z: r"\square" if z == "□" else tt(z)
    if q in a.finals:
        return "", tr(rf"{n(q)} est final : la machine \textbf{{s'arrête}}.", rf"{n(q)} is final: the machine \textbf{{stops}}.", rf"{n(q)} نهائية: الآلة \textbf{{تتوقّف}}.")
    t = a.trans.get((q, x))
    if not t:
        return "", tr(rf"Je lis {v(x)}. Aucune flèche pour {v(x)} dans {n(q)} : je suis \textbf{{bloqué}}.", rf"I read {v(x)}. No arrow for {v(x)} in {n(q)}: I am \textbf{{stuck}}.", rf"أقرأ {v(x)}. لا يوجد سهم لـ {v(x)} في {n(q)}: \textbf{{توقّفت}} بلا قبول.")
    q2, y, d = t
    D = {"D": tr("D", "R", "R"), "G": tr("G", "L", "L"), "S": "S"}[d]
    e = tr(f"Je lis {v(x)}. ", f"I read {v(x)}. ", f"أقرأ {v(x)}. ")
    e += tr(f"J'écris {v(y)}. ", f"I write {v(y)}. ", f"أكتب {v(y)}. ") if y != x else tr("Je ne change pas la case. ", "I do not change the cell. ", "لا أغيّر الخانة. ")
    e += {"D": tr("Je vais à droite. ", "I go right. ", "أذهب يمينًا. "), "G": tr("Je vais à gauche. ", "I go left. ", "أذهب يسارًا. "), "S": tr("Je ne bouge pas. ", "I do not move. ", "لا أتحرّك. ")}[d]
    e += tr(f"Je reste dans {n(q)}.", f"I stay in {n(q)}.", f"أبقى في {n(q)}.") if q2 == q else tr(f"Je passe dans {n(q2)}.", f"I go to {n(q2)}.", f"أنتقل إلى {n(q2)}.")
    return rf"$\delta({nu(n(q))},{w(x)})=({nu(n(q2))},{w(y)},\m{{{D}}})$", e


def ruban(nom, mot):
    a = MT[nom][0]
    ch, ok = a.calcul(mot)
    s = []
    for i, (q, r, p) in enumerate(ch):
        f, e = action_ruban(a, q, r[p])
        s.append(rf"\rubanx{{{i}}}{{{','.join(lettre(c) for c in r)}}}{{{p}}}{{{n(q)}}}{{{f + chr(92) * 2 + ' ' if f else ''}{e}}}")
    return "\n".join(s) + "\n"
