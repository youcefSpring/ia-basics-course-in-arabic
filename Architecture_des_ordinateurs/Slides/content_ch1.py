"""Chapitre 1 : organisation générale de l'unité centrale (niveau A0).
Histoire, composants, Von Neumann / Harvard, processeur, mémoire, bus.
Les diapos « run » animent soit un petit programme 8086, soit un calcul
(badge « calc ») : chaque ligne du calcul est une étape expliquée."""
from gen import T, text, run, quiz, boxes, chain, bars, curve, md, tx

NUM = 1
TITLE = T("Organisation de l'unité centrale",
          "Organisation of the central unit",
          "تنظيم الوحدة المركزية")
SUB = T("Processeur, mémoire et bus : qui fait quoi ?",
        "Processor, memory and buses: who does what?",
        "المعالج والذاكرة والنواقل: من يفعل ماذا؟")


# ------------------------------------------------------------------
# Petits dessins (en arabe, la gauche et la droite sont échangées)
# ------------------------------------------------------------------
W = 148
BOTH = "{Stealth[length=2.4mm]}-{Stealth[length=2.4mm]}, thick, gris"


def _t(v, L):
    return md(tx(v, L), L)


def _x(x, L):
    return W - x if L == "ar" else x


def diagram(nodes, links, frame=None):
    """nodes : (clé, x, y, largeur, couleur, texte T) ; links : (a, b, étiquette T ou None, double).
    frame : (x1, y1, x2, y2, titre T) dessine un grand cadre autour (le processeur)."""
    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        if frame:
            x1, y1, x2, y2, ttl = frame
            s.append(f"\\draw[prune, very thick, rounded corners=6pt, fill=lavande!60] ({_x(x1, L)},{y1}) rectangle ({_x(x2, L)},{y2});")
            s.append(f"\\node[font=\\bfseries\\small, text=prune, anchor=north] at ({_x((x1 + x2) / 2, L)},{y1-0.5}) {{\\RTLt{{{_t(ttl, L)}}}}};")
        for key, x, y, w, c, t in nodes:
            s.append(f"\\node[khatwa={c}, text width={w-4}mm] ({key}) at ({_x(x, L)},{y}) {{\\RTLt{{{_t(t, L)}}}}};")
        for a, b, lab, both in links:
            st = BOTH if both else "sahm"
            lbl = (f" node[midway, above, font=\\scriptsize\\bfseries, text=gris] {{\\RTLt{{{_t(lab, L)}}}}}"
                   if lab else "")
            s.append(f"\\draw[{st}] ({a}) --{lbl} ({b});")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def history(items):
    """items : (année, texte T). Une flèche du temps avec des points."""
    def f(L):
        n = len(items)
        step = (W - 40) / (n - 1)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        a, b = (_x(2, L), _x(W - 2, L))
        s.append(f"\\draw[sahm, very thick] ({a},0) -- ({b},0);")
        cols = ["prune", "rose", "menthe", "soleil", "corail"]
        for i, (year, t) in enumerate(items):
            x = _x(20 + i * step, L)
            c = cols[i % len(cols)]
            s.append(f"\\fill[{c}] ({x},0) circle (1.8);")
            s.append(f"\\node[font=\\bfseries\\small, text={c}] at ({x},5) {{\\LTRv{{{year}}}}};")
            s.append(f"\\node[anchor=north, text width={step-3}mm, align=center, font=\\scriptsize] at ({x},-3) {{\\RTLt{{{_t(t, L)}}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def pyramid(levels):
    """levels : (nom T, largeur, couleur, info T), du haut (rapide) vers le bas (lent)."""
    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        cx = 52
        for i, (name, w, c, info) in enumerate(levels):
            y = -i * 8.5
            s.append(f"\\node[draw={c}, fill={c}!14, thick, rounded corners=2pt, minimum width={w}mm, "
                     f"minimum height=7.5mm, font=\\bfseries\\small] at ({_x(cx, L)},{y}) {{\\RTLt{{{_t(name, L)}}}}};")
            anc = "east" if L == "ar" else "west"
            s.append(f"\\node[anchor={anc}, font=\\small, text=gris] at ({_x(cx + 50, L)},{y}) {{\\RTLt{{{_t(info, L)}}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def buses():
    """Processeur à gauche, mémoire et E/S en haut, 3 bus horizontaux."""
    names = [(T("données", "data", "المعطيات"), 0, True, "prune"),
             (T("adresses", "addresses", "العناوين"), -5, False, "rose"),
             (T("contrôle", "control", "التحكم"), -10, True, "menthe")]

    def f(L):
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        x1, x2 = _x(6, L), _x(34, L)
        s.append(f"\\draw[prune, very thick, fill=prune!12, rounded corners=4pt] ({x1},5) rectangle ({x2},-14);")
        s.append(f"\\node[font=\\bfseries\\small, text width=26mm, align=center] at ({_x(20, L)},-5) {{\\RTLt{{{_t(T('Processeur', 'Processor', 'المعالج'), L)}}}}};")
        for key, x, c, t in (("m", 82, "rose", T("Mémoire", "Memory", "الذاكرة")),
                             ("e", 124, "menthe", T("Entrées / sorties", "Input / output", "الإدخال / الإخراج"))):
            s.append(f"\\node[khatwa={c}, text width=28mm, minimum height=7mm] ({key}) at ({_x(x, L)},11) {{\\RTLt{{{_t(t, L)}}}}};")
            for k, (_, y, _, _) in enumerate(names):
                xx = _x(x - 8 + 8 * k, L)
                s.append(f"\\draw[gris, thick] ({xx},7) -- ({xx},{y});")
                s.append(f"\\fill[gris] ({xx},{y}) circle (0.8);")
        for name, y, both, c in names:
            st = (f"{{Stealth[length=2.4mm]}}-{{Stealth[length=2.4mm]}}, very thick, {c}" if both
                  else f"-{{Stealth[length=2.4mm]}}, very thick, {c}")
            s.append(f"\\draw[{st}] ({x2},{y}) -- ({_x(144, L)},{y});")
            anc = "south east" if L == "ar" else "south west"
            s.append(f"\\node[anchor={anc}, font=\\scriptsize\\bfseries, text={c}, inner sep=1pt] at ({_x(36, L)},{y}) {{\\RTLt{{{_t(name, L)}}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


def wires(bits):
    """Un bus de len(bits) fils : chaque fil porte un bit, tous en même temps."""
    def f(L):
        n = len(bits)
        s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
        top, gap = 0, 3.9
        y2 = -(n - 1) * gap
        for key, x, c, t in (("a", 18, "prune", CPU_T), ("b", 130, "rose", MEM_T)):
            s.append(f"\\node[khatwa={c}, text width=24mm, minimum height={(n-1)*gap+6}mm] ({key}) at ({_x(x, L)},{y2/2}) {{\\RTLt{{{_t(t, L)}}}}};")
        for i, b in enumerate(bits):
            y = top - i * gap
            s.append(f"\\draw[gris, thick] ({_x(32, L)},{y}) -- ({_x(116, L)},{y});")
            s.append(f"\\node[font=\\small\\ttfamily\\bfseries, fill=white, inner sep=0.8pt, text={'rose' if b == '1' else 'prune'}] at ({_x(74, L)},{y}) {{\\LTRv{{{b}}}}};")
        s.append(f"\\node[font=\\scriptsize\\bfseries, text=gris, anchor=south] at ({_x(74, L)},{top+1.5}) {{\\RTLt{{{_t(T(f'{n} fils = {n} bits', f'{n} wires = {n} bits', f'{n} أسلاك = {n} بتات'), L)}}}}};")
        s.append("\\end{tikzpicture}}\\end{center}")
        return "\n".join(s)
    return f


CPU_T = T("Processeur", "Processor", "المعالج")
MEM_T = T("Mémoire", "Memory", "الذاكرة")
IO_T = T("Entrées / sorties", "Input / output", "الإدخال / الإخراج")

SLIDES = [
    # ---------------------------------------------------------- l'ordinateur
    text(T("Qu'est-ce qu'un ordinateur ?", "What is a computer?", "ما هو الحاسوب؟"),
         [T("Un **ordinateur** est une machine électronique.",
            "A **computer** is an electronic machine.",
            "**الحاسوب** آلة إلكترونية."),
          T("Il traite des **informations** : nombres, textes, images.",
            "It works on **information**: numbers, texts, pictures.",
            "يعالج **المعلومات**: أعدادًا ونصوصًا وصورًا."),
          T("Il suit une liste d'ordres : un **programme**.",
            "It follows a list of orders: a **program**.",
            "يتبع قائمة من الأوامر: **برنامجًا**.")],
         pic=chain([T("Données", "Data", "معطيات"), T("Ordinateur", "Computer", "الحاسوب"),
                    T("Résultat", "Result", "نتيجة")])),
    text(T("Tout est 0 et 1", "Everything is 0 and 1", "كل شيء 0 و1"),
         [T("Dans l'ordinateur, tout est écrit avec des 0 et des 1.",
            "Inside the computer, everything is written with 0 and 1.",
            "داخل الحاسوب، كل شيء يُكتب بالرقمين 0 و1."),
          T("Un **bit** est un seul chiffre : 0 ou 1.",
            "A **bit** is one single digit: 0 or 1.",
            "**البت** رقم واحد فقط: 0 أو 1."),
          T("Un **octet** est un groupe de 8 bits. Ici : la lettre A.",
            "A **byte** is a group of 8 bits. Here: the letter A.",
            "**البايت** مجموعة من 8 بتات. هنا: الحرف \\LR{A}.")],
         pic=boxes({"1 bit": "1", "8 bits = 'A'": "0100 0001"})),
    text(T("Un peu d'histoire", "A little history", "قليل من التاريخ"),
         [T("Les ordinateurs changent beaucoup depuis 80 ans.",
            "Computers have changed a lot in 80 years.",
            "تغيّرت الحواسيب كثيرًا منذ 80 سنة."),
          T("Chaque époque a une nouvelle technologie : une **génération**.",
            "Each period has a new technology: a **generation**.",
            "لكل فترة تقنية جديدة: **جيل**.")],
         pic=history([("1642", T("Pascaline (mécanique)", "Pascaline (mechanical)", "آلة باسكال (ميكانيكية)")),
                       ("1946", T("ENIAC : tubes à vide", "ENIAC: vacuum tubes", "\\LR{ENIAC}: أنابيب مفرغة")),
                       ("1955", T("transistors", "transistors", "الترانزستورات")),
                       ("1965", T("circuits intégrés", "integrated circuits", "الدارات المتكاملة")),
                       ("1971", T("microprocesseur Intel 4004", "Intel 4004 microprocessor", "المعالج الدقيق \\LR{Intel 4004}"))])),
    text(T("Les générations", "The generations", "الأجيال"),
         [T("1re (1945) : **tubes à vide**. ENIAC remplit une grande salle.",
            "1st (1945): **vacuum tubes**. ENIAC fills a big room.",
            "الأول (1945): **الأنابيب المفرغة**. \\LR{ENIAC} يملأ قاعة كبيرة."),
          T("2e (1955) : **transistors**. 3e (1965) : **circuits intégrés**.",
            "2nd (1955): **transistors**. 3rd (1965): **integrated circuits**.",
            "الثاني (1955): **الترانزستورات**. الثالث (1965): **الدارات المتكاملة**."),
          T("4e (1971) : **microprocesseur**, tout le processeur sur une puce.",
            "4th (1971): **microprocessor**, the whole processor on one chip.",
            "الرابع (1971): **المعالج الدقيق**، المعالج كله في شريحة واحدة.")],
         pic=chain([T("1 : tubes", "1: tubes", "1: الأنابيب"), T("2 : transistors", "2: transistors", "2: الترانزستورات"),
                    T("3 : circuits", "3: circuits", "3: الدارات"), T("4 : une puce", "4: one chip", "4: شريحة واحدة")])),
    text(T("La loi de Moore", "Moore's law", "قانون مور"),
         [T("Le nombre de transistors d'une puce **double** tous les 2 ans.",
            "The number of transistors on a chip **doubles** every 2 years.",
            "عدد الترانزستورات في الشريحة **يتضاعف** كل سنتين."),
          T("Le graphique est en échelle « log » : chaque trait = x 10.",
            "The chart uses a \"log\" scale: each step = x 10.",
            "الرسم بسلّم لوغاريتمي: كل درجة = \\LR{x 10}.")],
         pic=bars([("4004 (1971)", 2300, "2300"), ("8086 (1978)", 29000, "29000"),
                   ("Pentium (1993)", 3.1e6, "3.1 M"), ("Core i7 (2008)", 7.3e8, "731 M"),
                   ("2020", 1.6e10, "16 000 M")], log=True, height=19)),
    run(T("La loi de Moore, pas à pas", "Moore's law, step by step", "قانون مور خطوة بخطوة"),
        "; doubles every 2 years\n1971 : 2300\n1973 : 2300 x 2 = 4600\n1975 : 4600 x 2 = 9200\n"
        "1977 : 9200 x 2 = 18400\n1979 : 18400 x 2 = 36800\n1981 : 36800 x 2 = 73600",
        [(2, {"year": "1971", "transistors": "2300"}, None,
          T("Départ : le 4004 a 2300 transistors.", "Start: the 4004 has 2300 transistors.", "البداية: في \\LR{4004} يوجد 2300 ترانزستور.")),
         (3, {"year": "1973", "transistors": "4600"}, None,
          T("2 ans plus tard : on double. `2300 x 2 = 4600`.", "2 years later: we double. `2300 x 2 = 4600`.", "بعد سنتين: نضاعف. `2300 x 2 = 4600`.")),
         (4, {"year": "1975", "transistors": "9200"}, None,
          T("Encore 2 ans : `4600 x 2 = 9200`.", "2 more years: `4600 x 2 = 9200`.", "سنتان أخريان: `4600 x 2 = 9200`.")),
         (5, {"year": "1977", "transistors": "18400"}, None,
          T("Encore : `9200 x 2 = 18400`.", "Again: `9200 x 2 = 18400`.", "مرة أخرى: `9200 x 2 = 18400`.")),
         (6, {"year": "1979", "transistors": "36800"}, None,
          T("Encore : `18400 x 2 = 36800`.", "Again: `18400 x 2 = 36800`.", "مرة أخرى: `18400 x 2 = 36800`.")),
         (7, {"year": "1981", "transistors": "73600"}, "73600",
          T("En 10 ans : 5 doublements. 32 fois plus !", "In 10 years: 5 doublings. 32 times more!", "في 10 سنوات: 5 مضاعفات. أكثر بـ 32 مرة!"))],
        badge="calc"),
    text(T("Ce que fait un ordinateur", "What a computer does", "ماذا يفعل الحاسوب"),
         [T("Un ordinateur fait toujours 3 choses.",
            "A computer always does 3 things.",
            "الحاسوب يفعل دائمًا 3 أشياء."),
          T("Il **reçoit** des données, il les **traite**, il **rend** un résultat.",
            "It **receives** data, it **processes** it, it **gives** a result.",
            "**يستقبل** المعطيات، ثم **يعالجها**، ثم **يعطي** نتيجة.")],
         pic=chain([T("Entrée : clavier, souris", "Input: keyboard, mouse", "الإدخال: لوحة المفاتيح، الفأرة"),
                    T("Traitement : processeur", "Processing: processor", "المعالجة: المعالج"),
                    T("Sortie : écran, imprimante", "Output: screen, printer", "الإخراج: الشاشة، الطابعة")])),
    text(T("Matériel et logiciel", "Hardware and software", "العتاد والبرمجيات"),
         [T("Le **matériel** : ce qu'on peut toucher (circuits, clavier, écran).",
            "**Hardware**: what you can touch (circuits, keyboard, screen).",
            "**العتاد**: ما يمكن لمسه (الدارات، لوحة المفاتيح، الشاشة)."),
          T("Le **logiciel** : les programmes (Windows, un navigateur, un jeu).",
            "**Software**: the programs (Windows, a web browser, a game).",
            "**البرمجيات**: البرامج (\\LR{Windows}، متصفح، لعبة)."),
          T("Le logiciel dit au matériel quoi faire.",
            "Software tells the hardware what to do.",
            "البرمجيات تقول للعتاد ماذا يفعل.")],
         pic=diagram([("l", 34, 0, 44, "rose", T("Logiciel : les programmes", "Software: the programs", "البرمجيات: البرامج")),
                      ("m", 114, 0, 44, "prune", T("Matériel : les circuits", "Hardware: the circuits", "العتاد: الدارات"))],
                     [("l", "m", T("ordres", "orders", "أوامر"), False)])),
    text(T("Les composants essentiels", "The main parts", "المكونات الأساسية"),
         [T("**Processeur** : il exécute les instructions.",
            "**Processor**: it runs the instructions.",
            "**المعالج**: ينفّذ التعليمات."),
          T("**Mémoire** : elle garde le programme et les données.",
            "**Memory**: it keeps the program and the data.",
            "**الذاكرة**: تحفظ البرنامج والمعطيات."),
          T("**Entrées/sorties** : le lien avec l'extérieur.",
            "**Input/output**: the link with the outside world.",
            "**الإدخال/الإخراج**: الصلة مع العالم الخارجي.")],
         pic=diagram([("c", 30, 0, 36, "prune", CPU_T), ("m", 118, 0, 36, "rose", MEM_T),
                      ("e", 74, -17, 40, "menthe", IO_T)],
                     [("c", "m", T("bus", "bus", "ناقل"), True), ("c", "e", None, True), ("m", "e", None, True)])),
    text(T("L'unité centrale et les bus", "The central unit and the buses", "الوحدة المركزية والنواقل"),
         [T("L'**unité centrale** = le processeur + la mémoire centrale.",
            "The **central unit** = the processor + the main memory.",
            "**الوحدة المركزية** = المعالج + الذاكرة المركزية."),
          T("Un **bus** est un groupe de fils. Il transporte les informations.",
            "A **bus** is a group of wires. It carries information.",
            "**الناقل** مجموعة من الأسلاك. ينقل المعلومات."),
          T("Les bus relient le processeur, la mémoire et les entrées/sorties.",
            "Buses connect the processor, the memory and input/output.",
            "النواقل تربط المعالج والذاكرة والإدخال/الإخراج.")],
         pic=diagram([("c", 30, -3, 32, "prune", CPU_T), ("m", 80, -3, 32, "rose", MEM_T),
                      ("e", 128, -3, 30, "menthe", IO_T)],
                     [("c", "m", T("bus", "bus", "ناقل"), True), ("m", "e", T("bus", "bus", "ناقل"), True)],
                     frame=(8, 11, 102, -12, T("Unité centrale", "Central unit", "الوحدة المركزية")))),

    # ---------------------------------------------------------- Von Neumann / Harvard
    text(T("Le modèle de Von Neumann", "The Von Neumann model", "نموذج فون نيومان"),
         [T("Idée de 1945 : le programme est rangé **dans la mémoire**.",
            "Idea from 1945: the program is stored **in memory**.",
            "فكرة من سنة 1945: البرنامج يُخزَّن **في الذاكرة**."),
          T("Programme et données sont dans la **même mémoire**.",
            "Program and data are in the **same memory**.",
            "البرنامج والمعطيات في **الذاكرة نفسها**."),
          T("Il y a **un seul bus** entre le processeur et la mémoire.",
            "There is **only one bus** between processor and memory.",
            "يوجد **ناقل واحد فقط** بين المعالج والذاكرة.")],
         pic=diagram([("c", 32, 0, 40, "prune", T("Processeur : UC + UAL", "Processor: CU + ALU", "المعالج: وحدة التحكم + وحدة الحساب")),
                      ("m", 116, 0, 44, "rose", T("Une mémoire : instructions + données", "One memory: instructions + data", "ذاكرة واحدة: تعليمات + معطيات"))],
                     [("c", "m", T("un seul bus", "one bus", "ناقل واحد"), True)])),
    text(T("Le modèle de Harvard", "The Harvard model", "نموذج هارفارد"),
         [T("Il y a **deux mémoires** séparées.",
            "There are **two separate memories**.",
            "توجد **ذاكرتان** منفصلتان."),
          T("Une pour les instructions, une pour les données.",
            "One for instructions, one for data.",
            "واحدة للتعليمات وواحدة للمعطيات."),
          T("Deux bus : on lit une instruction **et** une donnée en même temps.",
            "Two buses: we read an instruction **and** a data at the same time.",
            "ناقلان: نقرأ تعليمة **و**معطى في الوقت نفسه.")],
         pic=diagram([("i", 20, 0, 34, "rose", T("Mémoire des instructions", "Instruction memory", "ذاكرة التعليمات")),
                      ("c", 74, 0, 32, "prune", CPU_T),
                      ("d", 128, 0, 34, "menthe", T("Mémoire des données", "Data memory", "ذاكرة المعطيات"))],
                     [("i", "c", T("bus 1", "bus 1", "الناقل 1"), False), ("c", "d", T("bus 2", "bus 2", "الناقل 2"), True)])),
    text(T("Qui utilise quel modèle ?", "Who uses which model?", "من يستعمل أي نموذج؟"),
         [T("Von Neumann : simple et souple. Dans les PC (8086, x86).",
            "Von Neumann: simple and flexible. In PCs (8086, x86).",
            "فون نيومان: بسيط ومرن. في الحواسيب الشخصية (\\LR{8086}، \\LR{x86})."),
          T("Harvard : plus rapide, mais il faut plus de fils.",
            "Harvard: faster, but it needs more wires.",
            "هارفارد: أسرع، لكنه يحتاج أسلاكًا أكثر."),
          T("Harvard est dans les microcontrôleurs (Arduino) et les DSP.",
            "Harvard is in microcontrollers (Arduino) and DSPs.",
            "هارفارد موجود في المتحكمات الدقيقة (\\LR{Arduino}) و\\LR{DSP}.")],
         pic=diagram([("v", 22, 0, 32, "prune", T("Von Neumann", "Von Neumann", "فون نيومان")),
                      ("p", 58, 0, 28, "prune", T("PC, serveur", "PC, server", "حاسوب، خادم")),
                      ("h", 98, 0, 28, "menthe", T("Harvard", "Harvard", "هارفارد")),
                      ("a", 132, 0, 28, "menthe", T("Arduino, DSP", "Arduino, DSP", "\\LR{Arduino}، \\LR{DSP}"))],
                     [("v", "p", None, False), ("h", "a", None, False)])),
    text(T("Le goulot de Von Neumann", "The Von Neumann bottleneck", "عنق زجاجة فون نيومان"),
         [T("Tout passe par **un seul bus**, comme une route à une voie.",
            "Everything goes through **one bus**, like a one-lane road.",
            "كل شيء يمر عبر **ناقل واحد**، مثل طريق بمسلك واحد."),
          T("Le processeur **attend** souvent : c'est le **goulot de Von Neumann**.",
            "The processor often **waits**: this is the **Von Neumann bottleneck**.",
            "المعالج **ينتظر** كثيرًا: هذا هو **عنق زجاجة فون نيومان**.")],
         pic=bars([(T("1 cycle du processeur", "1 processor cycle", "دورة واحدة للمعالج"), 0.5, "0.5 ns"),
                   (T("1 lecture en mémoire", "1 memory read", "قراءة واحدة من الذاكرة"), 60, "60 ns")], height=22)),
    text(T("Aujourd'hui : un peu des deux", "Today: a bit of both", "اليوم: قليل من الاثنين"),
         [T("Dans le processeur, le cache L1 a 2 parties : L1i et L1d.",
            "Inside the processor, the L1 cache has 2 parts: L1i and L1d.",
            "داخل المعالج، للذاكرة المخبئية \\LR{L1} جزءان: \\LR{L1i} و\\LR{L1d}."),
          T("L1i garde les instructions, L1d les données : c'est Harvard.",
            "L1i keeps instructions, L1d keeps data: this is Harvard.",
            "\\LR{L1i} تحفظ التعليمات و\\LR{L1d} المعطيات: هذا هارفارد.")],
         pic=diagram([("i", 46, 1.5, 30, "rose", "L1i"), ("d", 46, -12.5, 30, "menthe", "L1d"),
                      ("m", 118, -4.5, 36, "prune", T("Mémoire centrale", "Main memory", "الذاكرة المركزية"))],
                     [("i", "m", None, True), ("d", "m", None, True)],
                     frame=(18, 15, 74, -20, CPU_T))),
    quiz(T("Quel modèle ?", "Which model?", "أي نموذج؟"),
         [T("Un Arduino range son programme en Flash, ses données en SRAM.",
            "An Arduino keeps its program in Flash, its data in SRAM.",
            "يحفظ \\LR{Arduino} برنامجه في \\LR{Flash} ومعطياته في \\LR{SRAM}."),
          T("Von Neumann ou Harvard ?", "Von Neumann or Harvard?", "فون نيومان أم هارفارد؟")],
         T("**Harvard** : deux mémoires séparées.", "**Harvard**: two separate memories.", "**هارفارد**: ذاكرتان منفصلتان.")),

    # ---------------------------------------------------------- processeur
    text(T("Le processeur", "The processor", "المعالج"),
         [T("Le **processeur** (CPU) exécute les instructions.",
            "The **processor** (CPU) runs the instructions.",
            "**المعالج** (\\LR{CPU}) ينفّذ التعليمات."),
          T("Il lit une instruction, la comprend, puis l'exécute.",
            "It reads an instruction, understands it, then runs it.",
            "يقرأ تعليمة، ثم يفهمها، ثم ينفّذها."),
          T("Puis il passe à la suivante. Il recommence sans arrêt.",
            "Then it goes to the next one. It never stops.",
            "ثم ينتقل إلى التالية. ويعيد ذلك دون توقف.")],
         pic=chain([T("Lire", "Read", "يقرأ"), T("Comprendre", "Understand", "يفهم"),
                    T("Exécuter", "Run", "ينفّذ"), T("Suivante", "Next", "التالية")])),
    text(T("Les 3 parties du processeur", "The 3 parts of the processor", "الأجزاء الثلاثة للمعالج"),
         [T("**Unité de commande** (UC) : le chef. Elle donne les ordres.",
            "**Control unit** (CU): the boss. It gives the orders.",
            "**وحدة التحكم**: الرئيس. تعطي الأوامر."),
          T("**UAL** : la calculatrice. Elle fait +, -, ET, OU, comparer.",
            "**ALU**: the calculator. It does +, -, AND, OR, compare.",
            "**وحدة الحساب والمنطق**: الآلة الحاسبة. تجمع وتطرح وتقارن."),
          T("**Registres** : petites boîtes très rapides.",
            "**Registers**: small, very fast boxes.",
            "**السجلات**: علب صغيرة وسريعة جدًا.")],
         pic=diagram([("u", 30, -3, 34, "rose", T("Unité de commande", "Control unit", "وحدة التحكم")),
                      ("a", 74, -3, 30, "menthe", T("UAL", "ALU", "وحدة الحساب")),
                      ("r", 118, -3, 30, "soleil", T("Registres", "Registers", "السجلات"))],
                     [("u", "a", T("ordres", "orders", "أوامر"), False), ("a", "r", None, True)],
                     frame=(8, 11, 140, -13, CPU_T))),
    text(T("Qu'est-ce qu'un registre ?", "What is a register?", "ما هو السجل؟"),
         [T("Un **registre** est une petite boîte dans le processeur.",
            "A **register** is a small box inside the processor.",
            "**السجل** علبة صغيرة داخل المعالج."),
          T("Il garde un nombre pendant un calcul.",
            "It keeps a number during a calculation.",
            "يحفظ عددًا أثناء الحساب."),
          T("Il est beaucoup plus rapide que la mémoire. Exemples : AX, BX.",
            "It is much faster than memory. Examples: AX, BX.",
            "هو أسرع بكثير من الذاكرة. أمثلة: \\LR{AX}، \\LR{BX}.")],
         pic=boxes({"AX": "5", "BX": "3"})),
    run(T("UC, UAL et registres ensemble", "CU, ALU and registers together", "وحدة التحكم والحساب والسجلات معًا"),
        "mov ax, 5\nmov bx, 3\nadd ax, bx",
        [(1, {"AX": "5"}, None,
          T("L'UC lit l'ordre : mettre 5 dans AX.", "The CU reads the order: put 5 in AX.", "تقرأ وحدة التحكم الأمر: ضع 5 في \\LR{AX}.")),
         (2, {"BX": "3"}, None,
          T("Ordre suivant : mettre 3 dans BX.", "Next order: put 3 in BX.", "الأمر التالي: ضع 3 في \\LR{BX}.")),
         (3, {}, None,
          T("`add` veut dire additionner. L'UC appelle l'UAL.", "`add` means add. The CU calls the ALU.", "`add` تعني اجمع. وحدة التحكم تنادي وحدة الحساب.")),
         (3, {"AX": "8"}, None,
          T("L'UAL calcule `5 + 3 = 8`. Le résultat va dans AX.", "The ALU computes `5 + 3 = 8`. The result goes in AX.", "وحدة الحساب تحسب `5 + 3 = 8`. النتيجة في \\LR{AX}."))],
        intro=T("Un petit aperçu : 3 instructions du 8086.",
                "A small preview: 3 instructions of the 8086.",
                "لمحة صغيرة: 3 تعليمات من \\LR{8086}.")),
    text(T("L'horloge", "The clock", "الساعة"),
         [T("À chaque top (un **cycle**), le processeur avance d'une étape.",
            "At each tick (a **cycle**), the processor does one step.",
            "في كل نبضة (**دورة**) يتقدّم المعالج خطوة واحدة."),
          T("**Fréquence** = tops par seconde. 1 GHz = 1 milliard de tops.",
            "**Frequency** = ticks per second. 1 GHz = 1 billion ticks.",
            "**التردد** = عدد النبضات في الثانية. \\LR{1 GHz} = مليار نبضة.")],
         pic=curve([("CLK", [p for k in range(4) for p in ((k, 0), (k, 1), (k + 0.5, 1), (k + 0.5, 0))] + [(4, 0)], "prune")],
                   T("temps (cycles)", "time (cycles)", "الزمن (دورات)"), T("signal", "signal", "الإشارة"),
                   4, 1.2, xticks=(1, 2, 3, 4), yticks=(0, 1), height=16, marks=False)),
    run(T("Durée d'un cycle à 2 GHz", "Length of one cycle at 2 GHz", "مدة دورة واحدة بتردد \\LR{2 GHz}"),
        "f = 2 GHz\nf = 2 000 000 000 ticks/s\nT = 1 / f\nT = 1 / 2 000 000 000 s\nT = 0.000 000 000 5 s\nT = 0.5 ns",
        [(1, {"f": "2 GHz"}, None,
          T("Le processeur tourne à 2 GHz.", "The processor runs at 2 GHz.", "يعمل المعالج بتردد \\LR{2 GHz}.")),
         (2, {"f": "2 000 000 000/s"}, None,
          T("G veut dire milliard : 2 milliards de tops par seconde.", "G means billion: 2 billion ticks per second.", "\\LR{G} تعني مليار: ملياري نبضة في الثانية.")),
         (3, {}, None,
          T("Durée d'un cycle : T = 1 divisé par f.", "Length of one cycle: T = 1 divided by f.", "مدة الدورة: \\LR{T} = 1 مقسوم على \\LR{f}.")),
         (4, {}, None,
          T("On remplace f par 2 milliards.", "We replace f with 2 billion.", "نعوّض \\LR{f} بملياري.")),
         (5, {"T": "0.0000000005 s"}, None,
          T("Le calcul donne un tout petit temps.", "The result is a very tiny time.", "النتيجة زمن صغير جدًا.")),
         (6, {"T": "0.5 ns"}, "T = 0.5 ns",
          T("1 ns = 1 milliardième de seconde. Donc T = 0,5 ns.", "1 ns = 1 billionth of a second. So T = 0.5 ns.", "\\LR{1 ns} = جزء من مليار من الثانية. إذن \\LR{T = 0.5 ns}."))],
        badge="calc"),
    quiz(T("Qui fait le calcul ?", "Who does the calculation?", "من يقوم بالحساب؟"),
         [T("Le processeur doit faire `12 + 7`.", "The processor must do `12 + 7`.", "على المعالج أن يحسب `12 + 7`."),
          T("Quelle partie fait l'addition ?", "Which part does the addition?", "أي جزء يقوم بالجمع؟")],
         T("L'**UAL** (unité arithmétique et logique).", "The **ALU** (arithmetic and logic unit).", "**وحدة الحساب والمنطق**.")),

    # ---------------------------------------------------------- mémoire
    text(T("La mémoire : des cases numérotées", "Memory: numbered cells", "الذاكرة: خانات مرقّمة"),
         [T("La **mémoire** est une longue suite de **cases**.",
            "**Memory** is a long row of **cells**.",
            "**الذاكرة** سلسلة طويلة من **الخانات**."),
          T("Chaque case garde un octet (8 bits).",
            "Each cell keeps one byte (8 bits).",
            "كل خانة تحفظ بايتًا واحدًا (8 بتات)."),
          T("Chaque case a un numéro : son **adresse**.",
            "Each cell has a number: its **address**.",
            "لكل خانة رقم: **عنوانها**.")],
         pic=boxes({"0000h": "41h", "0001h": "05h", "0002h": "F0h", "0003h": "...", "0004h": "..."})),
    text(T("Adresse et contenu", "Address and content", "العنوان والمحتوى"),
         [T("Attention : l'adresse n'est pas le contenu !",
            "Careful: the address is not the content!",
            "انتبه: العنوان ليس هو المحتوى!"),
          T("Comme une maison : son numéro, et les gens dedans.",
            "Like a house: its number, and the people inside.",
            "مثل البيت: رقمه، والناس الذين بداخله."),
          T("On écrit les adresses en hexadécimal : `0010h` (h = hexa).",
            "We write addresses in hexadecimal: `0010h` (h = hex).",
            "نكتب العناوين بالنظام الست عشري: `0010h`.")],
         pic=boxes({"0010h": "41h"})),
    run(T("Lire et écrire une case", "Reading and writing a cell", "قراءة خانة والكتابة فيها"),
        "mov byte ptr [0010h], 41h\nmov al, [0010h]\nmov byte ptr [0010h], 07h\nmov bl, [0010h]",
        [(1, {"[0010h]": "41h"}, None,
          T("**Écrire** : on met 41h dans la case `0010h`.", "**Write**: we put 41h in cell `0010h`.", "**كتابة**: نضع \\LR{41h} في الخانة `0010h`.")),
         (2, {"AL": "41h"}, None,
          T("**Lire** : AL reçoit une copie. La case garde 41h.", "**Read**: AL gets a copy. The cell keeps 41h.", "**قراءة**: يأخذ \\LR{AL} نسخة. الخانة تبقى \\LR{41h}.")),
         (3, {"[0010h]": "07h"}, None,
          T("Écrire encore : 07h remplace 41h. 41h est perdu.", "Write again: 07h replaces 41h. 41h is lost.", "نكتب مجددًا: \\LR{07h} تحل محل \\LR{41h}. ضاعت \\LR{41h}.")),
         (4, {"BL": "07h"}, None,
          T("Lire : BL reçoit 07h. AL garde toujours 41h.", "Read: BL gets 07h. AL still keeps 41h.", "قراءة: يأخذ \\LR{BL} القيمة \\LR{07h}. و\\LR{AL} يبقى \\LR{41h}."))],
        intro=T("Deux actions seulement : **lire** et **écrire**.",
                "Only two actions: **read** and **write**.",
                "عمليتان فقط: **القراءة** و**الكتابة**.")),
    text(T("Combien de cases ?", "How many cells?", "كم خانة؟"),
         [T("1 fil : 2 numéros (0 et 1). Chaque fil en plus **double**.",
            "1 wire: 2 numbers (0 and 1). Each extra wire **doubles** it.",
            "سلك واحد: رقمان (0 و1). كل سلك إضافي **يضاعف** العدد."),
          T("Avec n fils, on a `2^n` cases.",
            "With n wires, we get `2^n` cells.",
            "مع \\LR{n} سلكًا نحصل على `2^n` خانة.")],
         pic=bars([(T("1 fil", "1 wire", "سلك واحد"), 2, "2"), (T("2 fils", "2 wires", "سلكان"), 4, "4"),
                   (T("3 fils", "3 wires", "3 أسلاك"), 8, "8"), (T("4 fils", "4 wires", "4 أسلاك"), 16, "16"),
                   (T("5 fils", "5 wires", "5 أسلاك"), 32, "32")], height=22)),
    run(T("Les puissances de 2, pas à pas", "Powers of 2, step by step", "قوى العدد 2 خطوة بخطوة"),
        "1 wire  : 2 cells\n2 wires : 2 x 2 = 4 cells\n3 wires : 2 x 2 x 2 = 8 cells\n"
        "10 wires: 2^10 = 1024 cells\n20 wires: 2^20 = 1048576 cells",
        [(1, {"n": "1", "cells": "2"}, None,
          T("1 fil : la case 0 ou la case 1. Donc 2 cases.", "1 wire: cell 0 or cell 1. So 2 cells.", "سلك واحد: الخانة 0 أو الخانة 1. إذن خانتان.")),
         (2, {"n": "2", "cells": "4"}, None,
          T("2 fils : 00, 01, 10, 11. Donc 4 cases.", "2 wires: 00, 01, 10, 11. So 4 cells.", "سلكان: \\LR{00, 01, 10, 11}. إذن 4 خانات.")),
         (3, {"n": "3", "cells": "8"}, None,
          T("3 fils : on double encore. 8 cases.", "3 wires: we double again. 8 cells.", "3 أسلاك: نضاعف مرة أخرى. 8 خانات.")),
         (4, {"n": "10", "cells": "1024"}, "1 KiB",
          T("10 fils : 1024 cases. C'est 1 Kio.", "10 wires: 1024 cells. This is 1 KiB.", "10 أسلاك: 1024 خانة. أي \\LR{1 KiB}.")),
         (5, {"n": "20", "cells": "1048576"}, "1 MiB",
          T("20 fils : 1048576 cases. C'est 1 Mio.", "20 wires: 1048576 cells. This is 1 MiB.", "20 سلكًا: 1048576 خانة. أي \\LR{1 MiB}."))],
        badge="calc"),
    text(T("RAM et ROM", "RAM and ROM", "\\LR{RAM} و\\LR{ROM}"),
         [T("**RAM** : on peut lire et écrire. Elle est **volatile**.",
            "**RAM**: we can read and write. It is **volatile**.",
            "**\\LR{RAM}**: نقرأ ونكتب فيها. وهي **متطايرة**."),
          T("Volatile veut dire : sans courant, tout est perdu.",
            "Volatile means: without power, everything is lost.",
            "متطايرة تعني: دون كهرباء يضيع كل شيء."),
          T("**ROM** : lecture seule, rien n'est perdu. Exemple : le BIOS.",
            "**ROM**: read only, nothing is lost. Example: the BIOS.",
            "**\\LR{ROM}**: قراءة فقط، لا يضيع شيء. مثال: \\LR{BIOS}.")],
         pic=diagram([("r", 38, 0, 52, "rose", T("RAM sans courant : vide", "RAM without power: empty", "\\LR{RAM} دون كهرباء: فارغة")),
                      ("o", 110, 0, 52, "menthe", T("ROM sans courant : intacte", "ROM without power: intact", "\\LR{ROM} دون كهرباء: سليمة"))], [])),
    text(T("Les familles de mémoire", "Memory families", "عائلات الذاكرة"),
         [T("**DRAM** : pas chère. C'est la mémoire centrale (barrettes).",
            "**DRAM**: cheap. It is the main memory (memory sticks).",
            "**\\LR{DRAM}**: رخيصة. هي الذاكرة المركزية (الشرائح)."),
          T("**SRAM** : très rapide mais chère. Pour les registres et caches.",
            "**SRAM**: very fast but expensive. For registers and caches.",
            "**\\LR{SRAM}**: سريعة جدًا لكنها غالية. للسجلات والذاكرة المخبئية."),
          T("**Flash** : garde tout sans courant. Clés USB, SSD.",
            "**Flash**: keeps everything without power. USB keys, SSDs.",
            "**\\LR{Flash}**: تحفظ كل شيء دون كهرباء. مفاتيح \\LR{USB}، \\LR{SSD}.")]),
    text(T("Combien de temps pour lire ?", "How long to read?", "كم يدوم الوصول؟"),
         [T("Temps pour lire une donnée (échelle log : chaque trait = x 10).",
            "Time to read one data (log scale: each step = x 10).",
            "زمن قراءة معطى (سلّم لوغاريتمي: كل درجة = \\LR{x 10})."),
          T("Le SSD est environ 100000 fois plus lent qu'un registre !",
            "The SSD is about 100000 times slower than a register!",
            "\\LR{SSD} أبطأ من السجل بحوالي 100000 مرة!")],
         pic=bars([(T("registre", "register", "سجل"), 0.3, "0.3 ns"), ("L1 (SRAM)", 1, "1 ns"),
                   ("L2 (SRAM)", 4, "4 ns"), ("DRAM", 60, "60 ns"), ("SSD (Flash)", 1e5, "100000 ns")], log=True, height=19)),
    text(T("La hiérarchie mémoire", "The memory hierarchy", "هرمية الذاكرة"),
         [T("Rapide = petite et chère. Grande = lente et pas chère.",
            "Fast = small and expensive. Big = slow and cheap.",
            "السريعة = صغيرة وغالية. الكبيرة = بطيئة ورخيصة."),
          T("Alors on empile les mémoires : c'est la **hiérarchie**.",
            "So we stack the memories: this is the **hierarchy**.",
            "لذلك نرتّب الذواكر طبقات: هذه هي **الهرمية**.")],
         pic=pyramid([(T("Registres", "Registers", "السجلات"), 34, "prune",
                       T("le plus rapide : moins de 1 ns", "fastest: less than 1 ns", "الأسرع: أقل من \\LR{1 ns}")),
                      (T("Cache (SRAM)", "Cache (SRAM)", "المخبئية (\\LR{SRAM})"), 52, "rose",
                       T("de 1 à 10 ns", "1 to 10 ns", "من \\LR{1} إلى \\LR{10 ns}")),
                      (T("Mémoire centrale (DRAM)", "Main memory (DRAM)", "الذاكرة المركزية (\\LR{DRAM})"), 70, "menthe",
                       T("environ 60 ns", "about 60 ns", "حوالي \\LR{60 ns}")),
                      (T("Disque, SSD", "Disk, SSD", "القرص، \\LR{SSD}"), 88, "corail",
                       T("le plus grand, le plus lent", "biggest, slowest", "الأكبر والأبطأ"))])),
    quiz(T("Coupure de courant !", "Power cut!", "انقطاع الكهرباء!"),
         [T("Le courant s'arrête d'un coup.", "The power stops suddenly.", "تنقطع الكهرباء فجأة."),
          T("Que devient ce qui est dans la RAM ? Et sur le SSD ?",
            "What happens to what is in RAM? And on the SSD?",
            "ماذا يحدث لما في \\LR{RAM}؟ وما في \\LR{SSD}؟")],
         T("La RAM perd tout (volatile). Le SSD garde ses fichiers.",
           "RAM loses everything (volatile). The SSD keeps its files.",
           "\\LR{RAM} تفقد كل شيء (متطايرة). و\\LR{SSD} يحفظ ملفاته.")),

    # ---------------------------------------------------------- bus
    text(T("La largeur d'un bus", "The width of a bus", "عرض الناقل"),
         [T("Chaque fil transporte 1 bit. Sa **largeur** = son nombre de fils.",
            "Each wire carries 1 bit. Its **width** = its number of wires.",
            "كل سلك ينقل بتًا واحدًا. **عرضه** = عدد أسلاكه."),
          T("Un bus de 16 fils transporte 16 bits à la fois.",
            "A 16-wire bus carries 16 bits at once.",
            "ناقل من 16 سلكًا ينقل 16 بتًا دفعة واحدة.")],
         pic=wires(["0", "1", "0", "0", "0", "0", "0", "1"])),
    text(T("Les 3 bus", "The 3 buses", "النواقل الثلاثة"),
         [T("**Bus de données** : la valeur. Dans les deux sens.",
            "**Data bus**: the value. In both directions.",
            "**ناقل المعطيات**: القيمة. في الاتجاهين."),
          T("**Bus d'adresses** : le numéro de la case. Du processeur vers les autres.",
            "**Address bus**: the cell number. From the processor to the others.",
            "**ناقل العناوين**: رقم الخانة. من المعالج نحو الآخرين."),
          T("**Bus de contrôle** : les ordres (lire, écrire, horloge).",
            "**Control bus**: the orders (read, write, clock).",
            "**ناقل التحكم**: الأوامر (اقرأ، اكتب، الساعة).")],
         pic=buses()),
    run(T("Lire une case, pas à pas", "Reading a cell, step by step", "قراءة خانة خطوة بخطوة"),
        "; read the cell 0010h into AL\nmov al, [0010h]\n; 1) address bus <- 0010h\n"
        "; 2) control bus <- READ\n; 3) data bus    <- 41h\n; 4) AL          <- 41h",
        [(2, {"[0010h]": "41h"}, None,
          T("Le processeur veut lire la case `0010h`. Elle contient 41h.", "The processor wants cell `0010h`. It holds 41h.", "يريد المعالج قراءة الخانة `0010h`. فيها \\LR{41h}.")),
         (3, {"ADDR": "0010h"}, None,
          T("Étape 1 : il met l'adresse sur le bus d'adresses.", "Step 1: it puts the address on the address bus.", "الخطوة 1: يضع العنوان على ناقل العناوين.")),
         (4, {"CTRL": "READ"}, None,
          T("Étape 2 : il envoie l'ordre « lire » sur le bus de contrôle.", "Step 2: it sends the order \"read\" on the control bus.", "الخطوة 2: يرسل الأمر «اقرأ» على ناقل التحكم.")),
         (5, {"DATA": "41h"}, None,
          T("Étape 3 : la mémoire met 41h sur le bus de données.", "Step 3: memory puts 41h on the data bus.", "الخطوة 3: تضع الذاكرة \\LR{41h} على ناقل المعطيات.")),
         (6, {"AL": "41h"}, None,
          T("Étape 4 : le processeur range 41h dans AL. Fini !", "Step 4: the processor puts 41h in AL. Done!", "الخطوة 4: يضع المعالج \\LR{41h} في \\LR{AL}. انتهى!"))],
        intro=T("Les 3 bus travaillent ensemble.", "The 3 buses work together.", "النواقل الثلاثة تعمل معًا.")),
    text(T("Le bus d'adresses et la taille de la mémoire", "Address bus and memory size", "ناقل العناوين وحجم الذاكرة"),
         [T("Le 8086 a 20 fils d'adresse : `2^20` cases = 1 Mio.",
            "The 8086 has 20 address wires: `2^20` cells = 1 MiB.",
            "للمعالج \\LR{8086} عشرون سلك عنوان: `2^20` خانة = \\LR{1 MiB}."),
          T("Un processeur 32 bits : `2^32` cases = 4 Gio.",
            "A 32-bit processor: `2^32` cells = 4 GiB.",
            "معالج \\LR{32} بت: `2^32` خانة = \\LR{4 GiB}.")],
         pic=bars([(T("16 fils", "16 wires", "16 سلكًا"), 2**16, "64 KiB"), (T("20 fils (8086)", "20 wires (8086)", "20 سلكًا (\\LR{8086})"), 2**20, "1 MiB"),
                   (T("24 fils", "24 wires", "24 سلكًا"), 2**24, "16 MiB"), (T("32 fils", "32 wires", "32 سلكًا"), 2**32, "4 GiB")],
                  log=True, height=20)),
    quiz(T("À toi de compter", "Your turn to count", "دورك في العدّ"),
         [T("Un bus d'adresses a 16 fils. Combien de cases ?",
            "An address bus has 16 wires. How many cells?",
            "ناقل عناوين فيه 16 سلكًا. كم خانة؟")],
         T("`2^16 = 65536` cases, soit 64 Kio.", "`2^16 = 65536` cells, so 64 KiB.", "`2^16 = 65536` خانة، أي \\LR{64 KiB}.")),
    text(T("À retenir", "Remember", "تذكّر"),
         [T("Ordinateur = processeur + mémoire + entrées/sorties + bus.",
            "Computer = processor + memory + input/output + buses.",
            "الحاسوب = المعالج + الذاكرة + الإدخال/الإخراج + النواقل."),
          T("Von Neumann : une seule mémoire. Harvard : deux mémoires.",
            "Von Neumann: one memory. Harvard: two memories.",
            "فون نيومان: ذاكرة واحدة. هارفارد: ذاكرتان."),
          T("Processeur = UC + UAL + registres. Bus : données, adresses, contrôle.",
            "Processor = CU + ALU + registers. Buses: data, address, control.",
            "المعالج = تحكم + حساب + سجلات. النواقل: معطيات، عناوين، تحكم.")]),
]
