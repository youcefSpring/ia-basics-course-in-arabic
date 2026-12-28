TITLE = "⟦Fabriquer du hasard¦Making chance¦نصنع الصدفة⟧"
CHAP = "⟦Simulation¦Simulation¦المحاكاة⟧"
SUB = "⟦Le secret des jeux et des IA qui écrivent¦The secret of games and of AIs that write¦سرّ الألعاب والذكاء الاصطناعي الذي يكتب⟧"
GOALS = ["⟦Transformer `rand()` en n'importe quelle loi.¦Turn `rand()` into any distribution.¦أحوّل `rand()` إلى أيّ قانون.⟧", "⟦Comprendre comment une IA choisit un mot.¦Understand how an AI chooses a word.¦أفهم كيف يختار الذكاء الاصطناعي كلمة.⟧", "⟦Calculer $\\pi$ avec des points au hasard.¦Compute $\\pi$ with random points.¦أحسب $\\pi$ بنقاط عشوائية.⟧"]
V("-log(1-.8)/.1 ~ 16.09 ; sqrt(.36) ~ 0.6 ; 1.96*sqrt(.25/10000) ~ 0.0098 ; .6+.3 ~ 0.9 ; .5+.3 ~ 0.8 ; pi/4 ~ 0.785 ; -log(.5)/.1 ~ 6.93")
AVANT = "double U(void) { return (rand() + 0.5) / (RAND_MAX + 1.0); }"
def mots(u=None):
    s, x = "", -60
    for p, m, c in ((.6, "⟦bleu¦blue¦أزرق⟧", "soleil"), (.3, "⟦gris¦grey¦رمادي⟧", "gris"), (.1, "⟦vert¦green¦أخضر⟧", "menthe")):
        w = 120 * p
        on = u is not None and x <= -60 + 120 * u < x + w
        s += rf"\fill[{c}!{75 if on else 28}] ({x},0) rectangle ({x + w},14);\draw[{c}, line width={2 if on else .8}pt] ({x},0) rectangle ({x + w},14);\node[font=\bfseries] at ({x + w / 2},8.6) {{\w{{{m}}}}};\node[font=\small] at ({x + w / 2},3.6) {{\nb{{{p}}}}};"
        x += w
    for t in (0, .6, .9, 1):
        s += rf"\node[font=\small, anchor=north] at ({-60 + 120 * t},-1) {{\nb{{{t}}}}};"
    if u is not None:
        s += rf"\draw[rose, line width=2.4pt, -{{Stealth[length=4mm]}}] ({-60 + 120 * u},27) -- ({-60 + 120 * u},15);\node[text=rose, font=\bfseries, anchor=south] at ({-60 + 120 * u},27) {{$U=\ $\nb{{{u}}}}};"
    return s + r"\path (0,34) -- (0,-6);"
_g = np.random.default_rng(3)
_p = _g.random((3000, 2))
def cible(n, r):
    d = (_p[:n] ** 2).sum(1) < 1
    est = f"{4 * d.mean():.2f}"
    return (nuage(_p[:n][d][:, 0], _p[:n][d][:, 1], (0, 1), (0, 1), 42, 42, "menthe", r) + nuage(_p[:n][~d][:, 0], _p[:n][~d][:, 1], (0, 1), (0, 1), 42, 42, "corail", r) + r"\draw[prune, line width=1.5pt] (21,0) arc (0:90:42);"
            + rf"\node[font=\Large\bfseries, text=prune, anchor=west] at (28,21) {{$\pi\approx\ $\nb{{{est}}}}};\path (-62,0) -- (62,0);")
f67 = lambda x: 6 * x * (1 - x)
_q = _g.random((230, 2))
_ok = _q[:, 1] * 1.5 < 6 * _q[:, 0] * (1 - _q[:, 0])
SLIDES = [
    BD("⟦Le monstre prévisible¦The predictable monster¦الوحش المتوقَّع⟧",
       "⟦Toujours le même chemin : **ennuyeux** !¦Always the same path: **boring**!¦دائمًا نفس الطريق: **مملّ**!⟧",
       G(P(-22, "prune", "triste"), I(9, 13, "faGhost", "gris", "\\fontsize{36}{36}\\selectfont"), I(26, 13, "faRedo", "corail"), R("⟦Je le connais par cœur...¦I know it by heart...¦أعرفه عن ظهر قلب...⟧", -20, 42)),
       "⟦Un peu de **hasard** : chaque partie est neuve.¦A bit of **chance**: every game is new.¦قليل من **الصدفة**: كلّ لعبة جديدة.⟧",
       G(P(-22, "prune"), I(9, 13, "faGhost", "prune", "\\fontsize{36}{36}\\selectfont"), I(26, 13, "faRandom", "menthe"), S("⟦Où va-t-il aller ?¦Where will it go?¦إلى أين سيذهب؟⟧", -20, 40)),
       "⟦**simuler**, c'est fabriquer du hasard avec un programme.¦to **simulate** is to make chance with a program.¦**المحاكاة** هي صنع الصدفة ببرنامج.⟧"),
    PONT("⟦Une seule source : `rand()`¦Only one source: `rand()`¦مصدر واحد: `rand()`⟧", ["double U(void)", "{ return (rand() + 0.5)", "    / (RAND_MAX + 1.0); }"], [r"U\sim\mathcal{U}\,]0,1[", r"P(U\le u)=u"], "⟦`U()` donne un nombre entre 0 et 1, tous avec la même chance.¦`U()` gives a number between 0 and 1, all equally likely.¦`U()` تعطي عددًا بين 0 و1، وكلّها بنفس الفرصة.⟧"),
    DEVINE("⟦On lance deux fois le même programme avec `srand(7)`. Les nombres « au hasard » sont :¦We run the same program twice with `srand(7)`. The \"random\" numbers are:¦نشغّل نفس البرنامج مرّتين مع `srand(7)`. الأعداد «العشوائية» تكون:⟧", ["⟦différents¦different¦مختلفة⟧", "⟦les mêmes¦the same¦نفسها⟧", "⟦tous égaux à 7¦all equal to 7¦كلّها 7⟧"], 1, "⟦la machine **calcule** ses nombres : même graine, même suite.¦the machine **computes** its numbers: same seed, same sequence.¦الآلة **تحسب** أعدادها: نفس البذرة، نفس المتتالية.⟧"),
    FILM("⟦« Le ciel est... » : l'IA choisit¦\"The sky is...\": the AI chooses¦«السماء لونها...»: الذكاء الاصطناعي يختار⟧", (mots(), "⟦Chaque mot reçoit un morceau de $[0,1]$, **long comme sa probabilité**.¦Each word gets a piece of $[0,1]$, **as long as its probability**.¦كلّ كلمة تأخذ قطعة من $[0,1]$ **بطول احتمالها**.⟧"), (mots(.42), "⟦$U=0.42$ tombe dans le premier morceau : « bleu ».¦$U=0.42$ falls in the first piece: \"blue\".¦$U=0.42$ يقع في القطعة الأولى: «أزرق».⟧"),
         (mots(.75), "⟦$U=0.75$ : « gris ». Un autre jour, une autre phrase !¦$U=0.75$: \"grey\". Another day, another sentence!¦$U=0.75$: «رمادي». يوم آخر، جملة أخرى!⟧"), (mots(.94), "⟦$U=0.94$ : « vert », rare mais possible. L'IA **surprend**.¦$U=0.94$: \"green\", rare but possible. The AI **surprises** us.¦$U=0.94$: «أخضر»، نادر لكن ممكن. الذكاء الاصطناعي **يفاجئ**.⟧")),
    PROG("⟦Une mini-IA en C¦A mini AI in C¦ذكاء اصطناعي صغير بلغة C⟧", '''const char *mot(double u) {
    if (u < 0.6) return "⟦bleu¦blue⟧";  // ⟦longueur¦length⟧ 0.6
    if (u < 0.9) return "⟦gris¦grey⟧";  // ⟦longueur¦length⟧ 0.3
    return "⟦vert¦green⟧";              // ⟦le reste¦the rest⟧
}
int main(void) {
    srand(5);                   // ⟦la graine¦the seed⟧
    for (int i = 0; i < 6; i++)
        printf("%s\\n", mot(U()));
}''', "⟦Le ciel est... six réponses de notre programme.¦The sky is... six answers from our program.¦السماء لونها... ستّة أجوبة من برنامجنا.⟧", avant=AVANT),
    DEF("⟦La méthode de l'inverse¦The inverse method¦طريقة الدالّة العكسية⟧", "⟦Pour une loi continue : on tire $U$, puis on lit la fonction $F$ **à l'envers**.¦For a continuous distribution: we draw $U$, then we read $F$ **backwards**.¦لقانون مستمرّ: نسحب $U$ ثم نقرأ الدالّة $F$ **بالعكس**.⟧", [r"F(x)=P(X\le x)", r"X=F^{-1}(U)"], "⟦$F^{-1}(u)$ répond à : « quel $x$ a une part $u$ avant lui ? »¦$F^{-1}(u)$ answers: \"which $x$ has a share $u$ before it?\"¦$F^{-1}(u)$ تجيب: «أيّ $x$ قبله نسبة $u$؟»⟧"),
    SOL("⟦Fabriquer un temps d'attente¦Making a waiting time¦صنع مدّة انتظار⟧", "⟦Exponentielle : $F(x)=1-\\mathrm{e}^{-\\lambda x}$. On résout $F(x)=u$.¦Exponential: $F(x)=1-\\mathrm{e}^{-\\lambda x}$. We solve $F(x)=u$.¦الأسّي: $F(x)=1-\\mathrm{e}^{-\\lambda x}$. نحلّ $F(x)=u$.⟧",
        [r"\mathrm{e}^{-\lambda x}", "=1-u", "⟦j'isole l'exponentielle¦I isolate the exponential¦أعزل الأسّ⟧"], [r"-\lambda x", r"=\ln(1-u)", "⟦je prends $\\ln$¦I take $\\ln$¦آخذ $\\ln$⟧"], ["x", r"=-\dfrac{\ln(1-u)}{\lambda}", "⟦je divise par $-\\lambda$¦I divide by $-\\lambda$¦أقسم على $-\\lambda$⟧"], ["x", r"=-\dfrac{\ln(0.2)}{0.1}\approx16.09", "$u=0.8,\\ \\lambda=0.1$"], note="⟦une seule ligne de C : `-log(1 - U()) / 0.1`¦only one line of C: `-log(1 - U()) / 0.1`¦سطر واحد في C: `-log(1 - U()) / 0.1`⟧"),
    PROG("⟦Cent mille attentes¦A hundred thousand waits¦مئة ألف انتظار⟧", '''int main(void) {
    double s = 0;                  // ⟦la somme¦the sum⟧
    int n = 100000;
    srand(1);
    for (int i = 0; i < n; i++)
        s += -log(1 - U()) / 0.1;  // ⟦une attente¦one wait⟧
    printf("%.2f min\\n", s / n);
}''', "⟦La théorie dit 10 minutes en moyenne. Et la machine ?¦The theory says 10 minutes on average. And the machine?¦النظرية تقول 10 دقائق في المتوسّط. والآلة؟⟧", avant=AVANT),
    DEF("⟦Fabriquer une cloche : \\LTRv{Box-Muller}¦Making a bell: Box-Muller¦صنع جرس: طريقة Box-Muller⟧".replace("\\LTRv{Box-Muller}", "Box-Muller"), "⟦Deux nombres plats $U_1$, $U_2$ deviennent **un point de la cloche**.¦Two flat numbers $U_1$, $U_2$ become **one point of the bell**.¦عددان منتظمان $U_1$ و$U_2$ يصبحان **نقطة من الجرس**.⟧", [r"Z=\sqrt{-2\ln U_1}\ \cos(2\pi U_2)", r"X=\mu+\sigma Z"], "⟦Première ligne : la cloche standard. Deuxième ligne : on la place où l'on veut.¦First line: the standard bell. Second line: we put it where we want.¦السطر الأوّل: الجرس المعياري. الثاني: نضعه حيث نريد.⟧"),
    FIG("⟦La méthode du rejet : jeter et trier¦The rejection method: throw and sort¦طريقة الرفض: نرمي ثم نفرز⟧", nuage(_q[_ok][:, 0], _q[_ok][:, 1], (0, 1), (0, 1), 100, 38, "menthe", .95) + nuage(_q[~_ok][:, 0], _q[~_ok][:, 1], (0, 1), (0, 1), 100, 38, "corail", .8) + courbe(f67, 0, 1, w=100, h=38, maxi=1.5, axe=False),
        "⟦je garde les points **sous** la courbe ; leurs abscisses suivent la densité $f$.¦I keep the points **under** the curve; their abscissas follow the density $f$.¦أحتفظ بالنقاط **تحت** المنحنى؛ فواصلها تتبع الكثافة $f$.⟧"),
    FILM("⟦Trouver $\\pi$ avec la pluie¦Finding $\\pi$ with rain¦نجد $\\pi$ بالمطر⟧", (cible(50, .9), "⟦50 gouttes. Part dans le quart de disque : environ $\\pi/4$.¦50 drops. Share inside the quarter disc: about $\\pi/4$.¦50 قطرة. النسبة داخل ربع القرص: حوالي $\\pi/4$.⟧"), (cible(500, .6), "⟦500 gouttes : on multiplie la part par 4, on s'approche.¦500 drops: we multiply the share by 4, we get closer.¦500 قطرة: نضرب النسبة في 4 ونقترب.⟧"), (cible(3000, .32), "⟦3000 gouttes : pas besoin de règle ni de compas !¦3000 drops: no ruler, no compass needed!¦3000 قطرة: لا نحتاج مسطرة ولا مدوّرًا!⟧")),
    PROG("⟦Un million de gouttes¦One million drops¦مليون قطرة⟧", '''int main(void) {
    int k = 0, n = 1000000;     // k : ⟦gouttes dans le disque¦drops in the disc⟧
    srand(3);
    for (int i = 0; i < n; i++) {
        double x = U(), y = U();
        if (x*x + y*y < 1) k++;
    }
    printf("pi = %.3f\\n", 4.0 * k / n);
}''', avant=AVANT),
    SOL("⟦Quelle confiance ?¦How much trust?¦ما مقدار الثقة؟⟧", "⟦On estime une probabilité $p$ proche de $0.5$ avec $n=10\\,000$ essais. Marge d'erreur ?¦We estimate a probability $p$ close to $0.5$ with $n=10\\,000$ tries. Margin of error?¦نقدّر احتمالًا $p$ قريبًا من $0.5$ بـ $n=10\\,000$ محاولة. ما هامش الخطأ؟⟧", [r"\text{⟦marge¦margin¦الهامش⟧}", r"=1.96\sqrt{\dfrac{p(1-p)}{n}}", "⟦épisode 5¦episode 5¦الحلقة 5⟧"], ["", r"=1.96\sqrt{\dfrac{0.25}{10000}}=1.96\times0.005=0.0098", "⟦je calcule¦I calculate¦أحسب⟧"],
        note="⟦pour une erreur 10 fois plus petite, il faut **100 fois** plus d'essais.¦for an error 10 times smaller, we need **100 times** more tries.¦لخطأ أصغر 10 مرّات نحتاج محاولات أكثر **100 مرّة**.⟧"),
    TOI("⟦Loi : 1 ($0.5$), 2 ($0.3$), 3 ($0.2$). La machine donne $U=0.65$. Quelle valeur ?¦Distribution: 1 ($0.5$), 2 ($0.3$), 3 ($0.2$). The machine gives $U=0.65$. Which value?¦القانون: 1 ($0.5$)، 2 ($0.3$)، 3 ($0.2$). تعطي الآلة $U=0.65$. ما القيمة؟⟧", "⟦Limites : $0.5$ puis $0.8$. $0.65$ est entre les deux : la valeur est **2**.¦Limits: $0.5$ then $0.8$. $0.65$ is between them: the value is **2**.¦الحدود: $0.5$ ثم $0.8$. العدد $0.65$ بينهما: القيمة هي **2**.⟧"),
    BOSS("⟦Un jeu veut un nombre de densité $f(x)=2x$ sur $[0,1]$. Trouve la ligne de C.¦A game wants a number with density $f(x)=2x$ on $[0,1]$. Find the line of C.¦لعبة تريد عددًا كثافته $f(x)=2x$ على $[0,1]$. أوجد سطر C.⟧", ["F(x)", r"=\int_0^x2t\,\mathrm{d}t=x^2", "⟦aire jusqu'à $x$¦area up to $x$¦المساحة حتّى $x$⟧"], ["x^2=u", r"\Rightarrow\ x=\sqrt u", "$x\\ge0$"], ["u=0.36", r"\Rightarrow\ x=\sqrt{0.36}=0.6", "⟦un essai¦a test¦تجربة⟧"], note="⟦la réponse : `x = sqrt(U());`¦the answer: `x = sqrt(U());`¦الجواب: `x = sqrt(U());`⟧"),
    BADGE(N, "⟦Fabricant de hasard¦Chance maker¦صانع الصدفة⟧", "faRandom", ["⟦Discret : je découpe $[0,1]$.¦Discrete: I cut $[0,1]$.¦متقطّع: أقطّع $[0,1]$.⟧", "⟦Continu : $X=F^{-1}(U)$.¦Continuous: $X=F^{-1}(U)$.¦مستمرّ: $X=F^{-1}(U)$.⟧", "⟦Toujours donner la marge d'erreur.¦Always give the margin of error.¦دائمًا أعطي هامش الخطأ.⟧"],
          "⟦Prochain épisode : compter les poissons **sans les voir** !¦Next episode: count the fish **without seeing them**!¦الحلقة القادمة: نعدّ السمك **دون أن نراه**!⟧"),
]
