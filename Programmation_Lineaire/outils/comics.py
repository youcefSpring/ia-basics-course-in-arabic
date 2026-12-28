"""Histoires « problème / solution » du début des chapitres -> ../figures/<langue>/bd_chN.tex"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "Slides"))
import stories as st  # noqa: E402
from langue import LANG, tr  # noqa: E402

P = st.person


def sc(c, face, term, bulle, pense=False):
    def f(L):
        return P(-22, c, face=face, arms=("bas", "avant")) + st.terminal(16, term) + (st.think if pense else st.say)(0, 31.5, min(66, max(30, len(bulle) * 1.36 + 6)), 8, st.T(bulle), (-20, 21), L)
    return f


BD = {
    1: ((tr("Je produis **au hasard**.", "I produce **at random**.", "أنتج **بالصدفة**."),
         sc("soleil", "triste", tr(["T-shirts : 5 ?", "Mugs : 5 ?"], ["T-shirts: 5?", "Mugs: 5?"], ["T-shirts: 5?", "Mugs: 5?"]), tr("Je gagne peu. Pourquoi ?", "I earn little. Why?", "أربح قليلًا. لماذا؟"), True)),
        (tr("J'écris le problème **en maths**.", "I write the problem **in maths**.", "أكتب المسألة **بالرياضيات**."),
         sc("soleil", "joie", ["max Z = 3x1+2x2", "2x1 + x2 <= 18"], tr("Le calcul choisit pour moi !", "The maths chooses for me!", "الحساب يختار لي!"))),
        tr("un **programme linéaire** = un but + des limites, écrits avec des additions.", "a **linear program** = a goal + limits, written with additions.", "**البرنامج الخطي** هو هدف مع حدود، نكتبها بعمليات الجمع.")),
    2: ((tr("Il y a **trop de choix** possibles.", "There are **too many** possible choices.", "توجد **خيارات كثيرة** جدًّا."),
         sc("menthe", "triste", ["(0,0) (1,0)", "(1,1) (2,5) ..."], tr("Je dois tout essayer ?", "Must I try them all?", "هل أجرّب كلّ شيء؟"), True)),
        (tr("Je **dessine** : seuls les coins comptent.", "I **draw**: only the corners matter.", "**أرسم**: الأركان وحدها مهمّة."),
         sc("menthe", "joie", tr(["5 coins", "le meilleur : D"], ["5 corners", "the best: D"], ["5 corners", "the best: D"]), tr("Cinq essais, et c'est fini !", "Five tries, and it is done!", "خمس محاولات، وانتهينا!"))),
        tr("le meilleur choix est toujours sur un **coin** du dessin.", "the best choice is always on a **corner** of the drawing.", "أفضل اختيار يكون دائمًا في **ركن** من الرسم.")),
    3: ((tr("Avec 50 produits, **pas de dessin**.", "With 50 products, **no drawing**.", "مع 50 منتجًا، **لا يوجد رسم**."),
         sc("rose", "triste", ["x1, x2, ... x50", tr("dessin : ???", "drawing: ???", "drawing: ???")], tr("Une feuille a 2 dimensions...", "A sheet has 2 dimensions...", "للورقة بُعدان فقط..."), True)),
        (tr("Je marche **de coin en coin**.", "I walk **from corner to corner**.", "أمشي **من ركن إلى ركن**."),
         sc("rose", "joie", ["0 -> 24 -> 30", "-> 33 : stop !"], tr("Le simplexe monte tout seul !", "The simplex climbs by itself!", "السمبلكس يصعد وحده!"))),
        tr("le **simplexe** va d'un coin à un coin meilleur, puis s'arrête.", "the **simplex** goes from a corner to a better corner, then stops.", "**السمبلكس** ينتقل من ركن إلى ركن أفضل، ثم يتوقّف.")),
    4: ((tr("On me propose **une heure de plus**.", "I am offered **one more hour**.", "يُعرض عليّ **ساعة إضافية**."),
         sc("prune", "neutre", tr(["1 h = 1000 DA", "accepter ?"], ["1 h = 1000 DA", "accept?"], ["1 h = 1000 DA", "accept?"]), tr("Est-ce que ça vaut le prix ?", "Is it worth the price?", "هل تستحقّ هذا السعر؟"), True)),
        (tr("Le problème **dual** donne le prix.", "The **dual** problem gives the price.", "المسألة **الثنائية** تعطي السعر."),
         sc("prune", "joie", tr(["1 h rapporte", "1250 DA : oui !"], ["1 h brings", "1250 DA: yes!"], ["1 h brings", "1250 DA: yes!"]), tr("Je sais combien vaut l'heure !", "I know what an hour is worth!", "أعرف كم تساوي الساعة!"))),
        tr("le **dual** donne la valeur de chaque ressource.", "the **dual** gives the value of each resource.", "المسألة **الثنائية** تعطي قيمة كلّ مورد.")),
}
if __name__ == "__main__":
    for L in [LANG]:          # la langue : PL_LANG=fr|en|ar
        d = ICI / "figures" / L
        d.mkdir(parents=True, exist_ok=True)
        for n, (pb, sol, note) in BD.items():
            s = st.strip([(st.T(pb[0]), pb[1]), (st.T(sol[0]), sol[1])], st.T(note), cap_h=15.5, static=True, decor=["bureau", "classe"][n % 2], pb=True)(L)
            (d / f"bd_ch{n}.tex").write_text(s.replace("\\noindent", "", 1) + "%\n", encoding="utf-8")
