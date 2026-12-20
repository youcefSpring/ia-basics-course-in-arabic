"""Chapitre 4 : processeurs 32 et 64 bits (IA-32, x86-64).
Les sorties montrées sont réelles (asm_examples_en/ch4, gcc sous Linux x86-64).
Les valeurs de RAX des diapos « run » ont été vérifiées par asm en ligne."""
from gen import T, text, code, run, quiz, boxes, chain, raw, decision, bars, curve, timeline

NUM = 4
TITLE = T("Processeurs 32 et 64 bits", "32-bit and 64-bit processors",
          "معالجات \\LR{32} و\\LR{64} بت")
SUB = T("De l'IA-32 à l'AMD64, pas à pas",
        "From IA-32 to AMD64, step by step",
        "من IA-32 إلى AMD64، خطوة بخطوة")

# ------------------------------------------------------------------
# Dessins (identiques dans les 3 langues)
# ------------------------------------------------------------------
RAX_PIC = raw(
    "\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm,font=\\ttfamily\\small]"
    "\\draw[prune,thick,fill=lavande] (0,0) rectangle (128,8);"
    "\\draw[rose,thick,fill=blush] (64,0) rectangle (128,8);"
    "\\draw[menthe,thick,fill=brume] (96,0) rectangle (128,8);"
    "\\draw[menthe] (112,0) -- (112,8);"
    "\\node at (32,4) {63 \\dots{} 32}; \\node at (80,4) {31 \\dots{} 16};"
    "\\node at (104,4) {AH}; \\node at (120,4) {AL};"
    "\\draw[|<->|,prune,thick] (0,-3) -- node[below]{RAX (64)} (128,-3);"
    "\\draw[|<->|,rose,thick] (64,-11) -- node[below]{EAX (32)} (128,-11);"
    "\\draw[|<->|,menthe,thick] (96,11) -- node[above]{AX (16)} (128,11);"
    "\\end{tikzpicture}}\\end{center}")


def _simd_pic():
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm,font=\\ttfamily\\small]"]
    rows = [("xmm0", ["1.5", "2.0", "3.0", "4.0"], "lavande", 0),
            ("xmm1", ["10", "20", "30", "40"], "blush", -10),
            ("xmm0", ["11.5", "22.0", "33.0", "44.0"], "brume", -23)]
    for name, vals, col, y in rows:
        s.append(f"\\node[text=prune, font=\\ttfamily\\small\\bfseries] at (8,{y}) {{{name}}};")
        for i, v in enumerate(vals):
            s.append(f"\\node[draw=prune, fill={col}, minimum width=17mm, minimum height=7mm] "
                     f"at ({28 + i * 20},{y}) {{{v}}};")
    for i in range(4):
        s.append(f"\\node[text=rose, font=\\bfseries] at ({28 + i * 20},-5) {{+}};")
        s.append(f"\\draw[sahm] ({28 + i * 20},-14) -- ({28 + i * 20},-19);")
    s.append("\\node[text=prune, font=\\ttfamily\\bfseries] at (122,-10) {addps};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "".join(s)


SIMD_PIC = raw(_simd_pic())

REX_PIC = raw(
    "\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm,font=\\ttfamily]"
    + "".join(f"\\node[draw={'prune' if i < 4 else 'rose'}, fill={'lavande' if i < 4 else 'blush'}, "
              f"thick, minimum width=11mm, minimum height=8mm] at ({i * 12},0) {{{v}}};"
              for i, v in enumerate(["0", "1", "0", "0", "W", "R", "X", "B"]))
    + "\\draw[prune, very thick] (-5,-5) -- (41,-5);"
    "\\node[text=prune, font=\\small] at (18,-11) {0100 = 4h};"
    "\\draw[rose, very thick] (43,-5) -- (89,-5);"
    "\\node[text=rose, font=\\small] at (66,-11) {W = 1 : 64 bits};"
    "\\node[font=\\small, anchor=west] at (98,0) {48h = 0100 1000};"
    "\\end{tikzpicture}}\\end{center}")


def _lanes(L):
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm,font=\\ttfamily\\small]"]
    for row, (name, n, col, y) in enumerate([("XMM (128)", 4, "menthe", 0), ("YMM (256)", 8, "rose", -11)]):
        s.append(f"\\node[anchor=east, text=prune, font=\\ttfamily\\small\\bfseries] at (24,{y}) {{{name}}};")
        for i in range(n):
            s.append(f"\\node[draw={col}, fill={col}!15, thick, minimum width=13mm, minimum height=7mm] "
                     f"at ({32 + i * 14},{y}) {{float}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "".join(s)


LANES = raw(_lanes(None))


_STAGE_TXT = [T("IF : chercher", "IF: fetch", "جلب (\\LR{IF})"),
              T("ID : décoder", "ID: decode", "فك (\\LR{ID})"),
              T("EX : calculer", "EX: compute", "حساب (\\LR{EX})"),
              T("MEM : mémoire", "MEM: memory", "ذاكرة (\\LR{MEM})"),
              T("WB : écrire", "WB: write", "كتابة (\\LR{WB})")]


def STAGES(L):
    """5 étages reliés par des flèches (de droite à gauche en arabe)."""
    cols = ["prune", "rose", "menthe", "soleil", "corail"]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i, t in enumerate(_STAGE_TXT):
        p = i if L != "ar" else 4 - i
        s.append(f"\\node[draw={cols[i]}, fill={cols[i]}!12, thick, rounded corners=4pt, "
                 f"minimum width=22mm, minimum height=10mm, font=\\small] (s{i}) at ({p * 28},0) "
                 f"{{\\RTLt{{{t[L]}}}}};")
    for i in range(4):
        s.append(f"\\draw[sahm] (s{i}) -- (s{i + 1});")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "".join(s)


SUM_SRC = """.intel_syntax noprefix
.globl sum
sum:
    mov  rax, rdi        # rax <- a
    add  rax, rsi        # rax <- a + b
    ret                  # result in rax"""

SUM_C = """#include <stdio.h>
long sum(long a, long b);
int main(void) {
    long result = sum(5000000000, 7);
    printf("sum = %ld\\n", result);
    return 0;
}"""

TOTAL_SRC = """total:
    xor  rax, rax       # sum <- 0
    xor  rcx, rcx       # index <- 0
loop_start:
    cmp  rcx, rsi       # index < size ?
    jge  done
    add  rax, [rdi + rcx*8]
    inc  rcx
    jmp  loop_start
done:
    ret"""

TOTAL_C = """#include <stdio.h>
long total(long *array, long size);
int main(void) {
    long grades[5] = {12, 15, 9, 18, 6};
    printf("total = %ld\\n",
           total(grades, 5));
    return 0;
}"""

SSE_SRC = """.intel_syntax noprefix
.globl add4
add4:
    movups xmm0, [rdi]   # 4 floats of a
    movups xmm1, [rsi]   # 4 floats of b
    addps  xmm0, xmm1    # 4 additions
    movups [rdx], xmm0   # store results
    ret"""

AVX_SRC = """.intel_syntax noprefix
.globl add8
add8:
    vmovups ymm0, [rdi]        # 8 floats
    vaddps  ymm0, ymm0, [rsi]  # + 8 floats
    vmovups [rdx], ymm0        # 8 results
    vzeroupper
    ret"""

PIPE_SRC = """mov rax, [rdi]
add rbx, rcx
inc rdx
sub rsi, 8"""

LIFE_SRC = """mov rax, [rdi]
# IF : fetch the bytes at RIP
# ID : decode, read RDI
# EX : compute the address
# MEM: read 8 bytes in memory
# WB : write them into RAX"""

SLIDES = [
    # ---------------------------------------------------------------
    # 1. De 16 à 32 et 64 bits
    # ---------------------------------------------------------------
    text(T("Que veut dire « n bits » ?", "What does \"n bits\" mean?", "ماذا يعني «n بت»؟"),
         [T("Un **registre** est une petite boîte dans le processeur.",
            "A **register** is a small box inside the processor.",
            "**السجل** علبة صغيرة داخل المعالج."),
          T("Un processeur **n bits** a des boîtes de n bits.",
            "An **n-bit** processor has boxes of n bits.",
            "المعالج ذو **n بت** له علب من n بت."),
          T("Il calcule sur n bits en une seule fois.",
            "It computes on n bits in one go.",
            "يحسب على n بت دفعة واحدة.")],
         pic=boxes({"AX = 5": "0000 0000 0000 0101"})),
    text(T("Trois générations", "Three generations", "ثلاثة أجيال"),
         [T("Le 8086 a des boîtes de 16 bits.", "The 8086 has 16-bit boxes.",
            "المعالج 8086 له علب من 16 بت."),
          T("L'IA-32 a des boîtes de 32 bits. Le x86-64 : 64 bits.",
            "IA-32 has 32-bit boxes. x86-64 has 64 bits.",
            "المعالج IA-32 له علب من 32 بت، وx86-64 من 64 بت.")
],
         pic=bars([("8086", 16, "16"), ("IA-32", 32, "32"), ("x86-64", 64, "64")],
                  height=22)),
    text(T("Le plus grand nombre", "The biggest number", "أكبر عدد"),
         [T("Chaque fois qu'on double les bits, le plus grand nombre explose.",
            "Each time we double the bits, the biggest number explodes.",
            "كلما ضاعفنا عدد البتات، يكبر أكبر عدد كثيرًا."),
          T("L'échelle du dessin est **logarithmique** : ×10 à chaque cran.",
            "The chart scale is **logarithmic**: ×10 at each step.",
            "سلم الرسم **لوغاريتمي**: ×10 في كل درجة.")],
         pic=bars([(T("16 bits", "16 bits", "\\LR{16} بت"), 65535, "65535"), (T("32 bits", "32 bits", "\\LR{32} بت"), 4294967295, "4294967295"),
                   (T("64 bits", "64 bits", "\\LR{64} بت"), 1.8e19, "1.8e19")], log=True, height=22)),
    text(T("La mémoire qu'on peut utiliser", "The memory we can use", "الذاكرة التي يمكن استعمالها"),
         [T("8086 : 1 Mio. IA-32 : 4 Gio par programme.",
            "8086: 1 MiB. IA-32: 4 GiB per program.",
            "8086: 1 ميغابايت. IA-32: 4 جيغابايت لكل برنامج."),
          T("x86-64 : 256 Tio. C'est énorme ! (échelle logarithmique)",
            "x86-64: 256 TiB. That is huge! (log scale)",
            "x86-64: \\LR{256} تيرابايت. هذا ضخم! (سلم لوغاريتمي)")],
         pic=bars([("8086", 2**20, "1 MiB"), ("IA-32", 2**32, "4 GiB"),
                   ("x86-64", 2**48, "256 TiB")], log=True, height=22)),
    text(T("Pourquoi passer à 64 bits ?", "Why move to 64 bits?", "لماذا ننتقل إلى 64 بت؟"),
         [T("**Mémoire** : plus de limite de 4 Gio.",
            "**Memory**: no more 4 GiB limit.",
            "**الذاكرة**: لا حدّ عند 4 جيغابايت بعد الآن."),
          T("**Vitesse** : de grands nombres en une instruction, et 16 registres.",
            "**Speed**: big numbers in one instruction, and 16 registers.",
            "**السرعة**: أعداد كبيرة في تعليمة واحدة، و16 سجلًا."),
          T("**Compatibilité** : les vieux programmes marchent encore.",
            "**Compatibility**: old programs still work.",
            "**التوافق**: البرامج القديمة ما زالت تعمل.")],
         pic=bars([(T("registres IA-32", "IA-32 registers", "سجلات IA-32"), 8, "8"),
                   (T("registres x86-64", "x86-64 registers", "سجلات x86-64"), 16, "16")],
                  height=16, width=80)),
    quiz(T("Mémoire en 32 bits", "Memory in 32 bits", "الذاكرة في 32 بت"),
         [T("Un programme 32 bits peut utiliser combien de mémoire au plus ?",
            "At most, how much memory can a 32-bit program use?",
            "ما أقصى ذاكرة يستعملها برنامج 32 بت؟")],
         T("**4 Gio** (2 puissance 32 octets).", "**4 GiB** (2 to the power 32 bytes).",
           "**4 جيغابايت** (2 أس 32 بايت).")),
    text(T("Un peu d'histoire", "A bit of history", "قليل من التاريخ"),
         [T("Chaque nouveauté **ajoute** quelque chose, sans rien casser.",
            "Each new step **adds** something, without breaking anything.",
            "كل جديد **يضيف** شيئًا دون أن يكسر شيئًا."),
          T("SSE et AVX : calculer sur plusieurs nombres à la fois.",
            "SSE and AVX: compute on many numbers at once.",
            "SSE وAVX: الحساب على عدة أعداد في آن واحد.")],
         pic=chain([T("IA-32 (1985)", "IA-32 (1985)", "\\LR{IA-32 (1985)}"),
                    T("SSE (1999)", "SSE (1999)", "\\LR{SSE (1999)}"),
                    T("AMD64 (2003)", "AMD64 (2003)", "\\LR{AMD64 (2003)}"),
                    T("AVX (2011)", "AVX (2011)", "\\LR{AVX (2011)}")])),
    text(T("AMD64 gagne", "AMD64 wins", "AMD64 يفوز"),
         [T("2001 : l'Itanium d'Intel. Il ne lit pas les vieux programmes : échec.",
            "2001: Intel's Itanium. It cannot run old programs: failure.",
            "2001: معالج Itanium من Intel. لا يشغّل البرامج القديمة: فشل."),
          T("2003 : AMD fait un 64 bits **compatible** : AMD64.",
            "2003: AMD makes a **compatible** 64-bit design: AMD64.",
            "2003: صنعت AMD معالجًا 64 بت **متوافقًا**: AMD64.")
],
         pic=decision(T("Lit les vieux programmes ?", "Runs old programs?", "يشغّل البرامج القديمة؟"),
                      T("AMD64 (2003) : succès, copié par Intel", "AMD64 (2003): success, copied by Intel",
                        "AMD64 نجح ونسخته Intel"),
                      T("Itanium (2001) : échec", "Itanium (2001): failure", "Itanium فشل"))),
    text(T("Les modes d'un x86-64", "The modes of an x86-64", "أنماط معالج x86-64"),
         [T("**Mode réel** : au démarrage, il agit comme un 8086.",
            "**Real mode**: at start-up, it acts like an 8086.",
            "**النمط الحقيقي**: عند التشغيل يعمل مثل 8086."),
          T("**Mode protégé** : programmes 32 bits, mémoire protégée.",
            "**Protected mode**: 32-bit programs, protected memory.",
            "**النمط المحمي**: برامج 32 بت وذاكرة محمية."),
          T("**Mode long** : programmes 64 bits (Linux, Windows).",
            "**Long mode**: 64-bit programs (Linux, Windows).",
            "**النمط الطويل**: برامج 64 بت (Linux وWindows).")],
         pic=chain([T("démarrage : réel", "start-up: real", "التشغيل: حقيقي"),
                    T("protégé (32 bits)", "protected (32 bits)", "محمي (\\LR{32} بت)"),
                    T("long (64 bits)", "long (64 bits)", "طويل (\\LR{64} بت)")])),

    # ---------------------------------------------------------------
    # 2. Les registres
    # ---------------------------------------------------------------
    text(T("AX grandit : EAX puis RAX", "AX grows: EAX then RAX", "AX يكبر: EAX ثم RAX"),
         [T("AX (16 bits) devient EAX (32 bits), puis RAX (64 bits).",
            "AX (16 bits) becomes EAX (32 bits), then RAX (64 bits).",
            "AX (16 بت) يصبح EAX (32 بت) ثم RAX (64 بت)."),
          T("Les petites boîtes sont **dans** la grande, à droite.",
            "The small boxes are **inside** the big one, on the right.",
            "العلب الصغيرة **داخل** الكبيرة، في جهة اليمين.")],
         pic=RAX_PIC),
    text(T("Un exemple de RAX", "An example of RAX", "مثال على RAX"),
         [T("RAX contient 16 chiffres hexadécimaux (8 octets).",
            "RAX holds 16 hexadecimal digits (8 bytes).",
            "يحمل RAX ستة عشر رقمًا ست عشريًا (8 بايتات)."),
          T("EAX = les 8 chiffres de droite. AX = les 4 derniers.",
            "EAX = the 8 digits on the right. AX = the last 4.",
            "EAX = الأرقام الثمانية على اليمين. AX = الأربعة الأخيرة."),
          T("AH et AL sont les deux octets de AX.",
            "AH and AL are the two bytes of AX.",
            "AH وAL هما بايتا AX.")],
         pic=boxes({"RAX": "1122334455667788", "EAX": "55667788", "AX": "7788",
                    "AH": "77", "AL": "88"})),
    run(T("On écrit dans les petites parties", "Writing into the small parts", "نكتب في الأجزاء الصغيرة"),
        "mov rax, 0x1122334455667788\nmov al, 0x99\nmov ax, 0x1234\nmov eax, 5",
        [(1, {"RAX": "1122334455667788", "EAX": "55667788", "AX": "7788", "AL": "88"}, None,
          T("RAX reçoit 8 octets. EAX, AX, AL en sont des parties.",
            "RAX gets 8 bytes. EAX, AX and AL are parts of it.",
            "يستقبل RAX ثمانية بايتات. EAX وAX وAL أجزاء منه.")),
         (2, {"RAX": "1122334455667799", "EAX": "55667799", "AX": "7799", "AL": "99"}, None,
          T("Seul AL change. Le reste de RAX ne bouge pas.",
            "Only AL changes. The rest of RAX does not move.",
            "يتغير AL وحده. باقي RAX لا يتغير.")),
         (3, {"RAX": "1122334455661234", "EAX": "55661234", "AX": "1234", "AL": "34"}, None,
          T("Seul AX (16 bits) change. Le haut reste.",
            "Only AX (16 bits) changes. The top stays.",
            "يتغير AX (16 بت) وحده. الجزء العلوي يبقى.")),
         (4, {"RAX": "0000000000000005", "EAX": "00000005", "AX": "0005", "AL": "05"}, None,
          T("Surprise ! Écrire EAX met des 0 dans le haut de RAX.",
            "Surprise! Writing EAX puts 0s in the top of RAX.",
            "مفاجأة! الكتابة في EAX تضع أصفارًا في أعلى RAX."))],
        intro=T("Valeurs vérifiées sur un vrai PC 64 bits.",
                "Values checked on a real 64-bit PC.",
                "قيم تم التحقق منها على حاسوب 64 بت حقيقي."),
        badge="x86-64"),
    text(T("La règle à retenir", "The rule to remember", "القاعدة التي نتذكرها"),
         [T("`mov eax, 5` met aussi à 0 les 32 bits du haut de RAX.",
            "`mov eax, 5` also clears the top 32 bits of RAX.",
            "`mov eax, 5` تصفّر أيضًا الـ 32 بت العليا من RAX."),
          T("`mov ax, 5` et `mov al, 5` ne touchent pas au reste.",
            "`mov ax, 5` and `mov al, 5` do not touch the rest.",
            "`mov ax, 5` و`mov al, 5` لا تلمسان الباقي."),
          T("Seule l'écriture en **32 bits** efface le haut.",
            "Only a **32-bit** write clears the top.",
            "الكتابة على **32 بت** وحدها تمسح الجزء العلوي.")]),
    quiz(T("Que vaut RAX ?", "What is RAX?", "كم يساوي RAX؟"),
         [T("RAX = `00000000FFFFFFFF`. On fait `mov al, 0`.",
            "RAX = `00000000FFFFFFFF`. We do `mov al, 0`.",
            "RAX = `00000000FFFFFFFF`. ننفذ `mov al, 0`."),
          T("Que vaut RAX maintenant ?", "What is RAX now?", "كم يساوي RAX الآن؟")],
         T("`00000000FFFFFF00` : seul AL (le dernier octet) change.",
           "`00000000FFFFFF00`: only AL (the last byte) changes.",
           "`00000000FFFFFF00`: يتغير AL وحده (آخر بايت).")),
    text(T("Huit nouveaux registres", "Eight new registers", "ثمانية سجلات جديدة"),
         [T("En 64 bits, on gagne **R8 à R15** : 16 registres en tout.",
            "In 64 bits, we get **R8 to R15**: 16 registers in total.",
            "في 64 بت نحصل على **R8 إلى R15**: 16 سجلًا في المجموع."),
          T("Eux aussi ont des parties : R8D (32), R8W (16), R8B (8).",
            "They also have parts: R8D (32), R8W (16), R8B (8).",
            "لها أيضًا أجزاء: R8D (32) وR8W (16) وR8B (8).")],
         pic=boxes({"R8": "64", "R8D": "32", "R8W": "16", "R8B": "8"})),
    text(T("Les autres registres", "The other registers", "السجلات الأخرى"),
         [T("Même idée : SI devient ESI puis RSI ; SP devient RSP.",
            "Same idea: SI becomes ESI then RSI; SP becomes RSP.",
            "نفس الفكرة: SI يصبح ESI ثم RSI، وSP يصبح RSP."),
          T("IP devient **RIP** : l'adresse de l'instruction suivante.",
            "IP becomes **RIP**: the address of the next instruction.",
            "IP يصبح **RIP**: عنوان التعليمة التالية."),
          T("Nouveaux : XMM (128 bits) et YMM (256 bits) pour SSE/AVX.",
            "New: XMM (128 bits) and YMM (256 bits) for SSE/AVX.",
            "جديد: XMM (128 بت) وYMM (256 بت) من أجل SSE وAVX.")],
         pic=boxes({"16": "SI SP BP IP", "32": "ESI ESP EBP EIP", "64": "RSI RSP RBP RIP"})),

    # ---------------------------------------------------------------
    # 3. Adressage
    # ---------------------------------------------------------------
    text(T("Fini les segments : la mémoire plate", "No more segments: flat memory", "وداعًا للمقاطع: الذاكرة المسطحة"),
         [T("8086 : adresse = segment × 16 + décalage. C'est compliqué.",
            "8086: address = segment × 16 + offset. It is complicated.",
            "8086: العنوان = المقطع × 16 + الإزاحة. هذا معقد."),
          T("32/64 bits : la mémoire est **un seul grand tableau** d'octets.",
            "32/64 bits: memory is **one big array** of bytes.",
            "في 32 و64 بت: الذاكرة **جدول واحد كبير** من البايتات."),
          T("Une adresse = un seul nombre. C'est le **modèle plat**.",
            "An address = one single number. This is the **flat model**.",
            "العنوان = عدد واحد فقط. هذا هو **النموذج المسطح**.")],
         pic=boxes({"8086": "1234h:0010h", "x86-64": "0000000000401000h"})),
    text(T("La forme d'une adresse", "The shape of an address", "شكل العنوان"),
         [T("adresse = **base** + **index** × **échelle** + **déplacement**",
            "address = **base** + **index** × **scale** + **displacement**",
            "العنوان = **القاعدة** + **الفهرس** × **السلم** + **الإزاحة**"),
          T("L'échelle = taille d'une case : 1, 2, 4 ou 8 octets.",
            "The scale = size of one item: 1, 2, 4 or 8 bytes.",
            "السلم = حجم الخانة: 1 أو 2 أو 4 أو 8 بايتات."),
          T("Un `long` fait 8 octets, donc échelle 8.",
            "A `long` is 8 bytes, so scale 8.",
            "حجم `long` هو 8 بايتات، إذن السلم 8.")],
         pic=chain([T("base", "base", "القاعدة"),
                    T("+ index × échelle", "+ index × scale", "+ الفهرس × السلم"),
                    T("+ déplacement", "+ displacement", "+ الإزاحة"),
                    T("= adresse", "= address", "= العنوان")])),
    run(T("Calculer une adresse", "Computing an address", "نحسب عنوانًا"),
        "# long t[4] starts at 1000h\n# rdi = 1000h, rcx = 2\nmov rax, [rdi + rcx*8]\n"
        "# step 1: rcx*8 = 2*8 = 16 = 10h\n# step 2: 1000h + 10h = 1010h\n# step 3: read 8 bytes at 1010h",
        [(1, {"RDI": "1000h"}, None,
          T("Un tableau de `long` commence à l'adresse 1000h.",
            "An array of `long` starts at address 1000h.",
            "جدول من نوع `long` يبدأ عند العنوان `1000h`.")),
         (2, {"RCX": "2"}, None,
          T("On veut la case numéro 2 (la 3e case).",
            "We want item number 2 (the 3rd item).",
            "نريد الخانة رقم 2 (الخانة الثالثة).")),
         (3, {}, None,
          T("Base = RDI, index = RCX, échelle = 8.",
            "Base = RDI, index = RCX, scale = 8.",
            "القاعدة = RDI، الفهرس = RCX، السلم = 8.")),
         (4, {"RCX*8": "10h"}, None,
          T("`2 × 8 = 16`, et 16 s'écrit 10h.", "`2 × 8 = 16`, and 16 is written 10h.",
            "`2 × 8 = 16`، و16 تُكتب `10h`.")),
         (5, {"address": "1010h"}, None,
          T("On ajoute la base : `1000h + 10h = 1010h`.",
            "We add the base: `1000h + 10h = 1010h`.",
            "نضيف القاعدة: `1000h + 10h = 1010h`.")),
         (6, {"RAX": "t[2]"}, None,
          T("RAX reçoit les 8 octets de `t[2]`.",
            "RAX gets the 8 bytes of `t[2]`.",
            "يستقبل RAX ثمانية بايتات `t[2]`."))],
        badge="x86-64"),
    code(T("Quatre formes utiles", "Four useful forms", "أربعة أشكال مفيدة"),
         [T("Presque tous les registres peuvent servir de base ou d'index.",
            "Almost every register can be a base or an index.",
            "كل السجلات تقريبًا تصلح قاعدةً أو فهرسًا.")],
         "# base + displacement\nmov eax, [rbp - 8]\n# base + index*scale\nmov rax, [rdi + rcx*8]\n"
         "# base + index*scale + disp\nmov eax, [rbx + rsi*4 + 16]\n# relative to RIP\nmov rax, [rip + counter]",
         badge="x86-64"),
    text(T("L'adressage relatif à RIP", "RIP-relative addressing", "العنونة النسبية إلى RIP"),
         [T("On écrit une distance : « 16 octets après RIP ».",
            "We write a distance: \"16 bytes after RIP\".",
            "نكتب مسافة: «16 بايتًا بعد RIP»."),
          T("Le programme peut être chargé **n'importe où** en mémoire.",
            "The program can be loaded **anywhere** in memory.",
            "يمكن تحميل البرنامج في **أي مكان** من الذاكرة.")],
         pic=boxes({"RIP": "401000h", "+ 16": "10h", "[rip + 16]": "401010h"})),
    quiz(T("À toi de calculer", "Your turn to compute", "دورك في الحساب"),
         [T("RDI = 1000h et RCX = 3. Quelle adresse lit `[rdi + rcx*8]` ?",
            "RDI = 1000h and RCX = 3. Which address does `[rdi + rcx*8]` read?",
            "RDI = `1000h` وRCX = 3. أي عنوان تقرأ `[rdi + rcx*8]`؟")],
         T("`3 × 8 = 24 = 18h`, donc `1000h + 18h = 1018h`.",
           "`3 × 8 = 24 = 18h`, so `1000h + 18h = 1018h`.",
           "`3 × 8 = 24 = 18h`، إذن `1000h + 18h = 1018h`.")),
    code(T("Somme d'un tableau : la fonction", "Sum of an array: the function", "مجموع جدول: الدالة"),
         [T("RDI = adresse du tableau, RSI = taille. Le résultat va dans RAX.",
            "RDI = array address, RSI = size. The result goes in RAX.",
            "RDI = عنوان الجدول، RSI = الحجم. النتيجة في RAX.")],
         TOTAL_SRC, badge="x86-64"),
    code(T("Somme d'un tableau : l'appel en C", "Sum of an array: the call in C", "مجموع جدول: الاستدعاء من C"),
         [T("Le C appelle notre fonction assembleur `total`.",
            "C calls our assembly function `total`.",
            "لغة C تستدعي دالتنا `total` المكتوبة بالمجمّع.")],
         TOTAL_C, "total = 60", badge="C"),
    run(T("La boucle, pas à pas", "The loop, step by step", "الحلقة خطوة بخطوة"),
        TOTAL_SRC,
        [(1, {"RDI": "t", "RSI": "5"}, None,
          T("Le C donne : RDI = adresse du tableau, RSI = 5.",
            "C gives: RDI = array address, RSI = 5.",
            "تعطي C: RDI = عنوان الجدول، RSI = 5.")),
         (2, {"RAX": "0"}, None, T("La somme commence à 0.", "The sum starts at 0.", "المجموع يبدأ من 0.")),
         (3, {"RCX": "0"}, None, T("L'index commence à 0.", "The index starts at 0.", "الفهرس يبدأ من 0.")),
         (5, {}, None, T("On compare RCX (0) et RSI (5).", "We compare RCX (0) and RSI (5).",
                         "نقارن RCX (0) مع RSI (5).")),
         (6, {}, None, T("0 est plus petit que 5 : pas de saut.", "0 is less than 5: no jump.",
                         "0 أصغر من 5: لا قفز.")),
         (7, {"t[rcx]": "12", "RAX": "12"}, None,
          T("Case `t + 0*8` = 12. `0 + 12 = 12`.", "Item `t + 0*8` = 12. `0 + 12 = 12`.",
            "الخانة `t + 0*8` = 12. `0 + 12 = 12`.")),
         (8, {"RCX": "1"}, None, T("RCX = 1 : on passe à la case suivante.", "RCX = 1: we go to the next item.",
                                   "RCX = 1: ننتقل إلى الخانة التالية.")),
         (9, {}, None, T("On remonte au début de la boucle.", "We go back to the start of the loop.",
                         "نعود إلى بداية الحلقة.")),
         (7, {"t[rcx]": "15", "RAX": "27"}, None,
          T("Tour 2 : `12 + 15 = 27`.", "Turn 2: `12 + 15 = 27`.", "الدورة 2: `12 + 15 = 27`.")),
         (7, {"RCX": "2", "t[rcx]": "9", "RAX": "36"}, None,
          T("Tour 3 : `27 + 9 = 36`.", "Turn 3: `27 + 9 = 36`.", "الدورة 3: `27 + 9 = 36`.")),
         (7, {"RCX": "3", "t[rcx]": "18", "RAX": "54"}, None,
          T("Tour 4 : `36 + 18 = 54`.", "Turn 4: `36 + 18 = 54`.", "الدورة 4: `36 + 18 = 54`.")),
         (7, {"RCX": "4", "t[rcx]": "6", "RAX": "60"}, None,
          T("Tour 5 : `54 + 6 = 60`.", "Turn 5: `54 + 6 = 60`.", "الدورة 5: `54 + 6 = 60`.")),
         (6, {"RCX": "5", "t[rcx]": None}, None,
          T("RCX = 5 = RSI : cette fois, `jge` saute à `done`.",
            "RCX = 5 = RSI: this time, `jge` jumps to `done`.",
            "RCX = 5 = RSI: هذه المرة تقفز `jge` إلى `done`.")),
         (11, {}, "total = 60",
          T("`ret` : on revient au C avec 60 dans RAX.",
            "`ret`: back to C with 60 in RAX.",
            "`ret`: نعود إلى C و60 في RAX."))],
        badge="x86-64"),

    # ---------------------------------------------------------------
    # 4. Jeu d'instructions
    # ---------------------------------------------------------------
    text(T("Même instruction, code différent", "Same instruction, different code", "نفس التعليمة، شفرة مختلفة"),
         [T("Le **code machine** = les octets que le processeur lit.",
            "The **machine code** = the bytes the processor reads.",
            "**شفرة الآلة** = البايتات التي يقرؤها المعالج."),
          T("En 64 bits, un octet de plus apparaît devant : 48.",
            "In 64 bits, one more byte appears in front: 48.",
            "في 64 بت يظهر بايت إضافي في المقدمة: 48."),
          T("Codes réels, donnés par l'assembleur `as`.",
            "Real codes, given by the assembler `as`.",
            "شفرات حقيقية أعطاها المجمّع `as`.")],
         pic=boxes({"mov eax, 5": "B8 05 00 00 00", "mov rax, 5": "48 C7 C0 05 00 00 00",
                    "add eax, ebx": "01 D8"})),
    text(T("Le préfixe REX", "The REX prefix", "البادئة REX"),
         [T("**REX** est un octet entre 40h et 4Fh, placé devant.",
            "**REX** is a byte between 40h and 4Fh, put in front.",
            "**REX** بايت بين `40h` و`4Fh`، يوضع في المقدمة."),
          T("Bit W = 1 : 64 bits. Les bits R, X, B ouvrent R8 à R15.",
            "Bit W = 1: 64 bits. Bits R, X, B open R8 to R15.",
            "البت W = 1: يعني 64 بت. البتات R وX وB تفتح R8 إلى R15.")],
         pic=REX_PIC),
    quiz(T("Devine le code", "Guess the code", "خمّن الشفرة"),
         [T("`add eax, ebx` donne `01 D8`.", "`add eax, ebx` gives `01 D8`.",
            "`add eax, ebx` تعطي `01 D8`."),
          T("Quel est le code de `add rax, rbx` ?", "What is the code of `add rax, rbx`?",
            "ما هي شفرة `add rax, rbx`؟")],
         T("`48 01 D8` : le même code, avec le préfixe REX 48 devant.",
           "`48 01 D8`: the same code, with the REX prefix 48 in front.",
           "`48 01 D8`: نفس الشفرة مع البادئة REX وهي 48 في المقدمة.")),
    text(T("Donner des paramètres à une fonction", "Giving parameters to a function", "نعطي وسائط لدالة"),
         [T("32 bits : tous les paramètres vont dans la **pile** (lent).",
            "32 bits: all parameters go on the **stack** (slow).",
            "في 32 بت: كل الوسائط توضع في **المكدس** (بطيء)."),
          T("64 bits : dans des **registres**, dans cet ordre (rapide).",
            "64 bits: in **registers**, in this order (fast).",
            "في 64 بت: في **السجلات** بهذا الترتيب (سريع)."),
          T("Le résultat revient dans **RAX**.", "The result comes back in **RAX**.",
            "النتيجة ترجع في **RAX**.")],
         pic=boxes({"1": "RDI", "2": "RSI", "3": "RDX", "4": "RCX", "5": "R8", "6": "R9"})),
    code(T("Une addition 64 bits : l'assembleur", "A 64-bit addition: the assembly", "جمع على 64 بت: المجمّع"),
         [T("`a` arrive dans RDI et `b` dans RSI.",
            "`a` arrives in RDI and `b` in RSI.",
            "`a` تصل في RDI و`b` في RSI."),
          T("On met le résultat dans RAX, puis `ret`.",
            "We put the result in RAX, then `ret`.",
            "نضع النتيجة في RAX ثم `ret`.")],
         SUM_SRC, badge="x86-64"),
    code(T("Une addition 64 bits : le C", "A 64-bit addition: the C side", "جمع على 64 بت: جهة C"),
         [T("5000000000 est plus grand que `4294967295` : il faut 64 bits.",
            "5000000000 is bigger than `4294967295`: we need 64 bits.",
            "5000000000 أكبر من `4294967295`: نحتاج إلى 64 بت."),
          T("Sortie réelle du programme :", "Real output of the program:",
            "المخرجات الحقيقية للبرنامج:")],
         SUM_C, "sum = 5000000007", badge="C"),
    run(T("L'appel, pas à pas", "The call, step by step", "الاستدعاء خطوة بخطوة"),
        SUM_SRC,
        [(3, {"RDI": "5000000000", "RSI": "7"}, None,
          T("Le C met `a` dans RDI et `b` dans RSI.",
            "C puts `a` in RDI and `b` in RSI.",
            "تضع C الوسيط `a` في RDI و`b` في RSI.")),
         (4, {"RAX": "5000000000"}, None,
          T("On copie `a` dans RAX.", "We copy `a` into RAX.", "ننسخ `a` في RAX.")),
         (5, {"RAX": "5000000007"}, None,
          T("`5000000000 + 7 = 5000000007`, en une instruction.",
            "`5000000000 + 7 = 5000000007`, in one instruction.",
            "`5000000000 + 7 = 5000000007` في تعليمة واحدة.")),
         (6, {}, "sum = 5000000007",
          T("`ret` : retour au C. Il lit RAX et l'affiche.",
            "`ret`: back to C. It reads RAX and prints it.",
            "`ret`: العودة إلى C. تقرأ RAX وتعرضه."))],
        badge="x86-64"),

    # SIMD
    text(T("SIMD : une instruction, plusieurs nombres", "SIMD: one instruction, many numbers", "SIMD: تعليمة واحدة، أعداد كثيرة"),
         [T("**SIMD** : une seule instruction fait plusieurs calculs.",
            "**SIMD**: one single instruction does many calculations.",
            "**SIMD**: تعليمة واحدة تقوم بعدة حسابات."),
          T("Ici : 4 additions en même temps.",
            "Here: 4 additions at the same time.",
            "هنا: 4 عمليات جمع في الوقت نفسه.")],
         pic=SIMD_PIC),
    text(T("Les registres XMM et YMM", "The XMM and YMM registers", "السجلات XMM وYMM"),
         [T("Un `float` (nombre à virgule) fait 32 bits.",
            "A `float` (decimal number) is 32 bits.",
            "حجم `float` (عدد عشري) هو 32 بت."),
          T("**SSE** : XMM a 128 bits, donc 4 `float`.",
            "**SSE**: XMM has 128 bits, so 4 `float`.",
            "**SSE**: السجل XMM فيه 128 بت، أي 4 من `float`."),
          T("**AVX** : YMM a 256 bits, donc 8 `float`.",
            "**AVX**: YMM has 256 bits, so 8 `float`.",
            "**AVX**: السجل YMM فيه 256 بت، أي 8 من `float`.")],
         pic=LANES),
    code(T("SSE : 4 additions d'un coup", "SSE: 4 additions at once", "SSE: أربع عمليات جمع دفعة واحدة"),
         [T("Le C donne a = 1.5, 2, 3, 4 et b = 10, 20, 30, 40.",
            "C gives a = 1.5, 2, 3, 4 and b = 10, 20, 30, 40.",
            "تعطي C: `a = 1.5, 2, 3, 4` و`b = 10, 20, 30, 40`.")],
         SSE_SRC, "11.5 22.0 33.0 44.0", badge="x86-64"),
    run(T("SSE, pas à pas", "SSE, step by step", "SSE خطوة بخطوة"),
        SSE_SRC,
        [(4, {"XMM0": "1.5 2.0 3.0 4.0"}, None,
          T("On charge les 4 nombres de `a` dans XMM0.",
            "We load the 4 numbers of `a` into XMM0.",
            "نحمّل أعداد `a` الأربعة في XMM0.")),
         (5, {"XMM1": "10 20 30 40"}, None,
          T("On charge les 4 nombres de `b` dans XMM1.",
            "We load the 4 numbers of `b` into XMM1.",
            "نحمّل أعداد `b` الأربعة في XMM1.")),
         (6, {"XMM0": "11.5 22.0 33.0 44.0"}, None,
          T("Une instruction, 4 additions : `1.5 + 10 = 11.5`...",
            "One instruction, 4 additions: `1.5 + 10 = 11.5`...",
            "تعليمة واحدة و4 عمليات جمع: `1.5 + 10 = 11.5`...")),
         (7, {}, None,
          T("On range les 4 résultats dans le tableau `r`.",
            "We store the 4 results in the array `r`.",
            "نخزّن النتائج الأربع في الجدول `r`.")),
         (8, {}, "11.5 22.0 33.0 44.0",
          T("Retour au C, qui affiche `r`.", "Back to C, which prints `r`.",
            "العودة إلى C التي تعرض `r`."))],
        badge="x86-64"),
    code(T("AVX : 8 additions d'un coup", "AVX: 8 additions at once", "AVX: ثماني عمليات جمع دفعة واحدة"),
         [T("Registres YMM, instructions en `v`. a = 1 à 8, b = 10 partout.",
            "YMM registers, `v` instructions. a = 1 to 8, b = 10 everywhere.",
            "سجلات YMM وتعليمات تبدأ بـ `v`. `a` من 1 إلى 8، و`b` = 10.")],
         AVX_SRC, "11 12 13 14 15 16 17 18", badge="x86-64"),
    text(T("Moins d'instructions", "Fewer instructions", "تعليمات أقل"),
         [T("Pour faire 8 additions de `float` :", "To do 8 `float` additions:",
            "للقيام بثماني عمليات جمع `float`:"),
          T("sans SIMD il faut 8 instructions, avec SSE 2, avec AVX 1 seule.",
            "without SIMD we need 8 instructions, with SSE 2, with AVX only 1.",
            "بدون SIMD نحتاج 8 تعليمات، ومع SSE اثنتين، ومع AVX واحدة فقط.")],
         pic=bars([(T("sans SIMD", "no SIMD", "بدون SIMD"), 8, "8"), ("SSE", 2, "2"), ("AVX", 1, "1")],
                  height=22, width=100)),
    quiz(T("Combien de calculs ?", "How many calculations?", "كم عملية حساب؟"),
         [T("Combien d'additions de `float` fait un seul `vaddps` sur YMM ?",
            "How many `float` additions does one `vaddps` on YMM do?",
            "كم عملية جمع `float` تنفذها `vaddps` واحدة على YMM؟")],
         T("**8** : 256 bits divisés par 32 bits.", "**8**: 256 bits divided by 32 bits.",
           "**8**: \\LR{256} بت مقسومة على \\LR{32} بت.")),

    # ---------------------------------------------------------------
    # 5. Pipeline
    # ---------------------------------------------------------------
    text(T("Le pipeline : une chaîne de montage", "The pipeline: an assembly line", "خط الأنابيب: خط تجميع"),
         [T("Pense au linge : laver, sécher, plier.",
            "Think of laundry: wash, dry, fold.",
            "فكّر في الغسيل: غسل، تجفيف، طي."),
          T("Pendant qu'un linge sèche, le suivant se lave déjà.",
            "While one load dries, the next one is already washing.",
            "بينما يجف غسيل، يُغسل الذي بعده."),
          T("Le **pipeline** fait pareil avec les instructions.",
            "The **pipeline** does the same with instructions.",
            "**خط الأنابيب** يفعل الشيء نفسه مع التعليمات.")]),
    text(T("Les 5 étages", "The 5 stages", "الطوابق الخمسة"),
         [T("Chaque instruction passe par 5 **étages**, l'un après l'autre.",
            "Each instruction goes through 5 **stages**, one after another.",
            "تمر كل تعليمة بخمسة **طوابق**، واحدًا بعد الآخر."),
          T("Chaque étage dure 1 **cycle** (un tic de l'horloge).",
            "Each stage takes 1 **cycle** (one tick of the clock).",
            "كل طابق يستغرق **دورة** واحدة (نبضة من الساعة).")],
         pic=STAGES),
    run(T("La vie de `mov rax, [rdi]`", "The life of `mov rax, [rdi]`", "حياة `mov rax, [rdi]`"),
        LIFE_SRC,
        [(1, {"RDI": "2000h", "[2000h]": "42", "RAX": "0"}, None,
          T("But : copier les 8 octets de l'adresse RDI dans RAX.",
            "Goal: copy the 8 bytes at address RDI into RAX.",
            "الهدف: نسخ 8 بايتات من العنوان RDI إلى RAX.")),
         (2, {"bytes": "48 8B 07"}, None,
          T("IF : le processeur lit 3 octets : 48 8B 07.",
            "IF: the processor reads 3 bytes: 48 8B 07.",
            "IF: يقرأ المعالج 3 بايتات: `48 8B 07`.")),
         (3, {}, None,
          T("ID : il comprend « MOV ». Il lit RDI = 2000h.",
            "ID: it understands \"MOV\". It reads RDI = 2000h.",
            "ID: يفهم «MOV». يقرأ RDI = `2000h`.")),
         (4, {"address": "2000h"}, None,
          T("EX : l'adresse est RDI, donc 2000h.",
            "EX: the address is RDI, so 2000h.",
            "EX: العنوان هو RDI، أي `2000h`.")),
         (5, {}, None,
          T("MEM : il lit les 8 octets à 2000h : la valeur 42.",
            "MEM: it reads the 8 bytes at 2000h: the value 42.",
            "MEM: يقرأ 8 بايتات عند `2000h`: القيمة 42.")),
         (6, {"RAX": "42"}, None,
          T("WB : 42 est écrit dans RAX. Fini !",
            "WB: 42 is written into RAX. Done!",
            "WB: تُكتب 42 في RAX. انتهى!"))],
        badge="x86-64"),
    text(T("ADD et JMP dans les étages", "ADD and JMP in the stages", "ADD وJMP في الطوابق"),
         [T("`add rax, rbx` : EX fait l'addition, WB écrit RAX.",
            "`add rax, rbx`: EX does the addition, WB writes RAX.",
            "`add rax, rbx`: يجمع EX، ويكتب WB في RAX."),
          T("Pour `add`, l'étage MEM ne fait rien.",
            "For `add`, the MEM stage does nothing.",
            "مع `add` لا يفعل الطابق MEM شيئًا."),
          T("`jmp loop_start` : EX change RIP. MEM et WB ne font rien.",
            "`jmp loop_start`: EX changes RIP. MEM and WB do nothing.",
            "`jmp loop_start`: يغيّر EX قيمة RIP. لا يفعل MEM وWB شيئًا.")]),
    run(T("Quatre instructions dans le pipeline", "Four instructions in the pipeline", "أربع تعليمات في خط الأنابيب"),
        PIPE_SRC,
        [(1, {"cycle": "1", "IF": "mov", "ID": "-", "EX": "-", "MEM": "-", "WB": "-"}, None,
          T("Cycle 1 : on va chercher `mov`.", "Cycle 1: we fetch `mov`.", "الدورة 1: نجلب `mov`.")),
         (2, {"cycle": "2", "IF": "add", "ID": "mov"}, None,
          T("Cycle 2 : `mov` est décodé, `add` est cherché.",
            "Cycle 2: `mov` is decoded, `add` is fetched.",
            "الدورة 2: تُفك `mov` وتُجلب `add`.")),
         (3, {"cycle": "3", "IF": "inc", "ID": "add", "EX": "mov"}, None,
          T("Cycle 3 : trois instructions travaillent en même temps.",
            "Cycle 3: three instructions work at the same time.",
            "الدورة 3: ثلاث تعليمات تعمل في الوقت نفسه.")),
         (4, {"cycle": "4", "IF": "sub", "ID": "inc", "EX": "add", "MEM": "mov"}, None,
          T("Cycle 4 : `sub` entre à son tour.", "Cycle 4: `sub` comes in too.",
            "الدورة 4: تدخل `sub` بدورها.")),
         (1, {"cycle": "5", "IF": "-", "ID": "sub", "EX": "inc", "MEM": "add", "WB": "mov"}, None,
          T("Cycle 5 : `mov` est terminée !", "Cycle 5: `mov` is finished!", "الدورة 5: انتهت `mov`!")),
         (2, {"cycle": "6", "ID": "-", "EX": "sub", "MEM": "inc", "WB": "add"}, None,
          T("Cycle 6 : `add` est terminée.", "Cycle 6: `add` is finished.", "الدورة 6: انتهت `add`.")),
         (3, {"cycle": "7", "EX": "-", "MEM": "sub", "WB": "inc"}, None,
          T("Cycle 7 : `inc` est terminée.", "Cycle 7: `inc` is finished.", "الدورة 7: انتهت `inc`.")),
         (4, {"cycle": "8", "MEM": "-", "WB": "sub"}, None,
          T("Cycle 8 : tout est fini. 8 cycles au lieu de `4 × 5 = 20`.",
            "Cycle 8: all done. 8 cycles instead of `4 × 5 = 20`.",
            "الدورة 8: انتهى الكل. 8 دورات بدل `4 × 5 = 20`."))],
        intro=T("Une étape = un cycle. En rose : l'instruction qui entre ou qui finit.",
                "Each step = one cycle. Pink line: the instruction coming in or finishing.",
                "كل خطوة = دورة. السطر الوردي: التعليمة التي تدخل أو تنتهي."),
        badge="x86-64"),
    text(T("Le chronogramme", "The timing chart", "المخطط الزمني"),
         [T("Le temps avance vers la droite : une colonne = un cycle.",
            "Time goes to the right: one column = one cycle.",
            "الزمن يتقدم نحو اليمين: كل عمود = دورة."),
          T("Au cycle 5 (en jaune), les 5 étages travaillent ensemble.",
            "At cycle 5 (in yellow), all 5 stages work together.",
            "في الدورة 5 (بالأصفر) تعمل الطوابق الخمسة معًا.")],
         pic=timeline([("mov rax, [rdi]", 1, ["IF", "ID", "EX", "MEM", "WB"]), ("add rbx, rcx", 2, ["IF", "ID", "EX", "MEM", "WB"]),
                       ("inc rdx", 3, ["IF", "ID", "EX", "MEM", "WB"]), ("sub rsi, 8", 4, ["IF", "ID", "EX", "MEM", "WB"])], 8, hl=5)),
    text(T("Le gain du pipeline", "What the pipeline gains", "ربح خط الأنابيب"),
         [T("Sans pipeline : `5 × n` cycles. Avec : `5 + (n - 1)` cycles.",
            "Without a pipeline: `5 × n` cycles. With: `5 + (n - 1)` cycles.",
            "بدون خط أنابيب: `5 × n` دورة. معه: `5 + (n - 1)` دورة."),
          T("Une fois plein, **une instruction finit à chaque cycle**.",
            "Once full, **one instruction finishes every cycle**.",
            "عندما يمتلئ، **تنتهي تعليمة في كل دورة**.")],
         pic=curve([(T("sans pipeline", "without pipeline", "بدون خط أنابيب"),
                     [(n, 5 * n) for n in range(0, 11)], "corail"),
                    (T("avec pipeline", "with pipeline", "مع خط الأنابيب"),
                     [(n, n + 4) for n in range(1, 11)], "menthe")],
                   T("instructions", "instructions", "التعليمات"), T("cycles", "cycles", "الدورات"),
                   10, 50, xticks=(2, 4, 6, 8, 10), yticks=(10, 20, 30, 40, 50), height=22)),
    text(T("Aléa de données", "Data hazard", "خطر البيانات"),
         [T("`add rax, rbx` a besoin du RAX lu par `mov` : elle **attend**.",
            "`add rax, rbx` needs the RAX loaded by `mov`: it **waits**.",
            "`add rax, rbx` تحتاج RAX الذي تقرؤه `mov`: إنها **تنتظر**."),
          T("Le résultat passe **directement** de MEM à EX : 1 seule bulle (--).",
            "The result goes **directly** from MEM to EX: only 1 bubble (--).",
            "تمر النتيجة **مباشرة** من MEM إلى EX: فقاعة واحدة فقط (--).")],
         pic=timeline([("mov rax, [rdi]", 1, ["IF", "ID", "EX", "MEM", "WB"]),
                       ("add rax, rbx", 2, ["IF", "ID", "--", "EX", "MEM", "WB"])], 7, hl=4)),
    text(T("Aléa de contrôle", "Control hazard", "خطر التحكم"),
         [T("Le saut `jne` est connu en EX. Deux instructions déjà chargées sont fausses.",
            "The jump `jne` is known in EX. Two fetched instructions are wrong.",
            "القفزة `jne` تُعرف في EX. تعليمتان مجلوبتان خاطئتان."),
          T("On les jette : 2 cycles perdus. Solution : **deviner** le saut (prédiction).",
            "We throw them away: 2 cycles lost. Fix: **guess** the jump (prediction).",
            "نرميهما: ضياع دورتين. الحل: **تخمين** القفزة (التنبؤ).")],
         pic=timeline([("jne loop_start", 1, ["IF", "ID", "EX", "MEM", "WB"]), ("mov rbx, 1 (x)", 2, ["IF", "ID", "--"]),
                       ("ret (x)", 3, ["IF", "--"]), ("loop_start: ...", 4, ["IF", "ID", "EX", "MEM", "WB"])], 8, hl=4)),
    text(T("Aléa structurel et processeurs actuels", "Structural hazard and today's CPUs", "الخطر البنيوي ومعالجات اليوم"),
         [T("**Structurel** : deux étages veulent la même chose. On la double.",
            "**Structural**: two stages want the same thing. We double it.",
            "**البنيوي**: طابقان يريدان الشيء نفسه. نضاعفه."),
          T("Aujourd'hui : 14 à 20 étages, plusieurs instructions par cycle.",
            "Today: 14 to 20 stages, several instructions per cycle.",
            "اليوم: من 14 إلى 20 طابقًا، وعدة تعليمات في كل دورة.")],
         pic=bars([(T("ce cours", "this course", "هذا الدرس"), 5, "5"),
                   (T("processeur actuel", "today's CPU", "معالج اليوم"), 17, "14-20")],
                  height=20, width=80)),
    quiz(T("Combien de cycles ?", "How many cycles?", "كم دورة؟"),
         [T("Pipeline à 5 étages, sans aléa : combien de cycles pour 10 instructions ?",
            "5-stage pipeline, no hazard: how many cycles for 10 instructions?",
            "خط أنابيب بخمسة طوابق بلا أخطار: كم دورة لـ 10 تعليمات؟")],
         T("`5 + 9 = 14` cycles (au lieu de `10 × 5 = 50`).",
           "`5 + 9 = 14` cycles (instead of `10 × 5 = 50`).",
           "`5 + 9 = 14` دورة (بدل `10 × 5 = 50`).")),
    text(T("À retenir", "Remember", "تذكّر"),
         [T("64 bits : 16 registres (RAX à R15), beaucoup de mémoire, modèle plat.",
            "64 bits: 16 registers (RAX to R15), lots of memory, flat model.",
            "64 بت: 16 سجلًا (RAX إلى R15)، ذاكرة كبيرة، نموذج مسطح."),
          T("Paramètres dans RDI, RSI... ; résultat dans RAX ; préfixe REX.",
            "Parameters in RDI, RSI...; result in RAX; REX prefix.",
            "الوسائط في RDI وRSI...؛ النتيجة في RAX؛ البادئة REX."),
          T("SSE/AVX : 4 ou 8 nombres d'un coup. Pipeline : 1 instruction par cycle.",
            "SSE/AVX: 4 or 8 numbers at once. Pipeline: 1 instruction per cycle.",
            "SSE وAVX: 4 أو 8 أعداد دفعة واحدة. خط الأنابيب: تعليمة كل دورة.")]),
]
