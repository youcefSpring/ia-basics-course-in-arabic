#!/usr/bin/env python3
"""Écrit un fichier .tex par TP et par langue (contenu : tps.py ; style et outils : ../Courses).
python3 gen_tp.py [ar|en|fr] [--only N] ; affiche « fichier.tex|dossier/nom du PDF »."""
import importlib
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI), str(ICI.parent / "Courses"), str(ICI.parent / "Slides")]
from a4 import T, agrandi, bloc_code, boite, dessin, document, gen, puces, rendre, t, tableau, titre  # noqa: E402
from kit import STEPS, MAP  # noqa: E402
from pedagogie import M, COUL  # noqa: E402
from tps import TPS, HEAD, SAVE  # noqa: E402

W = lambda *a: a
TP = {"fr": "TP", "en": "Lab", "ar": "تطبيق"}
C5 = ["prune", "rose", "soleil", "menthe", "corail"]


def nom(s):
    s = re.sub("[\u064b-\u0652]", "", s)      # sans harakat dans un nom de fichier
    return re.sub(r"\W+", "_", s.replace("'", "_")).strip("_")


def tp(d, L):
    n = d["n"]
    et = {"fr": f"TP \\LTRv{{{n}}}", "en": f"Lab \\LTRv{{{n}}}", "ar": f"العمل التطبيقي \\LTRv{{{n}}}"}[L]
    s = [f"\\begin{{tcolorbox}}[enhanced, arc=4mm, boxrule=0pt, frame hidden, interior style={{left color=prune, right color=rose}}, halign=flush center, top=9pt, bottom=9pt, before skip=0pt, after skip=8pt]"
         f"\\color{{white}}{{\\khatt\\bfseries\\RTLt{{{et}}}}}\\par\\smallskip{{\\khatt\\bfseries\\LARGE\\RTLt{{{titre(d['titre'], L)}}}}}\\end{{tcolorbox}}"]
    dots = "\\,\\dotfill"
    s.append("\\noindent{\\small " + titre(W("Nom", "Name", "الاسم"), L) + dots + "\\ " + titre(W("Groupe", "Group", "الفوج"), L) + "\\,\\makebox[2.4cm]{\\dotfill}\\ " + titre(W("Note", "Mark", "العلامة"), L) + "\\ \\makebox[1.5cm]{\\dotfill}\\LTRv{/\\,20}}\\par\\smallskip")
    gen.BRAND_ON[0] = False      # pas de logo dans ce petit tableau
    s.append(tableau([W("Durée", "Time", "المدة"), W("Matériel", "You need", "الأدوات"), W("Avant", "Before", "قبل البداية")],
                     [[W(d["duree"], d["duree"], d["duree"].replace(" h", " سا").replace("سا 30", "سا و 30 د")), d["mat"], W(f"module {d['mod']} du cours : lire et installer les outils", f"module {d['mod']} of the course: read it and install the tools", f"الوحدة {d['mod']} من الدرس: القراءة وتثبيت الأدوات")]], L, [0.16, 0.46, 0.34]))
    gen.BRAND_ON[0] = True
    s.append(boite("prune", "faBullseye", W("À la fin, tu sais…", "At the end, you can…", "في النهاية تستطيع…"), puces(d["buts"], L), L))
    pb = [x for x in importlib.import_module(f"content_ch{d['mod']}").SLIDES if x.get("pb")][d["pb"]]
    s.append("\\petit{" + titre(W("L'histoire", "The story", "القصة"), L) + "}\n" + agrandi(dessin(pb["pic"], L)))
    chemin = STEPS(("x",) * 3, *[(c, e["titre"], (f"{e['pts']} points",) * 2 + (f"{e['pts']} نقاط" if 3 <= e["pts"] <= 10 else "نقطتان",)) for c, e in zip(C5, d["etapes"])])
    s.append("\\petit{" + titre(W("Le chemin du TP", "The path of this lab", "مراحل العمل"), L) + "}\n" + rendre(chemin, L, None))
    s.append("\\petit{" + titre(W("Le schéma", "The diagram", "المخطط"), L) + "}\n" + agrandi(dessin(d["pic"], L)))
    if d["plan"]:
        s.append(tableau(d.get("plan_head", HEAD), d["plan"], L, [0.18, 0.32, 0.25, 0.21]))
    for i, e in enumerate(d["etapes"], 1):
        gen.VU.clear()
        s.append(f"\\etapeTP{{{i}}}{{{titre(e['titre'], L)}}}\n" + puces([x for x in e["faire"] if x is not SAVE], L))
        if e["code"]:
            s.append(bloc_code(e["code"], L, e["badge"]))
        if e["out"]:
            lab = W("Tu dois voir (résultat réel) :", "You must see (real result):", "يجب أن ترى (نتيجة حقيقية):") if e["reel"] else W("Tu dois voir (exemple) :", "You must see (example):", "يجب أن ترى (مثال):")
            s.append("\\par\\Needspace*{5\\baselineskip}\\noindent{\\small\\bfseries\\color{gris}" + titre(lab, L) + "}\\par\\nopagebreak\n" + "\\begin{ecran}\\begin{lignes}\\color{white}\n"
                     + "\n".join(f"\\lcode{{{gen.esc(l) or '~'}}}" for l in e["out"].split("\n")) + "\n\\end{lignes}\\end{ecran}\n")
        if SAVE in e["faire"]:
            s.append(puces([SAVE], L))
        if e["voir"]:
            s.append("\\par\\noindent{\\small\\bfseries\\color{gris}" + titre(W("Tu dois voir :", "You must see:", "يجب أن ترى:"), L) + "} " + t(e["voir"], L) + "\\par\n")
        if d.get("table") and d["table"][0] == i - 1:
            s.append(tableau(d["table"][1], d["table"][2], L, [0.1, 0.6, 0.26] if n == 9 else [0.46, 0.25, 0.25]))
        p = e["pts"]
        s.append(boite("soleil", "faPencil*", W(f"Question {i} ({p} points)", f"Question {i} ({p} points)", f"السؤال {i} ({p} نقاط)" if p > 2 else f"السؤال {i} (نقطتان)"), t(e["q"], L) + "\\trait" * (2 if p < 5 else 3) + "\\par\\vspace{1mm}", L))
    m = M[d["mod"]]
    carte = MAP(("x",) * 3, ("À retenir", "Remember", "تذكّر"), *[(h, x, k) for (h, x), k in zip(m["resume"], COUL)])
    s.append("\\Needspace*{18\\baselineskip}\\petit{" + titre(W("À retenir du module", "Remember from the module", "تذكّر من الوحدة"), L) + "}\n" + rendre(carte, L, None))
    s.append(boite("soleil", "faHome", W("Devoir", "Homework", "واجب منزلي"), t(d["devoir"], L), L))
    s.append("\\clearpage\\petit{" + titre(W("Corrigé (regarde après avoir essayé !)", "Answers (look after you try!)", "الأجوبة (انظر بعد المحاولة!)"), L) + "}\n")
    s.append(tableau([W("Question", "Question", "السؤال"), W("Réponse", "Answer", "الجواب"), W("Points", "Points", "النقاط")], [[str(i), e["r"], str(e["pts"])] for i, e in enumerate(d["etapes"], 1)], L, [0.13, 0.71, 0.12]))
    s.append(boite("menthe", "faHome", W("Le devoir", "The homework", "الواجب"), t(d["rd"], L) + (bloc_code(d["rcode"], L, "Python") if d.get("rcode") else ""), L))
    return "\n".join(s)


def main():
    a = sys.argv[1:]
    only = int(a.pop(a.index("--only") + 1)) if "--only" in a else None
    a = [x for x in a if x != "--only"]
    for L in a or ["ar", "en", "fr"]:
        for d in TPS:
            if only in (None, d["n"]):
                n, ti = d["n"], gen.tx(T(*d["titre"]), L)
                f = f"tp{n:02d}_{L}.tex"
                pdf = f"{TP[L]} {n} - " + ti.replace(" : ", ", ").replace(": ", "، " if L == "ar" else ", ")
                (ICI / f).write_text(document(L, titre(T("Réseaux : prêt pour l'emploi 2027", "Networks: job-ready 2027", "الشبكات: جاهز للعمل 2027"), L), pdf, tp(d, L), "../Courses/style"), encoding="utf-8")
                print(f"{f}|{L}/{TP[L]}{n:02d}_{nom(ti)}.pdf")


if __name__ == "__main__":
    main()
