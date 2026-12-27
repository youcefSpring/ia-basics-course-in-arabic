"""Histoires « le problème / la solution » au début des chapitres, en trois langues (moteur : ../Slides).
Écrit ../figures/<langue>/bd_chN.tex et peint les images dans ../art : le cours se compile ensuite seul.
Les diapos (../Slides) reprennent les mêmes histoires : BD[n] = (problème, solution, note)."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI / "Slides"))
import stories as st  # noqa: E402

tt = lambda x: st.T(*x) if isinstance(x, tuple) else st.T(x, x, x)
large = lambda w, v, L: min(68, max(w, len(st.tx(tt(v), L)) * 1.36 + 6))      # la bulle s'élargit avec le texte
say = lambda x, y, w, h, v, to, L: st.say(x, y, large(w, v, L), h, tt(v), to, L)
think = lambda x, y, w, h, v, to, L: st.think(x, y, large(w, v, L), h, tt(v), to, L)
P = st.person
term = lambda x, l, L: st.terminal(x, [st.tx(tt(v), L) for v in l])
H = (-15, 24)
BD = {
 1: ((("Une faute de frappe : le programme est refusé.", "One typing mistake: the program is rejected.", "خطأ في الكتابة: البرنامج مرفوض."), lambda L: P(-22, "soleil", face="triste") + term(16, ["$ gcc a.c", "error: itn ?"], L) + say(4, 31.5, 44, 8, ("Comment sait-il que « itn » est faux ?", "How does it know that “itn” is wrong?", "كيف عرف أن `itn` خطأ؟"), H, L)),
     (("Des **règles précises** disent ce qui est permis.", "**Exact rules** say what is allowed.", "**قواعد دقيقة** تحدّد المسموح."), lambda L: P(-22, "prune", arms=("bas", "avant")) + term(16, [("int  : oui", "int  : yes", "int  : yes"), ("itn  : non", "itn  : no", "itn  : no")], L) + say(4, 31.5, 44, 8, ("Il suit des règles. On va les écrire !", "It follows rules. We will write them!", "يتبع قواعد. سنكتبها معًا!"), H, L)),
     ("un **langage** est défini par des règles qu'une machine peut vérifier.", "a **language** is defined by rules that a machine can check.", "**اللغة** تحدّدها قواعد تستطيع الآلة أن تتحقّق منها.")),
 2: ((("Sans liste de lettres, on ne peut rien vérifier.", "With no list of letters, we can check nothing.", "بلا قائمة حروف لا نستطيع التحقّق."), lambda L: P(-23, "rose", face="neutre") + P(20, "soleil") + say(-4, 31.5, 42, 8, ("« 0a1 », c'est un mot ?", "Is “0a1” a word?", "هل `0a1` كلمة؟"), (-16, 24), L)),
     (("On fixe d'abord les **lettres permises**.", "First we choose the **allowed letters**.", "نحدّد أولًا **الحروف المسموحة**."), lambda L: P(-23, "rose") + P(20, "soleil", arms=("bas", "haut")) + say(-4, 31.5, 46, 8, ("Avec les lettres 0 et 1 : non !", "With the letters 0 and 1: no!", "مع الحرفين 0 و 1: لا!"), (13, 24), L)),
     ("d'abord l'**alphabet**, puis les **mots**, puis le **langage**.", "first the **alphabet**, then the **words**, then the **language**.", "أولًا **الأبجدية**، ثم **الكلمات**، ثم **اللغة**.")),
 3: ((("On ne peut pas écrire une liste infinie.", "We cannot write an infinite list.", "لا يمكن كتابة قائمة بلا نهاية."), lambda L: P(-22, "soleil", face="triste") + st.sheet(4, 10, 9, 12) + st.sheet(16, 10, 9, 12) + st.sheet(28, 10, 9, 12) + say(3, 31.5, 46, 8, ("ab, aabb, aaabbb... ça ne finit jamais !", "ab, aabb, aaabbb... it never ends!", "الكلمات كثيرة جدًّا، لن أنتهي أبدًا!"), H, L)),
     (("**Deux règles** fabriquent tous ces mots.", "**Two rules** build all these words.", "**قاعدتان** تصنعان كل هذه الكلمات."), lambda L: P(-22, "menthe", arms=("bas", "avant")) + term(16, ["S -> a S b", ("S -> vide", "S -> empty", "S -> empty")], L) + say(3, 31.5, 46, 8, ("Deux règles suffisent !", "Two rules are enough!", "قاعدتان تكفيان!"), H, L)),
     ("une **grammaire** est une petite liste de règles qui fabrique les mots.", "a **grammar** is a small list of rules that builds the words.", "**النحو** قائمة صغيرة من القواعد تصنع الكلمات.")),
 4: ((("Relire tout le mot à chaque fois est trop lent.", "Reading the whole word again is too slow.", "إعادة قراءة الكلمة كلها بطيئة جدًّا."), lambda L: P(-22, "prune", face="neutre") + st.pc(17, "", 20, 13) + think(3, 31.5, 46, 8, ("Faut-il tout garder en mémoire ?", "Must I keep everything in memory?", "هل يجب أن أحفظ كل شيء؟"), H, L)),
     (("Une seule information suffit : **l'état**.", "One piece of information is enough: **the state**.", "معلومة واحدة تكفي: **الحالة**."), lambda L: P(-22, "prune") + term(16, [("lu : a a b", "read : a a b", "read : a a b"), ("état : q2", "state: q2", "state: q2")], L) + say(3, 31.5, 46, 8, ("Non : juste où j'en suis.", "No: just where I am.", "لا: فقط أين وصلت."), H, L)),
     ("un **automate** lit une lettre, change d'état, et oublie la lettre.", "an **automaton** reads a letter, changes state, and forgets the letter.", "**الآلي** يقرأ حرفًا، ويغيّر حالته، ثم ينسى الحرف.")),
 5: ((("Un programme par recherche : trop long.", "One program for each search: too long.", "برنامج لكل بحث: عمل طويل جدًّا."), lambda L: P(-22, "soleil", face="neutre") + st.phone(20, 11) + think(0, 31.5, 46, 8, ("Trouver tous les numéros 05, 06, 07...", "Find all the numbers 05, 06, 07...", "أريد كل الأرقام التي تبدأ بـ 05 أو 06..."), H, L)),
     (("Une **formule courte** décrit tout.", "A **short formula** describes everything.", "**صيغة قصيرة** تصف كل شيء."), lambda L: P(-22, "soleil") + term(16, ["0(5|6|7)", "[0-9]{8}"], L) + say(0, 31.5, 46, 8, ("Une formule, et c'est fini.", "One formula, and it is done.", "صيغة واحدة وانتهى العمل."), H, L)),
     ("une **expression régulière** est une formule qui décrit un langage.", "a **regular expression** is a formula that describes a language.", "**التعبير النمطي** صيغة تصف لغة.")),
 6: ((("Deux automates différents font le même travail.", "Two different automata do the same work.", "آليان مختلفان يقومان بالعمل نفسه."), lambda L: P(-23, "rose", face="neutre") + P(21, "soleil") + say(-11, 31.5, 32, 8, ("J'ai 6 états.", "I have 6 states.", "عندي 6 حالات."), (-17, 24), L) + say(20, 31.5, 26, 8, ("Moi 4 !", "I have 4!", "أنا 4!"), (20, 25), L)),
     (("On **fusionne** les états pareils.", "We **merge** the equal states.", "**ندمج** الحالات المتشابهة."), lambda L: P(-23, "rose") + P(21, "soleil", arms=("bas", "haut")) + say(-1, 31.5, 50, 8, ("Je fusionne... 4 aussi. C'est le même !", "I merge... 4 too. It is the same one!", "أدمج... 4 أيضًا. إنه نفس الآلي!"), (-16, 24), L)),
     ("**minimiser**, c'est garder le plus petit nombre d'états possible.", "**to minimize** is to keep the smallest possible number of states.", "**التصغير** هو الاحتفاظ بأقل عدد ممكن من الحالات.")),
 7: ((("Le programme tourne **sans fin**.", "The program runs **with no end**.", "البرنامج يدور **بلا نهاية**."), lambda L: P(-22, "menthe", face="triste") + term(16, ["A -> A a", "A -> A a ..."], L) + say(3, 31.5, 46, 8, ("A appelle A, qui appelle A...", "A calls A, which calls A...", "A تستدعي A التي تستدعي A..."), H, L)),
     (("On **réécrit** les règles.", "We **rewrite** the rules.", "**نعيد كتابة** القواعد."), lambda L: P(-22, "menthe", arms=("bas", "avant")) + term(16, ["A -> b X", ("X -> a X | vide", "X -> a X | empty", "X -> a X | empty")], L) + say(3, 31.5, 46, 8, ("Mêmes mots, meilleures règles.", "Same words, better rules.", "الكلمات نفسها وقواعد أفضل."), H, L)),
     ("on **transforme** les règles, jamais le langage.", "we **change** the rules, never the language.", "**نغيّر** القواعد، ولا نغيّر اللغة أبدًا.")),
 8: ((("Avec 5 états, on compte jusqu'à 5. Et après ?", "With 5 states, we count to 5. And then?", "بخمس حالات نعدّ إلى 5. وبعدها؟"), lambda L: P(-22, "soleil", face="triste") + term(16, ["((((((((", ("combien ?", "how many?", "how many?")], L) + say(3, 31.5, 46, 8, ("Mes états ne suffisent plus !", "My states are not enough!", "حالاتي لم تعد تكفي!"), H, L)),
     (("Une **pile** : on pose dessus, on reprend dessus.", "A **stack**: we put on top, we take from the top.", "**المكدّس**: نضع في الأعلى ونأخذ من الأعلى."), lambda L: P(-22, "soleil") + st.box(16, 5) + st.box(16, 14) + st.box(16, 23) + say(-9, 32, 36, 8, ("J'en pose une à chaque « ( ».", "I put one for each “(”.", "أضع علبة لكل قوس."), H, L)),
     ("automate + **pile** = on peut compter et vérifier les imbrications.", "automaton + **stack** = we can count and check nesting.", "آلي + **مكدّس** = نستطيع العدّ والتحقّق من التداخل.")),
 9: ((("La pile ne montre que le dessus. C'est peu.", "The stack only shows its top. It is not much.", "المكدّس يُظهر قمّته فقط. هذا قليل."), lambda L: P(-22, "prune", face="neutre") + st.box(16, 5) + st.box(16, 14) + think(3, 31.5, 46, 8, ("Et pour relire ce qui est en dessous ?", "And to read again what is below?", "وكيف أقرأ ما في الأسفل؟"), H, L)),
     (("Un **ruban** : lire, écrire, avancer, reculer.", "A **tape**: read, write, go forward, go back.", "**شريط**: نقرأ ونكتب ونتقدّم ونرجع."), lambda L: P(-22, "prune", arms=("bas", "avant")) + st.sheet(4, 12, 9, 11) + st.sheet(16, 12, 9, 11) + st.sheet(28, 12, 9, 11) + say(3, 31.5, 46, 8, ("Un crayon, une gomme, des cases !", "A pencil, an eraser, cells!", "قلم وممحاة وخانات!"), H, L)),
     ("la **machine de Turing** calcule autant qu'un ordinateur.", "the **Turing machine** computes as much as a computer.", "**آلة تورينغ** تحسب كل ما يحسبه الحاسوب.")),
}
if __name__ == "__main__":
    for L in sys.argv[1:] or ["fr", "en", "ar"]:
        for n, (pb, sol, note) in BD.items():
            s = st.strip([(tt(pb[0]), pb[1]), (tt(sol[0]), sol[1])], tt(note), cap_h=15.5, static=True, decor=["bureau", "classe"][n % 2], pb=True)(L)
            d = ICI / "figures" / L
            d.mkdir(parents=True, exist_ok=True)
            (d / f"bd_ch{n}.tex").write_text(s.replace("\\noindent", "", 1) + "%\n", encoding="utf-8")
