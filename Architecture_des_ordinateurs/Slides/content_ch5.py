"""Chapitre 5 : architectures des processeurs récents (niveau A0).
Multi-cœurs, parallélisme, loi d'Amdahl, cohérence, mémoire cache.
Les diapos « run » animent des calculs et de petits caches :
chaque boîte = une valeur intermédiaire ou une ligne de cache.
Mesures : asm_examples_en/ch5 (cores.c, cache.c), chiffres du cours."""
from gen import T, text, code, run, quiz, chain, tx, bars, curve, train

NUM = 5
TITLE = T("Processeurs récents", "Modern processors", "المعالجات الحديثة")
SUB = T("Plusieurs cœurs et la mémoire cache",
        "Many cores and the cache memory",
        "أنوية كثيرة والذاكرة المخبئية")

CALC = "CALC"   # étiquette du panneau quand le « code » est un calcul


# ------------------------------------------------------------------
# Arabe : les formules et les unités doivent rester de gauche à droite.
# md() de gen.py entoure chaque mot latin séparément (l'ordre s'inverse
# dans une phrase arabe) : on met les formules entre `...` et on écrit
# les unités en arabe.
# ------------------------------------------------------------------
import re as _re

_UNITS = {"ns": "نانوثانية", "GHz": "غيغاهرتز", "KiB": "كيلوبايت", "MiB": "ميغابايت", "nm": "نانومتر"}
_TOK = r"[A-Za-z0-9_.\[\]()^]+"
_FORMULA = _re.compile(_TOK + r"(?:\s(?:[=+×/*≈-]|mod)\s" + _TOK + r")+")
_SINGLE = _re.compile(r"(?<![A-Za-z0-9_`])([A-Z]\(\d+\)|\d+M|[0-9A-F]{2}h(?:-[0-9A-F]{2}h)?|m\[\d+\]\[\d+\])(?![A-Za-z0-9_`])")


def _tick(m):
    f = m.group(0)
    end = ""
    while f.endswith("."):
        f, end = f[:-1], "." + end
    return "`" + f.replace("×", "*").replace("≈", "~") + "`" + end


def _ar(t):
    t = _re.sub(r"\\LR\{(\d+) (ns|GHz|KiB|MiB|nm)\}", lambda m: m.group(1) + " " + _UNITS[m.group(2)], t)
    parts = t.split("`")
    for i in range(0, len(parts), 2):
        q = _FORMULA.sub(_tick, parts[i])
        sub = q.split("`")
        for j in range(0, len(sub), 2):
            sub[j] = _SINGLE.sub(lambda m: "`" + m.group(1) + "`", sub[j])
        parts[i] = "`".join(sub)
    return "`".join(parts).replace("≈", "~")


def fix_ar(x):
    if isinstance(x, dict):
        if set(x) == {"fr", "en", "ar"}:
            return dict(x, ar=_ar(x["ar"]))
        return {k: fix_ar(v) for k, v in x.items()}
    if isinstance(x, list):
        return [fix_ar(v) for v in x]
    if isinstance(x, tuple):
        return tuple(fix_ar(v) for v in x)
    return x


# ------------------------------------------------------------------
# Dessins propres au chapitre (TikZ, valables dans les 3 langues)
# ------------------------------------------------------------------
def chip(L):
    core = tx(T("Cœur", "Core", "نواة"), L)
    l3 = tx(T("cache L3 partagé par les 4 cœurs", "L3 cache shared by the 4 cores",
              "ذاكرة مخبئية \\LR{L3} مشتركة بين الأنوية الأربع"), L)
    ram = tx(T("mémoire centrale (DRAM)", "main memory (DRAM)",
               "الذاكرة المركزية (\\LR{DRAM})"), L)
    puce = tx(T("une seule puce", "one chip", "شريحة واحدة"), L)
    s = ["\\begin{center}\\scalebox{0.72}{\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         "\\draw[prune, thick, rounded corners=4pt, fill=lavande!60] (0,0) rectangle (140,-34);",
         f"\\node[anchor=south west, font=\\scriptsize\\bfseries, text=prune] at (1,0.3) {{\\RTLt{{{puce}}}}};"]
    for i in range(4):
        x = 3 + i * 34.25
        num = f"\\LR{{{i}}}" if L == "ar" else str(i)
        s.append(f"\\draw[prune, thick, fill=prune!15, rounded corners=2pt] ({x},-2) rectangle ({x+31},-9);")
        s.append(f"\\node[font=\\small\\bfseries] at ({x+15.5},-5.5) {{\\RTLt{{{core} {num}}}}};")
        s.append(f"\\draw[rose, fill=rose!15, rounded corners=2pt] ({x},-11) rectangle ({x+31},-16);")
        s.append(f"\\node[font=\\scriptsize\\latinsf] at ({x+15.5},-13.5) {{L1i + L1d}};")
        s.append(f"\\draw[menthe, fill=menthe!15, rounded corners=2pt] ({x},-18) rectangle ({x+31},-23);")
        s.append(f"\\node[font=\\scriptsize\\latinsf] at ({x+15.5},-20.5) {{L2}};")
    s.append("\\draw[corail, fill=corail!15, rounded corners=2pt] (3,-26) rectangle (137,-32);")
    s.append(f"\\node[font=\\small] at (70,-29) {{\\RTLt{{{l3}}}}};")
    s.append("\\draw[sahm] (70,-34) -- (70,-40);")
    s.append(f"\\node[anchor=north, font=\\small] at (70,-40.5) {{\\RTLt{{{ram}}}}};")
    s.append("\\end{tikzpicture}}}\\end{center}")
    return "\n".join(s)


def pyramid(L):
    levels = {
        "fr": ["registres · < 1 Kio · 1 cycle", "L1 · 32 Kio · 4 cycles",
               "L2 · 256 Kio · 12 cycles", "L3 · 8 Mio · 40 cycles",
               "DRAM · des Gio · 200 cycles"],
        "en": ["registers · < 1 KiB · 1 cycle", "L1 · 32 KiB · 4 cycles",
               "L2 · 256 KiB · 12 cycles", "L3 · 8 MiB · 40 cycles",
               "DRAM · many GiB · 200 cycles"],
        "ar": ["السجلات · دورة واحدة",
               "\\LR{L1} · \\LR{32 KiB} · \\LR{4} دورات",
               "\\LR{L2} · \\LR{256 KiB} · \\LR{12} دورة",
               "\\LR{L3} · \\LR{8 MiB} · \\LR{40} دورة",
               "\\LR{DRAM} · عدة \\LR{GiB} · \\LR{200} دورة"],
    }[L]
    fast = tx(T("plus rapide", "faster", "أسرع"), L)
    big = tx(T("plus grand", "bigger", "أكبر"), L)
    cols = ["prune", "rose", "menthe", "soleil", "corail"]
    s = ["\\begin{center}\\scalebox{0.92}{\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for k, lab in enumerate(levels):
        w = 56 + k * 16
        y = -k * 7.5
        s.append(f"\\draw[{cols[k]}, thick, fill={cols[k]}!15, rounded corners=2pt] ({74-w/2},{y}) rectangle ({74+w/2},{y-6.3});")
        s.append(f"\\node[font=\\small] at (74,{y-3.15}) {{\\RTLt{{{lab}}}}};")
    s.append("\\draw[-{Stealth[length=2.6mm]}, very thick, menthe] (9,-37) -- (9,0);")
    s.append(f"\\node[rotate=90, font=\\scriptsize\\bfseries, text=menthe, anchor=south] at (8,-18) {{\\RTLt{{{fast}}}}};")
    s.append("\\draw[-{Stealth[length=2.6mm]}, very thick, corail] (139,0) -- (139,-37);")
    s.append(f"\\node[rotate=-90, font=\\scriptsize\\bfseries, text=corail, anchor=south] at (140,-18) {{\\RTLt{{{big}}}}};")
    s.append("\\end{tikzpicture}}}\\end{center}")
    return "\n".join(s)


def address(L):
    head = tx(T("une adresse de 32 bits", "a 32-bit address", "عنوان من \\LR{32} بتًا"), L)
    names = {"fr": ["étiquette", "index (ensemble)", "déplacement"],
             "en": ["tag", "index (set)", "offset"],
             "ar": ["الوسم (\\LR{tag})", "الفهرس (المجموعة)", "الإزاحة"]}[L]
    bits = ["20", "6", "6"]
    bl = tx(T("bits", "bits", "بتات"), L)
    parts = [(9, 79, "blush", "rose"), (79, 109, "lavande", "prune"), (109, 139, "brume", "menthe")]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         f"\\node[font=\\small\\bfseries, text=prune] at (74,4) {{\\RTLt{{{head}}}}};"]
    for (a, b, f, d), n, k in zip(parts, names, bits):
        s.append(f"\\draw[{d}, thick, fill={f}] ({a},0) rectangle ({b},-9);")
        s.append(f"\\node[font=\\small] at ({(a+b)/2},-4.5) {{\\RTLt{{{n}}}}};")
        kk = f"\\LR{{{k}}}" if L == "ar" else k
        s.append(f"\\node[font=\\scriptsize, text=gris] at ({(a+b)/2},-12) {{\\RTLt{{{kk} {bl}}}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def line64(L):
    """Une ligne de cache : 16 cases int de 4 octets = 64 octets."""
    cap = tx(T("1 ligne de cache = 64 octets = 16 entiers", "1 cache line = 64 bytes = 16 ints",
               "سطر واحد = \\LR{64} بايتًا = \\LR{16} عددًا صحيحًا"), L)
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i in range(16):
        x = 6 + i * 8.5
        c = "rose" if i == 0 else "menthe"
        s.append(f"\\fill[{c}!20, draw={c}, thick, rounded corners=1pt] ({x},0) rectangle ++(7.6,8);")
        s.append(f"\\node[font=\\tiny\\ttfamily] at ({x+3.8},4) {{{i}}};")
    s.append("\\draw[prune, thick, |-|] (6,-2) -- (141.6,-2);")
    s.append(f"\\node[font=\\small\\bfseries, text=prune] at (74,-8) {{\\RTLt{{{cap}}}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def direct_map(L):
    """Correspondance directe : bloc n -> ligne n mod 4."""
    mem = tx(T("blocs en mémoire", "memory blocks", "كتل الذاكرة"), L)
    cac = tx(T("cache (4 lignes)", "cache (4 lines)", "المخبئية (\\LR{4} أسطر)"), L)
    cols = ["prune", "rose", "menthe", "soleil"]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         f"\\node[font=\\scriptsize\\bfseries, text=gris, anchor=east] at (24,4) {{\\RTLt{{{mem}}}}};",
         f"\\node[font=\\scriptsize\\bfseries, text=gris, anchor=east] at (24,-20) {{\\RTLt{{{cac}}}}};"]
    for b in range(8):
        x = 27 + b * 14
        c = cols[b % 4]
        s.append(f"\\fill[{c}!20, draw={c}, thick, rounded corners=1pt] ({x},0) rectangle ++(12,8);")
        s.append(f"\\node[font=\\small\\ttfamily] at ({x+6},4) {{B{b}}};")
    for k in range(4):
        x = 41 + k * 21
        c = cols[k]
        s.append(f"\\fill[{c}!35, draw={c}, very thick, rounded corners=1pt] ({x},-24) rectangle ++(16,8);")
        s.append(f"\\node[font=\\small\\ttfamily] at ({x+8},-20) {{line{k}}};")
    for b in range(8):
        k = b % 4
        s.append(f"\\draw[-{{Stealth[length=1.8mm]}}, {cols[k]}, thick] ({27+b*14+6},-0.5) -- ({41+k*21+8},-15.5);")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


SLIDES = [
    # ---------------- Tendances ----------------
    text(T("Dans ce chapitre", "In this chapter", "في هذا الفصل"),
         [T("Pourquoi un processeur a maintenant **plusieurs cœurs**.",
            "Why a processor now has **many cores**.",
            "لماذا صار للمعالج **عدة أنوية**."),
          T("Combien on gagne vraiment avec plusieurs cœurs.",
            "How much we really gain with many cores.",
            "كم نربح حقًا بعدة أنوية."),
          T("Comment la **mémoire cache** rend la mémoire rapide.",
            "How the **cache memory** makes memory fast.",
            "كيف تجعل **الذاكرة المخبئية** الذاكرة سريعة.")],
         pic=chain([T("plusieurs cœurs", "many cores", "عدة أنوية"),
                    T("loi d'Amdahl", "Amdahl's law", "قانون أمدال"),
                    T("mémoire cache", "cache memory", "الذاكرة المخبئية")])),
    text(T("La fréquence", "The frequency", "التردد"),
         [T("Le processeur avance au rythme d'une horloge : tic, tic, tic...",
            "The processor moves to the beat of a clock: tick, tick, tick...",
            "يعمل المعالج على إيقاع ساعة: تك، تك، تك..."),
          T("La **fréquence** = le nombre de tics par seconde (1 GHz = 1 milliard).",
            "The **frequency** = the number of ticks per second (1 GHz = 1 billion).",
            "**التردد** = عدد التكّات في الثانية (\\LR{1 GHz} = مليار).")],
         pic=bars([("8086 (1978)", 0.005, "5 MHz"), ("Pentium (1993)", 0.066, "66 MHz"),
                   ("P III (2000)", 1, "1 GHz"), ("P4 (2004)", 3.8, "3.8 GHz"),
                   ("i7 (2019)", 4.8, "4.8 GHz")], log=True, height=18,
                  unit=T("fréquence", "frequency", "التردد"))),
    text(T("Le mur de la puissance", "The power wall", "جدار الاستطاعة"),
         [T("Jusqu'en 2004, on montait la fréquence pour aller plus vite.",
            "Until 2004, we raised the frequency to go faster.",
            "حتى سنة 2004 كنا نرفع التردد لنسرع."),
          T("Mais plus de tics = plus de courant = plus de **chaleur**.",
            "But more ticks = more current = more **heat**.",
            "لكن تكّات أكثر = تيار أكثر = **حرارة** أكثر."),
          T("Vers 4 GHz, la puce chauffe trop : c'est le **mur de la puissance**.",
            "Near 4 GHz, the chip gets too hot: this is the **power wall**.",
            "قرب \\LR{4 GHz} تسخن الشريحة كثيرًا: هذا **جدار الاستطاعة**.")],
         pic=chain([T("plus de GHz", "more GHz", "تردد أعلى"),
                    T("plus de watts", "more watts", "استطاعة أكبر"),
                    T("trop chaud", "too hot", "حرارة زائدة"),
                    T("on s'arrête", "we stop", "نتوقف")])),
    run(T("Calcul : la chaleur monte vite", "Calculation: heat grows fast", "حساب: الحرارة ترتفع بسرعة"),
        "; P = C * V * V * f\n; start: P = 10 W\nf = f * 2\nP = 10 * 2\nV = V * 1.2\nP = 20 * 1.2 * 1.2\n; almost 3 times more heat",
        [(1, {"f": "x1", "V": "x1", "P": "10 W"}, None,
          T("P = puissance (en watts). V = tension. f = fréquence.",
            "P = power (in watts). V = voltage. f = frequency.",
            "P = الاستطاعة بالواط. V = التوتر. f = التردد.")),
         (3, {"f": "x2"}, None,
          T("On double la fréquence : 2 fois plus de tics.",
            "We double the frequency: 2 times more ticks.",
            "نضاعف التردد: تكّات أكثر مرتين.")),
         (4, {"P": "20 W"}, None,
          T("P suit f : 10 × 2 = 20 W.", "P follows f: 10 × 2 = 20 W.", "P تتبع f: 10 × 2 = 20 واط.")),
         (5, {"V": "x1.2"}, None,
          T("Pour aller vite, la puce demande plus de tension.",
            "To go fast, the chip needs more voltage.",
            "لتسرع، تحتاج الشريحة توترًا أكبر.")),
         (6, {"P": "28.8 W"}, None,
          T("V compte deux fois : 20 × 1,2 × 1,2 = 28,8 W.",
            "V counts twice: 20 × 1.2 × 1.2 = 28.8 W.",
            "V يُحسب مرتين: 20 × 1.2 × 1.2 = 28.8 واط.")),
         (7, {}, None,
          T("Vitesse × 2, mais chaleur × 2,9 : c'est trop !",
            "Speed × 2, but heat × 2.9: it is too much!",
            "السرعة × 2 لكن الحرارة × 2.9: هذا كثير!"))],
        intro=T("Exemple simple avec la formule P = C × V × V × f.",
                "A simple example with the formula P = C × V × V × f.",
                "مثال بسيط بالقانون P = C × V × V × f."),
        badge=CALC),
    text(T("Les tendances d'aujourd'hui", "Today's trends", "اتجاهات اليوم"),
         [T("Plusieurs **cœurs** sur une puce, au lieu d'un seul cœur rapide.",
            "Many **cores** on one chip, instead of one fast core.",
            "عدة **أنوية** على شريحة واحدة بدل نواة واحدة سريعة."),
          T("Des transistors de plus en plus petits (1 nm = 1 milliardième de m).",
            "Smaller and smaller transistors (1 nm = 1 billionth of a metre).",
            "ترانزستورات أصغر فأصغر (\\LR{1 nm} = جزء من مليار من المتر).")],
         pic=bars([("1978", 3000, "3000 nm"), ("1993", 800, "800 nm"), ("2004", 90, "90 nm"),
                   ("2014", 14, "14 nm"), ("2023", 3, "3 nm")], log=True, height=18,
                  unit=T("taille d'un transistor", "transistor size", "حجم الترانزستور"))),

    # ---------------- Multi-cœurs ----------------
    text(T("Qu'est-ce qu'un cœur ?", "What is a core?", "ما هي النواة؟"),
         [T("Un **cœur** est un processeur complet : UC, UAL, registres, cache L1.",
            "A **core** is a full processor: CU, ALU, registers, L1 cache.",
            "**النواة** معالج كامل: وحدة تحكم، وحدة حساب، سجلات، \\LR{L1}."),
          T("Un processeur **multi-cœur** a plusieurs cœurs sur la même puce.",
            "A **multi-core** processor has many cores on the same chip.",
            "المعالج **متعدد الأنوية** فيه عدة أنوية على الشريحة نفسها.")],
         pic=chip),
    quiz(T("Pourquoi plusieurs cœurs ?", "Why many cores?", "لماذا عدة أنوية؟"),
         [T("Pourquoi ne monte-t-on plus la fréquence à 10 GHz ?",
            "Why don't we raise the frequency to 10 GHz?",
            "لماذا لا نرفع التردد إلى \\LR{10 GHz}؟")],
         T("La puce serait **trop chaude** (mur de la puissance). On ajoute des cœurs.",
           "The chip would be **too hot** (power wall). We add cores.",
           "ستكون الشريحة **ساخنة جدًا** (جدار الاستطاعة). فنضيف أنوية.")),
    text(T("Un fil d'exécution", "A thread", "خيط التنفيذ"),
         [T("Un **fil** (thread) = une suite d'instructions qui s'exécute.",
            "A **thread** = a list of instructions that runs.",
            "**الخيط** (\\LR{thread}) = سلسلة تعليمات تُنفَّذ."),
          T("Un programme peut avoir plusieurs fils.",
            "A program can have many threads.",
            "يمكن أن يكون للبرنامج عدة خيوط."),
          T("Avec 4 cœurs, 4 fils travaillent **en même temps**.",
            "With 4 cores, 4 threads work **at the same time**.",
            "بأربع أنوية تعمل أربعة خيوط **في الوقت نفسه**.")],
         pic=chain([T("1 programme", "1 program", "برنامج واحد"),
                    T("4 fils", "4 threads", "4 خيوط"),
                    T("4 cœurs", "4 cores", "4 أنوية"),
                    T("en même temps", "at the same time", "في الوقت نفسه")])),
    text(T("Les niveaux de parallélisme", "The levels of parallelism", "مستويات التوازي"),
         [T("**Instructions** : plusieurs instructions en cours (pipeline).",
            "**Instructions**: many instructions in progress (pipeline).",
            "**التعليمات**: عدة تعليمات قيد التنفيذ (خط الأنابيب)."),
          T("**Données** : une instruction, 4 ou 8 nombres (SSE, AVX).",
            "**Data**: one instruction, 4 or 8 numbers (SSE, AVX).",
            "**المعطيات**: تعليمة واحدة على 4 أو 8 أعداد (\\LR{SSE, AVX})."),
          T("**Fils** : chaque cœur exécute son propre fil.",
            "**Threads**: each core runs its own thread.",
            "**الخيوط**: كل نواة تنفّذ خيطها الخاص.")],
         pic=chain([T("instructions", "instructions", "التعليمات"),
                    T("données", "data", "المعطيات"),
                    T("fils", "threads", "الخيوط")],
                   colors=["prune", "rose", "menthe"])),
    text(T("SMT : deux fils sur un cœur", "SMT: two threads on one core", "\\LR{SMT}: خيطان على نواة واحدة"),
         [T("Un fil attend souvent la mémoire. Le cœur reste alors libre.",
            "A thread often waits for memory. Then the core is free.",
            "الخيط ينتظر الذاكرة كثيرًا. فتبقى النواة فارغة."),
          T("Avec le **SMT**, un 2e fil utilise ce temps libre.",
            "With **SMT**, a 2nd thread uses this free time.",
            "مع **\\LR{SMT}** يستعمل خيط ثانٍ هذا الوقت الفارغ."),
          T("Chez Intel, cela s'appelle Hyper-Threading.",
            "Intel calls it Hyper-Threading.",
            "تسمّيه \\LR{Intel} باسم \\LR{Hyper-Threading}.")],
         pic=chain([T("4 cœurs", "4 cores", "4 أنوية"),
                    T("× 2 fils", "× 2 threads", "× خيطان"),
                    T("8 processeurs logiques", "8 logical processors", "8 معالجات منطقية")])),
    code(T("Mesure réelle : le travail d'un fil", "Real test: the work of one thread", "قياس حقيقي: عمل خيط واحد"),
         [T("400 millions de tours, coupés en 4. Chaque fil fait son morceau.",
            "400 million turns, cut in 4. Each thread does its piece.",
            "400 مليون دورة مقسمة على 4. كل خيط ينجز قطعته.")],
         "#define N 4\n#define LIMIT 400000000L\nvoid *compute(void *argument) {\n  long index = (long)argument;\n  long start = index * (LIMIT / N);\n  long end = start + LIMIT / N;\n  long sum = 0;\n  for (long v = start; v < end; v++)\n    sum += v % 7;\n  partial_sums[index] = sum;\n  return NULL;\n}",
         "total = 1199999997", badge="C"),
    run(T("Qui fait quel morceau ?", "Who does which piece?", "من ينجز أي قطعة؟"),
        "#define N 4\n#define LIMIT 400000000L\n// one piece = LIMIT / N\nfor (long i = 0; i < N; i++)\n  pthread_create(&threads[i], NULL,\n                 compute, (void *)i);",
        [(3, {"piece": "100M"}, None,
          T("400 millions / 4 = 100 millions (100M) par fil.",
            "400 million / 4 = 100 million (100M) per thread.",
            "`400M / 4 = 100M` لكل خيط.")),
         (5, {"i": "0", "T0": "0"}, None,
          T("On crée le fil 0. Il commence à 0.",
            "We create thread 0. It starts at 0.",
            "ننشئ الخيط 0. يبدأ من 0.")),
         (5, {"i": "1", "T1": "100M"}, None,
          T("Le fil 1 commence à 1 × 100M = 100M.",
            "Thread 1 starts at 1 × 100M = 100M.",
            "الخيط 1 يبدأ من 1 × 100M = 100M.")),
         (5, {"i": "2", "T2": "200M"}, None,
          T("Le fil 2 commence à 2 × 100M = 200M.",
            "Thread 2 starts at 2 × 100M = 200M.",
            "الخيط 2 يبدأ من 2 × 100M = 200M.")),
         (5, {"i": "3", "T3": "300M"}, None,
          T("Le fil 3 commence à 300M. Il finit à 400M.",
            "Thread 3 starts at 300M. It ends at 400M.",
            "الخيط 3 يبدأ من 300M وينتهي عند 400M.")),
         (4, {"i": "4"}, None,
          T("i = 4 : la boucle s'arrête. Les 4 fils tournent ensemble.",
            "i = 4: the loop stops. The 4 threads run together.",
            "i = 4: تتوقف الحلقة. الخيوط الأربعة تعمل معًا."))],
        badge="C"),
    run(T("Calcul : combien de fois plus vite ?", "Calculation: how many times faster?", "حساب: كم مرة أسرع؟"),
        "; same program, real test\n; 1 thread : 0.37 s\n; 4 threads: 0.09 s\nspeedup = 0.37 / 0.09\nspeedup = 4.1\n; about 4 times faster",
        [(2, {"1 thread": "0.37 s"}, "1 thread : 0.37 s",
          T("Avec 1 seul fil, le calcul dure 0,37 seconde.",
            "With only 1 thread, the work takes 0.37 second.",
            "بخيط واحد يستغرق الحساب 0.37 ثانية.")),
         (3, {"4 threads": "0.09 s"}, "4 threads: 0.09 s",
          T("Avec 4 fils sur 4 cœurs : 0,09 seconde.",
            "With 4 threads on 4 cores: 0.09 second.",
            "بأربعة خيوط على أربع أنوية: 0.09 ثانية.")),
         (4, {}, None,
          T("L'**accélération** = temps avant / temps après.",
            "The **speedup** = time before / time after.",
            "**التسريع** = الزمن قبل / الزمن بعد.")),
         (5, {"speedup": "x4.1"}, None,
          T("0,37 / 0,09 ≈ 4,1.", "0.37 / 0.09 ≈ 4.1.", "0.37 / 0.09 ≈ 4.1.")),
         (6, {}, None,
          T("Les 4 morceaux sont indépendants : gain ≈ 4.",
            "The 4 pieces are independent: gain ≈ 4.",
            "القطع الأربع مستقلة: الربح 4 تقريبًا."))],
        badge=CALC),
    text(T("Les avantages", "The advantages", "المزايا"),
         [T("Plus de calcul, sans monter la fréquence.",
            "More work done, without raising the frequency.",
            "حساب أكثر دون رفع التردد."),
          T("Moins de chaleur. Plusieurs programmes en même temps.",
            "Less heat. Many programs at the same time.",
            "حرارة أقل. وعدة برامج في الوقت نفسه.")],
         pic=bars([(T("1 fil", "1 thread", "خيط واحد"), 0.37, "0.37 s"),
                   (T("4 fils", "4 threads", "4 خيوط"), 0.09, "0.09 s")],
                  height=18, unit=T("temps mesuré (plus bas = mieux)", "measured time (lower = better)",
                         "الزمن المقيس (الأقل أفضل)"))),
    text(T("Les défis", "The challenges", "التحديات"),
         [T("Il faut **couper** le programme en fils. Ce n'est pas facile.",
            "We must **cut** the program into threads. It is not easy.",
            "يجب **تقسيم** البرنامج إلى خيوط. وهذا ليس سهلًا."),
          T("Les fils doivent parfois s'**attendre** (synchronisation).",
            "Threads must sometimes **wait** for each other (synchronization).",
            "على الخيوط أحيانًا أن **ينتظر** بعضها بعضًا (التزامن)."),
          T("Une partie du programme ne se coupe pas : elle limite le gain.",
            "One part of the program cannot be cut: it limits the gain.",
            "جزء من البرنامج لا يُقسَّم: وهو يحدّ من الربح.")],
         pic=chain([T("couper", "cut", "التقسيم"),
                    T("attendre", "wait", "الانتظار"),
                    T("partie seule", "alone part", "الجزء الوحيد")],
                   colors=["soleil", "rose", "corail"])),

    # ---------------- Amdahl ----------------
    text(T("La loi d'Amdahl", "Amdahl's law", "قانون أمدال"),
         [T("p = la part du programme qu'on peut couper. n = nombre de cœurs.",
            "p = the part of the program we can cut. n = number of cores.",
            "p = الجزء الذي يمكن تقسيمه. n = عدد الأنوية."),
          T("Accélération maximale : `A = 1 / ((1 - p) + p / n)`.",
            "Maximum speedup: `A = 1 / ((1 - p) + p / n)`.",
            "أقصى تسريع: `A = 1 / ((1 - p) + p / n)`.")],
         pic=curve([("ideal: A = n", [(1, 1), (2, 2), (4, 4), (8, 8)], "gris"),
                    ("p = 0.9", [(1, 1), (2, 1.82), (4, 3.08), (8, 4.71), (16, 6.4)], "prune"),
                    ("p = 0.5", [(1, 1), (2, 1.33), (4, 1.6), (8, 1.78), (16, 1.88)], "corail")],
                   T("cœurs n", "cores n", "الأنوية n"), T("accélération A", "speedup A", "التسريع A"),
                   16, 8, xticks=(1, 2, 4, 8, 16), yticks=(2, 4, 6, 8), height=22)),
    run(T("Calcul : Amdahl pas à pas", "Calculation: Amdahl step by step", "حساب: قانون أمدال خطوة بخطوة"),
        "; p = 0.9 (90% can be cut)\n; n = 4 cores\nseq = 1 - p\npar = p / n\nT = seq + par\nA = 1 / T\n; infinite cores: par = 0\nA = 1 / 0.1",
        [(1, {"p": "0.9"}, None,
          T("90 % du programme se coupe : p = 0,9.",
            "90% of the program can be cut: p = 0.9.",
            "90% من البرنامج يُقسَّم: p = 0.9.")),
         (2, {"n": "4"}, None,
          T("On a 4 cœurs : n = 4.", "We have 4 cores: n = 4.", "لدينا أربع أنوية: n = 4.")),
         (3, {"seq": "0.1"}, None,
          T("Part qui reste seule : 1 - 0,9 = 0,1.",
            "Part that stays alone: 1 - 0.9 = 0.1.",
            "الجزء الذي يبقى وحده: 1 - 0.9 = 0.1.")),
         (4, {"par": "0.225"}, None,
          T("Part coupée, sur 4 cœurs : 0,9 / 4 = 0,225.",
            "Cut part, on 4 cores: 0.9 / 4 = 0.225.",
            "الجزء المقسَّم على 4 أنوية: 0.9 / 4 = 0.225.")),
         (5, {"T": "0.325"}, None,
          T("Nouveau temps : 0,1 + 0,225 = 0,325.",
            "New time: 0.1 + 0.225 = 0.325.",
            "الزمن الجديد: 0.1 + 0.225 = 0.325.")),
         (6, {"A": "3.08"}, None,
          T("A = 1 / 0,325 ≈ 3,1. Pas 4 !",
            "A = 1 / 0.325 ≈ 3.1. Not 4!",
            "A = 1 / 0.325 ≈ 3.1. وليس 4!")),
         (7, {"n": "inf", "par": "0"}, None,
          T("Avec une infinité de cœurs, la part coupée devient 0.",
            "With infinite cores, the cut part becomes 0.",
            "بعدد لا نهائي من الأنوية، يصير الجزء المقسَّم 0.")),
         (8, {"T": "0.1", "A": "10"}, None,
          T("A = 1 / 0,1 = 10 : jamais plus de 10 fois plus vite.",
            "A = 1 / 0.1 = 10: never more than 10 times faster.",
            "A = 1 / 0.1 = 10: أبدًا لا أكثر من 10 مرات."))],
        badge=CALC),
    quiz(T("Quiz : Amdahl", "Quiz: Amdahl", "سؤال: قانون أمدال"),
         [T("La moitié du programme se coupe (p = 0,5).",
            "Half of the program can be cut (p = 0.5).",
            "نصف البرنامج يُقسَّم (p = 0.5)."),
          T("Accélération maximale avec une infinité de cœurs ?",
            "Maximum speedup with infinite cores?",
            "ما أقصى تسريع بعدد لا نهائي من الأنوية؟")],
         T("A = 1 / 0,5 = **2**. La partie seule fixe la limite.",
           "A = 1 / 0.5 = **2**. The alone part sets the limit.",
           "A = 1 / 0.5 = **2**. الجزء الوحيد يحدد الحد.")),

    # ---------------- Cohérence ----------------
    text(T("La cohérence des caches", "Cache coherence", "ترابط الذواكر المخبئية"),
         [T("Chaque cœur a son cache. Deux cœurs peuvent copier la même variable.",
            "Each core has its cache. Two cores can copy the same variable.",
            "لكل نواة ذاكرتها المخبئية. قد تنسخ نواتان المتغير نفسه."),
          T("Si un cœur change sa copie, le protocole **MESI** corrige l'autre.",
            "If one core changes its copy, the **MESI** protocol fixes the other.",
            "إذا غيّرت نواة نسختها، يصحح بروتوكول **\\LR{MESI}** الأخرى.")],
         pic=chain([T("cœur 0 écrit x = 7", "core 0 writes x = 7", "النواة 0 تكتب 7 في x"),
                    T("MESI prévient", "MESI warns", "\\LR{MESI} ينبّه"),
                    T("copie du cœur 1 invalide", "core 1 copy invalid", "نسخة النواة 1 باطلة")],
                   colors=["prune", "soleil", "corail"])),
    run(T("Simulation : deux cœurs, une variable", "Simulation: two cores, one variable", "محاكاة: نواتان ومتغير واحد"),
        "; x = 5 in RAM\ncore0: read x\ncore1: read x\ncore0: write x = 7\ncore1: read x",
        [(1, {"RAM x": "5"}, None,
          T("Au début, x vaut 5 dans la mémoire centrale.",
            "At the start, x is 5 in main memory.",
            "في البداية x = 5 في الذاكرة المركزية.")),
         (2, {"cache0 x": "5"}, None,
          T("Le cœur 0 lit x : une copie va dans son cache.",
            "Core 0 reads x: a copy goes into its cache.",
            "النواة 0 تقرأ x: تذهب نسخة إلى ذاكرتها المخبئية.")),
         (3, {"cache1 x": "5"}, None,
          T("Le cœur 1 lit x : lui aussi a une copie.",
            "Core 1 reads x: it also has a copy.",
            "النواة 1 تقرأ x: لها نسخة أيضًا.")),
         (4, {"cache0 x": "7", "cache1 x": "invalid"}, None,
          T("Le cœur 0 écrit 7. MESI rend la copie du cœur 1 invalide.",
            "Core 0 writes 7. MESI makes core 1's copy invalid.",
            "النواة 0 تكتب 7. يجعل \\LR{MESI} نسخة النواة 1 غير صالحة.")),
         (5, {"cache1 x": "7", "RAM x": "7"}, None,
          T("Le cœur 1 relit x : il reçoit bien la nouvelle valeur 7.",
            "Core 1 reads x again: it gets the new value 7.",
            "النواة 1 تقرأ x من جديد: تأخذ القيمة الجديدة 7."))],
        badge=CALC),

    # ---------------- Cache ----------------
    text(T("Qu'est-ce qu'une mémoire cache ?", "What is a cache memory?", "ما هي الذاكرة المخبئية؟"),
         [T("La mémoire centrale (RAM) est grande mais lente.",
            "Main memory (RAM) is big but slow.",
            "الذاكرة المركزية (\\LR{RAM}) كبيرة لكنها بطيئة."),
          T("Le **cache** est une petite mémoire très rapide, près du processeur.",
            "The **cache** is a small, very fast memory, near the processor.",
            "**الذاكرة المخبئية** صغيرة وسريعة جدًا، قريبة من المعالج."),
          T("Image : ton bureau (cache) et la grande bibliothèque (RAM).",
            "Picture: your desk (cache) and the big library (RAM).",
            "تشبيه: مكتبك (المخبئية) والمكتبة الكبيرة (\\LR{RAM}).")],
         pic=chain([T("processeur", "processor", "المعالج"),
                    T("cache : rapide", "cache: fast", "المخبئية: سريعة"),
                    T("RAM : lente", "RAM: slow", "\\LR{RAM}: بطيئة")],
                   colors=["prune", "menthe", "corail"])),
    text(T("Le principe de localité", "The locality principle", "مبدأ المحلية"),
         [T("**Localité temporelle** : une donnée utilisée revient bientôt.",
            "**Temporal locality**: a data used comes back soon.",
            "**المحلية الزمنية**: المعطى المستعمل يعود قريبًا."),
          T("**Localité spatiale** : après une case, on lit sa voisine.",
            "**Spatial locality**: after one cell, we read its neighbour.",
            "**المحلية المكانية**: بعد خانة نقرأ جارتها.")],
         pic=train(["10", "20", "30", "40", "50", "60"], name="t")),
    text(T("Les lignes de cache", "Cache lines", "أسطر الذاكرة المخبئية"),
         [T("Le cache ne copie pas un seul octet : il copie une **ligne**.",
            "The cache does not copy one byte: it copies a **line**.",
            "لا تنسخ المخبئية بايتًا واحدًا: بل تنسخ **سطرًا**."),
          T("Une ligne = 64 octets voisins = 16 entiers `int` de 4 octets.",
            "One line = 64 neighbour bytes = 16 `int` numbers of 4 bytes.",
            "السطر = 64 بايتًا متجاورة = 16 عددًا `int` بأربعة بايتات.")],
         pic=line64),
    text(T("Succès et défaut", "Hit and miss", "النجاح والإخفاق"),
         [T("**Succès** (hit) : la donnée est dans le cache. C'est rapide.",
            "**Hit**: the data is in the cache. It is fast.",
            "**النجاح** (\\LR{hit}): المعطى في المخبئية. هذا سريع."),
          T("**Défaut** (miss) : la donnée n'y est pas.",
            "**Miss**: the data is not there.",
            "**الإخفاق** (\\LR{miss}): المعطى ليس فيها."),
          T("Après un défaut, on va chercher toute la ligne en RAM.",
            "After a miss, we fetch the whole line from RAM.",
            "بعد الإخفاق نجلب السطر كله من \\LR{RAM}.")],
         pic=chain([T("lire x", "read x", "اقرأ x"),
                    T("dans le cache ?", "in the cache?", "في المخبئية؟"),
                    T("oui : succès", "yes: hit", "نعم: نجاح"),
                    T("non : défaut", "no: miss", "لا: إخفاق")],
                   colors=["prune", "soleil", "menthe", "corail"])),
    text(T("Le temps moyen d'accès", "The average access time", "متوسط زمن الوصول"),
         [T("Chaque accès paie le cache. Un défaut paie en plus la mémoire.",
            "Each access pays the cache. A miss also pays the memory.",
            "كل وصول يدفع زمن المخبئية، والإخفاق يدفع زيادة زمن الذاكرة."),
          T("`T = T_cache + taux_defaut * T_memoire`",
            "`T = T_cache + miss_rate * T_memory`",
            "`T = T_cache + miss_rate * T_memory`")],
         pic=bars([(T("cache seul", "cache only", "المخبئية وحدها"), 1, "1 ns"),
                   (T("avec cache (5 % de défauts)", "with cache (5% misses)", "مع المخبئية (5% إخفاق)"), 4, "4 ns"),
                   (T("sans cache", "without cache", "بدون مخبئية"), 60, "60 ns")],
                  height=18, unit=T("temps moyen d'un accès", "average time of one access", "متوسط زمن الوصول"))),
    run(T("Calcul : le temps moyen", "Calculation: the average time", "حساب: متوسط الزمن"),
        "; cache: 1 ns, memory: 60 ns\n; miss rate: 5% = 0.05\nextra = 0.05 * 60\nT = 1 + extra\n; without cache: 60 ns\ngain = 60 / 4",
        [(1, {"T_cache": "1 ns", "T_mem": "60 ns"}, None,
          T("Le cache répond en 1 ns. La mémoire en 60 ns.",
            "The cache answers in 1 ns. Memory in 60 ns.",
            "تجيب المخبئية في \\LR{1 ns} والذاكرة في \\LR{60 ns}.")),
         (2, {"miss": "0.05"}, None,
          T("5 accès sur 100 sont des défauts : 0,05.",
            "5 accesses out of 100 are misses: 0.05.",
            "5 وصولات من 100 إخفاق: 0.05.")),
         (3, {"extra": "3 ns"}, None,
          T("Coût moyen des défauts : 0,05 × 60 = 3 ns.",
            "Average cost of misses: 0.05 × 60 = 3 ns.",
            "متوسط كلفة الإخفاقات: 0.05 × 60 = \\LR{3 ns}.")),
         (4, {"T": "4 ns"}, None,
          T("On ajoute le temps du cache : 1 + 3 = 4 ns.",
            "We add the cache time: 1 + 3 = 4 ns.",
            "نضيف زمن المخبئية: 1 + 3 = \\LR{4 ns}.")),
         (6, {"gain": "x15"}, None,
          T("Sans cache : 60 ns. 60 / 4 = 15 fois plus rapide !",
            "Without cache: 60 ns. 60 / 4 = 15 times faster!",
            "بدون مخبئية: \\LR{60 ns}. 60 / 4 = أسرع 15 مرة!"))],
        badge=CALC),
    quiz(T("Quiz : temps moyen", "Quiz: average time", "سؤال: متوسط الزمن"),
         [T("Cache : 1 ns. Mémoire : 50 ns. Taux de défaut : 10 %.",
            "Cache: 1 ns. Memory: 50 ns. Miss rate: 10%.",
            "المخبئية: \\LR{1 ns}. الذاكرة: \\LR{50 ns}. نسبة الإخفاق: 10%."),
          T("Quel est le temps moyen d'accès ?",
            "What is the average access time?",
            "ما متوسط زمن الوصول؟")],
         T("T = 1 + 0,1 × 50 = 1 + 5 = **6 ns**.",
           "T = 1 + 0.1 × 50 = 1 + 5 = **6 ns**.",
           "T = 1 + 0.1 × 50 = 1 + 5 = **\\LR{6 ns}**.")),
    text(T("La hiérarchie de notre processeur", "The hierarchy of our processor", "هرمية معالجنا"),
         [T("Processeur de test : Intel Core i7-8665U (commande `lscpu`).",
            "Test processor: Intel Core i7-8665U (command `lscpu`).",
            "معالج الاختبار: \\LR{Intel Core i7-8665U} (الأمر `lscpu`)."),
          T("En haut : petit et rapide. En bas : grand et lent.",
            "At the top: small and fast. At the bottom: big and slow.",
            "في الأعلى: صغير وسريع. في الأسفل: كبير وبطيء.")],
         pic=pyramid),
    text(T("Combien de cycles pour lire une donnée ?", "How many cycles to read a data?", "كم دورة لقراءة معطى؟"),
         [T("Chaque niveau plus bas est environ 3 à 5 fois plus lent.",
            "Each lower level is about 3 to 5 times slower.",
            "كل مستوى أدنى أبطأ بنحو 3 إلى 5 مرات."),
          T("La RAM : 200 cycles. 200 fois plus lent qu'un registre !",
            "RAM: 200 cycles. 200 times slower than a register!",
            "\\LR{RAM}: 200 دورة. أبطأ 200 مرة من السجل!")],
         pic=bars([(T("registre", "register", "سجل"), 1, "1"), ("L1", 4, "4"), ("L2", 12, "12"),
                   ("L3", 40, "40"), ("DRAM", 200, "200")], log=True, height=18,
                  unit=T("cycles (i7-8665U)", "cycles (i7-8665U)", "دورات (i7-8665U)"))),

    # ---------------- Correspondance ----------------
    text(T("Où ranger une ligne ?", "Where to put a line?", "أين نضع السطر؟"),
         [T("**Directe** : chaque ligne a **une seule** place possible.",
            "**Direct**: each line has **only one** possible place.",
            "**مباشرة**: لكل سطر مكان **واحد فقط**."),
          T("**Totalement associative** : une ligne va **n'importe où**.",
            "**Fully associative**: a line can go **anywhere**.",
            "**تجميعية كليًا**: يذهب السطر إلى **أي مكان**."),
          T("**Par ensembles** : une ligne choisit parmi k places (le plus utilisé).",
            "**Set-associative**: a line picks one of k places (most used).",
            "**تجميعية بالمجموعات**: يختار السطر من بين k أماكن (الأكثر استعمالًا).")]),
    text(T("La correspondance directe en image", "Direct mapping in a picture", "التوافق المباشر بالصورة"),
         [T("Le bloc n va toujours à la ligne n mod 4 (le reste de n / 4).",
            "Block n always goes to line n mod 4 (the remainder of n / 4).",
            "الكتلة n تذهب دائمًا إلى السطر n mod 4 (باقي قسمة n على 4)."),
          T("B0 et B4 veulent la même ligne : c'est un **conflit**.",
            "B0 and B4 want the same line: this is a **conflict**.",
            "\\LR{B0} و\\LR{B4} يريدان السطر نفسه: هذا **تعارض**.")],
         pic=direct_map),
    run(T("Simulation : un petit cache direct", "Simulation: a small direct cache", "محاكاة: مخبئية مباشرة صغيرة"),
        "; 4 lines, place = block mod 4\nread block 0\nread block 1\nread block 0\nread block 4\nread block 0\nread block 1",
        [(1, {"line0": "-", "line1": "-", "line2": "-", "line3": "-", "hits": "0", "misses": "0"}, None,
          T("4 places vides. Le bloc n va à la place n mod 4.",
            "4 empty places. Block n goes to place n mod 4.",
            "أربعة أماكن فارغة. الكتلة n تذهب إلى المكان n mod 4.")),
         (2, {"line0": "B0", "misses": "1"}, None,
          T("0 mod 4 = 0. La place 0 est vide : défaut.",
            "0 mod 4 = 0. Place 0 is empty: miss.",
            "0 mod 4 = 0. المكان 0 فارغ: إخفاق.")),
         (3, {"line1": "B1", "misses": "2"}, None,
          T("1 mod 4 = 1. Place 1 vide : défaut.",
            "1 mod 4 = 1. Place 1 is empty: miss.",
            "1 mod 4 = 1. المكان 1 فارغ: إخفاق.")),
         (4, {"hits": "1"}, None,
          T("Le bloc 0 est déjà à la place 0 : succès !",
            "Block 0 is already in place 0: hit!",
            "الكتلة 0 موجودة في المكان 0: نجاح!")),
         (5, {"line0": "B4", "misses": "3"}, None,
          T("4 mod 4 = 0 : le bloc 4 chasse le bloc 0.",
            "4 mod 4 = 0: block 4 pushes out block 0.",
            "4 mod 4 = 0: الكتلة 4 تطرد الكتلة 0.")),
         (6, {"line0": "B0", "misses": "4"}, None,
          T("Le bloc 0 revient : défaut. C'est un **conflit**.",
            "Block 0 comes back: miss. This is a **conflict**.",
            "الكتلة 0 تعود: إخفاق. هذا **تعارض**.")),
         (7, {"hits": "2"}, None,
          T("Le bloc 1 est toujours là : succès. Bilan : 2 sur 6.",
            "Block 1 is still there: hit. Result: 2 out of 6.",
            "الكتلة 1 ما زالت هنا: نجاح. النتيجة: 2 من 6."))],
        intro=T("Un **bloc** = un morceau de mémoire de la taille d'une ligne.",
                "A **block** = a piece of memory the size of one line.",
                "**الكتلة** = قطعة من الذاكرة بحجم سطر واحد."),
        badge=CALC),
    text(T("Découper l'adresse", "Splitting the address", "تقسيم العنوان"),
         [T("Le **déplacement** dit quel octet dans la ligne.",
            "The **offset** says which byte in the line.",
            "**الإزاحة** تقول أي بايت داخل السطر."),
          T("L'**index** dit quel ensemble. L'**étiquette** dit quel bloc.",
            "The **index** says which set. The **tag** says which block.",
            "**الفهرس** يقول أي مجموعة. **الوسم** يقول أي كتلة.")],
         pic=address),
    run(T("Calcul : le cache L1d du i7", "Calculation: the L1d cache of the i7", "حساب: المخبئية \\LR{L1d} في \\LR{i7}"),
        "; L1d: 32 KiB, 8 ways\nsize = 32 * 1024\nlines = 32768 / 64\nsets = 512 / 8\noffset = log2(64)\nindex = log2(64)\ntag = 32 - 6 - 6",
        [(2, {}, None,
          T("32 Kio = 32 × 1024 = 32 768 octets.",
            "32 KiB = 32 × 1024 = 32768 bytes.",
            "\\LR{32 KiB} = 32 × 1024 = 32768 بايتًا.")),
         (3, {"lines": "512"}, None,
          T("Lignes de 64 octets : 32 768 / 64 = 512 lignes.",
            "Lines of 64 bytes: 32768 / 64 = 512 lines.",
            "أسطر من 64 بايتًا: 32768 / 64 = 512 سطرًا.")),
         (4, {"sets": "64"}, None,
          T("8 places par ensemble : 512 / 8 = 64 ensembles.",
            "8 places per set: 512 / 8 = 64 sets.",
            "8 أماكن في كل مجموعة: 512 / 8 = 64 مجموعة.")),
         (5, {"offset": "6 bits"}, None,
          T("64 octets par ligne : `2^6 = 64`, donc 6 bits.",
            "64 bytes per line: `2^6 = 64`, so 6 bits.",
            "64 بايتًا في السطر: `2^6 = 64`، إذن 6 بتات.")),
         (6, {"index": "6 bits"}, None,
          T("64 ensembles : encore 6 bits.",
            "64 sets: 6 bits again.",
            "64 مجموعة: 6 بتات أيضًا.")),
         (7, {"tag": "20 bits"}, None,
          T("Adresse de 32 bits : le reste, 32 - 12 = 20 bits.",
            "32-bit address: the rest, 32 - 12 = 20 bits.",
            "عنوان من 32 بتًا: الباقي 32 - 12 = 20 بتًا."))],
        badge=CALC),

    # ---------------- Remplacement et écriture ----------------
    text(T("Le remplacement LRU", "LRU replacement", "الاستبدال \\LR{LRU}"),
         [T("L'ensemble est plein et une nouvelle ligne arrive.",
            "The set is full and a new line arrives.",
            "المجموعة ممتلئة ووصل سطر جديد."),
          T("Qui sort ? La ligne utilisée **il y a le plus longtemps**.",
            "Who leaves? The line used **the longest time ago**.",
            "من يخرج؟ السطر المستعمل **منذ أطول مدة**."),
          T("C'est la règle **LRU** (Least Recently Used).",
            "This is the **LRU** rule (Least Recently Used).",
            "هذه قاعدة **\\LR{LRU}** (\\LR{Least Recently Used}).")],
         pic=chain([T("ensemble plein", "set is full", "مجموعة ممتلئة"),
                    T("qui est le plus ancien ?", "who is the oldest?", "من الأقدم؟"),
                    T("il sort", "it leaves", "يخرج"),
                    T("la nouvelle ligne entre", "the new line enters", "يدخل السطر الجديد")])),
    run(T("Simulation : LRU avec 2 places", "Simulation: LRU with 2 places", "محاكاة: \\LR{LRU} بمكانين"),
        "; one set with 2 places\nread A\nread B\nread A\nread C\nread B",
        [(1, {"place 0": "-", "place 1": "-", "oldest": "-", "hits": "0"}, None,
          T("Un ensemble, 2 places vides.",
            "One set, 2 empty places.",
            "مجموعة واحدة فيها مكانان فارغان.")),
         (2, {"place 0": "A", "oldest": "A"}, None,
          T("A arrive : défaut. A va dans la place 0.",
            "A arrives: miss. A goes to place 0.",
            "يصل A: إخفاق. يذهب A إلى المكان 0.")),
         (3, {"place 1": "B", "oldest": "A"}, None,
          T("B : défaut. Place 1. A est maintenant le plus ancien.",
            "B: miss. Place 1. A is now the oldest.",
            "B: إخفاق. المكان 1. صار A الأقدم.")),
         (4, {"hits": "1", "oldest": "B"}, None,
          T("A est là : succès ! A devient récent, B le plus ancien.",
            "A is there: hit! A becomes recent, B the oldest.",
            "A موجود: نجاح! صار A حديثًا وB الأقدم.")),
         (5, {"place 1": "C", "oldest": "A"}, None,
          T("C : défaut, plus de place. B sort (le plus ancien).",
            "C: miss, no room. B leaves (the oldest).",
            "C: إخفاق ولا مكان. يخرج B (الأقدم).")),
         (6, {"place 0": "B", "oldest": "C"}, None,
          T("B revient : défaut. A sort. Bilan : 1 succès sur 5.",
            "B comes back: miss. A leaves. Result: 1 hit out of 5.",
            "يعود B: إخفاق. يخرج A. النتيجة: نجاح واحد من 5."))],
        badge=CALC),
    text(T("Écrire dans le cache", "Writing into the cache", "الكتابة في المخبئية"),
         [T("**Écriture immédiate** (write-through) : cache **et** RAM à chaque fois.",
            "**Write-through**: cache **and** RAM every time.",
            "**الكتابة الفورية**: في المخبئية **و**\\LR{RAM} كل مرة."),
          T("**Écriture différée** (write-back) : le cache, puis la RAM à la sortie.",
            "**Write-back**: the cache, then RAM when the line leaves.",
            "**الكتابة المؤجلة**: في المخبئية، ثم \\LR{RAM} عند خروج السطر.")],
         pic=bars([("write-through", 3, "3"), ("write-back", 1, "1")], height=18,
                  unit=T("écritures en RAM pour 3 écritures de x", "RAM writes for 3 writes of x",
                         "كتابات \\LR{RAM} لثلاث كتابات في x"))),
    run(T("Simulation : compter les écritures en RAM", "Simulation: counting RAM writes", "محاكاة: نعدّ الكتابات في \\LR{RAM}"),
        "; x is in the cache\nwrite x = 1\nwrite x = 2\nwrite x = 3\n; the line leaves the cache",
        [(1, {"cache x": "0", "WT writes": "0", "WB writes": "0"}, None,
          T("WT = écriture immédiate. WB = écriture différée.",
            "WT = write-through. WB = write-back.",
            "\\LR{WT} = الكتابة الفورية. \\LR{WB} = الكتابة المؤجلة.")),
         (2, {"cache x": "1", "WT writes": "1"}, None,
          T("x = 1. WT écrit aussi en RAM. WB : rien.",
            "x = 1. WT also writes to RAM. WB: nothing.",
            "x = 1. \\LR{WT} تكتب في \\LR{RAM} أيضًا. \\LR{WB}: لا شيء.")),
         (3, {"cache x": "2", "WT writes": "2"}, None,
          T("x = 2. WT : 2 écritures en RAM.",
            "x = 2. WT: 2 writes to RAM.",
            "x = 2. \\LR{WT}: كتابتان في \\LR{RAM}.")),
         (4, {"cache x": "3", "WT writes": "3"}, None,
          T("x = 3. WT : 3 écritures en RAM.",
            "x = 3. WT: 3 writes to RAM.",
            "x = 3. \\LR{WT}: 3 كتابات في \\LR{RAM}.")),
         (5, {"WB writes": "1"}, None,
          T("La ligne sort : WB écrit une seule fois la valeur 3.",
            "The line leaves: WB writes the value 3 only once.",
            "يخرج السطر: \\LR{WB} تكتب القيمة 3 مرة واحدة."))],
        badge=CALC),

    # ---------------- Mesure lignes / colonnes ----------------
    code(T("Mesure réelle : lignes ou colonnes ?", "Real test: rows or columns?", "قياس حقيقي: أسطر أم أعمدة؟"),
         [T("Matrice 4096 × 4096 : même somme, 2 ordres. Par colonnes : 18 fois plus lent !",
            "4096 × 4096 matrix: same sum, two orders. By columns: 18 times slower!",
            "مصفوفة 4096 × 4096: المجموع نفسه بترتيبين. بالأعمدة: أبطأ 18 مرة!")],
         "#define SIZE 4096\nstatic int matrix[SIZE][SIZE];\n// by rows\nfor (int r = 0; r < SIZE; r++)\n  for (int c = 0; c < SIZE; c++)\n    sum += matrix[r][c];\n// by columns\nfor (int c = 0; c < SIZE; c++)\n  for (int r = 0; r < SIZE; r++)\n    sum += matrix[r][c];",
         "by rows    : 0.009 s\nby columns : 0.156 s\nratio      : x18.2", badge="C"),
    text(T("La mesure en graphique", "The test as a chart", "القياس في رسم بياني"),
         [T("Même nombre d'additions. Par colonnes : 0,156 / 0,009 ≈ 18 fois plus lent.",
            "Same number of additions. By columns: 0.156 / 0.009 ≈ 18 times slower.",
            "عدد الجمع نفسه. بالأعمدة: أبطأ بنحو 18 مرة (0.156 / 0.009).")],
         pic=bars([(T("par lignes", "by rows", "بالأسطر"), 0.009, "0.009 s"),
                   (T("par colonnes", "by columns", "بالأعمدة"), 0.156, "0.156 s")],
                  height=18, unit=T("temps mesuré", "measured time", "الزمن المقيس"))),
    run(T("Pourquoi ? Simulation du cache", "Why? Cache simulation", "لماذا؟ محاكاة المخبئية"),
        "; 1 line = 64 B = 16 int\n; by rows:\nread m[0][0]\nread m[0][1]\nread m[0][15]\n; by columns:\nread m[0][0]\nread m[1][0]\nread m[2][0]",
        [(3, {"rows hit": "0", "rows miss": "1"}, None,
          T("m[0][0] : défaut. La ligne apporte 16 entiers voisins.",
            "m[0][0]: miss. The line brings 16 neighbour ints.",
            "m[0][0]: إخفاق. يجلب السطر 16 عددًا متجاورًا.")),
         (4, {"rows hit": "1"}, None,
          T("m[0][1] est déjà dans la ligne : succès.",
            "m[0][1] is already in the line: hit.",
            "m[0][1] موجود في السطر: نجاح.")),
         (5, {"rows hit": "15"}, None,
          T("Jusqu'à m[0][15] : 15 succès pour 1 défaut.",
            "Up to m[0][15]: 15 hits for 1 miss.",
            "حتى m[0][15]: 15 نجاحًا مقابل إخفاق واحد.")),
         (7, {"cols hit": "0", "cols miss": "1"}, None,
          T("Par colonnes, m[0][0] : défaut.",
            "By columns, m[0][0]: miss.",
            "بالأعمدة، m[0][0]: إخفاق.")),
         (8, {"cols miss": "2"}, None,
          T("m[1][0] est 16 Kio plus loin : autre ligne, défaut.",
            "m[1][0] is 16 KiB further: other line, miss.",
            "m[1][0] أبعد بـ \\LR{16 KiB}: سطر آخر، إخفاق.")),
         (9, {"cols miss": "3"}, None,
          T("Encore un défaut. Presque chaque accès rate le cache.",
            "One more miss. Almost every access misses the cache.",
            "إخفاق آخر. كل وصول تقريبًا يخطئ المخبئية."))],
        intro=T("En C, une ligne de la matrice est rangée d'un seul bloc.",
                "In C, one row of the matrix is stored in one piece.",
                "في \\LR{C} يُخزَّن سطر المصفوفة قطعة واحدة."),
        badge=CALC),
    text(T("À retenir", "Remember", "تذكّر"),
         [T("Trop chaud pour plus de GHz : on met plusieurs cœurs.",
            "Too hot for more GHz: we put many cores.",
            "الحرارة تمنع رفع التردد: فنضع عدة أنوية."),
          T("Amdahl : la partie non coupée limite l'accélération.",
            "Amdahl: the part not cut limits the speedup.",
            "أمدال: الجزء غير المقسَّم يحدّ من التسريع."),
          T("Cache : localité, lignes de 64 octets, succès et défauts.",
            "Cache: locality, 64-byte lines, hits and misses.",
            "المخبئية: المحلية، أسطر من 64 بايتًا، نجاح وإخفاق.")]),
]
SLIDES = fix_ar(SLIDES)
