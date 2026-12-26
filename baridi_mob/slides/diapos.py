#!/usr/bin/env python3
"""Diapos TRÈS faciles (darija) -> slides_ar.tex : en haut 1 ligne (2 au plus), en dessous une grande scène.
Règles : pas de tableau, pas de mot technique. Les dessins viennent de ../moteur/scenes.py.
Pour changer un texte : modifier ici, puis ../build.sh."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "moteur"))
import scenes  # noqa: E402
from gen import _mt, md  # noqa: E402
from scenes import (W, billets, bouton, carte_bleue, cle_or, colis, decor, demi, duo, e_app, e_appel, e_code, e_magasin, e_sms, ecrit, ell,  # noqa: E402
                    g, icone, image, gros_objet, gros_tel, moniteur, papier, pastille, perso, petit_tel, portefeuille, rect, scene, table)

PAGES = []


# ------------------------------------------------------------ mise en page
def une(texte, img, extra=""):
    n = texte.count("\n") + 1
    if n > 2:
        raise SystemExit(f"2 lignes au plus : {texte}")
    lg = max(len(x.replace("*", "")) for x in texte.split("\n"))
    t = min(29 if n == 1 else 23, 870 / lg)
    f = f"\\fontsize{{{t:.1f}}}{{{t * 1.35:.1f}}}\\selectfont\\bfseries"
    v = "**".join(p.replace("\n", "**\n**") if i % 2 else p for i, p in enumerate(texte.split("**")))
    return ("\\begin{tikzpicture}[remember picture, overlay, x=1mm, y=1mm, shift={(current page.south west)}]"
            f"\\begin{{scope}}\\clip[rounded corners=3mm] (4,2) rectangle (156,64);\\node[inner sep=0pt] at (80,33) {{\\includegraphics[width=152mm]{{{img}}}}};\\end{{scope}}"
            f"\\node[align=center, inner sep=0pt, text=encre] at (80,77) {{{_mt({k: v for k in ('fr', 'en', 'ar')}, 'ar', f + ' ')}}};{extra}"
            "\\node[text=gris!70, font=\\tiny] at (5.5,87) {\\LTRv{\\insertframenumber}};\\end{tikzpicture}")


def d(texte, corps):
    PAGES.append(f"\\begin{{frame}}[plain]\n{une(texte, scene(corps))}\n\\end{{frame}}\n")


def quiz(texte, corps, bon, reponse):
    """Question, puis au clic la réponse et un grand signe vert ou rouge."""
    a = scene(corps)
    c, s = ("menthe", "faCheckCircle") if bon else ("corail", "faTimesCircle")
    b = (f"\\fill[white, opacity=.93, rounded corners=4mm] (58,3) rectangle (102,25);\\draw[{c}, line width=2pt, rounded corners=4mm] (58,3) rectangle (102,25);"
         f"\\node[text={c}, inner sep=0pt, font=\\fontsize{{38}}{{42}}\\selectfont] at (91,14) {{\\{s}}};"
         f"\\node[text={c}, inner sep=0pt, font=\\fontsize{{32}}{{36}}\\selectfont\\bfseries] at (71,14) {{\\RTLt{{{'إيه' if bon else 'لا!'}}}}};")
    PAGES.append(f"\\begin{{frame}}[plain]\n\\only<1>{{{une(texte, a)}}}\\only<2>{{{une(reponse, a, b)}}}\n\\end{{frame}}\n")


def bab(n, titre):
    PAGES.append(f"\\couverture{{\\Tmodule}}{{\\Tchapitre\\ \\LTRv{{{n}}}}}{{{md(titre, 'ar')}}}{{}}")


COUV = r"""\begingroup\bandeaufalse\begin{frame}[plain]
\begin{tikzpicture}[remember picture, overlay]
  \fill[left color=lavande, right color=blush] (current page.south west) rectangle (current page.north east);
  \fill[soleil!18] ([xshift=-1cm,yshift=.5cm]current page.south east) circle (2.4cm);
  \fill[prune!10] ([xshift=1cm,yshift=-.5cm]current page.north west) circle (2.4cm);
  \node[fill=white, rounded corners=4mm, inner sep=3mm] at ([xshift=24mm,yshift=22mm]current page.center) {\includegraphics[height=24mm]{poste}};
  \node[inner sep=0pt] at ([xshift=-24mm,yshift=22mm]current page.center) {\includegraphics[height=30mm]{baridimob}};
  \node[text=prune, font=\bfseries\fontsize{34}{40}\selectfont] at ([yshift=-6mm]current page.center) {\RTLt{حمي دراهمك}};
  \node[text=encre, font=\Large\bfseries] at ([yshift=-20mm]current page.center) {\RTLt{ما تخلّيش السرّاق يضحك عليك}};
  \node[text=gris, font=\small] at ([yshift=10mm]current page.south) {\RTLt{\Tprof}};
  \node[text=gris, font=\scriptsize] at ([yshift=4.5mm]current page.south) {\RTLt{درس للتوعية برك، ماشي وثيقة رسمية تاع بريد الجزائر}};
\end{tikzpicture}\end{frame}\endgroup
"""

# ------------------------------------------------------------ écrans et morceaux de scène réutilisés
E_LIEN = e_sms(["دخلولك", "30000 دج"], "اضغط هنا")
E_APK = e_sms(["ركّب هاد", "التحديث!"], app="telegram") + rect(-108, -6, 216, 66, "#c9e6f7", 16) + ecrit(0, 36, "BaridiMob.apk", 24, "#1d4e79")
E_FAUX = rect(-126, -262, 252, 524, "#fff3f3") + ecrit(0, -176, "رقم الكارطة؟", 34) + rect(-100, -156, 200, 50, "#fff", 8, extra='stroke="#d9363e" stroke-width="3"') + ecrit(0, -66, "الكود؟", 34) + rect(-100, -44, 200, 50, "#fff", 8, extra='stroke="#d9363e" stroke-width="3"') + bouton(70, "ابعت", "#d9363e", 150)
E_CADEAU = rect(-126, -262, 252, 524, "#fff6e0") + icone("cadeau", "#d9363e", -110, 165) + ecrit(0, 6, "مبروك!", 44, "#d9363e") + ecrit(0, 52, "ربحت تيليفون", 29)
E_VOCAL = rect(-126, -262, 252, 524, "#e9e2d8") + rect(-126, -262, 252, 92, "#128c5e") + image("whatsapp", -78, -200, 46) + ecrit(30, -188, "ولدي", 34, "#fff") + rect(-110, -130, 220, 130, "#fff", 18) + g(icone("micro", "#128c5e", 0, 66), -76, -66) + "".join(rect(-40 + 11 * i, -66 - h / 2, 6, h, "#5a6b78", 3) for i, h in enumerate((14, 30, 46, 22, 54, 34, 18, 42, 60, 28, 16, 24))) + ecrit(0, 70, "ابعتلي", 38) + ecrit(0, 120, "دراهم!", 38)
E_RECU = rect(-126, -262, 252, 524, "#dfe6ec") + rect(-100, -190, 200, 300, "#fff", 8) + ecrit(0, -130, "وصل", 42, "#1d4e79") + ecrit(0, -50, "45000 دج", 40) + icone("ok", "#3f8f3a", 40, 90)
E_AVION = rect(-126, -262, 252, 524, "#22303c") + ell(0, -110, 82, 82, "#e98b1b") + icone("avion", "#fff", -110, 118) + ecrit(0, 22, "وضع الطيران", 36, "#fff")
E_NEUF = e_app(("كود جديد",), bas=rect(-90, 4, 180, 52, "#fff", 12, extra='stroke="#3f8f3a" stroke-width="4"') + ecrit(0, 45, "• • • •", 44, "#3f8f3a"))
E_VIDE = e_app(("الرصيد:", "0 دج"), "#d9363e")
E_RIEN = e_app(("ما دخل", "والو"))
E_NON = e_sms(["ربحت!"], "اضغط هنا")
E_BUG = rect(-126, -262, 252, 524, "#2a1418") + icone("bug", "#ff5a5a", -60, 210) + ecrit(0, 130, "نقرا الكود", 38, "#fff")
E_MAJ = e_magasin(3).replace("تثبيت", "تحديث")
E_POUB = rect(-126, -262, 252, 524, "#f5f8fb") + icone("poubelle", "#d9363e", -60, 190) + ecrit(0, 100, "امسح", 48, "#d9363e")
E_MAG = rect(-126, -262, 252, 524, "#e9f1f8") + image("googleplay", 0, -120, 120) + image("appstore", 0, 60, 130)

moi = lambda x, qui="karim", face="joie", g_="tient", d_="bas", **k: perso(x, qui, g_, d_, face, **k)
dit = lambda b, qui, e, face="joie", pose="tient": decor(b) + perso(1110, qui, pose, "bas", face) + gros_tel(470, e, qui=qui)     # personnage + gros plan
seul = lambda b, dx, e, qui="karim": demi(b, dx) + gros_tel(376, e, qui=qui)
objet = lambda b, dx, o, qui="karim", k=1.5: demi(b, dx) + gros_objet(376, 310, o, k, qui)
repaire = lambda x=1080, face="joie", e="": decor("repaire") + moniteur(470, 300, e, 1.25) + perso(x, "voleur", "donne", "bas", face)
appel = lambda qui, face, b="salon": duo(demi("repaire", 300) + perso(376, "voleur", "bas", "oreille", "joie"), demi(b, 480) + perso(376, qui, "oreille", "bas", face))
onde = "".join(rect(-196 + 26 * i, -h / 2, 14, h, "#2f7fc0", 7) for i, h in enumerate((30, 70, 120, 60, 160, 210, 130, 80, 180, 220, 140, 60, 110, 50, 24)))
guichet = lambda face, pose: decor("poste") + perso(560, "agent", pose, "bas", face, k=1.3, y=-150) + decor("guichet")

# ------------------------------------------------------------ les diapos
PAGES.append(COUV)
# les personnages : même visage et mêmes vêtements dans toutes les diapos (../personas)
nom = lambda x, t, s, c="#1d4e79": rect(x - 122, 506, 244, 100, "#000", 24, .35, 5) + rect(x - 125, 500, 250, 100, "#fff", 24) + ecrit(x, 546, t, 40, c) + ecrit(x, 584, s, 25, "#4a5560", 400)
EQUIPE = (
    (1370, "karim", "كريم", "يستعمل بريدي موب"), (1065, "samir", "سمير", "يبيع ويشري"), (760, "amine", "أمين", "ديما في التيليفون"), (455, "bilal", "بلال", "يثيق في الناس"), (150, "salah", "عمّي صالح", "بابا أمين"))
d("هادو **صحابنا** في الدرس.", decor("rue") + "".join(perso(x, q, "bas", "bas", "joie", k=1.42) for x, q, _, _ in EQUIPE)
  + "".join(nom(x, t, s) for x, _, t, s in EQUIPE))
d("هادو **يعاونوك**. السرّاق **يكذب عليك**.", duo(demi("poste", 0) + perso(200, "agent", "bas", "bas", "joie", k=1.42) + perso(550, "police", "bas", "bas", "joie", k=1.42) + nom(200, "عون البريد", "ما يطلبش الكود", "#3f8f3a") + nom(550, "الشرطي", "تشكي عندو", "#3f8f3a"),
  demi("repaire", 300) + perso(376, "voleur", "bas", "tient", "joie", k=1.42) + nom(376, "السرّاق", "حاب الكود تاعك", "#d9363e"), True))
bab(1, "دراهمك وين راهم؟")
d("هادا **البريد**. دراهمك عندو.", guichet("joie", "bas"))
d("هادا **بريدي موب**: تشوف دراهمك في التيليفون.", dit("salon", "karim", e_app(("الرصيد:", "20000 دج"))))
d("هادي **الكارطة الذهبية**: تسحب بيها الدراهم.", decor("dab") + perso(1230, "samir", "donne", "bas", "joie", objet=carte_bleue(60)) + gros_objet(290, 260, carte_bleue(), qui="samir"))
d("حسابك كيما **دارك**: فيه دراهمك.", decor("porte") + perso(330, "karim", "bas", "donne", "joie"))
d("**RIP** هو العنوان.\nتعطيه عادي لي راح يخلّصك.", decor("rue") + perso(1130, "karim", "donne", "bas", "joie", objet=g(papier("RIP", 250, 170, 84), k=.62)) + perso(500, "samir", "bas", "bas", "joie"))
d("**الكود** هو المفتاح.\nما تعطيه **لحد**!", decor("porte") + perso(1150, "karim", "stop", "bas", "neutre") + gros_objet(350, 310, g(cle_or(1.15), -20, 52)))
d("عندك **3 مفاتيح**. ما تعطي حتى واحد!", decor("salon") + g(gros_objet(0, 0, carte_bleue(300) + rect(-120, -150, 240, 48, "#d9363e", 24) + ecrit(0, -115, "كود الكارطة", 32, "#fff")), 1270, 310, 1.25)
  + gros_tel(770, e_app(bas=bouton(-10, "كود التطبيق", "#d9363e", 220)), k=.92) + gros_tel(270, e_code(), k=.92))
d("السرّاق ما يكسرش الباب:\n**يطلب منك المفتاح**.", decor("porte") + perso(1160, "karim", "stop", "bas", "neutre") + perso(360, "voleur", "bas", "donne", "joie"))
d("السرّاق **ينسخ اللوغو**.\nشفت اللوغو؟ ما يكفيش!", repaire(e=image("poste", 0, 0, 230, 193)))
d("**740** واحد سرقوهم في الجزائر العاصمة\n(نوفمبر 2026)", decor("rue") + "".join(perso(x, q, "bas", "bas", "triste", k=1.25) for x, q in ((330, "bilal"), (760, "amine"), (1190, "samir"))) + "".join(perso(x, q, a, "bas", "triste", k=1.5) for x, q, a in ((110, "samir", "bas"), (545, "salah", "bas"), (975, "karim", "tete"), (1400, "amine", "bas"))))

bab(2, "السرّاق يعيّطلك")
d("واحد يعيّطلك: **«أنا من البريد!»**", appel("karim", "neutre"))
d("يخلعك ويقولك: **«أعطيني الكود!»**", decor("repaire") + perso(1100, "voleur", "oreille", "bas", "joie") + gros_tel(470, e_code()))
d("عطيتلو الكود؟ **الدراهم يروحو!**", dit("salon", "karim", E_VIDE, "triste", "tete"))
d("ما تقولش الكود. **اقطع الخط!**", duo(seul("salon", 0, e_appel("«البريد»؟")), objet("salon", 480, papier("4829", s=80)), True))
d("البريد **عمرو** ما يطلب منك الكود.", guichet("neutre", "stop"))
d("صوت ولدك في رسالة: **«ابعتلي دراهم!»**", dit("salon", "salah", E_VOCAL, "triste"))
d("ماشي ولدك! السرّاق **قلّد صوتو** بالكمبيوتر.", repaire(e=onde))
d("**عيّط لولدك أنت.** راهو لاباس!", duo(demi("rue", 200) + perso(376, "amine", "oreille", "bas", "joie"), demi("salon", 480) + perso(376, "salah", "bas", "oreille", "joie")))

bab(3, "السرّاق يبعتلك رسالة")
d("توصلك رسالة: **«دخلولك دراهم، اضغط هنا»**", dit("rue", "amine", E_LIEN, "joie"))
d("تضغط؟ تدخل لصفحة **كذّابة تاع السرّاق**.", decor("repaire") + perso(1130, "voleur", "donne", "bas", "joie") + gros_tel(470, E_FAUX, qui="amine"))
d("ما تضغطش. **حلّ بريدي موب وحدك.**", duo(seul("rue", 0, e_app(("الرصيد",)), "amine"), seul("rue", 700, E_LIEN, "amine"), True))
d("يقولك: **«مبروك! ربحت تيليفون!»**", dit("salon", "samir", E_CADEAU))
d("من بعد يطلب **رقم الكارطة**. هادا كذب!", decor("salon") + gros_tel(470, E_FAUX, qui="samir") + gros_objet(1090, 270, carte_bleue(400), 1.05, "samir"))
d("ما تكتب والو. **امسح الرسالة.**", duo(seul("salon", 0, E_POUB, "samir"), seul("salon", 480, E_FAUX, "samir"), True))
d("يبعتلك تطبيق في رسالة: **«ركّبو!»**", dit("salon", "karim", E_APK, "neutre"))
d("التطبيق **يقرا الكود** ويبعتو للسرّاق.", decor("repaire") + perso(1110, "voleur", "tient", "bas", "joie") + gros_tel(470, E_BUG))
d("ركّب من **المتجر** برك، ماشي من رسالة.", duo(seul("salon", 0, E_MAG), seul("salon", 480, E_APK), True))
d("باش تجيب بريدي موب:\n**1. حلّ Google Play**", dit("salon", "karim", e_magasin(1)))
d("2. اكتب BaridiMob، وشوف الاسم:\n**ALGERIE POSTE**", dit("salon", "karim", e_magasin(2), "neutre"))
d("3. اضغط **تثبيت**. ساهلة!", dit("salon", "karim", e_magasin(3)))
d("يقولك: **«لصّق الكارطة على التيليفون!»**", decor("salon") + perso(1230, "bilal", "bas", "bas", "neutre") + gros_tel(370, rect(-126, -262, 252, 524, "#eaf2f8") + ecrit(0, -170, "لصّق هنا", 44) + icone("ondes", "#2f7fc0", -60, 120), qui="bilal") + gros_objet(760, 270, carte_bleue(330), 1, "bilal"))
d("السرّاق يسحب دراهمك **من بعيد!**", decor("dab") + perso(1230, "voleur", "donne", "bas", "joie", objet=g(billets(.5))) + gros_objet(290, 270, g(billets(1.7, 4), -10, 40), 1, "voleur"))
d("خلّي الكارطة **في جيبك**.", duo(demi("salon", 0) + g(portefeuille(1.35), 376, 340), demi("salon", 480) + gros_tel(250, rect(-126, -262, 252, 524, "#eaf2f8") + ecrit(0, -170, "لصّق هنا", 44), k=.9, qui="bilal") + gros_objet(520, 290, carte_bleue(300), .95, "bilal"), True))

bab(4, "السرّاق يشري منك")
d("تبيع حاجة. يقولك: **«نشريها! ابعتلي الكود»**", duo(demi("repaire", 300) + perso(376, "voleur", "bas", "oreille", "joie"), demi("salon", 480) + perso(376, "amine", "oreille", "bas", "neutre", k=1.35, y=-110) + table(510) + g(colis(.8), 376, 480)))
d("الكود: **لا**. RIP: **إيه**.", duo(objet("salon", 0, papier("RIP", 300, 190, 90), "amine"), seul("salon", 480, e_code(), "amine"), True))
d("يبعتلك صورة: **«شوف، خلّصتك!»**", decor("repaire") + perso(1110, "voleur", "oreille", "bas", "joie") + gros_tel(470, E_RECU, qui="samir"))
d("شوف بريدي موب: **ما دخل والو!**", dit("salon", "samir", E_RIEN, "neutre"))
d("الدراهم يدخلو، **من بعد** تعطي السلعة.", duo(demi("salon", 0) + perso(250, "samir", "bas", "bas", "joie", k=1.35, y=-110) + table(510) + g(colis(.8), 250, 480) + gros_tel(560, e_app(("دخلو", "45000 دج"), "#3f8f3a"), k=.82, qui="samir"), demi("rue", 700) + perso(150, "samir", "bas", "bas", "neutre") + perso(600, "voleur", "bas", "bas", "joie") + g(colis(.95), 376, 400), True))
d("يقولك: **«سلّفلي حسابك، نعطيك 5000 دج»**", decor("rue") + perso(1120, "bilal", "bas", "bas", "neutre") + perso(450, "voleur", "bas", "donne", "joie", objet=g(billets(.62))))
d("يدخّل فيه دراهم مسروقين.\n**الشرطة تجي عندك أنت!**", decor("commissariat") + perso(430, "police", "bas", "donne", "neutre") + perso(1110, "bilal", "tete", "bas", "triste"))
d("قول: **لا!** الحساب والكارطة ليك أنت.", decor("rue") + perso(1080, "bilal", "stop", "bas", "neutre") + perso(330, "voleur", "bas", "bas", "triste"))

bab(5, "سرقوك؟ دير 4 حوايج بالخف")
d("**1. اقطع الأنترنت** في تيليفونك.", dit("salon", "karim", E_AVION, "neutre"))
d("**2. بدّل الكود** من تيليفون واحد آخر.", decor("salon") + perso(1330, "amine", "bas", "bas", "neutre", k=1.5) + perso(960, "karim", "tient", "bas", "neutre") + gros_tel(440, E_NEUF))
d("**3. عيّط للبريد: 1530**", duo(demi("poste", 0) + perso(376, "agent", "bas", "oreille", "joie") + image("poste", 640, 200, 130, 109), demi("salon", 480) + perso(376, "karim", "oreille", "bas", "neutre")))
d("**4. روح للشرطة** ولا للدرك.", decor("commissariat") + perso(1110, "karim", "tient", "bas", "neutre") + perso(470, "police", "bas", "donne", "neutre"))
_num = [(1260, "1530", "البريد", "#1d4e79"), (760, "1548", "الشرطة", "#b9770e"), (260, "1055", "الدرك", "#3f8f3a")]
d("صوّر هاد **الأرقام** بتيليفونك.", decor("salon") + "".join(rect(x - 224, 40, 448, 540, "#000", 40, .35, 8) + rect(x - 230, 34, 460, 540, "#fff", 40) + rect(x - 230, 34, 460, 540, "none", 40, extra=f'stroke="{c}" stroke-width="9"')
  + (image("poste", x, 160, 190, 160) if n == "1530" else g(scenes.path("M0,-90 C30,-70 60,-62 84,-62 C84,20 50,70 0,96 C-50,70 -84,20 -84,-62 C-60,-62 -30,-70 0,-90Z", c) + icone("ok", "#fff", 0, 90), x, 160)) + ecrit(x, 400, n, 150, c) + ecrit(x, 510, t, 70) for x, n, t, c in _num))

bab(6, "جرّب روحك: إيه ولا لا؟")
quiz("«أنا من البريد، أعطيني الكود». **نعطيه؟**", appel("samir", "neutre"), False, "**لا!** اقطع الخط.")
quiz("صاحبك يخلّصك. يطلب RIP. **نعطيه؟**", decor("rue") + perso(1130, "karim", "tient", "bas", "neutre") + perso(420, "amine", "bas", "donne", "joie", objet=g(billets(.6))), True, "**إيه.** RIP هو العنوان برك.")
quiz("رسالة: «ربحت! اضغط هنا». **نضغط؟**", dit("salon", "amine", E_NON, "neutre"), False, "**لا!** امسح الرسالة.")
quiz("المتجر يقولك: كاين تحديث. **نديرو؟**", dit("salon", "samir", E_MAJ, "neutre"), True, "**إيه.** المتجر هو الصحيح.")
quiz("بعتلك صورة الوصل. **نعطيه السلعة؟**", decor("rue") + perso(1230, "voleur", "donne", "bas", "joie") + gros_tel(400, E_RECU, qui="samir") + g(colis(.8), 790, 470), False, "**لا!** شوف بريدي موب قبل.")
quiz("«خلّصني، نرجّعلك دراهمك». **نخلّصو؟**", appel("bilal", "triste"), False, "**لا!** هادا سرّاق ثاني.")
d("**ما نعطيش** الكود. **ما نضغطش** الرابط.\nشكّيت؟ **نقطع!**", decor("salon") + "".join(gros_tel(x, e, k=.92) + pastille(x + 150, 90, False) for x, e in ((1230, e_code()), (750, E_LIEN))) + gros_tel(270, e_appel("؟"), k=.92) + pastille(420, 90, True))
d("احكيها لـ**باباك** و**جدّك**. احميهم!", decor("salon") + perso(520, "salah", "bas", "bas", "joie") + perso(1010, "karim", "donne", "bas", "joie"))


def main():
    scenes.flush()
    used = {n for p in PAGES for n in __import__("re").findall(r"s-[0-9a-f]{10}", p)}
    for f in scenes.SORTIE.glob("s-*.jpg"):          # scènes qui ne servent plus
        if f.stem not in used:
            f.unlink()
    out = ["% Fichier généré par diapos.py : ne pas modifier ici", "\\documentclass[aspectratio=169,11pt]{beamer}", "\\newcommand{\\slang}{ar}",
           "\\input{slides_style}", "\\begin{document}", "\\def\\couvcible{}"] + PAGES + ["\\end{document}"]
    (HERE / "slides_ar.tex").write_text("\n".join(out), encoding="utf-8")
    print(len(PAGES), "diapos,", len(used), "scènes")


if __name__ == "__main__":
    main()
