"""Chapitre 2 : Couche physique (fr, en, ar)."""
import math
from gen import T, text, code, run, comp, quiz, chain, mindmap, intro, md, tx, steps, cards, bars

NUM = 2
TITLE = T("La couche physique", "The physical layer", "الطبقة الفيزيائية")
SUB = T("Signaux, supports, conversions analogique et numérique, multiplexage",
        "Signals, media, analogue and digital conversions, multiplexing",
        "الإشارات، الأوساط، التحويل بين التماثلي والرقمي، تعدد الإرسال")

BRAND_EXTRA = {}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]


def _t(v, L):
    return "\\RTLt{" + md(tx(v, L), L) + "}"


# ---------------------------------------------------------------- dessins
def sine_pic(L):
    """Un sinus avec son amplitude A et sa période T (le temps va toujours vers la droite)."""
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         "\\draw[-{Stealth}, gris] (0,0) -- (104,0); \\draw[-{Stealth}, gris] (0,-13) -- (0,14);",
         f"\\node[font=\\scriptsize, text=gris, anchor=west] at (105,0) {{{_t(T('temps', 'time', 'الزمن'), L)}}};",
         "\\draw[prune, very thick, domain=0:96, samples=120, smooth] plot (\\x, {10*sin(\\x*7.5)});",
         "\\draw[rose, thick, <->] (12,0) -- (12,10); \\node[font=\\small\\bfseries, text=rose, anchor=west] at (13,5) {\\LTRv{A}};",
         "\\draw[soleil, thick, <->] (0,-12) -- (48,-12); \\node[font=\\small\\bfseries, text=soleil!80!black, fill=white, inner sep=1pt] at (24,-12) {\\LTRv{T}};",
         f"\\node[font=\\small, text=encre, anchor=west] at (58,11) {{\\LTRv{{f = 1 / T}}}};",
         "\\end{tikzpicture}}\\end{center}"]
    return "\n".join(s)


def fourier_pic(L):
    """Un carré = la somme de sinus 1, 3, 5 (on les montre au fil des clics)."""
    terms = [(1, "rose"), (3, "menthe"), (5, "soleil")]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         "\\draw[gris!50] (0,0) -- (96,0);",
         "\\draw[gris, dashed] (0,8) -- (24,8) -- (24,-8) -- (48,-8) -- (48,8) -- (72,8) -- (72,-8) -- (96,-8);"]
    expr = ""
    for k, (n, col) in enumerate(terms, 1):
        expr += f"{'+' if expr else ''}sin({n}*\\x*7.5)/{n}"
        s.append(f"\\draw[{col}, very thick, domain=0:96, samples=200, smooth, visible on=<{k}->] plot (\\x, {{10.2*({expr})}});")
    s.append(f"\\node[font=\\scriptsize, text=gris, anchor=west] at (98,8) {{{_t(T('le carré', 'the square', 'المربع'), L)}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


BITS = "10110010"


def line_pic(L):
    """NRZ, NRZI et Manchester pour 10110010 ; une ligne par clic."""
    w, hh = 11, 6
    rows = []
    lev, nrzi = 0, []
    for b in BITS:
        if b == "1":
            lev = 1 - lev
        nrzi.append(lev)
    rows.append(("NRZ", [[int(b), int(b)] for b in BITS], "prune"))
    rows.append(("NRZI", [[v, v] for v in nrzi], "rose"))
    rows.append(("Manchester", [[0, 1] if b == "1" else [1, 0] for b in BITS], "menthe"))
    x0 = 26
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i, b in enumerate(BITS):
        x = x0 + i * w
        s.append(f"\\node[font=\\small\\ttfamily\\bfseries, text=encre] at ({x + w / 2},5) {{{b}}};")
        s.append(f"\\draw[gris!40, dashed] ({x},2.5) -- ({x},-40);")
    s.append(f"\\draw[gris!40, dashed] ({x0 + 8 * w},2.5) -- ({x0 + 8 * w},-40);")
    for r, (name, segs, col) in enumerate(rows):
        y = -8 - r * 13
        s.append(f"\\begin{{scope}}[visible on=<{r + 1}->]")
        s.append(f"\\node[font=\\small\\bfseries, text={col}, anchor=east] at ({x0 - 2},{y + hh / 2}) {{\\LTRv{{{name}}}}};")
        pts = []
        for i, (a, b) in enumerate(segs):
            x = x0 + i * w
            pts += [(x, a), (x + w / 2, a), (x + w / 2, b), (x + w, b)]
        path = " -- ".join(f"({x:.1f},{y + v * hh})" for x, v in pts)
        s.append(f"\\draw[{col}, very thick, line join=round] {path};")
        s.append("\\end{scope}")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def mod_pic(L):
    """ASK, FSK, PSK pour les bits 1 0 1 1 (une ligne par clic)."""
    bits = [1, 0, 1, 1]
    w = 24
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    x0 = 18
    for i, b in enumerate(bits):
        s.append(f"\\node[font=\\small\\ttfamily\\bfseries] at ({x0 + i * w + w / 2},6) {{{b}}};")
        s.append(f"\\draw[gris!40, dashed] ({x0 + i * w},3) -- ({x0 + i * w},-34);")
    rows = [("ASK", "prune", lambda b: (4.5 if b else 1.5, 2, 0)),
            ("FSK", "rose", lambda b: (4.5, 4 if b else 2, 0)),
            ("PSK", "menthe", lambda b: (4.5, 2, 0 if b else 180))]
    for r, (name, col, f) in enumerate(rows):
        y = -5 - r * 12
        s.append(f"\\begin{{scope}}[visible on=<{r + 1}->]")
        s.append(f"\\node[font=\\small\\bfseries, text={col}, anchor=east] at ({x0 - 2},{y}) {{\\LTRv{{{name}}}}};")
        for i, b in enumerate(bits):
            a, n, ph = f(b)
            xa = x0 + i * w
            s.append(f"\\draw[{col}, thick, domain=0:{w}, samples=80, smooth] plot ({{{xa}+\\x}}, {{{y}+{a}*sin(\\x*{n * 360 / w:.2f}+{ph})}});")
        s.append("\\end{scope}")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def sample_pic(L):
    """Échantillonnage : 8 mesures d'un sinus, et les niveaux 0 à 7."""
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         "\\draw[gris!50] (0,0) -- (100,0);",
         "\\draw[prune!50, thick, domain=0:96, samples=120, smooth] plot (\\x, {12*sin(\\x*3.75)});"]
    lv = [4, 6, 7, 6, 4, 1, 0, 1]
    for n in range(8):
        x = n * 12
        v = 12 * math.sin(2 * math.pi * n / 8)
        s.append(f"\\draw[rose, thick, visible on=<{n + 1}->] ({x},0) -- ({x},{v:.2f}); \\fill[rose, visible on=<{n + 1}->] ({x},{v:.2f}) circle (1.2);")
        s.append(f"\\node[font=\\scriptsize\\ttfamily\\bfseries, text=encre, fill=lavande, rounded corners=1pt, inner sep=1.2pt, visible on=<{n + 1}->] at ({x},-17) {{{lv[n]}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


# ---------------------------------------------------------------- code
MAN = {"fr": 'const char *bits = "1011";\nchar ligne[16] = "";\nfor (int i = 0; bits[i]; i++) {\n  if (bits[i] == \'1\') strcat(ligne, "-+");\n  else strcat(ligne, "+-");\n}\nprintf("%s\\n", ligne);'}
MAN["en"] = MAN["ar"] = MAN["fr"].replace("ligne", "line")
LN = {"fr": "ligne", "en": "line", "ar": "line"}


def man_steps(L):
    n = LN[L]
    note = [T("Le premier bit vaut 1 : bas puis haut, `-+`.", "The first bit is 1: low then high, `-+`.", "البت الأول 1: منخفض ثم مرتفع `-+`."),
            T("Bit 0 : haut puis bas, `+-`.", "Bit 0: high then low, `+-`.", "البت 0: مرتفع ثم منخفض `+-`."),
            T("Bit 1 : encore `-+`.", "Bit 1: `-+` again.", "البت 1: مرة أخرى `-+`."),
            T("Dernier bit 1 : `-+`. Chaque bit a sa transition.", "Last bit 1: `-+`. Every bit has its transition.", "آخر بت 1: `-+`. لكل بت انتقاله.")]
    st = [(1, {"bits": "1011"}, None, T("Les 4 bits à envoyer.", "The 4 bits to send.", "البتات الأربعة المراد إرسالها.")),
          (2, {n: '""'}, None, T("La ligne est vide au départ.", "The line is empty at the start.", "السطر فارغ في البداية."))]
    acc = ""
    for i, b in enumerate("1011"):
        acc += "-+" if b == "1" else "+-"
        st.append((4 if b == "1" else 5, {"i": str(i), n: acc}, None, note[i]))
    st.append((7, None, "-++--+-+", T("Le signal Manchester de `1011`.", "The Manchester signal of `1011`.", "إشارة مانشستر لـ `1011`.")))
    return st


SHA = "double B = 3000;                  /* Hz */\nfor (int db = 10; db <= 30; db += 10) {\n    double sn = pow(10, db / 10.0);\n    double c = B * log2(1 + sn);\n    printf(\"%d dB : %.0f bit/s\\n\", db, c);\n}"
SHA_OUT = "10 dB : 10378 bit/s\n20 dB : 19975 bit/s\n30 dB : 29902 bit/s"
ECH = {"fr": "const double PI = 3.14159265358979;\nfor (int n = 0; n < 8; n++) {     /* 8 mesures */\n    double v = sin(2 * PI * n / 8.0);\n    int q = (int)lround((v + 1) / 2 * 7);\n    printf(\"%d \", q);             /* niveau 0..7 */\n}"}
ECH["en"] = ECH["ar"] = ECH["fr"].replace("/* 8 mesures */", "/* 8 samples */").replace("/* niveau 0..7 */", "/* level 0..7 */")

SLIDES = [
    # ---------------------------------------------- Prérequis
    comp(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), WORD,
         [[T("Signal", "Signal", "الإشارة"), T("une grandeur qui varie dans le temps et porte une information", "a quantity that varies in time and carries information", "مقدار يتغير مع الزمن ويحمل معلومة")],
          [T("Analogique", "Analogue", "التماثلي"), T("peut prendre **toutes** les valeurs : ta voix", "can take **any** value: your voice", "يأخذ **كل** القيم: صوتك")],
          [T("Numérique", "Digital", "الرقمي"), T("ne prend que **quelques** valeurs, souvent 0 et 1", "takes only **a few** values, often 0 and 1", "يأخذ **بعض** القيم فقط، غالبًا 0 و 1")]],
         widths=[0.25, 0.69]),
    comp(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), WORD,
         [[T("Hertz (Hz)", "Hertz (Hz)", "الهرتز `Hz`"), T("répétitions par seconde : 50 Hz pour le courant de Sonelgaz", "repetitions per second: 50 Hz for Sonelgaz power", "عدد التكرارات في الثانية: `50 Hz` لتيار سونلغاز")],
          [T("Sinus", "Sine", "الجيب"), T("la courbe en vague la plus simple", "the simplest wave-shaped curve", "أبسط منحنى على شكل موجة")],
          [T("Logarithme", "Logarithm", "اللوغاريتم"), T("`log2(8) = 3` car `2^3 = 8`", "`log2(8) = 3` because `2^3 = 8`", "`log2(8) = 3` لأن `2^3 = 8`")]],
         widths=[0.25, 0.69]),
    intro(T("La couche physique", "The physical layer", "الطبقة الفيزيائية"),
          [(T("Couche physique", "Physical layer", "الطبقة الفيزيائية"), T("la couche la plus basse du modèle", "the lowest layer of the model", "أدنى طبقة في النموذج")),
           (T("Support", "Medium", "الوسط"), T("le chemin du signal : câble, fibre, air", "the path of the signal: cable, fibre, air", "طريق الإشارة: كابل، ألياف، هواء"))],
          T("transformer les bits en signal, l'envoyer, puis retrouver les bits.", "turn bits into a signal, send it, then get the bits back.", "تحويل البتات إلى إشارة، إرسالها، ثم استرجاع البتات.")),
    mindmap(T("La couche physique", "The physical layer", "الطبقة الفيزيائية"), T("Couche physique", "Physical layer", "الطبقة الفيزيائية"),
            [(T("Signaux", "Signals", "الإشارات"), T("fréquence, bruit, débit max", "frequency, noise, max rate", "التردد، الضجيج، السرعة القصوى"), "prune"),
             (T("Supports", "Media", "الأوساط"), T("câbles, fibre, ondes", "cables, fibre, waves", "الكابلات، الألياف، الموجات"), "rose"),
             (T("Conversions", "Conversions", "التحويلات"), T("analogique et numérique", "analogue and digital", "التماثلي والرقمي"), "menthe"),
             (T("Partage", "Sharing", "التقاسم"), T("multiplexage, concentrateur", "multiplexing, concentrator", "تعدد الإرسال، المركِّز"), "soleil")],
            layout="tree"),

    # ---------------------------------------------- 1. Terminologie
    comp(T("Le vocabulaire (1/2)", "The vocabulary (1/2)", "المصطلحات (1/2)"), [T("Terme", "Term", "المصطلح"), T("Définition simple", "Simple definition", "تعريف بسيط"), T("Unité", "Unit", "الوحدة")],
         [[T("Bande passante", "Bandwidth", "عرض النطاق"), T("les fréquences que le support laisse passer", "the frequencies the medium lets through", "الترددات التي يمررها الوسط"), T("Hz : téléphone 300 à 3400 Hz", "Hz: phone 300 to 3400 Hz", "`Hz`: الهاتف من 300 إلى `3400 Hz`")],
          [T("Débit binaire", "Bit rate", "سرعة البتات"), T("bits envoyés par seconde", "bits sent per second", "البتات المرسلة في الثانية"), T("bit/s", "bit/s", "`bit/s`")],
          [T("Rapidité de modulation", "Modulation rate", "سرعة التعديل"), T("changements du signal par seconde", "signal changes per second", "تغيرات الإشارة في الثانية"), T("baud (Bd)", "baud (Bd)", "البود `Bd`")]]),
    comp(T("Le vocabulaire (2/2)", "The vocabulary (2/2)", "المصطلحات (2/2)"), [T("Terme", "Term", "المصطلح"), T("Définition simple", "Simple definition", "تعريف بسيط"), T("Exemple", "Example", "مثال")],
         [[T("Valence V", "Valence V", "التكافؤ V"), T("le nombre de niveaux du signal", "the number of signal levels", "عدد مستويات الإشارة"), T("2 niveaux : 1 bit par niveau", "2 levels: 1 bit per level", "مستويان: بت لكل مستوى")],
          [T("Atténuation", "Attenuation", "التوهين"), T("le signal s'affaiblit avec la distance", "the signal weakens with distance", "تضعف الإشارة مع المسافة"), T("en décibels (dB)", "in decibels (dB)", "بالديسيبل `dB`")],
          [T("Bruit", "Noise", "الضجيج"), T("un signal parasite qui s'ajoute", "an unwanted signal that adds up", "إشارة طفيلية تُضاف"), T("orage, moteur, autre câble", "storm, motor, another cable", "عاصفة، محرك، كابل آخر")]]),
    steps(T("Débit et rapidité de modulation", "Bit rate and baud rate", "سرعة البتات وسرعة التعديل"),
          [("prune", T("La formule", "The formula", "الصيغة"), T("`D = R x log2(V)`", "`D = R x log2(V)`", "`D = R x log2(V)`")),
           ("rose", T("Le modem", "The modem", "المودم"), T("`R = 2400` bauds, `V = 16`\ndonc `log2(16) = 4` bits", "`R = 2400` baud, `V = 16`\nso `log2(16) = 4` bits", "`R = 2400` بود و `V = 16`\nأي `log2(16) = 4` بتات")),
           ("menthe", T("Le débit", "The bit rate", "السرعة"), T("`D = 2400 x 4`\n`= 9600` bit/s", "`D = 2400 x 4`\n`= 9600` bit/s", "`D = 2400 x 4`\n`= 9600` بت/ث"))]),
    cards(T("Dans quel sens ?", "Which direction?", "في أي اتجاه؟"),
          [("prune", "\\faBroadcastTower", T("Simplex", "Simplex", "أحادي الاتجاه"), T("un seul sens : la radio", "one way only: the radio", "اتجاه واحد فقط: الراديو")),
           ("soleil", "\\faComments", T("Half-duplex", "Half duplex", "نصف مزدوج"), T("un sens à la fois : le talkie-walkie", "one way at a time: the walkie-talkie", "اتجاه في كل مرة: جهاز اللاسلكي")),
           ("menthe", "\\faPhone", T("Full-duplex", "Full duplex", "مزدوج كامل"), T("les deux en même temps : le téléphone", "both at once: the telephone", "الاتجاهان معًا: الهاتف"))]),

    # ---------------------------------------------- 2. Signaux
    intro(T("Le signal périodique", "The periodic signal", "الإشارة الدورية"),
          [(T("Période T", "Period T", "الدور T"), T("la durée d'une vague complète (s)", "the duration of one full wave (s)", "مدة موجة كاملة بالثانية")),
           (T("Fréquence f", "Frequency f", "التردد f"), T("le nombre de vagues par seconde : `f = 1 / T`", "the number of waves per second: `f = 1 / T`", "عدد الموجات في الثانية: `f = 1 / T`"))],
          T("un signal périodique se répète ; le plus simple est le sinus.", "a periodic signal repeats; the simplest is the sine.", "الإشارة الدورية تتكرر؛ وأبسطها الجيب.")),
    text(T("Le sinus", "The sine wave", "الموجة الجيبية"),
         [T("Formule : `s(t) = A sin(2 pi f t + phi)`.", "Formula: `s(t) = A sin(2 pi f t + phi)`.", "الصيغة: `s(t) = A sin(2 pi f t + phi)`")],
         pic=sine_pic),
    comp(T("Les trois caractéristiques", "The three characteristics", "الخصائص الثلاث"), [T("Caractéristique", "Characteristic", "الخاصية"), T("Ça veut dire...", "It means...", "معناها..."), T("Unité", "Unit", "الوحدة")],
         [[T("Amplitude A", "Amplitude A", "السعة A"), T("la hauteur maximale de la vague", "the maximum height of the wave", "أقصى ارتفاع للموجة"), T("volts (V)", "volts (V)", "الفولت `V`")],
          [T("Fréquence f", "Frequency f", "التردد f"), T("le nombre de périodes par seconde", "the number of periods per second", "عدد الأدوار في الثانية"), T("hertz : `f = 1 / T`", "hertz: `f = 1 / T`", "الهرتز: `f = 1 / T`")],
          [T("Phase phi", "Phase phi", "الطور phi"), T("le décalage de la vague au départ", "the shift of the wave at the start", "إزاحة الموجة في البداية"), T("degrés : 0°, 90°, 180°", "degrees: 0°, 90°, 180°", "بالدرجات: `0°` و `90°` و `180°`")]]),
    text(T("L'idée de Fourier", "Fourier's idea", "فكرة فورييه"),
         [T("Tout signal périodique est une **somme de sinus** : f, 3f, 5f...", "Every periodic signal is a **sum of sines**: f, 3f, 5f...", "كل إشارة دورية هي **مجموع موجات جيبية**: `f` ثم `3f` ثم `5f`..."),
          T("Un carré (nos bits) contient des fréquences **élevées**.", "A square wave (our bits) contains **high** frequencies.", "الموجة المربعة (بتاتنا) تحتوي ترددات **عالية**."),
          T("Bande passante trop petite : les bits arrivent arrondis.", "Bandwidth too small: the bits arrive rounded.", "عرض نطاق صغير جدًّا: تصل البتات مستديرة.")],
         pic=fourier_pic),
    steps(T("Atténuation et bruit", "Attenuation and noise", "التوهين والضجيج"),
          [("prune", T("Au départ", "At the start", "عند الانطلاق"), T("un signal fort et propre", "a strong, clean signal", "إشارة قوية ونظيفة")),
           ("corail", T("En chemin", "On the way", "في الطريق"), T("il s'**affaiblit** et reçoit du **bruit**", "it gets **weaker** and picks up **noise**", "**تضعف** ويُضاف إليها **ضجيج**")),
           ("soleil", T("On mesure", "We measure", "نقيس"), T("`10 log10(S/N)` en dB", "`10 log10(S/N)` in dB", "`10 log10(S/N)` بالديسيبل")),
           ("menthe", T("Exemple", "Example", "مثال"), T("`S/N = 1000` donne 30 dB", "`S/N = 1000` gives 30 dB", "`S/N = 1000` تعطي `30 dB`"))]),
    comp(T("Le débit maximum d'un canal", "The maximum rate of a channel", "السرعة القصوى لقناة"), [T("Formule", "Formula", "الصيغة"), T("Cas", "Case", "الحالة"), T("Expression", "Expression", "العبارة")],
         [[T("Nyquist", "Nyquist", "نايكويست"), T("canal **sans bruit**, V niveaux", "**noiseless** channel, V levels", "قناة **بدون ضجيج**، V مستوى"), T("`Dmax = 2B log2(V)`", "`Dmax = 2B log2(V)`", "`Dmax = 2B log2(V)`")],
          [T("Shannon", "Shannon", "شانون"), T("canal **avec bruit**", "**noisy** channel", "قناة **مع ضجيج**"), T("`C = B log2(1 + S/N)`", "`C = B log2(1 + S/N)`", "`C = B log2(1 + S/N)`")]],
         lines=[T("Shannon donne une limite : **on ne peut pas faire mieux**.", "Shannon gives a limit: **you cannot do better**.", "شانون يعطي حدًّا: **لا يمكن فعل أفضل**.")]),
    code(T("Shannon en C : une ligne téléphonique", "Shannon in C: a phone line", "شانون بلغة C: خط هاتفي"),
         [T("`B = 3000` Hz. Avec 30 dB, on ne dépasse pas 30 kbit/s.", "`B = 3000` Hz. With 30 dB, you cannot pass 30 kbit/s.", "`B = 3000 Hz`. مع `30 dB` لا نتجاوز `30 kbit/s`.")],
         SHA, SHA_OUT, badge="C"),
    text(T("Nyquist et Shannon en barres", "Nyquist and Shannon as bars", "نايكويست وشانون بالأعمدة"),
         [T("Même ligne (`B = 3000` Hz) : le débit maximal en bit/s.", "Same line (`B = 3000` Hz): the maximum bit rate in bit/s.", "نفس الخط (`B = 3000 Hz`): السرعة القصوى ببت/ث.")],
         pic=bars([(T("Nyquist 2 niveaux", "Nyquist 2 levels", "نايكويست 2 مستويات"), 6000, "6000"),
                   (T("Nyquist 4 niveaux", "Nyquist 4 levels", "نايكويست 4 مستويات"), 12000, "12000"),
                   (T("Nyquist 8 niveaux", "Nyquist 8 levels", "نايكويست 8 مستويات"), 18000, "18000"),
                   (T("Shannon 10 dB", "Shannon 10 dB", "شانون `10 dB`"), 10378, "10378"),
                   (T("Shannon 20 dB", "Shannon 20 dB", "شانون `20 dB`"), 19975, "19975"),
                   (T("Shannon 30 dB", "Shannon 30 dB", "شانون `30 dB`"), 29902, "29902")],
                  unit=T("bit/s", "bit/s", "بت/ث"), height=26)),

    # ---------------------------------------------- 3. Supports
    intro(T("Les supports de transmission", "Transmission media", "أوساط الإرسال"),
          [(T("Guidé", "Guided", "موجَّه"), T("le signal suit un câble : cuivre ou fibre", "the signal follows a cable: copper or fibre", "الإشارة تتبع كابلًا: نحاس أو ألياف")),
           (T("Non guidé", "Unguided", "غير موجَّه"), T("le signal voyage dans l'air : ondes radio", "the signal travels through the air: radio waves", "الإشارة تنتقل في الهواء: موجات الراديو"))],
          T("le support est le chemin physique du signal.", "the medium is the physical path of the signal.", "الوسط هو الطريق المادي للإشارة.")),
    mindmap(T("Les supports", "The media", "الأوساط"), T("Les supports", "The media", "الأوساط"),
            [(T("Guidés : cuivre", "Guided: copper", "موجّهة: نحاس"), T("paire torsadée, coaxial", "twisted pair, coaxial", "الزوج المجدول، المحوري"), "prune"),
             (T("Guidés : lumière", "Guided: light", "موجّهة: ضوء"), T("fibre optique", "optical fibre", "الألياف البصرية"), "rose"),
             (T("Non guidés", "Unguided", "غير موجّهة"), T("radio, Wi-Fi, micro-ondes, satellite", "radio, Wi-Fi, microwaves, satellite", "الراديو، Wi-Fi، الموجات الدقيقة، الأقمار"), "soleil")],
            layout="tree"),
    comp(T("Les supports guidés", "Guided media", "الأوساط الموجّهة"), [T("Support", "Medium", "الوسط"), T("Débit et distance", "Rate and distance", "السرعة والمسافة"), T("Exemple", "Example", "مثال")],
         [[T("Paire torsadée", "Twisted pair", "الزوج المجدول"), T("100 Mbit/s à 10 Gbit/s ; 100 m", "100 Mbit/s to 10 Gbit/s; 100 m", "من `100 Mbit/s` إلى `10 Gbit/s`؛ `100 m`"), T("le câble RJ45 du labo", "the lab RJ45 cable", "كابل RJ45 في المخبر")],
          [T("Coaxial", "Coaxial", "المحوري"), T("jusqu'à 1 Gbit/s ; 500 m", "up to 1 Gbit/s; 500 m", "حتى `1 Gbit/s`؛ `500 m`"), T("l'antenne de télévision", "the TV aerial", "هوائي التلفاز")],
          [T("Fibre optique", "Optical fibre", "الألياف البصرية"), T("plus de 100 Gbit/s ; 1 à 100 km", "over 100 Gbit/s; 1 to 100 km", "أكثر من `100 Gbit/s`؛ من 1 إلى `100 km`"), T("fibre Algérie Télécom, câble sous-marin", "Algérie Télécom fibre, undersea cable", "ألياف اتصالات الجزائر، الكابل البحري")]]),
    comp(T("Les supports non guidés", "Unguided media", "الأوساط غير الموجّهة"), [T("Support", "Medium", "الوسط"), T("Débit et distance", "Rate and distance", "السرعة والمسافة"), T("Exemple", "Example", "مثال")],
         [[T("Radio, Wi-Fi", "Radio, Wi-Fi", "الراديو، Wi-Fi"), T("50 Mbit/s à 1 Gbit/s ; 30 à 100 m", "50 Mbit/s to 1 Gbit/s; 30 to 100 m", "من `50 Mbit/s` إلى `1 Gbit/s`؛ من 30 إلى `100 m`"), T("le Wi-Fi de la cité U", "the cité U Wi-Fi", "Wi-Fi الإقامة الجامعية")],
          [T("Micro-ondes", "Microwaves", "الموجات الدقيقة"), T("100 Mbit/s ; 50 km en vue directe", "100 Mbit/s; 50 km in line of sight", "`100 Mbit/s`؛ `50 km` في خط مستقيم"), T("les pylônes de Mobilis", "Mobilis towers", "أبراج موبيليس")],
          [T("Satellite", "Satellite", "القمر الصناعي"), T("10 à 100 Mbit/s ; tout le pays", "10 to 100 Mbit/s; the whole country", "من 10 إلى `100 Mbit/s`؛ كل البلاد"), T("Alcomsat-1, satellite algérien", "Alcomsat-1, the Algerian satellite", "ألكومسات 1، القمر الجزائري")]]),
    text(T("Le débit maximal de chaque support", "The top rate of each medium", "السرعة القصوى لكل وسط"),
         [T("Échelle logarithmique : chaque trait vaut ×10. La fibre gagne.", "Log scale: each step is ×10. Fibre wins.", "سلّم لوغاريتمي: كل درجة ×10. الألياف تفوز.")],
         pic=bars([(T("Paire torsadée", "Twisted pair", "الزوج المجدول"), 10000, "10 Gbit/s"), (T("Coaxial", "Coaxial", "المحوري"), 1000, "1 Gbit/s"),
                   (T("Fibre", "Fibre", "الألياف"), 100000, "100 Gbit/s"), (T("Wi-Fi", "Wi-Fi", "Wi-Fi"), 1000, "1 Gbit/s"),
                   (T("Micro-ondes", "Microwaves", "الموجات الدقيقة"), 100, "100 Mbit/s"), (T("Satellite", "Satellite", "القمر الصناعي"), 100, "100 Mbit/s")],
                  log=True, unit=T("Mbit/s", "Mbit/s", "Mbit/s"), height=26)),
    cards(T("Deux remarques", "Two remarks", "ملاحظتان"),
          [("prune", "\\faSync", T("Paire torsadée", "Twisted pair", "الزوج المجدول"), T("le bruit touche les deux fils pareil : la différence reste propre", "noise hits both wires alike: the difference stays clean", "الضجيج يصيب السلكين بالتساوي: الفرق يبقى نظيفًا")),
           ("corail", "\\faSatellite", T("Satellite", "Satellite", "القمر الصناعي"), T("72 000 km aller-retour : 0,24 s de délai", "72,000 km round trip: 0.24 s of delay", "`72000 km` ذهابًا وإيابًا: تأخير `0.24 s`")),
           ("soleil", "\\faSun", T("Le Grand Sud", "The Far South", "الجنوب الكبير"), T("trop lent pour les jeux, très utile au Sud", "too slow for games, very useful in the South", "بطيء للألعاب، مفيد جدًّا في الجنوب"))]),

    # ---------------------------------------------- 4. A -> N (MIC)
    intro(T("De l'analogique au numérique", "From analogue to digital", "من التماثلي إلى الرقمي"),
          [(T("Échantillonner", "Sample", "أخذ العينات"), T("mesurer le signal à intervalles réguliers", "measure the signal at regular intervals", "قياس الإشارة في فترات منتظمة")),
           (T("Quantifier", "Quantise", "التكميم"), T("arrondir chaque mesure au niveau le plus proche", "round each measure to the nearest level", "تقريب كل قياس إلى أقرب مستوى")),
           (T("Coder", "Encode", "الترميز"), T("écrire le niveau en bits", "write the level in bits", "كتابة المستوى بالبتات"))],
          T("la méthode MIC (en anglais PCM) transforme ta voix en bits.", "the PCM method turns your voice into bits.", "طريقة PCM تحوّل صوتك إلى بتات.")),
    text(T("Échantillonner, quantifier, coder", "Sample, quantise, encode", "أخذ العينات، التكميم، الترميز"),
         [T("Un sinus mesuré 8 fois, puis arrondi sur 8 niveaux (3 bits).", "A sine measured 8 times, then rounded to 8 levels (3 bits).", "جيب يُقاس 8 مرات ثم يُقرَّب إلى 8 مستويات، أي 3 بتات.")],
         pic=sample_pic),
    code(T("La numérisation en C", "Digitising in C", "الرقمنة بلغة C"),
         [T("Les niveaux `4 6 7 6 4 1 0 1` donnent les bits `100 110 111 110 ...`", "The levels `4 6 7 6 4 1 0 1` give the bits `100 110 111 110 ...`", "المستويات `4 6 7 6 4 1 0 1` تعطي البتات `100 110 111 110 ...`")],
         ECH, "4 6 7 6 4 1 0 1", badge="C"),
    steps(T("À quelle vitesse mesurer ?", "How fast to measure?", "بأي سرعة نقيس؟"),
          [("prune", T("La règle", "The rule", "القاعدة"), T("`fe >= 2 fmax` : au moins **2 mesures** par vague", "`fe >= 2 fmax`: at least **2 samples** per wave", "`fe >= 2 fmax`: **قياسان** على الأقل في كل موجة")),
           ("corail", T("Sinon", "Otherwise", "وإلا"), T("signal reconstruit faux : le **repliement**", "wrong rebuilt signal: **aliasing**", "إشارة معاد بناؤها خاطئة: **التداخل**")),
           ("menthe", T("Le téléphone", "The phone", "الهاتف"), T("`fmax = 4` kHz, `fe = 8` kHz, 8 bits : 64 kbit/s", "`fmax = 4` kHz, `fe = 8` kHz, 8 bits: 64 kbit/s", "`fmax = 4 kHz` و `fe = 8 kHz` و 8 بتات: `64 kbit/s`"))]),

    # ---------------------------------------------- 5. N -> N
    intro(T("Le codage en ligne", "Line coding", "الترميز الخطي"),
          [(T("Codage en ligne", "Line coding", "الترميز الخطي"), T("la règle qui dit quelle tension représente quel bit", "the rule that says which voltage stands for which bit", "القاعدة التي تحدد أي جهد يمثل أي بت")),
           (T("Horloge", "Clock", "الساعة"), T("le repère qui dit où commence chaque bit", "the mark that tells where each bit starts", "المعلَم الذي يحدد بداية كل بت"))],
          T("sur un câble, on n'envoie pas « 0 » et « 1 » mais des tensions.", "on a cable, we do not send \"0\" and \"1\" but voltages.", "على الكابل لا نرسل «0» و«1» بل جهودًا كهربائية.")),
    text(T("Trois codages pour 10110010", "Three codings for 10110010", "ثلاثة ترميزات لـ 10110010"),
         [T("Ligne en haut = tension haute ; ligne en bas = tension basse.", "Line up = high voltage; line down = low voltage.", "الخط في الأعلى = جهد مرتفع؛ في الأسفل = جهد منخفض.")],
         pic=line_pic),
    comp(T("Les règles", "The rules", "القواعد"), [T("Codage", "Coding", "الترميز"), T("Règle", "Rule", "القاعدة"), T("Remarque", "Note", "ملاحظة")],
         [[T("NRZ", "NRZ", "NRZ"), T("1 = haut, 0 = bas", "1 = high, 0 = low", "1 = مرتفع، 0 = منخفض"), T("beaucoup de 0 : plus de repère", "many 0s: no more timing mark", "أصفار كثيرة: لا معلَم زمني")],
          [T("NRZI", "NRZI", "NRZI"), T("1 = on **change** de niveau", "1 = **change** level", "1 = **نغيّر** المستوى"), T("les suites de 1 restent lisibles", "runs of 1s stay readable", "سلاسل الواحدات تبقى مقروءة")],
          [T("Manchester", "Manchester", "مانشستر"), T("transition au **milieu** : 0 = `+-`, 1 = `-+`", "transition in the **middle**: 0 = `+-`, 1 = `-+`", "انتقال في **المنتصف**: 0 = `+-` و 1 = `-+`"), T("Ethernet 10 Mbit/s", "Ethernet 10 Mbit/s", "إيثرنت `10 Mbit/s`")]]),
    cards(T("Deux autres codages", "Two other codes", "ترميزان آخران"),
          [("rose", "\\faRandom", T("Manchester différentiel", "Differential Manchester", "مانشستر التفاضلي"), T("0 = une transition au début du bit ; marche même si on inverse les fils", "0 = a transition at the start of the bit; works even with swapped wires", "0 = انتقال في بداية البت؛ يعمل حتى لو بدّلنا السلكين")),
           ("soleil", "\\faTh", T("4B/5B", "4B/5B", "4B/5B"), T("4 bits deviennent 5 bits avec assez de 1 (Fast Ethernet)", "4 bits become 5 bits with enough 1s (Fast Ethernet)", "كل 4 بتات تصبح 5 بتات فيها ما يكفي من الواحدات"))]),
    run(T("Manchester pas à pas", "Manchester step by step", "مانشستر خطوة بخطوة"), MAN,
        {L: man_steps(L) for L in ("fr", "en", "ar")}, badge="C"),
    steps(T("Pourquoi Manchester ?", "Why Manchester?", "لماذا مانشستر؟"),
          [("corail", T("Le problème", "The problem", "المشكلة"), T("NRZ : mille 0 de suite = une ligne plate, on perd le compte", "NRZ: a thousand 0s in a row = a flat line, we lose count", "NRZ: ألف صفر متتالية = خط مستوٍ، نفقد العدّ")),
           ("menthe", T("La solution", "The fix", "الحل"), T("une transition dans chaque bit : il porte son **horloge**", "a transition in every bit: it carries its **clock**", "انتقال في كل بت: يحمل **ساعته**")),
           ("soleil", T("Le prix", "The price", "الثمن"), T("deux fois plus de changements par seconde", "twice as many changes per second", "ضعف عدد التغيرات في الثانية"))]),

    # ---------------------------------------------- 6. N -> A, A -> A
    intro(T("La modulation", "Modulation", "التعديل"),
          [(T("Porteuse", "Carrier", "الحاملة"), T("une onde sinus qui transporte les bits", "a sine wave that carries the bits", "موجة جيبية تنقل البتات")),
           (T("Modem", "Modem", "المودم"), T("**mo**dulateur-**dém**odulateur", "**mo**dulator-**dem**odulator", "مُعدِّل ومُزيل التعديل"))],
          T("on change une caractéristique de la porteuse selon les bits.", "we change one characteristic of the carrier according to the bits.", "نغيّر إحدى خصائص الحاملة حسب البتات.")),
    text(T("ASK, FSK, PSK pour 1011", "ASK, FSK, PSK for 1011", "ASK و FSK و PSK لـ 1011"),
         [T("On change la hauteur, puis la vitesse, puis le décalage de l'onde.", "We change the height, then the speed, then the shift of the wave.", "نغيّر الارتفاع، ثم السرعة، ثم إزاحة الموجة.")],
         pic=mod_pic),
    comp(T("Numérique vers analogique", "Digital to analogue", "من الرقمي إلى التماثلي"), [T("Modulation", "Modulation", "التعديل"), T("On change...", "We change...", "نغيّر..."), T("Exemple", "Example", "مثال")],
         [[T("ASK", "ASK", "ASK"), T("la hauteur (amplitude)", "the height (amplitude)", "الارتفاع (السعة)"), T("fibre : lumière forte ou faible", "fibre: strong or weak light", "الألياف: ضوء قوي أو ضعيف")],
          [T("FSK", "FSK", "FSK"), T("la vitesse (fréquence)", "the speed (frequency)", "السرعة (التردد)"), T("anciens modems, Bluetooth", "old modems, Bluetooth", "المودمات القديمة، Bluetooth")],
          [T("PSK", "PSK", "PSK"), T("le décalage (phase)", "the shift (phase)", "الإزاحة (الطور)"), T("Wi-Fi, cartes sans contact", "Wi-Fi, contactless cards", "Wi-Fi، البطاقات اللاتلامسية")]]),
    cards(T("La QAM", "QAM", "التعديل QAM"),
          [("prune", "\\faSlidersH", T("Deux réglages", "Two settings", "تعديلان معًا"), T("la hauteur **et** le décalage en même temps", "height **and** shift at the same time", "الارتفاع **والإزاحة** في الوقت نفسه")),
           ("rose", "\\faTh", T("16-QAM", "16-QAM", "16-QAM"), T("16 combinaisons : `log2(16) = 4` bits par changement", "16 combinations: `log2(16) = 4` bits per change", "16 تركيبة: `log2(16) = 4` بتات لكل تغيير")),
           ("menthe", "\\faWifi", T("Partout", "Everywhere", "في كل مكان"), T("ADSL, Wi-Fi et 4G l'utilisent", "ADSL, Wi-Fi and 4G use it", "ADSL و Wi-Fi و 4G تستعمله"))]),
    comp(T("Analogique vers analogique", "Analogue to analogue", "من التماثلي إلى التماثلي"), [T("Modulation", "Modulation", "التعديل"), T("Le message change...", "The message changes...", "الرسالة تغيّر..."), T("Exemple", "Example", "مثال")],
         [[T("AM", "AM", "AM"), T("la hauteur de la porteuse", "the height of the carrier", "ارتفاع الحاملة"), T("radio grandes ondes ; sensible au bruit", "long-wave radio; sensitive to noise", "راديو الموجات الطويلة؛ حساس للضجيج")],
          [T("FM", "FM", "FM"), T("la fréquence de la porteuse", "the frequency of the carrier", "تردد الحاملة"), T("radio FM : 88 à 108 MHz", "FM radio: 88 to 108 MHz", "راديو FM: من 88 إلى `108 MHz`")],
          [T("PM", "PM", "PM"), T("la phase de la porteuse", "the phase of the carrier", "طور الحاملة"), T("proche de FM, systèmes radio", "close to FM, radio systems", "قريب من FM، أنظمة الراديو")]]),
    intro(T("Les quatre conversions", "The four conversions", "التحويلات الأربعة"),
          [(T("Analogique", "Analogue", "التماثلي"), T("toutes les valeurs : la voix", "any value: the voice", "كل القيم: الصوت")),
           (T("Numérique", "Digital", "الرقمي"), T("des bits", "bits", "بتات"))],
          T("on passe d'une forme à l'autre selon le support.", "we go from one form to the other depending on the medium.", "ننتقل من شكل إلى آخر حسب الوسط.")),
    mindmap(T("Les quatre conversions", "The four conversions", "التحويلات الأربعة"), T("Convertir", "Convert", "التحويل"),
            [(T("Analogique vers numérique", "Analogue to digital", "تماثلي إلى رقمي"), T("MIC : échantillonner, quantifier, coder", "PCM: sample, quantise, encode", "PCM: عينات، تكميم، ترميز"), "prune"),
             (T("Numérique vers numérique", "Digital to digital", "رقمي إلى رقمي"), T("codage en ligne : NRZ, Manchester", "line coding: NRZ, Manchester", "الترميز الخطي: NRZ، مانشستر"), "rose"),
             (T("Numérique vers analogique", "Digital to analogue", "رقمي إلى تماثلي"), T("ASK, FSK, PSK, QAM", "ASK, FSK, PSK, QAM", "ASK، FSK، PSK، QAM"), "menthe"),
             (T("Analogique vers analogique", "Analogue to analogue", "تماثلي إلى تماثلي"), T("AM, FM, PM", "AM, FM, PM", "AM، FM، PM"), "soleil")],
            layout="radial"),

    # ---------------------------------------------- 7. Multiplexage
    intro(T("Le multiplexage", "Multiplexing", "تعدد الإرسال"),
          [(T("Multiplexeur", "Multiplexer", "المُجمِّع"), T("MUX : mélange plusieurs voies sur un support", "MUX: mixes several channels on one medium", "MUX: يجمع عدة قنوات على وسط واحد")),
           (T("Démultiplexeur", "Demultiplexer", "المُفرِّق"), T("DEMUX : les sépare à l'arrivée", "DEMUX: separates them on arrival", "DEMUX: يفصلها عند الوصول"))],
          T("une fibre coûte cher : on y fait passer plusieurs communications.", "a fibre is expensive: we send several communications on it.", "الألياف مكلفة: نمرر فيها عدة اتصالات.")),
    text(T("Le multiplexage", "Multiplexing", "تعدد الإرسال"),
         [T("Trois voies partagent le même câble, puis se séparent.", "Three channels share the same cable, then split again.", "ثلاث قنوات تتقاسم نفس الكابل ثم تنفصل.")],
         pic=chain([T("3 voies", "3 channels", "3 قنوات"), T("MUX", "MUX", "MUX"), T("un seul support", "one medium", "وسط واحد"), T("DEMUX", "DEMUX", "DEMUX"), T("3 voies", "3 channels", "3 قنوات")],
                   ["prune", "rose", "soleil", "rose", "menthe"])),
    comp(T("FDM, TDM, WDM", "FDM, TDM, WDM", "FDM و TDM و WDM"), [T("Technique", "Technique", "التقنية"), T("Chaque voie reçoit...", "Each channel gets...", "كل قناة تأخذ..."), T("Exemple", "Example", "مثال")],
         [[T("FDM (fréquence)", "FDM (frequency)", "FDM (التردد)"), T("sa **bande de fréquences**, tout le temps", "its own **frequency band**, all the time", "**نطاق تردد** خاصًّا بها، كل الوقت"), T("l'ADSL : voix et Internet", "ADSL: voice and Internet", "ADSL: الصوت والإنترنت")],
          [T("TDM (temps)", "TDM (time)", "TDM (الزمن)"), T("**toute** la bande, chacun son tour", "the **whole** band, each in turn", "**كل** النطاق، كلٌّ في دوره"), T("téléphone numérique : E1 = 32 voies", "digital phone: E1 = 32 channels", "الهاتف الرقمي: `E1` فيه 32 قناة")],
          [T("WDM (longueur d'onde)", "WDM (wavelength)", "WDM (طول الموجة)"), T("sa **couleur** de lumière", "its own **colour** of light", "**لون** ضوء خاص بها"), T("fibres sous-marines", "undersea fibres", "الألياف البحرية")]]),
    cards(T("L'ADSL à la maison", "ADSL at home", "ADSL في البيت"),
          [("prune", "\\faPhone", T("Téléphone", "Phone", "الهاتف"), T("de 0 à 4 kHz", "from 0 to 4 kHz", "من 0 إلى `4 kHz`")),
           ("soleil", "\\faFilter", T("Le filtre", "The filter", "المرشّح"), T("sépare les deux bandes : c'est du **FDM**", "splits the two bands: this is **FDM**", "يفصل النطاقين: هذا **FDM**")),
           ("menthe", "\\faGlobe", T("Internet", "Internet", "الإنترنت"), T("au-dessus de 25 kHz", "above 25 kHz", "فوق `25 kHz`"))],
          lines=[T("Une seule paire de cuivre pour deux usages.", "One copper pair for two uses.", "زوج نحاسي واحد لاستعمالين.")]),
    comp(T("Multiplexeur ou concentrateur ?", "Multiplexer or concentrator?", "المُجمِّع أم المركِّز؟"), [T("Critère", "Criterion", "المعيار"), T("Multiplexeur (TDM)", "Multiplexer (TDM)", "المُجمِّع (TDM)"), T("Concentrateur", "Concentrator", "المركِّز")],
         [[T("Place de chaque voie", "Each channel's slot", "مكان كل قناة"), T("fixe, même si la voie se tait", "fixed, even if the channel is silent", "ثابت حتى لو سكتت القناة"), T("seulement si la voie parle", "only if the channel talks", "فقط إذا تكلّمت القناة")],
          [T("Débit de sortie", "Output rate", "سرعة الخروج"), T("la somme des entrées", "the sum of the inputs", "مجموع المداخل"), T("plus petit que la somme", "smaller than the sum", "أصغر من المجموع")],
          [T("Mémoire", "Memory", "الذاكرة"), T("inutile", "not needed", "غير لازمة"), T("nécessaire : file d'attente", "needed: a queue", "لازمة: طابور انتظار")]]),

    # ---------------------------------------------- Quiz
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Un signal a une période de 2 ms. Quelle est sa fréquence ?", "A signal has a period of 2 ms. What is its frequency?", "إشارة دورها `2 ms`. ما ترددها؟")],
         T("`f = 1 / 0.002 = 500` Hz.", "`f = 1 / 0.002 = 500` Hz.", "`f = 1 / 0.002 = 500 Hz`")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Ligne : `B = 4000` Hz et `S/N = 15`. Capacité selon Shannon ?", "Line: `B = 4000` Hz and `S/N = 15`. Capacity according to Shannon?", "خط: `B = 4000 Hz` و `S/N = 15`. ما سعته حسب شانون؟")],
         T("`C = 4000 x log2(16) = 4000 x 4 = 16000` bit/s.", "`C = 4000 x log2(16) = 4000 x 4 = 16000` bit/s.", "`C = 4000 x log2(16) = 4000 x 4 = 16000` بت في الثانية.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Code `0011` en Manchester (0 = haut puis bas).", "Encode `0011` in Manchester (0 = high then low).", "رمّز `0011` بمانشستر (0 = مرتفع ثم منخفض).")],
         T("`+- +- -+ -+`", "`+- +- -+ -+`", "`+- +- -+ -+`")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("1200 bauds avec 8 niveaux. Quel est le débit ?", "1200 baud with 8 levels. What is the bit rate?", "`1200` بود مع 8 مستويات. ما السرعة؟")],
         T("`D = 1200 x log2(8) = 1200 x 3 = 3600` bit/s.", "`D = 1200 x log2(8) = 1200 x 3 = 3600` bit/s.", "`D = 1200 x log2(8) = 1200 x 3 = 3600` بت في الثانية.")),
]
