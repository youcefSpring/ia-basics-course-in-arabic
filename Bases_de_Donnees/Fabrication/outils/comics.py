"""Histoires « problème / solution » du début des chapitres -> ../figures/<langue>/bd_chN.tex"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "Slides"))
import stories as st  # noqa: E402
from langue import LANG, tr  # noqa: E402


def sc(c, face, term, bulle, pense=False):
    def f(L):
        return st.person(-22, c, face=face, arms=("bas", "avant")) + st.terminal(16, term) + (st.think if pense else st.say)(0, 31.5, min(66, max(30, len(bulle) * 1.36 + 6)), 8, st.T(bulle), (-20, 21), L)
    return f


BD = {
    1: ((tr("La boutique garde tout dans **un fichier**.", "The shop keeps everything in **one file**.", "المتجر يحفظ كلّ شيء في **ملفّ واحد**."),
         sc("soleil", "triste", tr(["Amine : Alger", "Amine : Oran ??"], *[["Amine: Algiers", "Amine: Oran ??"]] * 2), tr("Où habite Amine ?", "Where does Amine live?", "أين يسكن أمين؟"), True)),
        (tr("Une **base de données** : chaque chose une fois.", "A **database**: each thing only once.", "**قاعدة بيانات**: كلّ شيء مرّة واحدة."),
         sc("soleil", "joie", tr(["client 1 : Amine", "ville : Oran"], *[["customer 1: Amine", "city: Oran"]] * 2), tr("Une seule réponse, la bonne !", "One answer, the right one!", "جواب واحد، وهو الصحيح!"))),
        tr("une base de données évite de répéter, donc évite de se tromper.", "a database avoids repeating, so it avoids mistakes.", "قاعدة البيانات تتجنّب التكرار، فتتجنّب الخطأ.")),
    2: ((tr("Un seul **grand tableau** pour tout.", "One **big table** for everything.", "**جدول كبير** واحد لكلّ شيء."),
         sc("menthe", "triste", tr(["je supprime 102", "Bilal a disparu !"], *[["delete order 102", "Bilal is gone!"]] * 2), tr("J'ai perdu un client !", "I lost a customer!", "أضعت زبونًا!"), True)),
        (tr("Des **petites tables** reliées par des clés.", "**Small tables** linked by keys.", "**جداول صغيرة** تربطها مفاتيح."),
         sc("menthe", "joie", tr(["client", "commande, produit"], *[["customer", "orders, product"]] * 2), tr("Une table, une seule idée !", "One table, one single idea!", "جدول واحد، فكرة واحدة!"))),
        tr("**normaliser**, c'est découper une table pour qu'elle parle d'une seule chose.", "to **normalise** is to split a table so that it speaks about one thing.", "**التطبيع** هو تقسيم الجدول ليتكلّم عن شيء واحد.")),
    3: ((tr("Mille commandes : je cherche **à la main**.", "A thousand orders: I search **by hand**.", "ألف طلبية: أبحث **يدويًّا**."),
         sc("rose", "triste", tr(["101, 102, 103", "104, 105 ..."], *[["101, 102, 103", "104, 105 ..."]] * 2), tr("Qui a acheté un casque ?", "Who bought a headset?", "من اشترى سمّاعة؟"), True)),
        (tr("Je **pose la question** en SQL.", "I **ask the question** in SQL.", "**أطرح السؤال** بلغة SQL."),
         sc("rose", "joie", tr(["SELECT nom", "FROM client ..."], *[["SELECT name", "FROM customer ..."]] * 2), tr("Réponse : Amine et Yacine !", "Answer: Amine and Yacine!", "الجواب: أمين وياسين!"))),
        tr("l'**algèbre** dit comment calculer ; **SQL** dit ce que je veux.", "**algebra** says how to compute; **SQL** says what I want.", "**الجبر** يقول كيف نحسب؛ و**SQL** تقول ماذا نريد.")),
}
if __name__ == "__main__":
    d = ICI / "figures" / LANG
    d.mkdir(parents=True, exist_ok=True)
    for n, (pb, sol, note) in BD.items():
        s = st.strip([(st.T(pb[0]), pb[1]), (st.T(sol[0]), sol[1])], st.T(note), cap_h=15.5, static=True, decor=["bureau", "classe"][n % 2], pb=True)(LANG)
        (d / f"bd_ch{n}.tex").write_text(s.replace("\\noindent", "", 1) + "%\n", encoding="utf-8")
