"""Chapitre 4 : Couche réseau (fr, en, ar)."""
from gen import T, text, code, run, comp, quiz, chain, mindmap, intro, md, tx, steps, cards, bars

NUM = 4
TITLE = T("La couche réseau", "The network layer", "طبقة الشبكة")
SUB = T("Adresses IP, sous-réseaux, IPv4 et IPv6, fragmentation, commutation et routage",
        "IP addresses, subnets, IPv4 and IPv6, fragmentation, switching and routing",
        "عناوين IP، الشبكات الفرعية، IPv4 و IPv6، التجزئة، التبديل والتوجيه")

BRAND_EXTRA = {}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]


def _t(v, L):
    return "\\RTLt{" + md(tx(v, L), L) + "}"


# ---------------------------------------------------------------- dessins
def ip_pic(L):
    """192.168.10.77 : 4 octets, puis la partie réseau et la partie machine (/24)."""
    oc = ["192", "168", "10", "77"]
    bi = ["11000000", "10101000", "00001010", "01001101"]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i in range(4):
        col = "prune" if i < 3 else "rose"
        x = i * 30
        s.append(f"\\node[draw={col}, fill={col}!12, thick, rounded corners=2pt, minimum width=26mm, minimum height=9mm, font=\\large\\ttfamily\\bfseries] at ({x},0) {{{oc[i]}}};")
        s.append(f"\\node[font=\\scriptsize\\ttfamily, text=gris, visible on=<2->] at ({x},-8) {{{bi[i]}}};")
    s.append("\\begin{scope}[visible on=<3->]")
    s.append("\\draw[prune, thick, decorate, decoration={brace, mirror, amplitude=2mm}] (-13,-12) -- (73,-12);")
    s.append("\\draw[rose, thick, decorate, decoration={brace, mirror, amplitude=2mm}] (77,-12) -- (103,-12);")
    s.append(f"\\node[font=\\small\\bfseries, text=prune] at (30,-18) {{{_t(T('partie réseau (24 bits)', 'network part (24 bits)', 'جزء الشبكة: 24 بت'), L)}}};")
    s.append(f"\\node[font=\\small\\bfseries, text=rose] at (90,-18) {{{_t(T('machine', 'host', 'الجهاز'), L)}}};")
    s.append("\\end{scope}")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


GRAPH = {"A": (0, 0), "B": (30, 14), "C": (30, -14), "D": (64, 12), "E": (94, -4)}
EDGES = [("A", "B", 2), ("A", "C", 5), ("B", "C", 1), ("B", "D", 4), ("C", "D", 1), ("C", "E", 6), ("D", "E", 2)]
PATH = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E")]


def graph_pic(L):
    """Le graphe de routeurs ; le meilleur chemin A -> E s'allume au fil des clics."""
    X = (lambda x: 94 - x) if L == "ar" else (lambda x: x)
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for a, b, c in EDGES:
        (xa, ya), (xb, yb) = GRAPH[a], GRAPH[b]
        s.append(f"\\draw[gris!60, thick] ({X(xa)},{ya}) -- node[fill=white, inner sep=1pt, font=\\small\\bfseries, text=encre] {{{c}}} ({X(xb)},{yb});")
    for k, (a, b) in enumerate(PATH, 2):
        (xa, ya), (xb, yb) = GRAPH[a], GRAPH[b]
        s.append(f"\\draw[corail, line width=2.4pt, visible on=<{k}->] ({X(xa)},{ya}) -- ({X(xb)},{yb});")
    for n, (x, y) in GRAPH.items():
        col = "menthe" if n == "A" else "prune"
        s.append(f"\\node[circle, fill={col}, text=white, font=\\bfseries, minimum size=8mm] at ({X(x)},{y}) {{{n}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


# ---------------------------------------------------------------- code
IP_RUN = {"fr": 'uint32_t ip = 0xC0A80A4D;    /* .77 */\nint n = 26;\nuint32_t masque = ~0u << (32 - n);\nuint32_t reseau = ip & masque;\nuint32_t diff = reseau | ~masque;\nprintf("reseau    .%u\\n", reseau & 255);\nprintf("diffusion .%u\\n", diff & 255);',
          "en": 'uint32_t ip = 0xC0A80A4D;    /* .77 */\nint n = 26;\nuint32_t mask = ~0u << (32 - n);\nuint32_t net = ip & mask;\nuint32_t bcast = net | ~mask;\nprintf("network   .%u\\n", net & 255);\nprintf("broadcast .%u\\n", bcast & 255);'}
IP_RUN["ar"] = IP_RUN["en"]
NM = {"fr": ("masque", "reseau", "diff"), "en": ("mask", "net", "bcast")}
NM["ar"] = NM["en"]
OUT1 = {"fr": "reseau    .64", "en": "network   .64", "ar": "network   .64"}
OUT2 = {"fr": "diffusion .127", "en": "broadcast .127", "ar": "broadcast .127"}


def ip_steps(L):
    m, r, d = NM[L]
    return [(1, {"ip": "192.168.10.77"}, None, T("L'adresse tient dans un seul entier de 32 bits.", "The address fits in one 32-bit integer.", "العنوان في عدد صحيح واحد من 32 بت.")),
            (2, {"n": "26"}, None, T("Le préfixe : 26 bits pour le réseau.", "The prefix: 26 bits for the network.", "البادئة: 26 بتًّا للشبكة.")),
            (3, {m: ".192"}, None, T("26 bits à 1 : `255.255.255.192`. Dernier octet `11000000`.", "26 bits set to 1: `255.255.255.192`. Last byte `11000000`.", "26 بتًّا بقيمة 1: `255.255.255.192`. آخر بايت `11000000`.")),
            (4, {r: ".64"}, None, T("ET : `01001101 & 11000000 = 01000000`, soit 64.", "AND: `01001101 & 11000000 = 01000000`, that is 64.", "`AND`: `01001101 & 11000000 = 01000000` أي 64.")),
            (5, {d: ".127"}, None, T("OU avec l'inverse du masque : `01111111`, soit 127.", "OR with the inverted mask: `01111111`, that is 127.", "`OR` مع عكس القناع: `01111111` أي 127.")),
            (6, None, OUT1[L], T("Réseau : `192.168.10.64`.", "Network: `192.168.10.64`.", "الشبكة: `192.168.10.64`")),
            (7, None, OUT2[L], T("Diffusion : `192.168.10.127`. Entre les deux : 62 machines.", "Broadcast: `192.168.10.127`. In between: 62 hosts.", "البث: `192.168.10.127`. بينهما 62 جهازًا."))]


SUBN = {"fr": "uint32_t base = 0xC0A80A00;  /* .0 */\nfor (int i = 0; i < 4; i++) {\n    uint32_t r = base + i * 64;\n    printf(\"192.168.10.%u/26\\n\", r & 255);\n}"}
SUBN["en"] = SUBN["ar"] = SUBN["fr"]
SUBN_OUT = "192.168.10.0/26\n192.168.10.64/26\n192.168.10.128/26\n192.168.10.192/26"
FRAG = {"fr": "int reste = 4000 - 20;          /* donnees */\nint par = (1500 - 20) / 8 * 8;  /* 1480 */\nint off = 0;\nwhile (reste > 0) {\n    int part = reste > par ? par : reste;\n    reste -= part;\n    printf(\"%4d  %3d  MF=%d\\n\", part,\n           off / 8, reste > 0);\n    off += part;\n}",
        "en": "int left = 4000 - 20;           /* data */\nint per = (1500 - 20) / 8 * 8;  /* 1480 */\nint off = 0;\nwhile (left > 0) {\n    int part = left > per ? per : left;\n    left -= part;\n    printf(\"%4d  %3d  MF=%d\\n\", part,\n           off / 8, left > 0);\n    off += part;\n}"}
FRAG["ar"] = FRAG["en"]
FRAG_OUT = "1480    0  MF=1\n1480  185  MF=1\n1020  370  MF=0"

SLIDES = [
    # ---------------------------------------------- Prérequis
    comp(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), WORD,
         [[T("Paquet", "Packet", "الحزمة"), T("des données avec une adresse de départ et d'arrivée", "data with a start and an end address", "معطيات مع عنوان انطلاق وعنوان وصول")],
          [T("Routeur", "Router", "الموجّه"), T("l'appareil qui choisit la route entre deux réseaux", "the device that chooses the route between two networks", "الجهاز الذي يختار الطريق بين شبكتين")],
          [T("Saut (hop)", "Hop", "القفزة"), T("le passage d'un routeur au suivant", "going from one router to the next", "المرور من موجّه إلى التالي")]],
         widths=[0.25, 0.69]),
    comp(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), WORD,
         [[T("Binaire", "Binary", "الثنائي"), T("seulement 0 et 1 : `192 = 11000000`", "only 0 and 1: `192 = 11000000`", "0 و 1 فقط: `192 = 11000000`")],
          [T("Octet", "Byte", "البايت"), T("8 bits, de 0 à 255", "8 bits, from 0 to 255", "8 بتات، من 0 إلى 255")],
          [T("ET logique", "Logical AND", "و المنطقية"), T("1 seulement si les deux bits valent 1", "1 only if both bits are 1", "1 فقط إذا كان البتان 1")]],
         widths=[0.25, 0.69]),
    intro(T("La couche réseau", "The network layer", "طبقة الشبكة"),
          [(T("Adresser", "Address", "العنونة"), T("donner à chaque machine une adresse IP unique", "give each machine a unique IP address", "إعطاء كل جهاز عنوان IP فريدًا")),
           (T("Router", "Route", "التوجيه"), T("choisir la meilleure route à chaque routeur", "choose the best route at each router", "اختيار أفضل طريق عند كل موجّه"))],
          T("conduire un paquet d'un réseau à l'autre, jusqu'au bout du monde.", "carry a packet from network to network, to the other end of the world.", "إيصال حزمة من شبكة إلى أخرى حتى آخر العالم.")),
    mindmap(T("La couche réseau", "The network layer", "طبقة الشبكة"), T("Couche\nréseau", "Network\nlayer", "طبقة\nالشبكة"),
            [(T("Adressage", "Addressing", "العنونة"), T("adresse IP + masque", "IP address + mask", "عنوان IP + القناع"), "prune"),
             (T("IPv4 et IPv6", "IPv4 and IPv6", "IPv4 و IPv6"), T("le format du paquet", "the packet format", "شكل الحزمة"), "rose"),
             (T("Fragmentation", "Fragmentation", "التجزئة"), T("couper un gros paquet", "cut a big packet", "تقطيع حزمة كبيرة"), "soleil"),
             (T("Commutation", "Switching", "التبديل"), T("datagramme ou circuit virtuel", "datagram or virtual circuit", "الرزمة أو الدارة الافتراضية"), "menthe"),
             (T("Routage", "Routing", "التوجيه"), T("trouver le meilleur chemin", "find the best path", "إيجاد أفضل مسار"), "corail")],
            layout="radial"),

    # ---------------------------------------------- 1. Adresses
    intro(T("L'adresse IPv4", "The IPv4 address", "عنوان IPv4"),
          [(T("Adresse IPv4", "IPv4 address", "عنوان IPv4"), T("un nombre de **32 bits**", "a **32-bit** number", "عدد من **32 بت**")),
           (T("Notation pointée", "Dotted notation", "الكتابة النقطية"), T("4 octets en décimal, séparés par des points", "4 bytes in decimal, separated by dots", "4 بايتات بالعشري تفصلها نقاط"))],
          T("une adresse = une partie **réseau** + une partie **machine**.", "an address = a **network** part + a **host** part.", "العنوان = جزء **الشبكة** + جزء **الجهاز**.")),
    text(T("Lire une adresse IP", "Reading an IP address", "قراءة عنوان IP"),
         [T("« Rue Didouche Mourad, n° 77 » : la rue = le réseau, le numéro = la machine.", "Like \"Didouche Mourad street, no. 77\": street = network, number = host.", "مثل «شارع ديدوش مراد، رقم 77»: الشارع = الشبكة، الرقم = الجهاز.")],
         pic=ip_pic),
    comp(T("Les classes d'adresses", "Address classes", "أصناف العناوين"), [T("Classe", "Class", "الصنف"), T("1er octet", "1st byte", "البايت الأول"), T("Masque, usage", "Mask, use", "القناع، الاستعمال")],
         [[T("A", "A", "A"), T("1 à 126 (`0...`)", "1 to 126 (`0...`)", "من 1 إلى 126 `0...`"), T("`/8` : très grands réseaux", "`/8`: very large networks", "`/8`: شبكات كبيرة جدًّا")],
          [T("B", "B", "B"), T("128 à 191 (`10...`)", "128 to 191 (`10...`)", "من 128 إلى 191 `10...`"), T("`/16` : réseaux moyens", "`/16`: medium networks", "`/16`: شبكات متوسطة")],
          [T("C", "C", "C"), T("192 à 223 (`110...`)", "192 to 223 (`110...`)", "من 192 إلى 223 `110...`"), T("`/24` : 254 machines", "`/24`: 254 hosts", "`/24`: 254 جهازًا")]],
         lines=[T("Classe D (224 à 239) : multidiffusion. Classe E (240 à 255) : réservée.", "Class D (224 to 239): multicast. Class E (240 to 255): reserved.", "الصنف D من 224 إلى 239: البث الجماعي. الصنف E من 240 إلى 255: محجوز.")]),
    comp(T("Des adresses spéciales", "Special addresses", "عناوين خاصة"), [T("Adresse", "Address", "العنوان"), T("Rôle", "Role", "الدور")],
         [[T("`127.0.0.1`", "`127.0.0.1`", "`127.0.0.1`"), T("la **boucle locale** : ta propre machine (localhost)", "the **loopback**: your own machine (localhost)", "**الحلقة المحلية**: جهازك نفسه")],
          [T("`192.168.0.0/16`, `10.0.0.0/8`", "`192.168.0.0/16`, `10.0.0.0/8`", "`192.168.0.0/16` و `10.0.0.0/8`"), T("adresses **privées** : chez toi, à l'université, jamais sur Internet", "**private** addresses: at home, at university, never on the Internet", "عناوين **خاصة**: في البيت والجامعة، لا تمر على الإنترنت")],
          [T("bits machine à 0 / à 1", "host bits all 0 / all 1", "بتات الجهاز كلها 0 أو كلها 1"), T("l'adresse du **réseau** / la **diffusion**", "the **network** address / the **broadcast**", "عنوان **الشبكة** / **البث العام**")]],
         widths=[0.34, 0.6]),
    intro(T("Le masque et la notation CIDR", "The mask and CIDR notation", "القناع وكتابة CIDR"),
          [(T("Masque", "Mask", "القناع"), T("des 1 pour le réseau, puis des 0 pour la machine", "1s for the network, then 0s for the host", "واحدات للشبكة ثم أصفار للجهاز")),
           (T("CIDR", "CIDR", "CIDR"), T("`/26` = 26 bits à 1 = `255.255.255.192`", "`/26` = 26 bits set = `255.255.255.192`", "`/26` = 26 بتًّا بقيمة 1 = `255.255.255.192`"))],
          T("le masque dit où s'arrête le réseau et où commence la machine.", "the mask says where the network ends and the host starts.", "القناع يحدد أين تنتهي الشبكة وأين يبدأ الجهاز.")),
    steps(T("Les trois calculs à connaître", "The three calculations to know", "الحسابات الثلاثة"),
          [("prune", T("Réseau", "Network", "الشبكة"), T("adresse **ET** masque", "address **AND** mask", "العنوان `AND` القناع")),
           ("rose", T("Diffusion", "Broadcast", "البث"), T("réseau **OU** (NON masque)", "network **OR** (NOT mask)", "الشبكة `OR` عكس القناع")),
           ("menthe", T("Machines", "Hosts", "الأجهزة"), T("`2^(32-n) - 2`", "`2^(32-n) - 2`", "`2^(32-n) - 2`"))],
          note=T("On enlève 2 : l'adresse du réseau et la diffusion.", "We remove 2: the network address and the broadcast.", "نحذف 2: عنوان الشبكة وعنوان البث.")),
    comp(T("Le C parle binaire", "C speaks binary", "لغة C تتكلم الثنائي"), [T("En C", "In C", "في C"), T("Nom", "Name", "الاسم"), T("Exemple sur 4 bits", "Example on 4 bits", "مثال على 4 بتات")],
         [[T("`a & b`", "`a & b`", "`a & b`"), T("ET bit à bit", "bitwise AND", "`AND` بتًّا ببت"), T("`1100 & 1010 = 1000`", "`1100 & 1010 = 1000`", "`1100 & 1010 = 1000`")],
          [T("`a | b`", "`a | b`", "`a | b`"), T("OU bit à bit", "bitwise OR", "`OR` بتًّا ببت"), T("`1100 | 1010 = 1110`", "`1100 | 1010 = 1110`", "`1100 | 1010 = 1110`")],
          [T("`~a`, `a << n`", "`~a`, `a << n`", "`~a` و `a << n`"), T("inverser, décaler à gauche", "invert, shift left", "العكس، الإزاحة إلى اليسار"), T("`~1100 = 0011`, `0011 << 2 = 1100`", "`~1100 = 0011`, `0011 << 2 = 1100`", "`~1100 = 0011` و `0011 << 2 = 1100`")]]),
    run(T("Le PC de Yasmine : 192.168.10.77/26", "Yasmine's PC: 192.168.10.77/26", "حاسوب ياسمين: 192.168.10.77/26"), IP_RUN,
        {L: ip_steps(L) for L in ("fr", "en", "ar")},
        intro=T("Seul le dernier octet change : les trois premiers octets du masque valent 255.", "Only the last byte changes: the first three mask bytes are 255.", "يتغير آخر بايت فقط: البايتات الثلاثة الأولى للقناع تساوي 255."), badge="C"),

    # ---------------------------------------------- 2. Sous-réseaux
    intro(T("Les sous-réseaux", "Subnets", "الشبكات الفرعية"),
          [(T("Sous-réseau", "Subnet", "الشبكة الفرعية"), T("une partie d'un réseau", "a part of a network", "جزء من شبكة")),
           (T("Emprunter k bits", "Borrow k bits", "استعارة k بت"), T("prendre k bits à la machine donne `2^k` sous-réseaux", "taking k bits from the host gives `2^k` subnets", "أخذ k بت من الجهاز يعطي `2^k` شبكة فرعية"))],
          T("un problème dans un service ne gêne plus les autres.", "a problem in one department no longer disturbs the others.", "مشكلة في مصلحة لا تزعج المصالح الأخرى.")),
    text(T("L'ENSB découpe son réseau", "ENSB splits its network", "ENSB تقسّم شبكتها"),
         [T("L'ENSB a `192.168.10.0/24` et veut **4 réseaux**, un par service.", "ENSB has `192.168.10.0/24` and wants **4 networks**, one per department.", "لدى ENSB الشبكة `192.168.10.0/24` وتريد **4 شبكات**، واحدة لكل مصلحة."),
          T("4 = `2^2` : on emprunte 2 bits, le masque passe de `/24` à `/26`.", "4 = `2^2`: borrow 2 bits, the mask goes from `/24` to `/26`.", "`4 = 2^2`: نستعير بتين، فيصبح القناع `/26` بدل `/24`."),
          T("Chaque sous-réseau : 64 adresses, donc 62 machines.", "Each subnet: 64 addresses, so 62 hosts.", "كل شبكة فرعية: 64 عنوانًا، أي 62 جهازًا.")],
         pic=chain([T("Informatique `.0/26`", "CS `.0/26`", "الإعلام الآلي `.0/26`"), T("Biologie `.64/26`", "Biology `.64/26`", "الأحياء `.64/26`"), T("Administration `.128/26`", "Admin `.128/26`", "الإدارة `.128/26`"), T("Wi-Fi `.192/26`", "Wi-Fi `.192/26`", "Wi-Fi `.192/26`")],
                   ["prune", "menthe", "soleil", "rose"])),
    code(T("Les 4 sous-réseaux en C", "The 4 subnets in C", "الشبكات الفرعية الأربع بلغة C"),
         [T("Chaque sous-réseau commence 64 adresses après le précédent.", "Each subnet starts 64 addresses after the previous one.", "كل شبكة فرعية تبدأ بعد 64 عنوانًا من السابقة.")],
         SUBN, SUBN_OUT, badge="C"),

    # ---------------------------------------------- 3. IPv4 / IPv6
    intro(T("Le paquet IP", "The IP packet", "حزمة IP"),
          [(T("En-tête", "Header", "الترويسة"), T("l'enveloppe du paquet : 20 octets minimum en IPv4", "the packet's envelope: at least 20 bytes in IPv4", "ظرف الحزمة: 20 بايتًا على الأقل في IPv4")),
           (T("TTL", "TTL", "TTL"), T("durée de vie : chaque routeur enlève 1", "time to live: each router takes away 1", "مدة الحياة: كل موجّه ينقص 1"))],
          T("les routeurs lisent seulement l'en-tête, jamais les données.", "routers read only the header, never the data.", "الموجّهات تقرأ الترويسة فقط، لا المعطيات.")),
    comp(T("Les champs importants", "The important fields", "الحقول المهمة"), [T("Champ", "Field", "الحقل"), T("Rôle", "Role", "الدور")],
         [[T("TTL", "TTL", "TTL"), T("chaque routeur enlève 1 ; à 0, le paquet est détruit (pas de boucle infinie)", "each router takes away 1; at 0 the packet is destroyed (no endless loop)", "كل موجّه ينقص 1؛ عند 0 تُتلف الحزمة، فلا حلقة لا نهائية")],
          [T("Protocole", "Protocol", "البروتوكول"), T("à qui donner les données : 6 = TCP, 17 = UDP, 1 = ICMP", "who gets the data: 6 = TCP, 17 = UDP, 1 = ICMP", "لمن تُعطى المعطيات: 6 = TCP و 17 = UDP و 1 = ICMP")],
          [T("Adresses", "Addresses", "العناوين"), T("source et destination, 32 bits chacune", "source and destination, 32 bits each", "المصدر والوجهة، 32 بت لكل منهما")]],
         lines=[T("Et aussi : version, longueur, identification, offset, somme de contrôle.", "Also: version, length, identification, offset, checksum.", "وأيضًا: الإصدار، الطول، المعرّف، الإزاحة، مجموع التحقق.")], widths=[0.22, 0.72]),
    steps(T("Pourquoi IPv6 ?", "Why IPv6?", "لماذا IPv6؟"),
          [("prune", T("Adresse complète", "Full address", "العنوان الكامل"), T("`2001:0db8:0000:0000:`\n`0000:ff00:0042:8329`", "`2001:0db8:0000:0000:`\n`0000:ff00:0042:8329`", "`2001:0db8:0000:0000:`\n`0000:ff00:0042:8329`")),
           ("rose", T("Zéros de tête enlevés", "Leading zeros removed", "حذف أصفار البداية"), T("`2001:db8:0:0:`\n`0:ff00:42:8329`", "`2001:db8:0:0:`\n`0:ff00:42:8329`", "`2001:db8:0:0:`\n`0:ff00:42:8329`")),
           ("menthe", T("Un seul `::`", "A single `::`", "`::` مرة واحدة"), T("`2001:db8::`\n`ff00:42:8329`", "`2001:db8::`\n`ff00:42:8329`", "`2001:db8::`\n`ff00:42:8329`"))],
          lines=[T("IPv4 : 4,3 milliards d'adresses, épuisées. IPv6 : **128 bits**, en hexadécimal.", "IPv4: 4.3 billion addresses, all used. IPv6: **128 bits**, in hexadecimal.", "IPv4: حوالي 4.3 مليار عنوان، نفدت. IPv6: **128 بت** بالست عشري.")]),
    comp(T("IPv4 ou IPv6 ?", "IPv4 or IPv6?", "IPv4 أم IPv6؟"), [T("Point", "Point", "النقطة"), T("IPv4", "IPv4", "IPv4"), T("IPv6", "IPv6", "IPv6")],
         [[T("Adresse", "Address", "العنوان"), T("32 bits : `192.168.1.10`", "32 bits: `192.168.1.10`", "32 بت: `192.168.1.10`"), T("128 bits : `2001:db8::1`", "128 bits: `2001:db8::1`", "128 بت: `2001:db8::1`")],
          [T("En-tête", "Header", "الترويسة"), T("20 à 60 octets, 12 champs", "20 to 60 bytes, 12 fields", "من 20 إلى 60 بايتًا، 12 حقلًا"), T("40 octets fixes, 8 champs", "fixed 40 bytes, 8 fields", "40 بايتًا ثابتة، 8 حقول")],
          [T("Fragmentation", "Fragmentation", "التجزئة"), T("par les routeurs", "by the routers", "تقوم بها الموجّهات"), T("seulement par l'émetteur", "only by the sender", "يقوم بها المرسل فقط")]],
         lines=[T("La boucle locale IPv6 est `::1`, comme `127.0.0.1` en IPv4.", "The IPv6 loopback is `::1`, like `127.0.0.1` in IPv4.", "الحلقة المحلية في IPv6 هي `::1` مثل `127.0.0.1` في IPv4.")]),

    # ---------------------------------------------- 4. Fragmentation
    intro(T("La fragmentation", "Fragmentation", "التجزئة"),
          [(T("MTU", "MTU", "MTU"), T("la plus grande trame d'un réseau : 1500 octets en Ethernet", "the largest frame of a network: 1500 bytes on Ethernet", "أكبر إطار في الشبكة: 1500 بايت في إيثرنت")),
           (T("Offset", "Offset", "الإزاحة"), T("la place du fragment, **en blocs de 8 octets**", "the fragment's place, **in blocks of 8 bytes**", "مكان الجزء، **بكتل من 8 بايتات**"))],
          T("un paquet trop gros est coupé ; seul le destinataire le recolle.", "a packet that is too big is cut; only the receiver rebuilds it.", "الحزمة الكبيرة جدًّا تُقطّع؛ والمستقبل وحده يعيد تجميعها.")),
    text(T("Un paquet de 4000 octets sur Ethernet", "A 4000-byte packet on Ethernet", "حزمة من 4000 بايت على إيثرنت"),
         [T("En-tête 20 octets : il reste 3980 octets de données.", "20-byte header: 3980 bytes of data are left.", "ترويسة من 20 بايتًا: يبقى 3980 بايتًا من المعطيات."),
          T("Par fragment : `1500 - 20 = 1480` octets (un multiple de 8).", "Per fragment: `1500 - 20 = 1480` bytes (a multiple of 8).", "لكل جزء: `1500 - 20 = 1480` بايتًا، وهو مضاعف لـ 8."),
          T("Offsets : `0`, `1480 / 8 = 185`, `2960 / 8 = 370`.", "Offsets: `0`, `1480 / 8 = 185`, `2960 / 8 = 370`.", "الإزاحات: `0` ثم `1480 / 8 = 185` ثم `2960 / 8 = 370`.")],
         pic=chain([T("4000 octets", "4000 bytes", "4000 بايت"), T("1480 (MF=1)", "1480 (MF=1)", "`1480 (MF=1)`"), T("1480 (MF=1)", "1480 (MF=1)", "`1480 (MF=1)`"), T("1020 (MF=0)", "1020 (MF=0)", "`1020 (MF=0)`")],
                   ["prune", "rose", "rose", "menthe"])),
    code(T("La fragmentation en C", "Fragmentation in C", "التجزئة بلغة C"),
         [T("`/ 8 * 8` : la division entière du C donne le plus grand multiple de 8.", "`/ 8 * 8`: C integer division gives the largest multiple of 8.", "`/ 8 * 8`: القسمة الصحيحة في C تعطي أكبر مضاعف لـ 8.")],
         FRAG, FRAG_OUT, badge="C"),

    # ---------------------------------------------- 5. Commutation de paquets
    intro(T("La commutation de paquets", "Packet switching", "تبديل الحزم"),
          [(T("Stocker et retransmettre", "Store and forward", "خزّن ثم أرسل"), T("le routeur garde le paquet un instant, puis le renvoie", "the router keeps the packet a moment, then forwards it", "الموجّه يحتفظ بالحزمة لحظة ثم يعيد إرسالها")),
           (T("Partage", "Sharing", "التقاسم"), T("la ligne n'est réservée pour personne", "the line is reserved for no one", "الخط ليس محجوزًا لأحد"))],
          T("le message est coupé en paquets qui partagent les lignes.", "the message is cut into packets that share the lines.", "الرسالة تُقطّع إلى حزم تتقاسم الخطوط.")),
    mindmap(T("Deux façons de commuter", "Two ways of switching", "طريقتان للتبديل"), T("Commutation\nde paquets", "Packet\nswitching", "تبديل\nالحزم"),
            [(T("Datagramme", "Datagram", "الرزمة"), T("chaque paquet choisit sa route seul (IP)", "each packet chooses its own route (IP)", "كل حزمة تختار طريقها وحدها (IP)"), "prune"),
             (T("Circuit virtuel", "Virtual circuit", "الدارة الافتراضية"), T("un chemin fixé au début, suivi par tous (MPLS)", "a path set at the start, followed by all (MPLS)", "مسار يُحدد في البداية ويتبعه الجميع (MPLS)"), "rose")],
            layout="ptree"),
    comp(T("Datagramme ou circuit virtuel ?", "Datagram or virtual circuit?", "رزمة أم دارة افتراضية؟"), [T("Point", "Point", "النقطة"), T("Datagramme", "Datagram", "الرزمة"), T("Circuit virtuel", "Virtual circuit", "الدارة الافتراضية")],
         [[T("Chaque paquet porte", "Each packet carries", "كل حزمة تحمل"), T("l'adresse complète", "the full address", "العنوان الكامل"), T("un petit numéro de circuit", "a small circuit number", "رقمًا صغيرًا للدارة")],
          [T("Ordre d'arrivée", "Arrival order", "ترتيب الوصول"), T("pas garanti", "not guaranteed", "غير مضمون"), T("garanti", "guaranteed", "مضمون")],
          [T("Un routeur tombe", "A router fails", "سقوط موجّه"), T("on passe par ailleurs", "go another way", "نمر من طريق آخر"), T("le circuit est coupé", "the circuit is cut", "تنقطع الدارة")]]),

    # ---------------------------------------------- 6. Routage
    intro(T("Le routage", "Routing", "التوجيه"),
          [(T("Table de routage", "Routing table", "جدول التوجيه"), T("pour chaque réseau : le prochain saut et l'interface", "for each network: the next hop and the interface", "لكل شبكة: القفزة التالية والواجهة")),
           (T("Route par défaut", "Default route", "الطريق الافتراضي"), T("`0.0.0.0/0` : « pour tout le reste, va vers Internet »", "`0.0.0.0/0`: \"for everything else, go to the Internet\"", "`0.0.0.0/0`: «لكل ما تبقى، اذهب نحو الإنترنت»"))],
          T("le routage, c'est choisir le chemin de chaque paquet.", "routing means choosing the path of each packet.", "التوجيه هو اختيار مسار كل حزمة.")),
    comp(T("Une table de routage", "A routing table", "جدول توجيه"), [T("Destination", "Destination", "الوجهة"), T("Prochain saut", "Next hop", "القفزة التالية"), T("Interface", "Interface", "الواجهة")],
         [[T("`192.168.10.0/26`", "`192.168.10.0/26`", "`192.168.10.0/26`"), T("direct", "direct", "مباشر"), T("`eth0`", "`eth0`", "`eth0`")],
          [T("`10.20.0.0/16`", "`10.20.0.0/16`", "`10.20.0.0/16`"), T("`192.168.10.126`", "`192.168.10.126`", "`192.168.10.126`"), T("`eth1`", "`eth1`", "`eth1`")],
          [T("`0.0.0.0/0` (défaut)", "`0.0.0.0/0` (default)", "`0.0.0.0/0` الافتراضي"), T("`41.200.1.1`", "`41.200.1.1`", "`41.200.1.1`"), T("`eth2`", "`eth2`", "`eth2`")]]),
    mindmap(T("Les familles de routage", "Routing families", "عائلات التوجيه"), T("Le routage", "Routing", "التوجيه"),
            [(T("Statique", "Static", "الثابت"), T("routes écrites à la main", "routes written by hand", "طرق مكتوبة يدويًّا"), "prune"),
             (T("Dynamique", "Dynamic", "الديناميكي"), T("les routeurs s'échangent leurs routes", "routers exchange their routes", "الموجّهات تتبادل طرقها"), "rose"),
             (T("Centralisé", "Centralised", "المركزي"), T("un seul centre calcule tout", "one centre computes everything", "مركز واحد يحسب كل شيء"), "soleil"),
             (T("Distribué", "Distributed", "الموزّع"), T("chaque routeur calcule sa part", "each router computes its share", "كل موجّه يحسب نصيبه"), "menthe"),
             (T("Hiérarchique", "Hierarchical", "الهرمي"), T("le réseau découpé en zones", "the network split into areas", "الشبكة مقسّمة إلى مناطق"), "corail")],
            layout="tree"),
    comp(T("Centralisé ou distribué ?", "Centralised or distributed?", "مركزي أم موزّع؟"), [T("Point", "Point", "النقطة"), T("Centralisé", "Centralised", "المركزي"), T("Distribué", "Distributed", "الموزّع")],
         [[T("Qui calcule ?", "Who computes?", "من يحسب؟"), T("un centre de contrôle", "a control centre", "مركز تحكم"), T("chaque routeur", "each router", "كل موجّه")],
          [T("Avantage", "Strength", "الميزة"), T("vue complète, routes optimales", "full view, best routes", "رؤية كاملة، طرق مثلى"), T("pas de point unique de panne", "no single point of failure", "لا نقطة عطل وحيدة")],
          [T("Exemple", "Example", "مثال"), T("SDN", "SDN", "SDN"), T("RIP, OSPF, BGP", "RIP, OSPF, BGP", "RIP، OSPF، BGP")]]),
    cards(T("Statique ou dynamique ?", "Static or dynamic?", "ثابت أم ديناميكي؟"),
          [("soleil", "\\faHandPaper", T("Statique", "Static", "الثابت"), T("l'administrateur écrit chaque route : simple, mais figé", "the administrator writes each route: simple but fixed", "المسيّر يكتب كل طريق: بسيط لكنه جامد")),
           ("menthe", "\\faSync", T("Dynamique", "Dynamic", "الديناميكي"), T("les routeurs se parlent et mettent leurs tables à jour", "routers talk and update their tables", "الموجّهات تتحادث وتحدّث جداولها"))],
          lines=[T("Exemple : `sudo ip route add 10.20.0.0/16 via 192.168.10.126`", "Example: `sudo ip route add 10.20.0.0/16 via 192.168.10.126`", "مثال: `sudo ip route add 10.20.0.0/16 via 192.168.10.126`")]),
    text(T("Vecteur de distance : RIP", "Distance vector: RIP", "شعاع المسافة: RIP"),
         [T("Chaque routeur envoie **sa table** à ses **voisins**, toutes les 30 s.", "Each router sends **its table** to its **neighbours**, every 30 s.", "كل موجّه يرسل **جدوله** إلى **جيرانه** كل 30 ثانية."),
          T("R2 dit à R1 : « N3 à 1 saut ». R1 ajoute 1 : N3 via R2, **2 sauts**.", "R2 tells R1: \"N3 at 1 hop\". R1 adds 1: N3 via R2, **2 hops**.", "R2 يقول لـ R1: «N3 على قفزة واحدة». R1 يضيف 1: N3 عبر R2، **قفزتان**."),
          T("Le coût = le nombre de sauts, au plus 15.", "The cost = the number of hops, at most 15.", "الكلفة = عدد القفزات، 15 على الأكثر.")],
         pic=chain([T("N1", "N1", "N1"), T("R1", "R1", "R1"), T("R2", "R2", "R2"), T("N3", "N3", "N3")], ["menthe", "prune", "prune", "soleil"])),
    intro(T("État de liens : OSPF", "Link state: OSPF", "حالة الروابط: OSPF"),
          [(T("État de liens", "Link state", "حالة الروابط"), T("la liste des voisins d'un routeur et le coût de chaque lien", "a router's list of neighbours and the cost of each link", "قائمة جيران الموجّه وكلفة كل رابط")),
           (T("Dijkstra", "Dijkstra", "ديكسترا"), T("l'algorithme qui trouve les plus courts chemins", "the algorithm that finds the shortest paths", "الخوارزمية التي تجد أقصر المسارات"))],
          T("chaque routeur dessine la carte entière, puis calcule.", "each router draws the whole map, then computes.", "كل موجّه يرسم الخريطة كاملة ثم يحسب.")),
    text(T("Dijkstra sur 5 routeurs", "Dijkstra on 5 routers", "ديكسترا على 5 موجّهات"),
         [T("À chaque tour : on **fixe** le plus proche, puis on **améliore** ses voisins.", "Each round: **fix** the closest, then **improve** its neighbours.", "في كل دورة: **نثبّت** الأقرب، ثم **نحسّن** جيرانه."),
          T("Meilleur chemin vers E : A, B, C, D, E, de coût **6** (et non A, C, E : 11).", "Best path to E: A, B, C, D, E, cost **6** (not A, C, E: 11).", "أفضل مسار نحو E: A ثم B ثم C ثم D ثم E بكلفة **6**، لا A ثم C ثم E بكلفة 11.")],
         pic=graph_pic),
    comp(T("Les tours de Dijkstra", "The rounds of Dijkstra", "دورات ديكسترا"), [T("Tour", "Round", "الدورة"), T("On fixe", "We fix", "نثبّت"), T("Distances B, C, D, E", "Distances B, C, D, E", "المسافات B و C و D و E")],
         [[T("0 et 1", "0 and 1", "0 و 1"), T("A (0), puis B (2)", "A (0), then B (2)", "A (0) ثم B (2)"), T("2, 3, 6, infini", "2, 3, 6, infinite", "2، 3، 6، ما لا نهاية")],
          [T("2", "2", "2"), T("C (3)", "C (3)", "C (3)"), T("D passe à 4, E à 9", "D becomes 4, E 9", "D تصبح 4 و E تصبح 9")],
          [T("3 et 4", "3 and 4", "3 و 4"), T("D (4), puis E (6)", "D (4), then E (6)", "D (4) ثم E (6)"), T("E passe à **6**", "E becomes **6**", "E تصبح **6**")]]),
    comp(T("RIP ou OSPF ?", "RIP or OSPF?", "RIP أم OSPF؟"), [T("Point", "Point", "النقطة"), T("Vecteur de distance (RIP)", "Distance vector (RIP)", "شعاع المسافة (RIP)"), T("État de liens (OSPF)", "Link state (OSPF)", "حالة الروابط (OSPF)")],
         [[T("On envoie", "We send", "نرسل"), T("sa table, aux voisins", "the table, to neighbours", "الجدول إلى الجيران"), T("ses liens, à tous", "the links, to everyone", "الروابط إلى الجميع")],
          [T("Vue du réseau", "View of the network", "رؤية الشبكة"), T("partielle : « on m'a dit que... »", "partial: \"I was told that...\"", "جزئية: «قيل لي إن...»"), T("complète : la carte entière", "complete: the whole map", "كاملة: الخريطة كلها")],
          [T("Calcul, taille", "Computation, size", "الحساب، الحجم"), T("Bellman-Ford ; petits réseaux", "Bellman-Ford; small networks", "Bellman-Ford؛ شبكات صغيرة"), T("Dijkstra ; grands réseaux", "Dijkstra; large networks", "ديكسترا؛ شبكات كبيرة")]]),
    intro(T("Routage hiérarchique et externe", "Hierarchical and external routing", "التوجيه الهرمي والخارجي"),
          [(T("AS", "AS", "AS"), T("système autonome : les réseaux d'une seule organisation", "autonomous system: the networks of one organisation", "نظام مستقل: شبكات مؤسسة واحدة")),
           (T("BGP", "BGP", "BGP"), T("le protocole de routage **entre** les AS", "the routing protocol **between** ASes", "بروتوكول التوجيه **بين** الأنظمة المستقلة"))],
          T("Internet est trop grand pour une seule carte : on le découpe.", "the Internet is too big for one map: we split it.", "الإنترنت أكبر من خريطة واحدة: لذلك نقسّمه.")),
    mindmap(T("Interne ou externe ?", "Internal or external?", "داخلي أم خارجي؟"), T("Internet", "Internet", "الإنترنت"),
            [(T("Routage interne", "Internal routing", "التوجيه الداخلي"), T("**dans** un AS : RIP, OSPF ; zones OSPF autour de la zone 0", "**inside** an AS: RIP, OSPF; OSPF areas around area 0", "**داخل** AS: RIP و OSPF؛ مناطق OSPF حول المنطقة 0"), "prune"),
             (T("Routage externe", "External routing", "التوجيه الخارجي"), T("**entre** les AS : BGP suit les accords entre opérateurs", "**between** ASes: BGP follows the deals between operators", "**بين** الأنظمة: BGP يتبع الاتفاقات بين المتعاملين"), "corail")],
            layout="tree", note=T("Algérie Télécom, Mobilis et le CERIST ont chacun leur AS.", "Algérie Télécom, Mobilis and CERIST each have their own AS.", "لاتصالات الجزائر وموبيليس و CERIST نظام مستقل لكل منها.")),
    steps(T("Pourquoi une hiérarchie ?", "Why a hierarchy?", "لماذا الهرمية؟"),
          [("corail", T("Le facteur d'Alger", "The Algiers postman", "ساعي بريد العاصمة"), T("ne connaît pas les rues de Tamanrasset", "does not know the streets of Tamanrasset", "لا يعرف شوارع تمنراست")),
           ("prune", T("Le centre de tri", "The sorting centre", "مركز الفرز"), T("la wilaya s'en charge", "the wilaya takes care of it", "الولاية تتكفل بها")),
           ("menthe", T("Le résultat", "The result", "النتيجة"), T("petites tables, calculs rapides", "small tables, fast calculations", "جداول صغيرة وحسابات سريعة"))]),

    # ---------------------------------------------- Quiz
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Classe de `172.20.5.9` ? Et de `200.1.1.1` ?", "Class of `172.20.5.9`? And of `200.1.1.1`?", "ما صنف `172.20.5.9`؟ وصنف `200.1.1.1`؟")],
         T("172 est entre 128 et 191 : **B**. 200 est entre 192 et 223 : **C**.", "172 is between 128 and 191: **B**. 200 is between 192 and 223: **C**.", "172 بين 128 و 191: **B**. و 200 بين 192 و 223: **C**.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Pour `10.1.1.200/27` : réseau, diffusion, nombre de machines ?", "For `10.1.1.200/27`: network, broadcast, number of hosts?", "للعنوان `10.1.1.200/27`: الشبكة، البث، عدد الأجهزة؟")],
         T("Blocs de 32 : réseau `10.1.1.192`, diffusion `10.1.1.223`, 30 machines.", "Blocks of 32: network `10.1.1.192`, broadcast `10.1.1.223`, 30 hosts.", "كتل من 32: الشبكة `10.1.1.192` والبث `10.1.1.223` و 30 جهازًا.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Découper `192.168.5.0/24` en 8 sous-réseaux : quel masque ?", "Split `192.168.5.0/24` into 8 subnets: which mask?", "تقسيم `192.168.5.0/24` إلى 8 شبكات فرعية: أي قناع؟")],
         T("`2^3 = 8` : 3 bits empruntés, donc `/27` = `255.255.255.224`.", "`2^3 = 8`: 3 borrowed bits, so `/27` = `255.255.255.224`.", "`2^3 = 8`: نستعير 3 بتات، أي `/27` = `255.255.255.224`.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Raccourcis `fe80:0000:0000:0000:0a1b:0000:0000:0001`.", "Shorten `fe80:0000:0000:0000:0a1b:0000:0000:0001`.", "اختصر `fe80:0000:0000:0000:0a1b:0000:0000:0001`.")],
         T("`fe80::a1b:0:0:1` : un seul `::`, sur la plus longue suite de zéros.", "`fe80::a1b:0:0:1`: one `::` only, on the longest run of zeros.", "`fe80::a1b:0:0:1`: رمز `::` مرة واحدة على أطول سلسلة أصفار.")),
]
