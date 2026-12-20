"""Chapitre 2 : architecture interne des processeurs (niveau A0).
Noms des boîtes (registres) en anglais, comme le code : PC (= CO), IR (= RI),
MAR (= RA), MDR (= RD). Les valeurs d'indicateurs ont été vérifiées sur un
vrai processeur (add/sub 8 bits + pushf) ; les codes machine avec as/objdump."""
from gen import T, text, code, run, quiz, boxes, chain, decision, bars, curve, timeline, tx, md

NUM = 2
TITLE = T("Architecture interne des processeurs",
          "Internal architecture of processors",
          "البنية الداخلية للمعالجات")
SUB = T("Registres, UAL, unité de commande et cycle d'instruction",
        "Registers, ALU, control unit and instruction cycle",
        "السجلات، وحدة الحساب، وحدة التحكم ودورة التعليمة")


# ------------------------------------------------------------------
# Petits dessins propres à ce chapitre (fonctions de la langue L)
# ------------------------------------------------------------------
def _t(v, L):
    return "\\RTLt{" + md(tx(v, L), L) + "}"


def cpu_pic():
    """Les blocs du processeur et la mémoire (miroir en arabe)."""
    blocks = [(T("Unité de commande", "Control unit", "وحدة التحكم"), "rose", 22, -9),
              (T("UAL (calcul)", "ALU (computing)", "وحدة الحساب"), "menthe", 55, -9),
              (T("Registres", "Registers", "السجلات"), "prune", 88, -9),
              (T("Horloge", "Clock", "الساعة"), "soleil", 22, -21),
              (T("Indicateurs", "Flags", "الأعلام"), "corail", 55, -21),
              (T("PC / IR", "PC / IR", "\\LR{PC / IR}"), "prune", 88, -21)]

    def f(L):
        X = (lambda x: 148 - x) if L == "ar" else (lambda x: x)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        x1, x2 = sorted([X(2), X(108)])
        s.append(f"\\draw[prune, thick, rounded corners=6pt, fill=lavande!45] ({x1},2) rectangle ({x2},-27);")
        s.append(f"\\node[font=\\bfseries\\small, text=prune] at ({X(55)},-1.5) {{{_t(T('Processeur', 'Processor', 'المعالج'), L)}}};")
        for i, (lab, col, x, y) in enumerate(blocks):
            s.append(f"\\node[khatwa={col}, text width=26mm, minimum height=7mm] (b{i}) at ({X(x)},{y}) {{{_t(lab, L)}}};")
        s.append(f"\\node[khatwa=gris, text width=20mm, minimum height=16mm] (m) at ({X(132)},-13) {{{_t(T('Mémoire', 'Memory', 'الذاكرة'), L)}}};")
        s.append(f"\\draw[sahm, <->] ({X(108)},-13) -- node[above, font=\\scriptsize] {{{_t(T('bus', 'bus', 'النواقل'), L)}}} (m);")
        s.append("\\draw[sahm] (b0) -- (b1); \\draw[sahm, <->] (b1) -- (b2); \\draw[sahm] (b1) -- (b4);")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def cards(items, colors=("prune", "rose", "menthe")):
    """Cartes côte à côte, sans flèches (ordre inversé en arabe)."""
    def f(L):
        n = len(items)
        w = min(44, (138 - (n - 1) * 5) / n)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for p in range(n):
            i = p if L != "ar" else n - 1 - p
            x = p * (w + 5) + w / 2
            s.append(f"\\node[khatwa={colors[i % len(colors)]}, text width={w-4}mm] at ({x},0) {{{_t(items[i], L)}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def alu_pic():
    def f(L):
        name = _t(T("UAL", "ALU", "\\LR{ALU}"), L)
        op = _t(T("ordre : + - ET…", "order: + - AND…", "الأمر: + - \\LR{AND}"), L)
        fl = _t(T("indicateurs", "flags", "الأعلام"), L)
        return ("\\begin{center}\\LTRt{\\begin{tikzpicture}[x=0.6mm,y=0.6mm]"
                "\\draw[menthe, very thick, fill=brume] (0,0) -- (14,0) -- (20,-6) -- (26,0) -- (40,0) -- (31,-18) -- (9,-18) -- cycle;"
                f"\\node[font=\\bfseries] at (20,-12) {{{name}}};"
                "\\draw[sahm] (7,8) node[above, font=\\bfseries]{A} -- (7,0);"
                "\\draw[sahm] (33,8) node[above, font=\\bfseries]{B} -- (33,0);"
                "\\draw[sahm] (20,-18) -- (20,-25) node[below, font=\\bfseries]{R};"
                f"\\draw[sahm] (-16,-9) node[left, font=\\small]{{{op}}} -- (4,-9);"
                f"\\draw[sahm] (36,-9) -- (54,-9) node[right, font=\\small]{{{fl} Z, S, C}};"
                "\\end{tikzpicture}}\\end{center}")
    return f


def fa_pic():
    def f(L):
        name = tx(T("AC", "FA", "\\LR{FA}"), L)
        return ("\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"
                f"\\node[khatwa=menthe, text width=22mm, minimum height=10mm, font=\\bfseries\\large] (fa) at (0,0) {{{name}}};"
                "\\foreach \\x/\\n in {-8/a, 0/b, 8/cin} {\\draw[sahm] (\\x,10) node[above, font=\\ttfamily]{\\n} -- (\\x,5);}"
                "\\draw[sahm] (0,-5) -- (0,-9) node[below, font=\\ttfamily]{s};"
                "\\draw[sahm] (-13,0) -- (-30,0) node[left, font=\\ttfamily]{cout};"
                "\\end{tikzpicture}}\\end{center}")
    return f


def adder4_pic():
    def f(L):
        name = tx(T("AC", "FA", "FA"), L)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for k, x in zip((3, 2, 1, 0), (0, 28, 56, 84)):
            s.append(f"\\node[khatwa=menthe, text width=12mm, minimum height=9mm] (a{k}) at ({x},0) {{{name}\\textsubscript{{{k}}}}};")
            s.append(f"\\draw[sahm] ({x-3},9) node[above]{{$a_{k}$}} -- ({x-3},4.5);")
            s.append(f"\\draw[sahm] ({x+3},9) node[above]{{$b_{k}$}} -- ({x+3},4.5);")
            s.append(f"\\draw[sahm] ({x},-4.5) -- ({x},-9) node[below]{{$s_{k}$}};")
        s.append("\\draw[sahm] (a0) -- (a1); \\draw[sahm] (a1) -- (a2); \\draw[sahm] (a2) -- (a3);")
        s.append("\\draw[sahm] (102,0) node[right]{0} -- (a0);")
        s.append("\\draw[sahm] (a3) -- (-18,0) node[left, font=\\bfseries]{C};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def instr_pic():
    caps = [T("que faire ?", "what to do?", "ماذا نفعل؟"),
            T("où ranger ?", "where to put it?", "أين نضع؟"),
            T("avec quoi ?", "with what?", "بماذا؟")]

    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for i, (w, col) in enumerate(zip(("ADD", "AX", "BX"), ("blush", "lavande", "lavande"))):
            x = i * 36
            s.append(f"\\node[draw=prune, thick, fill={col}, minimum width=34mm, minimum height=10mm, font=\\ttfamily\\bfseries\\large] at ({x},0) {{{w}}};")
            s.append(f"\\node[font=\\small, text=gris] at ({x},-9) {{{_t(caps[i], L)}}};")
        s.append(f"\\node[font=\\small\\bfseries, text=rose] at (0,9) {{{_t(T('code opération', 'opcode', 'رمز العملية'), L)}}};")
        s.append(f"\\node[font=\\small\\bfseries, text=prune] at (54,9) {{{_t(T('opérandes', 'operands', 'المعاملات'), L)}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def L0(s):
    """Même texte latin (formule) dans les 3 langues, en bloc LTR en arabe."""
    return T(s, s, "\\LR{" + s + "}")


def truth_pic():
    """Table de vérité de l'additionneur complet, couchée (8 colonnes)."""
    rows = [("a", "00001111"), ("b", "00110011"), ("cin", "01010101"),
            ("s", "01101001"), ("cout", "00010111")]

    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for r, (name, bits) in enumerate(rows):
            y = -r * 5.6 - (1.5 if r >= 3 else 0)
            col = "lavande" if r < 3 else "menthe!25"
            s.append(f"\\node[font=\\ttfamily\\bfseries\\small, anchor=east] at (14,{y}) {{{name}}};")
            for c, b in enumerate(bits):
                s.append(f"\\node[draw=prune!40, fill={col}, minimum width=9mm, minimum height=5mm, font=\\ttfamily\\small] at ({20+c*10},{y}) {{{b}}};")
        s.append("\\draw[rose, thick] (10,-13.9) -- (96,-13.9);")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def pointer_pic():
    """BX contient une adresse : flèche vers la case mémoire."""
    def f(L):
        cells = [("0200h", "0011h"), ("0202h", "0022h"), ("0204h", "0033h")]
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
             "\\node[draw=rose, very thick, fill=rose!15, minimum width=16mm, minimum height=7mm, font=\\ttfamily] (bx) at (0,0) {0200h};",
             "\\node[font=\\ttfamily\\bfseries\\scriptsize, fill=rose!30, rounded corners=2pt] at (0,4.5) {BX};"]
        for i, (a, v) in enumerate(cells):
            x = 50 + i * 24
            fill = "soleil!35" if i == 0 else "white"
            s.append(f"\\node[draw=prune, thick, fill={fill}, minimum width=20mm, minimum height=7mm, font=\\ttfamily] (c{i}) at ({x},0) {{{v}}};")
            s.append(f"\\node[font=\\ttfamily\\scriptsize, text=gris] at ({x},-6.5) {{{a}}};")
        s.append(f"\\draw[sahm, rose, very thick] (bx.north) to[bend left=25] node[above, font=\\scriptsize] {{{_t(T('va voir', 'go and look', 'اذهب وانظر'), L)}}} (c0.north);")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def instr_imm_pic():
    """Immédiat : le nombre est dans l'instruction ; registre : il est dans BX."""
    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        for r, (ops, lab) in enumerate([(("MOV", "AX", "5"), T("immédiat", "immediate", "فوري")),
                                        (("MOV", "AX", "BX"), T("registre", "register", "سجل"))]):
            y = -r * 10
            for c, w in enumerate(ops):
                fill = "soleil!40" if c == 2 else ("blush" if c == 0 else "lavande")
                s.append(f"\\node[draw=prune, thick, fill={fill}, minimum width=16mm, minimum height=7mm, font=\\ttfamily\\bfseries] at ({c*17},{y}) {{{w}}};")
            s.append(f"\\node[font=\\small\\bfseries, text=prune, anchor=east] at (-10,{y}) {{{_t(lab, L)}}};")
        s.append("\\node[draw=rose, very thick, fill=rose!15, minimum width=16mm, minimum height=7mm, font=\\ttfamily] (bx) at (92,-10) {0005h};")
        s.append("\\node[font=\\ttfamily\\bfseries\\scriptsize, fill=rose!30, rounded corners=2pt] at (92,-5.5) {BX};")
        s.append("\\draw[sahm, rose] (83,-10) -- (43,-10);")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def clock_pic():
    pts = []
    for k in range(4):
        pts += [(2 * k, 0), (2 * k, 1), (2 * k + 1, 1), (2 * k + 1, 0)]
    pts.append((8, 0))
    return curve([(T("horloge", "clock", "الساعة"), pts, "rose")],
                 T("temps", "time", "الزمن"), T("signal", "signal", "الإشارة"),
                 8.5, 1.3, xticks=(0, 2, 4, 6, 8), yticks=(0, 1), height=16, marks=False,
                 notes=[(1, 1.15, T("1 cycle", "1 cycle", "دورة"))])


FETCH = T("1. Recherche", "1. Fetch", "1. الجلب")
DECODE = T("2. Décodage", "2. Decode", "2. فك الترميز")
EXEC = T("3. Exécution", "3. Execute", "3. التنفيذ")
WRITE = T("4. Écriture", "4. Write", "4. الكتابة")

SLIDES = [
    # ---------------- Introduction ----------------
    text(T("Dans le processeur", "Inside the processor", "داخل المعالج"),
         [T("Le processeur exécute les programmes.",
            "The processor runs the programs.",
            "المعالج ينفّذ البرامج."),
          T("Dedans, il y a plusieurs petites parties.",
            "Inside, there are several small parts.",
            "في داخله أجزاء صغيرة كثيرة."),
          T("Chaque partie a un seul travail.",
            "Each part has one job.",
            "لكل جزء عمل واحد.")],
         pic=cpu_pic()),
    text(T("Qui fait quoi ?", "Who does what?", "من يفعل ماذا؟"),
         [T("L'**unité de commande** est le chef : elle donne les ordres.",
            "The **control unit** is the boss: it gives the orders.",
            "**وحدة التحكم** هي الرئيس: تعطي الأوامر."),
          T("L'**UAL** est la calculatrice : elle fait les calculs.",
            "The **ALU** is the calculator: it does the computing.",
            "**وحدة الحساب والمنطق** هي الآلة الحاسبة: تقوم بالحسابات."),
          T("Les **registres** sont des petites boîtes pour les nombres.",
            "The **registers** are small boxes for numbers.",
            "**السجلات** علب صغيرة للأعداد.")],
         pic=cards([T("Chef = UC", "Boss = CU", "الرئيس = وحدة التحكم"),
                    T("Calcul = UAL", "Computing = ALU", "الحساب = \\LR{ALU}"),
                    T("Boîtes = registres", "Boxes = registers", "العلب = السجلات")])),
    text(T("L'horloge et les bus internes", "The clock and internal buses", "الساعة والنواقل الداخلية"),
         [T("L'**horloge** donne le rythme, comme un tambour.",
            "The **clock** gives the rhythm, like a drum.",
            "**الساعة** تعطي الإيقاع، مثل الطبل."),
          T("Les **bus internes** sont des fils entre les parties.",
            "The **internal buses** are wires between the parts.",
            "**النواقل الداخلية** أسلاك بين الأجزاء."),
          ],
         pic=clock_pic()),

    # ---------------- Registres ----------------
    text(T("Qu'est-ce qu'un registre ?", "What is a register?", "ما هو السجل؟"),
         [T("Un **registre** est une petite boîte dans le processeur.",
            "A **register** is a small box inside the processor.",
            "**السجل** علبة صغيرة داخل المعالج."),
          T("Il garde un seul nombre (8, 16, 32 ou 64 bits).",
            "It keeps one number (8, 16, 32 or 64 bits).",
            "يحفظ عددًا واحدًا (8 أو 16 أو 32 أو 64 بتًا)."),
          T("C'est la mémoire la plus rapide de l'ordinateur.",
            "It is the fastest memory in the computer.",
            "إنه أسرع ذاكرة في الحاسوب.")],
         pic=boxes({"AX": "0005h", "BX": "0003h", "CX": "0000h"})),
    text(T("Pourquoi des registres ?", "Why registers?", "لماذا السجلات؟"),
         [T("Lire un registre : moins d'un cycle.",
            "Reading a register: less than one cycle.",
            "قراءة سجل: أقل من دورة واحدة."),
          T("Lire la mémoire : des dizaines de cycles.",
            "Reading memory: tens of cycles.",
            "قراءة الذاكرة: عشرات الدورات."),
          ],
         pic=bars([(T("registre", "register", "سجل"), 1, "1"),
                   (T("mémoire cache", "cache memory", "الذاكرة المخبئية"), 4, "4"),
                   (T("mémoire centrale", "main memory", "الذاكرة الرئيسية"), 100, "100")],
                  log=True, height=13,
                  caption=T("temps de lecture, en cycles", "reading time, in cycles", "زمن القراءة بالدورات"))),
    text(T("Trois familles de registres", "Three families of registers", "ثلاث عائلات من السجلات"),
         [T("**Données** : ils gardent les nombres des calculs.",
            "**Data**: they keep the numbers of the calculations.",
            "**المعطيات**: تحفظ أعداد الحسابات."),
          T("**Adresses** : ils gardent un numéro de case mémoire.",
            "**Address**: they keep the number of a memory cell.",
            "**العناوين**: تحفظ رقم خانة في الذاكرة."),
          T("**Contrôle** : ils aident à suivre le programme.",
            "**Control**: they help to follow the program.",
            "**التحكم**: تساعد على تتبّع البرنامج.")],
         pic=cards([T("données : AX, BX", "data: AX, BX", "معطيات: \\LR{AX, BX}"),
                    T("adresses : SI, SP", "address: SI, SP", "عناوين: \\LR{SI, SP}"),
                    T("contrôle : PC, IR", "control: PC, IR", "تحكم: \\LR{PC, IR}")])),
    text(T("Le compteur ordinal (PC)", "The program counter (PC)", "عداد البرنامج (\\LR{PC})"),
         [T("Le **CO** (en anglais **PC**) garde l'adresse de la prochaine instruction.",
            "The **PC** keeps the address of the next instruction.",
            "**عداد البرنامج** (\\LR{CO} أو \\LR{PC}) يحفظ عنوان التعليمة التالية."),
          T("C'est comme un doigt sur une ligne de recette.",
            "It is like a finger on a line of a recipe.",
            "إنه مثل إصبع على سطر في وصفة طبخ."),
          T("Après chaque instruction, le doigt avance.",
            "After each instruction, the finger moves on.",
            "بعد كل تعليمة، يتقدّم الإصبع.")],
         pic=boxes({"PC": "0100h"})),
    text(T("Le registre d'instruction (IR)", "The instruction register (IR)", "سجل التعليمة (\\LR{IR})"),
         [T("Le **RI** (en anglais **IR**) garde l'instruction en cours.",
            "The **IR** keeps the current instruction.",
            "**سجل التعليمة** (\\LR{RI} أو \\LR{IR}) يحفظ التعليمة الحالية."),
          T("L'unité de commande la lit pour savoir quoi faire.",
            "The control unit reads it to know what to do.",
            "تقرؤها وحدة التحكم لتعرف ماذا تفعل."),
          T("Elle est écrite en code machine : des octets.",
            "It is written in machine code: bytes.",
            "إنها مكتوبة بلغة الآلة: بايتات.")],
         pic=boxes({"IR": "03 06 02 02"})),
    text(T("Parler avec la mémoire : MAR et MDR", "Talking to memory: MAR and MDR", "الحديث مع الذاكرة: \\LR{MAR} و\\LR{MDR}"),
         [T("**MAR** (ou RA) : l'adresse envoyée à la mémoire.",
            "**MAR**: the address sent to memory.",
            "**\\LR{MAR}** (أو \\LR{RA}): العنوان المرسل إلى الذاكرة."),
          T("**MDR** (ou RD) : la donnée qui arrive ou qui part.",
            "**MDR**: the data that comes in or goes out.",
            "**\\LR{MDR}** (أو \\LR{RD}): المعطى الذي يصل أو يخرج."),
          T("Comme une lettre : MAR est l'adresse, MDR le contenu.",
            "Like a letter: MAR is the address, MDR the content.",
            "مثل رسالة: \\LR{MAR} هو العنوان و\\LR{MDR} هو المحتوى.")],
         pic=boxes({"MAR": "0202h", "MDR": "0022h"})),
    text(T("Les indicateurs (flags)", "The flags", "الأعلام (\\LR{flags})"),
         [T("Un **indicateur** est un seul bit : 0 ou 1.",
            "A **flag** is one single bit: 0 or 1.",
            "**العلم** بت واحد فقط: 0 أو 1."),
          T("C'est comme une petite lampe : éteinte ou allumée.",
            "It is like a small lamp: off or on.",
            "إنه مثل مصباح صغير: مطفأ أو مضاء."),
          T("Après chaque calcul, l'UAL allume ou éteint les lampes.",
            "After each calculation, the ALU turns the lamps on or off.",
            "بعد كل حساب، تضيء وحدة الحساب المصابيح أو تطفئها.")],
         pic=boxes({"ZF": "0", "SF": "0", "CF": "1", "OF": "0", "PF": "1"})),
    text(T("Que dit chaque indicateur ?", "What does each flag say?", "ماذا يقول كل علم؟"),
         [T("**Z** = 1 : résultat zéro. **S** = 1 : résultat négatif.",
            "**Z** = 1: result is zero. **S** = 1: result is negative.",
            "**\\LR{Z}** = 1: النتيجة صفر. **\\LR{S}** = 1: النتيجة سالبة."),
          T("**C** = 1 : trop grand pour la boîte (retenue).",
            "**C** = 1: too big for the box (carry).",
            "**\\LR{C}** = 1: النتيجة أكبر من العلبة (حمل)."),
          T("**O** = 1 : erreur de signe. **P** = 1 : nombre pair de bits 1.",
            "**O** = 1: sign error. **P** = 1: even number of 1 bits.",
            "**\\LR{O}** = 1: خطأ في الإشارة. **\\LR{P}** = 1: عدد زوجي من البتات 1.")]),
    run(T("Trop grand pour 8 bits", "Too big for 8 bits", "أكبر من 8 بتات"),
        "mov al, 200\nadd al, 100   ; 300 ?",
        [(1, {"AL": "200", "CF": "0", "ZF": "0"}, None,
          T("On met 200 dans AL. AL a 8 bits : max 255.", "We put 200 in AL. AL has 8 bits: max 255.",
            "نضع 200 في \\LR{AL}. للسجل 8 بتات: الأقصى 255.")),
         (2, {"AL": "44"}, None,
          T("200 + 100 = 300. Trop grand ! On garde 300 - 256 = 44.", "200 + 100 = 300. Too big! We keep 300 - 256 = 44.",
            "\\LR{200 + 100 = 300}. كبير جدًا! نحفظ \\LR{300 - 256 = 44}.")),
         (2, {"CF": "1"}, None,
          T("Le bit en trop allume la lampe C : CF = 1.", "The extra bit turns on lamp C: CF = 1.",
            "البت الزائد يضيء المصباح \\LR{C}: \\LR{CF = 1}.")),
         (2, {"ZF": "0"}, None,
          T("44 n'est pas zéro, donc ZF reste à 0.", "44 is not zero, so ZF stays 0.",
            "44 ليست صفرًا، إذن يبقى \\LR{ZF = 0}."))],
        intro=T("Une boîte de 8 bits garde au plus 255.", "An 8-bit box holds at most 255.",
                "علبة من 8 بتات تحفظ 255 على الأكثر.")),
    quiz(T("À toi !", "Your turn!", "دورك!"),
         [T("Sur 8 bits : `mov al, 250` puis `add al, 10`.",
            "On 8 bits: `mov al, 250` then `add al, 10`.",
            "على 8 بتات: `mov al, 250` ثم `add al, 10`."),
          T("Que vaut AL ? Que vaut CF ?", "What is AL? What is CF?", "كم يساوي \\LR{AL}؟ وكم يساوي \\LR{CF}؟")],
         T("260 - 256 = 4, donc AL = 4 et CF = 1.", "260 - 256 = 4, so AL = 4 and CF = 1.",
           "\\LR{260 - 256 = 4}، إذن \\LR{AL = 4} و\\LR{CF = 1}.")),

    # ---------------- UAL ----------------
    text(T("L'UAL : la calculatrice", "The ALU: the calculator", "وحدة الحساب: الآلة الحاسبة"),
         [T("**UAL** = Unité Arithmétique et Logique.",
            "**ALU** = Arithmetic and Logic Unit.",
            "**وحدة الحساب والمنطق** (\\LR{ALU})."),
          T("Elle reçoit deux nombres A et B, et un ordre.",
            "It gets two numbers A and B, and an order.",
            "تستقبل عددين \\LR{A} و\\LR{B} وأمرًا."),
          T("Elle donne le résultat R et met à jour les indicateurs.",
            "It gives the result R and updates the flags.",
            "تعطي النتيجة \\LR{R} وتحدّث الأعلام.")],
         pic=alu_pic()),
    text(T("Ce que sait faire l'UAL", "What the ALU can do", "ماذا تعرف وحدة الحساب؟"),
         [T("**Calculs** : +, -, ×, ÷, ajouter 1.",
            "**Arithmetic**: +, -, ×, ÷, add 1.",
            "**الحساب**: + و- و× و÷ وزيادة 1."),
          T("**Logique** bit par bit : ET, OU, OU exclusif, NON.",
            "**Logic** bit by bit: AND, OR, XOR, NOT.",
            "**المنطق** بتًا ببت: \\LR{AND, OR, XOR, NOT}."),
          T("**Décalages** (×2, ÷2) et **comparaisons**.",
            "**Shifts** (×2, ÷2) and **comparisons**.",
            "**الإزاحات** (×2، ÷2) و**المقارنات**.")],
         pic=cards([L0("ADD  SUB  INC"), L0("AND  OR  XOR"), L0("SHL  SHR"), L0("CMP")],
                   colors=("prune", "rose", "menthe", "soleil"))),
    text(T("Additionner deux bits", "Adding two bits", "جمع بتين"),
         [T("0 + 0 = 0. 0 + 1 = 1. 1 + 0 = 1.",
            "0 + 0 = 0. 0 + 1 = 1. 1 + 0 = 1.",
            "\\LR{0 + 0 = 0}. \\LR{0 + 1 = 1}. \\LR{1 + 0 = 1}."),
          T("1 + 1 = 2. En binaire, 2 s'écrit 10.",
            "1 + 1 = 2. In binary, 2 is written 10.",
            "\\LR{1 + 1 = 2}. في الثنائي، يُكتب 2 هكذا: 10."),
          T("On écrit 0 et on garde 1 : c'est la **retenue**.",
            "We write 0 and keep 1: this is the **carry**.",
            "نكتب 0 ونحتفظ بـ 1: هذا هو **الحمل**.")],
         pic=cards([L0("0 + 0 = 0"), L0("0 + 1 = 1"), L0("1 + 0 = 1"), L0("1 + 1 = 10")],
                   colors=("prune", "menthe", "menthe", "rose"))),
    text(T("L'additionneur complet", "The full adder", "الجامع الكامل"),
         [T("Un **additionneur complet** (AC) additionne 3 bits : a, b, cin.",
            "A **full adder** (FA) adds 3 bits: a, b, cin.",
            "**الجامع الكامل** يجمع 3 بتات: \\LR{a} و\\LR{b} و\\LR{cin}."),
          T("cin est la retenue qui arrive de droite.",
            "cin is the carry coming from the right.",
            "\\LR{cin} هو الحمل القادم من اليمين."),
          T("Il donne la somme s et la retenue cout.",
            "It gives the sum s and the carry cout.",
            "يعطي المجموع \\LR{s} والحمل \\LR{cout}.")],
         pic=fa_pic()),
    text(T("La règle facile", "The easy rule", "القاعدة السهلة"),
         [T("Compte les 1 parmi a, b et cin.",
            "Count the 1s among a, b and cin.",
            "عُدّ الآحاد بين \\LR{a} و\\LR{b} و\\LR{cin}."),
          T("s = 1 si ce nombre est impair (1 ou 3).",
            "s = 1 if this count is odd (1 or 3).",
            "\\LR{s = 1} إذا كان هذا العدد فرديًا (1 أو 3)."),
          T("cout = 1 s'il y a au moins deux 1.",
            "cout = 1 if there are at least two 1s.",
            "\\LR{cout = 1} إذا وُجد واحدان على الأقل.")],
         pic=truth_pic()),
    run(T("Un additionneur complet, pas à pas", "One full adder, step by step", "جامع كامل، خطوة بخطوة"),
        "; a = 1   b = 0   cin = 1\n; s    = a XOR b XOR cin\n; cout = (a AND b)\n;        OR (cin AND (a XOR b))",
        [(1, {"a": "1", "b": "0", "cin": "1"}, None,
          T("Trois bits entrent : a = 1, b = 0, cin = 1.", "Three bits come in: a = 1, b = 0, cin = 1.",
            "تدخل ثلاثة بتات: \\LR{a = 1}، \\LR{b = 0}، \\LR{cin = 1}.")),
         (2, {"s": "0"}, None,
          T("Il y a deux 1 : c'est pair, donc s = 0.", "There are two 1s: even, so s = 0.",
            "يوجد واحدان: العدد زوجي، إذن \\LR{s = 0}.")),
         (3, {}, None,
          T("a ET b = 1 ET 0 = 0.", "a AND b = 1 AND 0 = 0.",
            "\\LR{a AND b = 1 AND 0 = 0}.")),
         (4, {"cout": "1"}, None,
          T("cin ET (a XOR b) = 1 ET 1 = 1. Donc cout = 1.", "cin AND (a XOR b) = 1 AND 1 = 1. So cout = 1.",
            "\\LR{cin AND (a XOR b) = 1}. إذن \\LR{cout = 1}.")),
         (4, {}, None,
          T("Vérifie : 1 + 0 + 1 = 2 = 10 en binaire.", "Check: 1 + 0 + 1 = 2 = 10 in binary.",
            "تحقّق: \\LR{1 + 0 + 1 = 2} = 10 في الثنائي."))]),
    text(T("4 additionneurs à la suite", "4 adders in a row", "4 جوامع متتالية"),
         [T("Pour 4 bits, on met 4 additionneurs côte à côte.",
            "For 4 bits, we put 4 adders side by side.",
            "لجمع 4 بتات نضع 4 جوامع جنبًا إلى جنب."),
          T("La retenue passe de droite à gauche.",
            "The carry goes from right to left.",
            "ينتقل الحمل من اليمين إلى اليسار."),
          T("La dernière retenue va dans l'indicateur C.",
            "The last carry goes into flag C.",
            "الحمل الأخير يذهب إلى العلم \\LR{C}.")],
         pic=adder4_pic()),
    run(T("Additionner 6 + 7 sur 4 bits", "Adding 6 + 7 on 4 bits", "جمع \\LR{6 + 7} على 4 بتات"),
        "; A = 6 = 0110\n; B = 7 = 0111\n; bit 0 : 0 + 1 + 0\n; bit 1 : 1 + 1 + 0\n; bit 2 : 1 + 1 + 1\n; bit 3 : 0 + 0 + 1\n; A + B = 1101 = 13",
        [(1, {"A": "0110", "B": "0111", "S": "????", "carry": "0"}, None,
          T("On écrit 6 et 7 en binaire. On commence à droite.", "We write 6 and 7 in binary. We start on the right.",
            "نكتب 6 و7 بالثنائي. نبدأ من اليمين.")),
         (3, {"S": "???1", "carry": "0"}, None,
          T("Bit 0 : 0 + 1 + 0 = 1. On écrit 1, retenue 0.", "Bit 0: 0 + 1 + 0 = 1. We write 1, carry 0.",
            "البت 0: \\LR{0 + 1 + 0 = 1}. نكتب 1، والحمل 0.")),
         (4, {"S": "??01", "carry": "1"}, None,
          T("Bit 1 : 1 + 1 = 2 = 10. On écrit 0, retenue 1.", "Bit 1: 1 + 1 = 2 = 10. We write 0, carry 1.",
            "البت 1: \\LR{1 + 1 = 2} = 10. نكتب 0، والحمل 1.")),
         (5, {"S": "?101", "carry": "1"}, None,
          T("Bit 2 : 1 + 1 + 1 = 3 = 11. On écrit 1, retenue 1.", "Bit 2: 1 + 1 + 1 = 3 = 11. We write 1, carry 1.",
            "البت 2: \\LR{1 + 1 + 1 = 3} = 11. نكتب 1، والحمل 1.")),
         (6, {"S": "1101", "carry": "0"}, None,
          T("Bit 3 : 0 + 0 + 1 = 1. On écrit 1, retenue 0.", "Bit 3: 0 + 0 + 1 = 1. We write 1, carry 0.",
            "البت 3: \\LR{0 + 0 + 1 = 1}. نكتب 1، والحمل 0.")),
         (7, {}, None,
          T("1101 = 8 + 4 + 1 = 13. Juste ! C = 0.", "1101 = 8 + 4 + 1 = 13. Correct! C = 0.",
            "\\LR{1101 = 8 + 4 + 1 = 13}. صحيح! \\LR{C = 0}."))]),
    text(T("Soustraire = additionner", "Subtracting = adding", "الطرح = جمع"),
         [T("L'UAL n'a pas de circuit spécial pour soustraire.",
            "The ALU has no special circuit to subtract.",
            "ليس لوحدة الحساب دارة خاصة بالطرح."),
          T("Pour A - B, elle inverse les bits de B et ajoute 1.",
            "For A - B, it flips the bits of B and adds 1.",
            "لحساب \\LR{A - B} تقلب بتات \\LR{B} وتضيف 1."),
          T("C'est le **complément à deux**. Puis elle additionne.",
            "This is the **two's complement**. Then it adds.",
            "هذا هو **المتمم إلى اثنين**. ثم تجمع.")],
         pic=chain([L0("B = 0101"), L0("NOT B + 1 = 1011"), L0("A + 1011")])),
    run(T("Calculer 7 - 5 sur 4 bits", "Computing 7 - 5 on 4 bits", "حساب \\LR{7 - 5} على 4 بتات"),
        "; A = 7 = 0111   B = 5 = 0101\n; NOT B     = 1010\n; NOT B + 1 = 1011\n; A + 1011  = 1 0010\n; keep 4 bits: 0010 = 2",
        [(1, {"A": "0111", "B": "0101"}, None,
          T("7 et 5 en binaire, sur 4 bits.", "7 and 5 in binary, on 4 bits.",
            "7 و5 بالثنائي على 4 بتات.")),
         (2, {"notB": "1010"}, None,
          T("On inverse chaque bit de B : 0 devient 1, 1 devient 0.", "We flip each bit of B: 0 becomes 1, 1 becomes 0.",
            "نقلب كل بت من \\LR{B}: 0 يصبح 1، و1 يصبح 0.")),
         (3, {"notB": "1011"}, None,
          T("On ajoute 1 : 1010 + 1 = 1011. C'est « -5 ».", "We add 1: 1010 + 1 = 1011. This is \"-5\".",
            "نضيف 1: \\LR{1010 + 1 = 1011}. هذا هو «\\LR{-5}».")),
         (4, {"R": "1 0010"}, None,
          T("On additionne : 0111 + 1011 = 1 0010 (5 bits).", "We add: 0111 + 1011 = 1 0010 (5 bits).",
            "نجمع: \\LR{0111 + 1011 = 1 0010} (5 بتات).")),
         (5, {"R": "0010"}, None,
          T("Le 5e bit tombe. Il reste 0010 = 2. Et 7 - 5 = 2 !", "The 5th bit falls out. 0010 = 2 is left. And 7 - 5 = 2!",
            "البت الخامس يسقط. يبقى \\LR{0010 = 2}. و\\LR{7 - 5 = 2}!"))]),
    text(T("Comparer deux nombres", "Comparing two numbers", "مقارنة عددين"),
         [T("Pour comparer A et B, l'UAL calcule A - B.",
            "To compare A and B, the ALU computes A - B.",
            "لمقارنة \\LR{A} و\\LR{B} تحسب وحدة الحساب \\LR{A - B}."),
          T("Elle jette le résultat. Elle garde les indicateurs.",
            "It throws the result away. It keeps the flags.",
            "ترمي النتيجة. وتحتفظ بالأعلام."),
          T("Z = 1 si A = B. C = 1 si A < B (sans signe).",
            "Z = 1 if A = B. C = 1 if A < B (unsigned).",
            "\\LR{Z = 1} إذا \\LR{A = B}. \\LR{C = 1} إذا \\LR{A < B} (بدون إشارة).")],
         pic=decision(T("A - B = 0 ?", "A - B = 0?", "\\LR{A - B = 0}؟"),
                      T("Z = 1 : égaux", "Z = 1: equal", "\\LR{Z = 1}: متساويان"),
                      T("Z = 0 : différents", "Z = 0: different", "\\LR{Z = 0}: مختلفان"))),
    run(T("CMP pas à pas", "CMP step by step", "\\LR{CMP} خطوة بخطوة"),
        "mov al, 5\ncmp al, 5   ; 5 - 5\ncmp al, 9   ; 5 - 9\ncmp al, 2   ; 5 - 2",
        [(1, {"AL": "5", "ZF": "0", "CF": "0"}, None,
          T("On met 5 dans AL.", "We put 5 in AL.", "نضع 5 في \\LR{AL}.")),
         (2, {"ZF": "1", "CF": "0"}, None,
          T("5 - 5 = 0 : égaux. ZF = 1. AL garde 5.", "5 - 5 = 0: equal. ZF = 1. AL keeps 5.",
            "\\LR{5 - 5 = 0}: متساويان. \\LR{ZF = 1}. يبقى \\LR{AL = 5}.")),
         (3, {"ZF": "0", "CF": "1"}, None,
          T("5 - 9 est négatif : 5 < 9. CF = 1.", "5 - 9 is negative: 5 < 9. CF = 1.",
            "\\LR{5 - 9} سالب: \\LR{5 < 9}. \\LR{CF = 1}.")),
         (4, {"ZF": "0", "CF": "0"}, None,
          T("5 - 2 = 3 : 5 > 2. ZF = 0 et CF = 0.", "5 - 2 = 3: 5 > 2. ZF = 0 and CF = 0.",
            "\\LR{5 - 2 = 3}: \\LR{5 > 2}. \\LR{ZF = 0} و\\LR{CF = 0}."))],
        intro=T("CMP ne change pas AL. Il change seulement les lampes.",
                "CMP does not change AL. It only changes the lamps.",
                "\\LR{CMP} لا تغيّر \\LR{AL}. تغيّر المصابيح فقط.")),
    quiz(T("Égaux ?", "Equal?", "متساويان؟"),
         [T("L'UAL compare 8 et 8. Que vaut l'indicateur Z ?",
            "The ALU compares 8 and 8. What is flag Z?",
            "تقارن وحدة الحساب 8 و8. كم يساوي العلم \\LR{Z}؟")],
         T("8 - 8 = 0, donc Z = 1 : les nombres sont égaux.", "8 - 8 = 0, so Z = 1: the numbers are equal.",
           "\\LR{8 - 8 = 0}، إذن \\LR{Z = 1}: العددان متساويان.")),

    # ---------------- Unité de commande ----------------
    text(T("L'unité de commande : le chef", "The control unit: the boss", "وحدة التحكم: الرئيس"),
         [T("Elle lit l'instruction montrée par le PC.",
            "It reads the instruction pointed to by the PC.",
            "تقرأ التعليمة التي يشير إليها \\LR{PC}."),
          T("Elle comprend ce qu'il faut faire.",
            "It understands what must be done.",
            "تفهم ما يجب فعله."),
          T("Elle envoie des ordres : les **signaux de commande**.",
            "It sends orders: the **control signals**.",
            "ترسل أوامر: **إشارات التحكم**.")],
         pic=chain([T("lire", "read", "تقرأ"), T("comprendre", "understand", "تفهم"),
                    T("donner les ordres", "give orders", "تعطي الأوامر")])),
    text(T("Les trois parties de l'UC", "The three parts of the CU", "الأجزاء الثلاثة لوحدة التحكم"),
         [T("Le **décodeur** comprend le code de l'instruction.",
            "The **decoder** understands the instruction code.",
            "**مفكك الترميز** يفهم رمز التعليمة."),
          T("Le **séquenceur** envoie les ordres un par un.",
            "The **sequencer** sends the orders one by one.",
            "**المتتالي** يرسل الأوامر واحدًا بعد واحد."),
          T("L'**horloge** donne le rythme : 2 GHz = 2 milliards de tops/s.",
            "The **clock** gives the rhythm: 2 GHz = 2 billion ticks/s.",
            "**الساعة** تعطي الإيقاع: \\LR{2 GHz} = ملياران من النبضات في الثانية.")],
         pic=chain([T("décodeur", "decoder", "مفكك الترميز"),
                    T("séquenceur", "sequencer", "المتتالي"),
                    T("ordres", "orders", "الأوامر")])),
    text(T("Câblé ou microprogrammé ?", "Hardwired or microprogrammed?", "سلكي أم مبرمج دقيقًا؟"),
         [T("**Câblé** : un circuit fixe. Très rapide, dur à changer (RISC).",
            "**Hardwired**: a fixed circuit. Very fast, hard to change (RISC).",
            "**السلكي**: دارة ثابتة. سريع جدًا، وصعب التغيير (\\LR{RISC})."),
          T("**Microprogrammé** : chaque instruction est un petit programme.",
            "**Microprogrammed**: each instruction is a small program.",
            "**المبرمج دقيقًا**: كل تعليمة برنامج صغير."),
          T("Facile à changer, mais plus lent (CISC, 8086).",
            "Easy to change, but slower (CISC, 8086).",
            "سهل التغيير لكنه أبطأ (\\LR{CISC}، 8086).")],
         pic=cards([T("câblé : rapide", "hardwired: fast", "السلكي: سريع"),
                    T("microprogrammé : souple", "microprogrammed: flexible", "المبرمج دقيقًا: مرن")],
                   colors=("menthe", "rose"))),

    # ---------------- Jeu d'instructions ----------------
    text(T("Le jeu d'instructions", "The instruction set", "مجموعة التعليمات"),
         [T("Le **jeu d'instructions** est la liste des ordres connus.",
            "The **instruction set** is the list of known orders.",
            "**مجموعة التعليمات** هي قائمة الأوامر المعروفة."),
          T("C'est le vocabulaire du processeur.",
            "It is the vocabulary of the processor.",
            "إنها مفردات المعالج."),
          T("Un programme pour x86 ne marche pas sur ARM.",
            "A program for x86 does not work on ARM.",
            "برنامج \\LR{x86} لا يعمل على \\LR{ARM}.")],
         pic=cards([T("programme x86 sur x86 : oui", "x86 program on x86: yes", "برنامج \\LR{x86} على \\LR{x86}: نعم"),
                    T("programme x86 sur ARM : non", "x86 program on ARM: no", "برنامج \\LR{x86} على \\LR{ARM}: لا")],
                   colors=("menthe", "corail"))),
    text(T("Une instruction, deux parties", "One instruction, two parts", "تعليمة واحدة، جزآن"),
         [T("Le **code opération** dit quoi faire.",
            "The **opcode** says what to do.",
            "**رمز العملية** يقول ماذا نفعل."),
          T("Les **opérandes** disent sur quoi travailler.",
            "The **operands** say what to work on.",
            "**المعاملات** تقول على ماذا نعمل."),
          T("`ADD AX, BX` : AX reçoit AX + BX.",
            "`ADD AX, BX`: AX gets AX + BX.",
            "`ADD AX, BX`: يأخذ \\LR{AX} القيمة \\LR{AX + BX}.")],
         pic=instr_pic()),
    text(T("Les familles d'instructions (1)", "Families of instructions (1)", "عائلات التعليمات (1)"),
         [T("**Transfert** : copier un nombre (`MOV`, `PUSH`, `POP`).",
            "**Transfer**: copy a number (`MOV`, `PUSH`, `POP`).",
            "**النقل**: نسخ عدد (`MOV`، `PUSH`، `POP`)."),
          T("**Arithmétique** : calculer (`ADD`, `SUB`, `INC`).",
            "**Arithmetic**: compute (`ADD`, `SUB`, `INC`).",
            "**الحساب**: الحساب (`ADD`، `SUB`، `INC`)."),
          T("**Logique** : travailler sur les bits (`AND`, `OR`, `SHL`).",
            "**Logic**: work on bits (`AND`, `OR`, `SHL`).",
            "**المنطق**: العمل على البتات (`AND`، `OR`، `SHL`).")]),
    text(T("Les familles d'instructions (2)", "Families of instructions (2)", "عائلات التعليمات (2)"),
         [T("**Comparaison** : allumer les lampes (`CMP`, `TEST`).",
            "**Comparison**: set the lamps (`CMP`, `TEST`).",
            "**المقارنة**: إضاءة المصابيح (`CMP`، `TEST`)."),
          T("**Contrôle de flux** : sauter ailleurs (`JMP`, `JE`, `CALL`).",
            "**Flow control**: jump somewhere else (`JMP`, `JE`, `CALL`).",
            "**التحكم في السير**: القفز إلى مكان آخر (`JMP`، `JE`، `CALL`)."),
          T("**Entrées/sorties** (`IN`, `OUT`) et **système** (`INT`, `HLT`).",
            "**Input/output** (`IN`, `OUT`) and **system** (`INT`, `HLT`).",
            "**الإدخال والإخراج** (`IN`، `OUT`) و**النظام** (`INT`، `HLT`).")]),
    run(T("Des familles dans un programme", "Families in a program", "عائلات في برنامج"),
        "mov ax, 5     ; transfer\nadd ax, 3     ; arithmetic\ncmp ax, 8     ; comparison\nje  done      ; flow control\nmov ax, 0     ; (skipped)\ndone:\nhlt           ; system",
        [(1, {"AX": "5", "ZF": "0"}, None,
          T("Transfert : on copie 5 dans AX.", "Transfer: we copy 5 into AX.",
            "نقل: ننسخ 5 في \\LR{AX}.")),
         (2, {"AX": "8"}, None,
          T("Arithmétique : 5 + 3 = 8. AX vaut 8.", "Arithmetic: 5 + 3 = 8. AX is 8.",
            "حساب: \\LR{5 + 3 = 8}. \\LR{AX} يساوي 8.")),
         (3, {"ZF": "1"}, None,
          T("Comparaison : 8 - 8 = 0, donc ZF = 1.", "Comparison: 8 - 8 = 0, so ZF = 1.",
            "مقارنة: \\LR{8 - 8 = 0}، إذن \\LR{ZF = 1}.")),
         (4, {}, None,
          T("`JE` = saute si égal. ZF = 1, donc on saute.", "`JE` = jump if equal. ZF = 1, so we jump.",
            "`JE` = اقفز إذا تساوى. \\LR{ZF = 1}، إذن نقفز.")),
         (7, {}, None,
          T("La ligne 5 est sautée. `HLT` arrête le processeur.", "Line 5 is skipped. `HLT` stops the processor.",
            "السطر 5 لم يُنفَّذ. `HLT` توقف المعالج."))]),
    text(T("CISC et RISC", "CISC and RISC", "\\LR{CISC} و\\LR{RISC}"),
         [T("**CISC** (8086) : beaucoup d'instructions, de 1 à 15 octets.",
            "**CISC** (8086): many instructions, from 1 to 15 bytes.",
            "**\\LR{CISC}** (8086): تعليمات كثيرة، من 1 إلى 15 بايت."),
          T("**RISC** : peu d'instructions simples, 4 octets. Ex. : ARM.",
            "**RISC**: few simple instructions, 4 bytes. E.g.: ARM.",
            "**\\LR{RISC}**: تعليمات قليلة وبسيطة، 4 بايتات. مثال: \\LR{ARM}.")],
         pic=bars([(T("x86 : la plus courte", "x86: shortest", "\\LR{x86}: الأقصر"), 1, "1"),
                   (T("x86 : la plus longue", "x86: longest", "\\LR{x86}: الأطول"), 15, "15"),
                   (T("ARM : toujours", "ARM: always", "\\LR{ARM}: دائمًا"), 4, "4")],
                  height=13, caption=T("taille d'une instruction, en octets", "size of one instruction, in bytes",
                                       "طول التعليمة بالبايت"))),

    # ---------------- Modes d'adressage ----------------
    text(T("Le mode d'adressage", "The addressing mode", "نمط العنونة"),
         [T("Le **mode d'adressage** dit où trouver le nombre.",
            "The **addressing mode** says where to find the number.",
            "**نمط العنونة** يقول أين نجد العدد."),
          T("`[x]` veut dire : le contenu de la case d'adresse x.",
            "`[x]` means: the content of the cell at address x.",
            "`[x]` تعني: محتوى الخانة ذات العنوان \\LR{x}."),
          T("L'adresse calculée s'appelle l'**adresse effective** (AE).",
            "The computed address is the **effective address** (EA).",
            "العنوان المحسوب يسمى **العنوان الفعلي** (\\LR{EA}).")],
         pic=boxes({"[0200h]": "0011h", "[0202h]": "0022h", "[0204h]": "0033h", "[0206h]": "0044h"})),
    text(T("Immédiat et registre", "Immediate and register", "الفوري والسجل"),
         [T("**Immédiat** : `MOV AX, 5`. Le 5 est dans l'instruction.",
            "**Immediate**: `MOV AX, 5`. The 5 is inside the instruction.",
            "**الفوري**: `MOV AX, 5`. العدد 5 داخل التعليمة."),
          T("**Registre** : `MOV AX, BX`. Le nombre est dans BX.",
            "**Register**: `MOV AX, BX`. The number is in BX.",
            "**السجل**: `MOV AX, BX`. العدد موجود في \\LR{BX}."),
          T("Pas de mémoire : c'est très rapide.",
            "No memory: it is very fast.",
            "لا ذاكرة هنا: هذا سريع جدًا.")],
         pic=instr_imm_pic()),
    text(T("Direct et indirect", "Direct and indirect", "المباشر وغير المباشر"),
         [T("**Direct** : `MOV AX, [0202h]`. L'adresse est écrite.",
            "**Direct**: `MOV AX, [0202h]`. The address is written.",
            "**المباشر**: `MOV AX, [0202h]`. العنوان مكتوب."),
          T("**Indirect** : `MOV AX, [BX]`. L'adresse est dans BX.",
            "**Indirect**: `MOV AX, [BX]`. The address is in BX.",
            "**غير المباشر**: `MOV AX, [BX]`. العنوان موجود في \\LR{BX}."),
          T("BX est comme un papier : « va voir la case 0200h ».",
            "BX is like a note: \"go and look at cell 0200h\".",
            "\\LR{BX} مثل ورقة: «اذهب وانظر في الخانة `0200h`».")],
         pic=pointer_pic()),
    text(T("Indexé, basé indexé, relatif", "Indexed, based indexed, relative", "المفهرس، القاعدي المفهرس، النسبي"),
         [T("**Indexé** : `[SI+4]`. Pratique pour les tableaux.",
            "**Indexed**: `[SI+4]`. Useful for arrays.",
            "**المفهرس**: `[SI+4]`. مفيد للجداول."),
          T("**Basé indexé** : `[BX+SI+4]`. On additionne les trois.",
            "**Based indexed**: `[BX+SI+4]`. We add the three.",
            "**القاعدي المفهرس**: `[BX+SI+4]`. نجمع الثلاثة."),
          T("**Relatif** : un saut fait PC + déplacement.",
            "**Relative**: a jump does PC + displacement.",
            "**النسبي**: القفزة تحسب \\LR{PC} + الإزاحة.")],
         pic=chain([L0("BX = 0200h"), L0("+ SI = 2"), L0("+ 4"), L0("EA = 0206h")],
                   colors=["rose", "prune", "soleil", "menthe"])),
    run(T("Six modes, pas à pas", "Six modes, step by step", "ستة أنماط، خطوة بخطوة"),
        "mov bx, 200h\nmov si, 2\nmov ax, 200h      ; immediate\nmov ax, bx        ; register\nmov ax, [202h]    ; direct\nmov ax, [bx]      ; indirect\nmov ax, [bx+si]   ; based indexed\nmov ax, [bx+si+4]",
        [(1, {"[200h]": "0011h", "BX": "0200h", "[202h]": "0022h", "[206h]": "0044h"}, None,
          T("BX reçoit 0200h. La mémoire a déjà des nombres.", "BX gets 0200h. Memory already has numbers.",
            "\\LR{BX} يأخذ `0200h`. في الذاكرة أعداد من قبل.")),
         (2, {"SI": "0002h"}, None,
          T("SI reçoit 2.", "SI gets 2.", "\\LR{SI} يأخذ 2.")),
         (3, {"AX": "0200h"}, None,
          T("Immédiat : le nombre 200h est dans l'instruction.", "Immediate: the number 200h is in the instruction.",
            "فوري: العدد `200h` داخل التعليمة.")),
         (4, {"AX": "0200h"}, None,
          T("Registre : AX reçoit une copie de BX.", "Register: AX gets a copy of BX.",
            "سجل: \\LR{AX} يأخذ نسخة من \\LR{BX}.")),
         (5, {"AX": "0022h"}, None,
          T("Direct : AE = 202h. La case 202h contient 0022h.", "Direct: EA = 202h. Cell 202h holds 0022h.",
            "مباشر: \\LR{EA} = `202h`. الخانة تحتوي `0022h`.")),
         (6, {"AX": "0011h"}, None,
          T("Indirect : AE = BX = 200h. On lit 0011h.", "Indirect: EA = BX = 200h. We read 0011h.",
            "غير مباشر: \\LR{EA = BX} = `200h`. نقرأ `0011h`.")),
         (7, {"AX": "0022h"}, None,
          T("AE = BX + SI = 200h + 2 = 202h. On lit 0022h.", "EA = BX + SI = 200h + 2 = 202h. We read 0022h.",
            "\\LR{EA = BX + SI} = `200h + 2 = 202h`. نقرأ `0022h`.")),
         (8, {"AX": "0044h"}, None,
          T("AE = 200h + 2 + 4 = 206h. On lit 0044h.", "EA = 200h + 2 + 4 = 206h. We read 0044h.",
            "\\LR{EA} = `200h + 2 + 4 = 206h`. نقرأ `0044h`."))],
        intro=T("Même instruction MOV, six façons de trouver le nombre.",
                "Same MOV instruction, six ways to find the number.",
                "نفس التعليمة \\LR{MOV}، ست طرق لإيجاد العدد.")),
    quiz(T("Calcule l'adresse", "Compute the address", "احسب العنوان"),
         [T("BX = 0300h et SI = 0004h.", "BX = 0300h and SI = 0004h.",
            "\\LR{BX} = `0300h` و\\LR{SI} = `0004h`."),
          T("Quelle est l'adresse effective de `[BX+SI+2]` ?",
            "What is the effective address of `[BX+SI+2]`?",
            "ما هو العنوان الفعلي لـ `[BX+SI+2]`؟")],
         T("0300h + 4 + 2 = 0306h (mode basé indexé).", "0300h + 4 + 2 = 0306h (based indexed mode).",
           "`0300h + 4 + 2 = 0306h` (النمط القاعدي المفهرس).")),

    # ---------------- Cycle d'instruction ----------------
    text(T("Le cycle d'instruction", "The instruction cycle", "دورة التعليمة"),
         [T("Pour chaque instruction, le processeur fait 4 étapes.",
            "For each instruction, the processor does 4 steps.",
            "لكل تعليمة، يقوم المعالج بـ 4 مراحل."),
          T("Puis il recommence avec la suivante. Sans fin !",
            "Then it starts again with the next one. Forever!",
            "ثم يعيد مع التعليمة التالية. بلا توقف!")],
         pic=chain([FETCH, DECODE, EXEC, WRITE], colors=["prune", "rose", "menthe", "corail"])),
    text(T("Étape 1 : la recherche", "Step 1: fetch", "المرحلة 1: الجلب"),
         [T("Le PC donne l'adresse. Elle va dans MAR.",
            "The PC gives the address. It goes into MAR.",
            "\\LR{PC} يعطي العنوان. يذهب إلى \\LR{MAR}."),
          T("La mémoire envoie l'instruction. Elle va dans IR.",
            "Memory sends the instruction. It goes into IR.",
            "ترسل الذاكرة التعليمة. تذهب إلى \\LR{IR}."),
          T("Le PC avance de la taille de l'instruction.",
            "The PC moves on by the size of the instruction.",
            "يتقدم \\LR{PC} بقدر طول التعليمة.")],
         pic=chain(["PC", "MAR", T("mémoire", "memory", "الذاكرة"), "IR"],
                   colors=["prune", "soleil", "gris", "rose"])),
    text(T("Étapes 2, 3 et 4", "Steps 2, 3 and 4", "المراحل 2 و3 و4"),
         [T("**Décodage** : l'UC lit IR. Quoi faire ? Avec quoi ?",
            "**Decode**: the CU reads IR. What to do? With what?",
            "**فك الترميز**: تقرأ وحدة التحكم \\LR{IR}. ماذا نفعل؟ وبماذا؟"),
          T("**Exécution** : l'UAL calcule et allume les lampes.",
            "**Execute**: the ALU computes and sets the lamps.",
            "**التنفيذ**: تحسب وحدة الحساب وتضيء المصابيح."),
          T("**Écriture** : le résultat va dans un registre ou en mémoire.",
            "**Write**: the result goes into a register or memory.",
            "**الكتابة**: تذهب النتيجة إلى سجل أو إلى الذاكرة.")]),
    text(T("Une instruction après l'autre", "One instruction after the other", "تعليمة بعد أخرى"),
         [T("Chaque case est un top d'horloge (un cycle).",
            "Each box is one clock tick (one cycle).",
            "كل خانة نبضة ساعة (دورة واحدة)."),
          T("IF = recherche, ID = décodage, EX = exécution, WB = écriture.",
            "IF = fetch, ID = decode, EX = execute, WB = write.",
            "\\LR{IF} = جلب، \\LR{ID} = فك، \\LR{EX} = تنفيذ، \\LR{WB} = كتابة.")],
         pic=timeline([("mov ax, [0300h]", 1, ["IF", "ID", "EX", "WB"]),
                       ("add ax, bx", 5, ["IF", "ID", "EX", "WB"])], 8, cell=12, labels_w=36)),
    run(T("Le cycle de ADD AX, [0202h]", "The cycle of ADD AX, [0202h]", "دورة التعليمة \\LR{ADD}"),
        "; start: PC=0100h  AX=0005h\n; 1 fetch  : MAR <- PC\n;            IR <- 03 06 02 02\n; 2 decode : ADD AX, [0202h]\n; 3 operand: MAR <- 0202h\n;            MDR <- [0202h]\n; 4 execute: 0005h + 0022h\n; 5 write  : AX <- 0027h",
        [(1, {"PC": "0100h", "IR": "?? ?? ?? ??", "MAR": "?", "MDR": "?", "AX": "0005h"}, None,
          T("Départ : le PC montre l'instruction à 0100h.", "Start: the PC points to the instruction at 0100h.",
            "البداية: \\LR{PC} يشير إلى التعليمة في `0100h`.")),
         (2, {"MAR": "0100h"}, None,
          T("Recherche : l'adresse du PC va dans MAR.", "Fetch: the PC address goes into MAR.",
            "الجلب: عنوان \\LR{PC} يذهب إلى \\LR{MAR}.")),
         (3, {"IR": "03 06 02 02", "PC": "0104h"}, None,
          T("4 octets arrivent dans IR. PC avance de 4 : 0104h.", "4 bytes arrive in IR. PC moves on by 4: 0104h.",
            "تصل 4 بايتات إلى \\LR{IR}. يتقدم \\LR{PC} بـ 4: `0104h`.")),
         (4, {}, None,
          T("Décodage : « ajouter une case mémoire à AX ».", "Decode: \"add a memory cell to AX\".",
            "فك الترميز: «أضف خانة من الذاكرة إلى \\LR{AX}».")),
         (5, {"MAR": "0202h"}, None,
          T("Il faut le nombre : l'adresse 0202h va dans MAR.", "It needs the number: address 0202h goes into MAR.",
            "نحتاج العدد: العنوان `0202h` يذهب إلى \\LR{MAR}.")),
         (6, {"MDR": "0022h"}, None,
          T("La mémoire renvoie 0022h dans MDR.", "Memory sends back 0022h into MDR.",
            "ترجع الذاكرة `0022h` في \\LR{MDR}.")),
         (7, {}, None,
          T("Exécution : l'UAL fait 5h + 22h = 27h.", "Execute: the ALU does 5h + 22h = 27h.",
            "التنفيذ: وحدة الحساب تحسب `5h + 22h = 27h`.")),
         (8, {"AX": "0027h"}, None,
          T("Écriture : AX reçoit 0027h. Ensuite : 0104h.", "Write: AX gets 0027h. Next: 0104h.",
            "الكتابة: \\LR{AX} يأخذ `0027h`. التالي: `0104h`."))],
        intro=T("Au départ, la case 0202h contient 0022h.", "At the start, cell 0202h holds 0022h.",
                "في البداية، الخانة `0202h` تحتوي `0022h`.")),
    text(T("Attention au PC", "Watch the PC", "انتبه إلى \\LR{PC}"),
         [T("Le PC avance **pendant la recherche**, avant l'exécution.",
            "The PC moves on **during fetch**, before execution.",
            "يتقدم \\LR{PC} **أثناء الجلب**، قبل التنفيذ."),
          T("Un saut (`JMP`) remplace simplement le PC.",
            "A jump (`JMP`) simply replaces the PC.",
            "القفزة (`JMP`) تستبدل \\LR{PC} فقط."),
          ],
         pic=chain([L0("PC = 0103h"), T("recherche : PC = 0105h", "fetch: PC = 0105h", "الجلب: \\LR{PC = 0105h}"),
                    T("JMP : PC = 0106h", "JMP: PC = 0106h", "\\LR{JMP: PC = 0106h}")])),
    run(T("Un saut change le PC", "A jump changes the PC", "القفزة تغيّر \\LR{PC}"),
        "mov ax, 1   ; 0100h  B8 01 00\njmp next    ; 0103h  EB 01\ninc ax      ; 0105h  40\nnext:\nhlt         ; 0106h  F4",
        [(1, {"PC": "0100h", "AX": "?"}, None,
          T("Le PC montre la première instruction.", "The PC points to the first instruction.",
            "\\LR{PC} يشير إلى التعليمة الأولى.")),
         (1, {"PC": "0103h", "AX": "0001h"}, None,
          T("3 octets lus : PC = 0103h. Puis AX reçoit 1.", "3 bytes read: PC = 0103h. Then AX gets 1.",
            "قُرئت 3 بايتات: \\LR{PC} = `0103h`. ثم \\LR{AX} يأخذ 1.")),
         (2, {"PC": "0105h"}, None,
          T("Recherche du JMP (2 octets) : PC = 0105h.", "Fetch of JMP (2 bytes): PC = 0105h.",
            "جلب \\LR{JMP} (بايتان): \\LR{PC} = `0105h`.")),
         (2, {"PC": "0106h"}, None,
          T("Exécution : PC = 0105h + 1 = 0106h.", "Execute: PC = 0105h + 1 = 0106h.",
            "التنفيذ: \\LR{PC} = `0105h + 1 = 0106h`.")),
         (5, {}, None,
          T("INC AX est sauté. AX vaut toujours 1.", "INC AX is skipped. AX is still 1.",
            "\\LR{INC AX} لم تُنفَّذ. يبقى \\LR{AX} = 1."))],
        intro=T("À droite de chaque ligne : son adresse et ses octets.",
                "On the right of each line: its address and its bytes.",
                "على يمين كل سطر: عنوانه وبايتاته.")),
    quiz(T("Où va le PC ?", "Where does the PC go?", "إلى أين يذهب \\LR{PC}؟"),
         [T("PC = 0100h. L'instruction fait 3 octets.",
            "PC = 0100h. The instruction is 3 bytes long.",
            "\\LR{PC} = `0100h`. طول التعليمة 3 بايتات."),
          T("Que vaut le PC juste après la recherche ?",
            "What is the PC just after fetch?",
            "كم يساوي \\LR{PC} مباشرة بعد الجلب؟")],
         T("0100h + 3 = 0103h.", "0100h + 3 = 0103h.", "`0100h + 3 = 0103h`.")),
    text(T("À retenir", "Remember", "تذكّر"),
         [T("Processeur = UC (chef) + UAL (calcul) + registres (boîtes).",
            "Processor = CU (boss) + ALU (computing) + registers (boxes).",
            "المعالج = وحدة التحكم + وحدة الحساب + السجلات."),
          T("PC : prochaine instruction. IR : instruction en cours.",
            "PC: next instruction. IR: current instruction.",
            "\\LR{PC}: التعليمة التالية. \\LR{IR}: التعليمة الحالية."),
          T("Cycle : recherche, décodage, exécution, écriture.",
            "Cycle: fetch, decode, execute, write.",
            "الدورة: جلب، فك ترميز، تنفيذ، كتابة.")]),
]
