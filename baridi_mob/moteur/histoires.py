#!/usr/bin/env python3
"""Écrit les histoires dessinées du cours : ../cours/histoires/<clé>.tex (texte en darija).
Pour changer une phrase : modifier ce fichier puis relancer ../build.sh."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stories  # noqa: E402
from stories import (fa, icon, img, pc, person, phone, say, spy, strip, tag, think, _txt)  # noqa: E402


def D(s):
    return {"fr": s, "en": s, "ar": s}


stories.RETENIR = D("ما تنساش")
TEL = "\\tiny"
BOIS = "brown!75!black"


def ecran(x, haut, bas=None, col="encre", y=11):
    """Téléphone : une ligne en haut, une étiquette ou une icône (code TikZ) en bas."""
    def f(L):
        return phone(x, y, _txt(x, y + 3, D(haut), L, TEL, col) + (bas(L) if bas else ""), 12, 20)
    return f


def carte(x, y, a=0, w=11):
    """Carte Edahabia (spécimen officiel du site poste.dz : numéro 1234...)."""
    return f"\\node[inner sep=0pt, rotate={-a}] at ({x},{y}) {{\\includegraphics[width={w}mm]{{dahabia}}}};"


def montant(x, y, v, col):
    return f"\\node[inner sep=0pt, text={col}, font=\\scriptsize\\bfseries] at ({x},{y}) {{\\LTRv{{{v}}}}};"


AVANT, HAUT = ("bas", "avant"), ("bas", "haut")
H = {
    "appel": (("labo", "rue", "labo"), "البريد عمرو ما يعيّطلك باش يطلب منك الكود.", [
        ("السرّاق يعيّط ويقول:\n**«أنا من البريد»**.", lambda L: person(-12, "rose", "barbe", "neutre", arms=AVANT) + icon(0, 13, "faPhone", "menthe") + spy(12)
         + say(0, 30.5, 36, 10, D("خويا، حسابك\nراح يتبلّع اليوم!"), (10.5, 20.8), L)),
        ("يخلعو باش ما يخمّمش،\nويطلب **كود SMS**.", lambda L: ecran(-9, "**الكود:**\n482913", lambda L: tag(-9, 7, D("SMS"), L, "soleil"))(L) + spy(9)
         + say(0, 30.5, 36, 10, D("اقرالي الكود لي\nوصلك، دروك دروك!"), (7.5, 20.8), L)),
        ("عطاه الكود:\nالحساب **تفرّغ**.", lambda L: person(-9, "rose", "barbe", "triste", arms=AVANT) + phone(9, 11, img(9, 14.5, "baridimob", 7) + tag(9, 7, D("0 دج"), L, "corail"), 12, 20)
         + think(0, 30.5, 36, 8, D("دراهمي راحو!"), (-7.5, 20.8), L))]),
    "virement": ("rue", "الدراهم تشوفهم داخل التطبيق، ماشي في SMS.", [
        ("أمين توصلو SMS:\n**«دخلولك دراهم»**.", lambda L: person(-9, "soleil", "barbe", arms=AVANT) + ecran(9, "**30000 دج**\nدخلولك", lambda L: _txt(9, 7, D("اضغط هنا"), L, TEL, "soleil"))(L)
         + think(0, 30.5, 36, 8, D("شكون بعتلي؟!"), (-7.5, 20.8), L)),
        ("الرابط يدّي لصفحة\n**مزوّرة** تشبه الرسمية.", lambda L: ecran(-9, "الاسم؟\nالكود؟", lambda L: tag(-9, 7, D("دخول"), L, "corail"))(L) + spy(9)
         + think(0, 30.5, 36, 10, D("كلش لي يكتبو\nيوصلني أنا!"), (7.5, 20.8), L)),
        ("أمين ما ضغطش:\n**حلّ التطبيق وحدو**.", lambda L: person(-9, "soleil", "barbe", arms=HAUT) + phone(9, 11, img(9, 15, "baridimob", 7) + _txt(9, 8, D("ما دخل\nوالو"), L, TEL), 12, 20)
         + say(0, 30.5, 36, 10, D("ما كان والو:\nهادا فخ!"), (-7.5, 20.8), L))]),
    "tombola": ("classe", "الربح الحقيقي ما يطلبش رقم الكارطة.", [
        ("سمير يشوف صفحة:\n**«اربح تيليفون!»**", lambda L: person(-9, "menthe", "barbe", arms=AVANT) + ecran(9, "**مبروك!**\nربحت", lambda L: icon(9, 7.5, "faGift", "corail", "\\Large"))(L)
         + say(0, 30.5, 36, 8, D("واو! ربحت!"), (-7.5, 20.8), L)),
        ("يطلبو منو **رقم الكارطة**\n«باش نبعتو الكادو».", lambda L: carte(-9, 9, 8) + icon(-9, 17, "faQuestion", "corail", "\\Large") + spy(9)
         + say(0, 30.5, 36, 10, D("اكتب رقم الكارطة\nو200 دج توصيل!"), (7.5, 20.8), L)),
        ("سمير يبلّغ على الصفحة\n**وما يكتب والو**.", lambda L: person(-9, "menthe", "barbe", arms=HAUT) + ecran(9, "تبليغ على\nالصفحة", lambda L: icon(9, 7.5, "faFlag", "corail", "\\Large"))(L)
         + say(0, 30.5, 36, 10, D("ما شاركتش أصلًا،\nكيفاش ربحت؟"), (-7.5, 20.8), L))]),
    "apk": (("labo", "labo", "rue"), "التحديث يجي من المتجر الرسمي، عمرو ما يجي في رسالة.", [
        ("ياسين يوصلو ملف:\n**«تحديث جديد»**.", lambda L: person(-9, "soleil", "barbe", arms=AVANT) + phone(9, 11, img(9, 15.5, "telegram", 5) + _txt(9, 8, D("تحديث\n`.apk`"), L, TEL), 12, 20)
         + say(0, 30.5, 36, 10, D("تحديث جديد؟\nنركّبو دروك!"), (-7.5, 20.8), L)),
        ("التطبيق المزوّر يطلب\n**يقرا SMS تاعك**.", lambda L: person(-9, "soleil", "barbe", "neutre", arms=AVANT) + ecran(9, "تسمحلي نقرا\nالرسائل؟", lambda L: tag(9, 7, D("نعم"), L, "corail"))(L)
         + think(0, 30.5, 36, 10, D("بالاك لازم...\nنضغط «نعم»."), (-7.5, 20.8), L)),
        ("في الليل، السرّاق يقرا الكود\nو**يحوّل الدراهم**.", lambda L: ecran(-9, "الكود وصل\n**للسرّاق**", lambda L: icon(-9, 7, "faBug", "corail", "\\Large"))(L) + spy(9)
         + say(0, 30.5, 36, 10, D("هو راقد، والكود\nيجيني وحدو!"), (7.5, 20.8), L))]),
    "nfc": (("labo", "labo", "rue"), "الكارطة ما تلصّقهاش في تيليفون كي يطلبها منك واحد.", [
        ("يعيّط «عون البنك»:\n**ركّب تطبيق الحماية**.", lambda L: person(-12, "prune", "barbe", "neutre", arms=AVANT) + icon(0, 13, "faPhone", "menthe") + spy(12)
         + say(0, 30.5, 38, 10, D("ركّب هاد التطبيق،\nيحميلك الكارطة!"), (10.5, 20.8), L)),
        ("بلال **يلصّق الكارطة**\nويكتب الكود السري.", lambda L: person(-11, "prune", "barbe", "neutre", arms=AVANT) + phone(9, 11, _txt(9, 16, D("لصّق\nالكارطة"), L, TEL), 12, 20) + carte(9, 7.5, 12) + icon(17.5, 9, "faWifi", "corail", "\\normalsize")
         + think(0, 30.5, 36, 8, D("هكّا نحميها..."), (-9.5, 20.8), L)),
        ("في نفس اللحظة، السرّاق\n**يسحب من بعيد**.", lambda L: pc(-8, icon(-8, 13.7, "faMoneyBillWave", "menthe", "\\LARGE"), 14) + spy(10)
         + say(0, 30.5, 36, 10, D("الكارطة في جيبو،\nوالدراهم عندي!"), (8.5, 20.8), L))]),
    "vente": ("rue", "باش يدخلولك الدراهم، يكفي رقم الحساب RIP.", [
        ("كريم يبيع مانيطة.\nواحد يقول: **نشريها**.", lambda L: person(-12, "rose", "barbe", arms=AVANT) + icon(0, 18.5, "faGamepad", "prune", "\\LARGE") + spy(12)
         + say(0, 30.5, 36, 10, D("نشريها بلا ما\nنشوفها! نخلّصك دروك."), (10.5, 20.8), L)),
        ("من بعد يطلب **الكود**\n«باش يدخلو الدراهم».", lambda L: ecran(-9, "**الكود:**\n730518", lambda L: tag(-9, 7, D("SMS"), L, "soleil"))(L) + spy(9)
         + say(0, 30.5, 36, 10, D("ابعتلي الكود باش\nيدخلولك الدراهم!"), (7.5, 20.8), L)),
        ("كريم فاهم اللعبة:\n**الكود يخرّج، ما يدخّلش**.", lambda L: person(-9, "rose", "barbe", arms=HAUT) + ecran(9, "بلوك", lambda L: icon(9, 9, "faBan", "corail", "\\LARGE"))(L)
         + say(0, 30.5, 36, 10, D("عندك RIP تاعي،\nوهو يكفيك!"), (-7.5, 20.8), L))]),
    "recu": (("rue", "labo", "labo"), "صورة الوصل ماشي دراهم: شوف الرصيد في التطبيق.", [
        ("الشاري يبعت **صورة وصل**:\n«راني خلّصتك».", lambda L: ecran(-9, "**وصل**\n45000 دج", lambda L: icon(-9, 7, "faCheck", "menthe", "\\large"))(L) + spy(9)
         + say(0, 30.5, 36, 10, D("شفت الوصل؟\nابعت السلعة!"), (7.5, 20.8), L)),
        ("سمير يحلّ التطبيق:\n**ما دخل والو**.", lambda L: person(-9, "menthe", "barbe", "neutre", arms=AVANT) + phone(9, 11, img(9, 15, "baridimob", 7) + _txt(9, 8, D("ما دخل\nوالو"), L, TEL), 12, 20)
         + think(0, 30.5, 36, 10, D("الصورة تتبدّل\nفي دقيقة..."), (-7.5, 20.8), L)),
        ("السلعة تبقى عندو\n**حتى يدخلو الدراهم**.", lambda L: person(-9, "menthe", "barbe", arms=HAUT) + icon(9, 8.5, "faBox", BOIS, "\\Huge")
         + say(0, 30.5, 36, 10, D("الدراهم في الحساب،\nمن بعد السلعة."), (-7.5, 20.8), L))]),
    "mule": (("classe", "labo", "labo"), "حسابك وكارطتك ما تسلّفهم لحتى واحد.", [
        ("«زميل» يقترح عليه\n**دراهم ساهلين**.", lambda L: person(-12, "soleil", "barbe", arms=AVANT) + carte(0, 8, 8) + spy(12)
         + say(0, 30.5, 36, 10, D("سلّفلي حسابك،\nنعطيك 5000 دج!"), (10.5, 20.8), L)),
        ("دراهم **مسروقين**\nيدخلو ويخرجو.", lambda L: spy(-12) + pc(6, montant(6, 15.5, "+90000", "menthe") + montant(6, 11.9, "-90000", "corail"), 16)
         + think(0, 30.5, 36, 10, D("الاسم تاعو هو،\nماشي تاعي!"), (-10.5, 20.8), L)),
        ("التحقيق يوصل\nلـ**مول الحساب**.", lambda L: person(-9, "soleil", "barbe", "triste", arms=AVANT) + icon(9, 11, "faBalanceScale", "encre", "\\Huge")
         + think(0, 30.5, 36, 10, D("الحساب باسمي...\nواش نقول؟"), (-7.5, 20.8), L))]),
    "voix": ("bureau", "اقطع، وعاود عيّط أنت للرقم لي تعرفو.", [
        ("عمي صالح يسمع\n**صوت ولدو** في رسالة.", lambda L: person(-9, "gris", "barbe", "triste", arms=AVANT, hc="gris!75") + phone(9, 11, img(9, 15, "whatsapp", 5) + icon(9, 8, "faMicrophone", "corail", "\\Large"), 12, 20)
         + say(0, 30.5, 38, 10, D("بابا، درت حادث!\nابعتلي 60000 دج!"), (9, 21.5), L)),
        ("الصوت **مقلّد** بالذكاء\nالاصطناعي.", lambda L: spy(-12) + pc(6, icon(6, 13.7, "faRobot", "soleil", "\\Huge"), 16)
         + think(0, 30.5, 36, 10, D("خديت صوتو من\nفيديو في الأنترنت."), (-10.5, 20.8), L)),
        ("يعيّط لولدو في\n**رقمو القديم**.", lambda L: person(-9, "gris", "barbe", arms=HAUT, hc="gris!75") + ecran(9, "**ولدي:**\nلاباس!", lambda L: icon(9, 7, "faPhone", "menthe", "\\Large"))(L)
         + say(0, 30.5, 36, 10, D("الحمد لله،\nكان كذب!"), (-7.5, 20.8), L))]),
    "secours": (("labo", "labo", "classe"), "الوقت هو الدراهم: كل دقيقة تحسب.", [
        ("كريم فاق. أول حاجة:\n**يقطع الأنترنت**.", lambda L: person(-9, "rose", "barbe", "neutre", arms=AVANT) + ecran(9, "وضع\nالطيران", lambda L: icon(9, 7, "faPlane", "soleil", "\\Large"))(L)
         + say(0, 30.5, 36, 8, D("نقطع عليه الطريق!"), (-7.5, 20.8), L)),
        ("بتيليفون **واحد آخر**:\nيعيّط لـ**1530**.", lambda L: person(-9, "rose", "barbe", "neutre", arms=AVANT) + phone(9, 11, img(9, 14.5, "poste", 8) + tag(9, 7, D("1530"), L, "menthe"), 12, 20)
         + say(0, 30.5, 36, 10, D("بلّعولي الكارطة\nوالحساب، من فضلكم!"), (-7.5, 20.8), L)),
        ("يحفظ الدليل\nو**يدير شكوى**.", lambda L: person(-9, "rose", "barbe", arms=HAUT) + icon(9, 14, "faFile*", "prune", "\\Huge") + tag(9, 5.5, D("1548 / 1055"), L, "soleil")
         + say(0, 30.5, 36, 10, D("عندي الصور والأرقام\nوالساعة بالضبط."), (-7.5, 20.8), L))]),
}


def main():
    out = HERE.parent / "cours" / "histoires"
    for key, (decor, note, cases) in H.items():
        tex = strip([(D(c), d) for c, d in cases], D(note), static=True, decor=decor)("ar")
        (out / f"{key}.tex").write_text("% Généré par moteur/histoires.py : ne pas modifier ici\n" + tex + "%\n", encoding="utf-8")
    print(len(H), "histoires")


if __name__ == "__main__":
    main()
