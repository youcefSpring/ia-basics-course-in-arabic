#!/usr/bin/env python3
"""Écrit cours_<langue>.tex : un seul livre par langue, à partir des modules des diapositives (../Slides/content_ch*.py),
des explications (textes.py) et du dictionnaire des commandes (commandes.py).
python3 gen_cours.py [ar|en|fr ...] ; affiche « fichier.tex|nom du PDF »."""
import importlib
import os
import sys

from a4 import T, ICI, agrandi, bloc_code, boite, dessin, document, gen, larg, place, puces, rendre, retenir, t, tableau, titre
from pedagogie import M, H_MOTS, H_ENS, H_ERR, OUTILS, bilan
from textes import X
from installation import I

TITRE = T("Réseaux : prêt pour l'emploi 2027", "Networks: job-ready 2027", "الشبكات: جاهز للعمل 2027")
SOUS = T("Le cours complet, du premier câble au premier emploi", "The full course, from the first cable to the first job", "الدرس الكامل من أول كابل إلى أول وظيفة")
PDF = {"fr": "Cours_Réseaux_prêt_pour_l_emploi_2027.pdf", "en": "Course_Networks_job_ready_2027.pdf", "ar": "درس_الشبكات_جاهز_للعمل_2027.pdf"}
MOD = T("Module", "Module", "الوحدة")
W = lambda *a: a


def accueil(L):
    """Page « Comment utiliser ce livre »."""
    s = "\\petit{" + titre(W("Comment utiliser ce livre", "How to use this book", "كيف تستعمل هذا الكتاب"), L) + "}\n"
    s += puces([W("Lis **un module par semaine**, dans l'ordre. Le module 1 ne demande aucune connaissance.", "Read **one module a week**, in order. Module 1 needs no knowledge.", "اقرأ **وحدة كل أسبوع** بالترتيب. الوحدة 1 لا تحتاج أي معرفة."),
                W("Chaque sujet commence par une histoire : **le problème**, puis **la solution**.", "Each topic starts with a story: **the problem**, then **the solution**.", "كل موضوع يبدأ بقصة: **المشكلة** ثم **الحل**."),
                W("Fais les exercices **avant** de lire les réponses, à la fin du module.", "Do the exercises **before** you read the answers, at the end of the module.", "حل التمارين **قبل** قراءة الأجوبة في نهاية الوحدة."),
                W("Avant les commandes, une fiche **« Installer »** te guide. Fais ensuite le **TP** qui porte le même numéro.", "Before the commands, an **“Install”** page guides you. Then do the **lab** with the same number.", "قبل الأوامر توجد صفحة **«التثبيت»** تساعدك. أنجز بعدها **العمل التطبيقي** الذي يحمل نفس الرقم.")], L)
    s += "\\petit{" + titre(W("Les couleurs", "The colours", "الألوان"), L) + "}\n"
    s += boite("prune", "faBookOpen", W("Bleu : l'idée", "Blue: the idea", "الأزرق: الفكرة"), t(W("Lis lentement. C'est l'explication du sujet.", "Read slowly. It explains the topic.", "اقرأ ببطء. هنا شرح الموضوع."), L), L)
    s += boite("menthe", "faLightbulb", W("Vert : un exemple", "Green: an example", "الأخضر: مثال"), t(W("Un cas réel ou un petit calcul.", "A real case or a small sum.", "حالة من الواقع أو حساب صغير."), L), L)
    s += boite("soleil", "faPencil*", W("Orange : à toi", "Orange: your turn", "البرتقالي: دورك"), t(W("Un exercice ou un devoir.", "An exercise or homework.", "تمرين أو واجب."), L), L)
    s += boite("corail", "faExclamationTriangle", W("Les écrans", "The screens", "الشاشات"), t(W("Les écrans Cisco sont des **exemples** écrits à la main. Les écrans `ping`, `dig` et Python sont réels.", "Cisco screens are **examples** typed by hand. The `ping`, `dig` and Python screens are real.", "شاشات Cisco **أمثلة** مكتوبة باليد. شاشات `ping` و `dig` و Python حقيقية."), L), L)
    return s


def fiche(f, L):
    """Fiche d'installation : étapes numérotées, commandes commentées, test, problèmes."""
    gen.VU.clear()
    s = ["\\installe{" + titre(f["titre"], L) + "}\n" + t(f["pourquoi"], L) + "\\par\n"]
    for nom, etapes in f["parties"]:
        s.append("\\petit{" + titre(nom, L) + "}\n")
        k = 0
        for e in etapes:
            if isinstance(e, dict):
                if e is etapes[0]:      # une partie ne commence pas par du code seul
                    k += 1
                    s.append(f"\\par\\noindent{{\\color{{menthe}}\\bfseries\\LTRv{{{k}.}}}}\\ \\ " + t(W("Tape ces lignes, une par une :", "Type these lines, one by one:", "اكتب هذه الأسطر، سطرًا بعد سطر:"), L) + "\\par\n")
                s.append(bloc_code(e["src"], L, e["badge"], e["out"]))
            else:
                k += 1
                s.append(f"\\par\\noindent{{\\color{{menthe}}\\bfseries\\LTRv{{{k}.}}}}\\ \\ {t(e, L)}\\par\n")
    if f.get("modes"):
        s.append("\\petit{" + titre(W("Où suis-je ? Lis la fin de ligne", "Where am I? Read the end of the line", "أين أنا؟ اقرأ نهاية السطر"), L) + "}\n" + tableau(
            [W("Tu vois", "You see", "ترى"), W("Tu es", "You are", "أنت"), W("Pour entrer", "To enter", "للدخول")],
            [["`R1>`", W("visiteur : on regarde un peu", "visitor: you look a little", "زائر: ننظر قليلًا"), W("touche Entrée", "Enter key", "زر Enter")],
             ["`R1#`", W("administrateur : on lit tout", "administrator: you read all", "مسيّر: نقرأ كل شيء"), "`enable`"],
             ["`R1(config)#`", W("dans les réglages", "in the settings", "داخل الإعدادات"), "`configure terminal`"],
             ["`R1(config-if)#`", W("dans un port", "in a port", "داخل منفذ"), "`interface g0/0/0`"]], L, [0.26, 0.38, 0.32]))
    s.append(boite("menthe", "faCheck", W("Test : tu dois voir", "Test: you must see", "اختبار: يجب أن ترى"), t(f["test"], L), L))
    s.append(tableau([W("Problème", "Problem", "المشكلة"), W("Solution", "Solution", "الحل")], [list(p) for p in f["problemes"]], L, [0.42, 0.54]))
    return "\n".join(s)


def module(c, L, vus):
    n, m, gl = c.NUM, M[c.NUM], []
    s = [f"\\setcounter{{sujet}}{{0}}\\chapitre{{{titre(MOD, L)} \\LTRv{{{n}}}}}{{{titre(c.TITLE, L)}}}{{{titre(c.SUB, L)}}}"]
    s.append(boite("prune", "faBullseye", W("À la fin, tu sais…", "At the end, you can…", "في النهاية تستطيع…"), puces(c.GOALS, L), L))
    s.append("\\petit{" + titre(W("Les mots à connaître", "Words to know", "كلمات يجب معرفتها"), L) + "}\n" + tableau(H_MOTS, m["mots"], L, [0.24, 0.40, 0.32]))
    if n in OUTILS:
        d = gen.logos(OUTILS[n])(L).replace("\\vspace{4mm}", "")
        s.append(d)
    qs, i, fin = [], -1, None
    if "rappel" in m:
        qs.append(m["rappel"])
    for sl in c.SLIDES:
        if sl["k"] == "quiz":
            qs.append((sl["lines"], sl["answer"]))
            continue
        tit = titre(sl["title"], L)
        if sl is c.SLIDES[-1]:
            fin = sl
            continue
        if sl.get("pb"):
            i += 1
            s += [fiche(f, L) for ou, f in I.get(n, []) if ou == i]
            if i == m["pause"][0]:
                qs.insert(1 if "rappel" in m else 0, m["pause"][1:])
            s.append(f"\\sujet{{{tit}}}")
            gen.VU.clear()
            s.append(agrandi(dessin(sl["pic"], L)))
            txt, ex = X[n][i]
            gen.VU.clear()
            s.append(boite("prune", "faBookOpen", W("L'idée", "The idea", "الفكرة"), t(txt, L), L))
            s.append(boite("menthe", "faLightbulb", W("Exemple", "Example", "مثال"), t(ex, L), L))
        else:
            s.append(f"\\Needspace*{{{place(sl)}\\baselineskip}}\\petit{{{tit}}}\n" + rendre(sl, L, vus))
    s += [fiche(f, L) for ou, f in I.get(n, []) if ou > i]
    e, *rangs = m["ensemble"]
    s.append("\\sujet{" + titre(W(*(a + b for a, b in zip(("Ensemble : ", "Together: ", "معًا: "), e))), L) + "}\n" + tableau(H_ENS, rangs, L, [0.38, 0.29, 0.29]))
    s.append("\\petit{" + titre(W("Les erreurs du débutant", "Beginner mistakes", "أخطاء المبتدئ"), L) + "}\n" + tableau(H_ERR, m["erreurs"], L, [0.33, 0.33, 0.30]))
    s.append("\\sujet{" + titre(W("Exercices", "Exercises", "تمارين"), L) + "}\n")
    for j, (q, r) in enumerate(qs, 1):
        lignes = q if isinstance(q, list) else [q]
        s.append(boite("soleil", "faPencil*", W(f"Exercice {j}", f"Exercise {j}", f"تمرين {j}"), "\\par ".join(t(x, L) for x in lignes) + "\\trait\\trait\\par\\vspace{1mm}", L))
    gen.VU.clear()
    s.append(boite("soleil", "faHome", W("Devoir", "Homework", "واجب منزلي"), puces(fin["lines"], L), L))
    from kit import MAP
    from pedagogie import RES, COUL
    carte = MAP(RES, ("À retenir", "Remember", "تذكّر"), *[(h, d, k) for (h, d), k in zip(m["resume"], COUL)])
    s.append("\\petit{" + titre(RES, L) + "}\n" + rendre(carte, L, vus))
    b = bilan(c.GOALS)
    s.append("\\petit{" + titre(b["title"], L) + "}\n" + tableau(b["head"], b["rows"], L, b["widths"]).replace("\uf0aa", "\\faSquare[regular]"))
    s.append("\\petit{" + titre(W("Réponses des exercices", "Answers to the exercises", "أجوبة التمارين"), L) + "}\n" + puces([r if isinstance(r, tuple) else r for _, r in qs], L, n=True))
    return "\n".join(s)


def aide_memoire(L, mods):
    """Annexe : toutes les commandes du cours, par module."""
    from commandes import explique
    s = [f"\\setcounter{{sujet}}{{0}}\\chapitre{{{titre(W('Annexe', 'Appendix', 'ملحق'), L)}}}{{{titre(W('Aide-mémoire des commandes', 'Command cheat sheet', 'ملخص الأوامر'), L)}}}{{{titre(W('À imprimer et à garder près du PC', 'Print it and keep it near the PC', 'اطبعه واتركه قرب الحاسوب'), L)}}}"]
    for c in mods:
        vus, rows = set(), []
        for sl in c.SLIDES:
            if sl["k"] == "code" and sl["badge"] in ("Cisco IOS", "Terminal", "PowerShell"):
                rows += [["`" + a + "`", d] for a, d in explique(gen.tx(sl["src"], L), vus) if not d[0].startswith(BASE) or c.NUM == 2]
        if rows:
            s.append(f"\\Needspace*{{{min(42, 5 + 2 * len(rows))}\\baselineskip}}\\petit{{{titre(MOD, L)} \\LTRv{{{c.NUM}}} : {titre(c.TITLE, L)}}}\n" + tableau([("La commande", "The command", "الأمر"), ("Ce qu'elle fait", "What it does", "ماذا يفعل")], rows, L, larg(rows), gras=False))
    return "\n".join(s)


BASE = ("entrer dans le port", "sortir de tous les réglages", "reculer d'un niveau", "allumer le port", "donner une adresse et un masque", "passer en mode administrateur", "entrer dans les réglages")


def garde(L):
    ti, so = titre(TITRE, L), titre(SOUS, L)
    p = gen.perso()
    ic = "".join(f"\\node[circle, fill=white, text=prune, font=\\Large, minimum size=13mm, inner sep=0pt] at ([xshift={(k - 4.5) * 17:.1f}mm, yshift=42mm]current page.south) {{\\{x}}};"
                 for k, x in enumerate(["faNetworkWired", "faPlug", "faSitemap", "faRoute", "faWifi", "faLock", "faServer", "faStethoscope", "faRobot", "faHandshake"]))
    return ("\\thispagestyle{garde}\\begin{tikzpicture}[remember picture, overlay]"
            "\\fill[left color=encre, right color=prune] (current page.north west) rectangle (current page.south east);"
            "\\fill[rose, opacity=0.25] ([xshift=-2cm,yshift=-1cm]current page.north east) circle (5cm);"
            "\\fill[rose, opacity=0.15] ([xshift=2cm,yshift=3cm]current page.south west) circle (4cm);"
            f"\\node[text=white, font=\\khatt\\bfseries\\fontsize{{32}}{{42}}\\selectfont, align=center, text width=16cm] at ([yshift=-5.2cm]current page.north) {{\\RTLt{{{ti}}}}};"
            f"\\node[text=white, font=\\large, align=center, text width=16cm] at ([yshift=-8.4cm]current page.north) {{\\RTLt{{{so}}}}};"
            f"\\node[circle, fill=white, draw=rose, line width=2pt, minimum size=100mm] at ([yshift=-14mm]current page.center) {{}};"
            f"\\node at ([yshift=-14mm]current page.center) {{\\includegraphics[width=84mm]{{{p}}}}};"
            + ic + "\\node[text=white, font=\\large] at ([yshift=2cm]current page.south) {\\RTLt{\\Tprof}};\\end{tikzpicture}\\clearpage\n")


def main():
    mods = [importlib.import_module(f"content_ch{n}") for n in range(1, 1 + int(os.environ.get("MODULES", 11)))]
    for L in sys.argv[1:] or ["ar", "en", "fr"]:
        vus = set()
        corps = [garde(L), "\\petit{\\RTLt{\\Tsommaire}}\\begin{multicols}{2}\\small\\linespread{1}\\selectfont\\setlength{\\parskip}{0pt}\\makeatletter\\@starttoc{toc}\\makeatother\\end{multicols}\\bigskip", accueil(L)]
        corps += [module(c, L, vus) for c in mods] + [aide_memoire(L, mods)]
        ti = gen.tx(TITRE, L)
        (ICI / f"cours_{L}.tex").write_text(document(L, titre(TITRE, L), ti.replace(" : ", " - ").replace(": ", " - "), "\n".join(corps)), encoding="utf-8")
        print(f"cours_{L}.tex|{PDF[L]}")


if __name__ == "__main__":
    main()
