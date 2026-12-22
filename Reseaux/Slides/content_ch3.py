"""Chapitre 3 : Couche liaison de données (fr, en, ar)."""
from gen import T, text, code, run, comp, quiz, chain, mindmap, intro, md, tx, steps, cards, bars

NUM = 3
TITLE = T("La couche liaison de données", "The data link layer", "طبقة ربط المعطيات")
SUB = T("Adressage MAC, contrôle de flux, Ethernet, erreurs, accès multiple, commutation",
        "MAC addressing, flow control, Ethernet, errors, multiple access, switching",
        "عنونة MAC، التحكم في التدفق، إيثرنت، الأخطاء، الوصول المتعدد، التبديل")

BRAND_EXTRA = {}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]


def _t(v, L):
    return "\\RTLt{" + md(tx(v, L), L) + "}"


# ---------------------------------------------------------------- dessins
def mac_pic(L):
    """Les 6 octets d'une adresse MAC : 3 pour le fabricant, 3 pour la carte."""
    by = ["08", "00", "27", "3A", "5B", "7C"]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i, b in enumerate(by):
        col = "prune" if i < 3 else "rose"
        s.append(f"\\node[draw={col}, fill={col}!12, thick, rounded corners=2pt, minimum width=15mm, minimum height=9mm, font=\\large\\ttfamily\\bfseries] at ({i * 18},0) {{{b}}};")
    s.append("\\draw[prune, thick, decorate, decoration={brace, mirror, amplitude=2mm}] (-7.5,-6) -- (43.5,-6);")
    s.append("\\draw[rose, thick, decorate, decoration={brace, mirror, amplitude=2mm}] (46.5,-6) -- (97.5,-6);")
    s.append(f"\\node[font=\\small\\bfseries, text=prune] at (18,-12) {{{_t(T('fabricant (OUI)', 'maker (OUI)', 'المصنّع `OUI`'), L)}}};")
    s.append(f"\\node[font=\\small\\bfseries, text=rose] at (72,-12) {{{_t(T('numéro de la carte', 'card number', 'رقم البطاقة'), L)}}};")
    s.append(f"\\node[font=\\small, text=gris] at (45,8) {{{_t(T('48 bits = 6 octets', '48 bits = 6 bytes', '48 بت = 6 بايتات'), L)}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def frame_pic(L):
    """La trame Ethernet : un champ par clic (ordre des octets sur le fil, de gauche à droite)."""
    f = [("Préambule + SFD", "Preamble + SFD", "Preamble + SFD", "8", 20, "gris"),
         ("MAC dest.", "Dest. MAC", "Dest. MAC", "6", 19, "prune"),
         ("MAC source", "Source MAC", "Source MAC", "6", 19, "rose"),
         ("Type", "Type", "Type", "2", 12, "soleil"),
         ("Données", "Data", "Data", "46 - 1500", 38, "menthe"),
         ("FCS", "FCS", "FCS", "4", 12, "corail")]
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    x = 0
    for k, (fr, en, ar, n, w, col) in enumerate(f, 1):
        nm = {"fr": fr, "en": en, "ar": ar}[L]
        s.append(f"\\begin{{scope}}[visible on=<{k}->]")
        s.append(f"\\node[draw={col}, fill={col}!15, thick, minimum width={w}mm, minimum height=11mm, font=\\scriptsize\\bfseries, align=center, text width={w - 2}mm] at ({x + w / 2},0) {{\\LTRv{{{nm}}}}};")
        s.append(f"\\node[font=\\scriptsize\\ttfamily, text=gris] at ({x + w / 2},-9) {{\\LTRv{{{n}}}}};")
        s.append("\\end{scope}")
        x += w
    lab = _t(T("octets", "bytes", "بايت"), L)
    s.append(f"\\node[font=\\scriptsize, text=gris, anchor=west] at ({x + 1},-9) {{{lab}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def sw_pic(L):
    """Envoyer et attendre : trame, ACK, trame, ACK (un échange par clic)."""
    ar = L == "ar"
    xa, xb = (100, 10) if ar else (10, 100)
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         f"\\node[font=\\small\\bfseries, text=prune] at ({xa},5) {{{_t(T('Émetteur', 'Sender', 'المرسل'), L)}}};",
         f"\\node[font=\\small\\bfseries, text=rose] at ({xb},5) {{{_t(T('Récepteur', 'Receiver', 'المستقبل'), L)}}};",
         f"\\draw[prune, thick] ({xa},1) -- ({xa},-33); \\draw[rose, thick] ({xb},1) -- ({xb},-33);"]
    y = 0
    for k in range(2):
        s.append(f"\\begin{{scope}}[visible on=<{k + 1}->]")
        s.append(f"\\draw[-{{Stealth}}, prune, very thick] ({xa},{y - 2}) -- node[above, sloped, font=\\scriptsize\\bfseries] {{{_t(T(f'trame {k}', f'frame {k}', f'الإطار {k}'), L)}}} ({xb},{y - 8});")
        s.append(f"\\draw[-{{Stealth}}, menthe, very thick] ({xb},{y - 9}) -- node[below, sloped, font=\\scriptsize\\bfseries] {{\\LTRv{{ACK {k}}}}} ({xa},{y - 15});")
        s.append("\\end{scope}")
        y -= 16
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


def win_pic(L):
    """La fenêtre glissante : 8 trames, fenêtre de 3 qui glisse à chaque ACK."""
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i in range(8):
        s.append(f"\\node[draw=gris, fill=white, minimum width=11mm, minimum height=9mm, font=\\ttfamily\\bfseries] at ({i * 13},0) {{{i}}};")
    for k, start in enumerate((0, 1, 2)):
        x0 = start * 13 - 6.5
        s.append(f"\\draw[soleil, line width=2pt, rounded corners=2pt, visible on=<{k + 1}>] ({x0 - 1},-6.5) rectangle ({x0 + 3 * 13 + 1},6.5);")
        for j in range(start):
            s.append(f"\\node[fill=menthe!35, minimum width=11mm, minimum height=9mm, font=\\ttfamily\\bfseries, visible on=<{k + 1}->] at ({j * 13},0) {{{j}}};")
    s.append(f"\\node[font=\\small, text=soleil!80!black, anchor=north] at (13,-9) {{{_t(T('la fenêtre (W = 3)', 'the window (W = 3)', 'النافذة `W = 3`'), L)}}};")
    s.append(f"\\node[font=\\small, text=menthe!70!black, anchor=north] at (75,-9) {{{_t(T('en vert : ACK reçu', 'green: ACK received', 'الأخضر: وصل ACK'), L)}}};")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


# ---------------------------------------------------------------- code
FEN = {"fr": "int trames = 8, rtt = 2;\nfor (int w = 1; w <= 4; w *= 2) {\n    int tours = (trames + w - 1) / w;\n    printf(\"W = %d : %2d unites\\n\", w, tours * rtt);\n}"}
FEN["en"] = FEN["ar"] = FEN["fr"].replace("trames", "frames").replace("tours", "trips").replace("unites", "units")
FEN_OUT = {"fr": "W = 1 : 16 unites\nW = 2 :  8 unites\nW = 4 :  4 unites"}
FEN_OUT["en"] = FEN_OUT["ar"] = FEN_OUT["fr"].replace("unites", "units")

MAC = {"fr": "struct ethernet {\n    uint8_t  mac_dst[6];\n    uint8_t  mac_src[6];\n    uint16_t type;          /* 0x0806 = ARP */\n};\nstruct ethernet e = {{0xFF,0xFF,0xFF,0xFF,0xFF,0xFF},\n                     {0x08,0x00,0x27,0x3A,0x5B,0x7C}, 0x0806};\nuint8_t *m = e.mac_src;\nprintf(\"%02X:%02X:%02X:%02X:%02X:%02X\\n\",\n       m[0], m[1], m[2], m[3], m[4], m[5]);\nprintf(\"%zu octets\\n\", sizeof e);"}
MAC["en"] = MAC["ar"] = MAC["fr"].replace("octets", "bytes")
MAC_OUT = {"fr": "08:00:27:3A:5B:7C\n14 octets", "en": "08:00:27:3A:5B:7C\n14 bytes", "ar": "08:00:27:3A:5B:7C\n14 bytes"}

PAR = {"fr": "int parite(unsigned char o) {\n    int n = 0;\n    for (int i = 0; i < 8; i++)\n        n += (o >> i) & 1;      /* compter les 1 */\n    return n % 2;\n}\nunsigned char c = 'C';          /* 01000011 */\nprintf(\"%d\\n\", parite(c));\nprintf(\"%d\\n\", parite(c ^ 0x08)); /* 1 bit faux */\nprintf(\"%d\\n\", parite(c ^ 0x0C)); /* 2 bits faux */"}
PAR["en"] = PAR["ar"] = (PAR["fr"].replace("parite", "parity").replace("compter les 1", "count the 1s")
                         .replace("1 bit faux", "1 bit wrong").replace("2 bits faux", "2 bits wrong"))

CS = {"fr": "uint16_t m[3] = {0x4500, 0x0030, 0xF4E1};\nuint32_t s = 0;\nfor (int i = 0; i < 3; i++)\n    s += m[i];\ns = (s & 0xFFFF) + (s >> 16); /* retenue */\ns = ~s & 0xFFFF;             /* inverser */\nprintf(\"0x%04X\\n\", (unsigned)s);"}
CS["en"] = CS["ar"] = CS["fr"].replace("/* retenue */", "/* carry */").replace("/* inverser */", "/* invert */")
CS_STEPS = [(1, {"m": "4500 0030 F4E1"}, None, T("Trois mots de 16 bits, en hexadécimal.", "Three 16-bit words, in hexadecimal.", "ثلاث كلمات من 16 بت بالست عشري.")),
            (2, {"s": "0"}, None, T("La somme commence à 0.", "The sum starts at 0.", "المجموع يبدأ من 0.")),
            (4, {"i": "0", "s": "0x4500"}, None, T("On ajoute le premier mot.", "We add the first word.", "نضيف الكلمة الأولى.")),
            (4, {"i": "1", "s": "0x4530"}, None, T("`4500 + 0030 = 4530`.", "`4500 + 0030 = 4530`.", "`4500 + 0030 = 4530`")),
            (4, {"i": "2", "s": "0x13A11"}, None, T("`4530 + F4E1 = 13A11` : il y a une retenue !", "`4530 + F4E1 = 13A11`: there is a carry!", "`4530 + F4E1 = 13A11`: هناك احتفاظ!")),
            (5, {"s": "0x3A12"}, None, T("On replie la retenue : `3A11 + 1 = 3A12`.", "We fold the carry: `3A11 + 1 = 3A12`.", "نطوي الاحتفاظ: `3A11 + 1 = 3A12`.")),
            (6, {"s": "0xC5ED"}, None, T("On inverse tous les bits : `C5ED`.", "We invert all the bits: `C5ED`.", "نعكس كل البتات: `C5ED`.")),
            (7, None, "0xC5ED", T("La somme de contrôle part avec les données.", "The checksum travels with the data.", "مجموع التحقق يُرسل مع المعطيات."))]

CRC = "char t[] = \"11010110110000\";      /* + 4 zeros */\nconst char *g = \"10011\";          /* x^4 + x + 1 */\nfor (int i = 0; i <= 9; i++)\n    if (t[i] == '1')\n        for (int j = 0; j < 5; j++)\n            t[i+j] = t[i+j] == g[j] ? '0' : '1';\nprintf(\"CRC : %s\\n\", t + 10);"

SLIDES = [
    # ---------------------------------------------- Prérequis
    comp(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), WORD,
         [[T("Trame", "Frame", "الإطار"), T("l'unité de données de la couche liaison : un « colis » de bits", "the data unit of the link layer: a \"parcel\" of bits", "وحدة معطيات طبقة الربط: «طرد» من البتات")],
          [T("Hexadécimal", "Hexadecimal", "الست عشري"), T("la base 16 : 0 à 9 puis A à F ; `FF = 255`", "base 16: 0 to 9 then A to F; `FF = 255`", "الأساس 16: من 0 إلى 9 ثم من A إلى F؛ `FF = 255`")],
          [T("XOR", "XOR", "XOR"), T("1 si les deux bits sont différents : `1 XOR 1 = 0`", "1 if the two bits differ: `1 XOR 1 = 0`", "1 إذا اختلف البتان: `1 XOR 1 = 0`")]],
         widths=[0.25, 0.69]),
    comp(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), WORD,
         [[T("Carte réseau", "Network card", "بطاقة الشبكة"), T("la pièce qui relie le PC au réseau", "the part that links the PC to the network", "القطعة التي تربط الحاسوب بالشبكة")],
          [T("Collision", "Collision", "التصادم"), T("deux trames envoyées en même temps sur le même support", "two frames sent at the same time on the same medium", "إطاران يُرسلان في نفس الوقت على نفس الوسط")],
          [T("ACK", "ACK", "ACK"), T("un petit message « bien reçu » : les coches bleues de WhatsApp", "a small \"got it\" message: WhatsApp's blue ticks", "رسالة صغيرة «وصلت»: العلامتان الزرقاوان في WhatsApp")]],
         widths=[0.25, 0.69]),
    intro(T("La couche liaison", "The link layer", "طبقة الربط"),
          [(T("Nœud voisin", "Neighbour node", "العقدة المجاورة"), T("la machine reliée directement, sans intermédiaire", "the machine linked directly, with nothing in between", "الجهاز المرتبط مباشرة دون وسيط")),
           (T("Trame", "Frame", "الإطار"), T("des bits avec une adresse et un contrôle", "bits with an address and a check", "بتات مع عنوان وتحقق"))],
          T("organiser les bits en trames et les passer au voisin, sans erreur.", "group bits into frames and pass them to the neighbour, error-free.", "تنظيم البتات في إطارات وتمريرها إلى الجار دون خطأ.")),
    mindmap(T("La couche liaison", "The link layer", "طبقة الربط"), T("Couche\nliaison", "Link\nlayer", "طبقة\nالربط"),
            [(T("Adresser", "Address", "العنونة"), T("l'adresse MAC de la carte", "the card's MAC address", "عنوان MAC للبطاقة"), "prune"),
             (T("Contrôler le flux", "Control the flow", "التحكم في التدفق"), T("ne pas noyer le récepteur", "do not flood the receiver", "عدم إغراق المستقبل"), "rose"),
             (T("Encadrer", "Frame", "التأطير"), T("la trame Ethernet 802.3", "the Ethernet 802.3 frame", "إطار إيثرنت 802.3"), "menthe"),
             (T("Détecter les erreurs", "Detect errors", "كشف الأخطاء"), T("parité, somme, CRC", "parity, checksum, CRC", "التكافؤ، المجموع، CRC"), "corail"),
             (T("Partager le support", "Share the medium", "تقاسم الوسط"), T("ALOHA, CSMA/CD, CSMA/CA", "ALOHA, CSMA/CD, CSMA/CA", "ALOHA، CSMA/CD، CSMA/CA"), "soleil")],
            layout="radial"),

    # ---------------------------------------------- 1. MAC
    intro(T("L'adresse MAC", "The MAC address", "عنوان MAC"),
          [(T("Adresse MAC", "MAC address", "عنوان MAC"), T("l'adresse **physique** d'une carte réseau", "the **physical** address of a network card", "العنوان **الفيزيائي** لبطاقة الشبكة")),
           (T("OUI", "OUI", "OUI"), T("les 3 premiers octets : le numéro du fabricant", "the first 3 bytes: the maker's number", "البايتات الثلاثة الأولى: رقم المصنّع"))],
          T("le fabricant grave l'adresse dans la carte : elle est unique au monde.", "the maker burns the address into the card: it is unique in the world.", "المصنّع ينقش العنوان في البطاقة: إنه فريد في العالم.")),
    text(T("Une adresse MAC", "A MAC address", "عنوان MAC"),
         [T("Sous Linux, `ip -br link` affiche les cartes et leurs adresses MAC.", "On Linux, `ip -br link` shows the cards and their MAC addresses.", "في لينكس، `ip -br link` يعرض البطاقات وعناوين MAC.")],
         pic=mac_pic),
    cards(T("Trois sortes de destination", "Three kinds of destination", "ثلاثة أنواع من الوجهات"),
          [("prune", "\\faUser", T("Unicast", "Unicast", "أحادي"), T("une seule carte (1er octet pair)\n`08:00:27:3A:5B:7C`", "one card (1st byte even)\n`08:00:27:3A:5B:7C`", "بطاقة واحدة، البايت الأول زوجي\n`08:00:27:3A:5B:7C`")),
           ("rose", "\\faUsers", T("Multicast", "Multicast", "جماعي"), T("un groupe (1er octet impair)\n`01:00:5E:00:00:01`", "a group (1st byte odd)\n`01:00:5E:00:00:01`", "مجموعة، البايت الأول فردي\n`01:00:5E:00:00:01`")),
           ("corail", "\\faBullhorn", T("Broadcast", "Broadcast", "بثّ عام"), T("**toutes** les cartes du réseau\n`FF:FF:FF:FF:FF:FF`", "**all** cards of the network\n`FF:FF:FF:FF:FF:FF`", "**كل** بطاقات الشبكة\n`FF:FF:FF:FF:FF:FF`"))]),
    cards(T("MAC ou IP ?", "MAC or IP?", "MAC أم IP؟"),
          [("prune", "\\faEthernet", T("Adresse MAC", "MAC address", "عنوان MAC"), T("seulement dans le réseau local, de voisin à voisin", "only in the local network, neighbour to neighbour", "داخل الشبكة المحلية فقط، من جار إلى جار")),
           ("rose", "\\faGlobe", T("Adresse IP", "IP address", "عنوان IP"), T("pour traverser plusieurs réseaux (chapitre 4)", "to cross several networks (chapter 4)", "لعبور عدة شبكات (الفصل 4)")),
           ("soleil", "\\faEnvelope", T("Comme une lettre", "Like a letter", "مثل الرسالة"), T("la rue change à chaque ville, l'adresse finale reste", "the street changes in each town, the final address stays", "الشارع يتغير في كل مدينة، والعنوان النهائي يبقى"))]),

    # ---------------------------------------------- 2. Contrôle de flux
    intro(T("Le contrôle de flux", "Flow control", "التحكم في التدفق"),
          [(T("Contrôle de flux", "Flow control", "التحكم في التدفق"), T("obliger l'émetteur à attendre que le récepteur soit prêt", "make the sender wait until the receiver is ready", "إلزام المرسل بالانتظار حتى يجهز المستقبل")),
           (T("Fenêtre W", "Window W", "النافذة W"), T("le nombre de trames envoyées sans attendre", "the number of frames sent without waiting", "عدد الإطارات المرسلة دون انتظار"))],
          T("un serveur rapide ne doit pas noyer un vieux PC lent.", "a fast server must not flood a slow old PC.", "يجب ألا يُغرق خادمٌ سريع حاسوبًا قديمًا بطيئًا.")),
    text(T("Envoyer et attendre", "Stop and wait", "أرسل وانتظر"),
         [T("On envoie **une** trame, puis on attend son ACK avant la suivante.", "We send **one** frame, then wait for its ACK before the next one.", "نرسل إطارًا **واحدًا**، ثم ننتظر ACK قبل التالي.")],
         pic=sw_pic),
    text(T("La fenêtre glissante", "The sliding window", "النافذة المنزلقة"),
         [T("On envoie jusqu'à **W** trames sans attendre.", "We send up to **W** frames without waiting.", "نرسل حتى **W** إطارات دون انتظار."),
          T("À chaque ACK, la fenêtre **glisse** d'une case.", "At each ACK, the window **slides** by one box.", "مع كل ACK **تنزلق** النافذة خانة واحدة.")],
         pic=win_pic),
    code(T("Combien de temps gagne-t-on ?", "How much time do we save?", "كم من الوقت نربح؟"),
         [T("8 trames, un aller-retour = 2 unités. Doubler W divise le temps par deux.", "8 frames, one round trip = 2 units. Doubling W halves the time.", "8 إطارات، الذهاب والإياب = وحدتان. مضاعفة W تقسم الزمن على اثنين.")],
         FEN, FEN_OUT, badge="C"),

    # ---------------------------------------------- 3. Ethernet
    intro(T("Ethernet et la norme 802.3", "Ethernet and the 802.3 standard", "إيثرنت والمعيار 802.3"),
          [(T("Ethernet", "Ethernet", "إيثرنت"), T("la technologie des réseaux locaux filaires", "the technology of wired local networks", "تقنية الشبكات المحلية السلكية")),
           (T("IEEE 802.3", "IEEE 802.3", "IEEE 802.3"), T("la norme qui la décrit", "the standard that describes it", "المعيار الذي يصفها"))],
          T("le câble RJ45 et le switch du labo, c'est de l'Ethernet.", "the lab's RJ45 cable and switch are Ethernet.", "كابل RJ45 ومبدّل المخبر هما إيثرنت.")),
    text(T("La trame Ethernet", "The Ethernet frame", "إطار إيثرنت"),
         [T("Taille totale sans préambule : de **64** à **1518** octets.", "Total size without preamble: from **64** to **1518** bytes.", "الحجم الكلي دون التمهيد: من **64** إلى **1518** بايتًا.")],
         pic=frame_pic),
    comp(T("Les champs de la trame (1/2)", "The frame fields (1/2)", "حقول الإطار (1/2)"), [T("Champ", "Field", "الحقل"), T("Taille", "Size", "الحجم"), T("Rôle", "Role", "الدور")],
         [[T("Préambule + SFD", "Preamble + SFD", "التمهيد + SFD"), T("7 + 1 octets", "7 + 1 bytes", "7 + 1 بايت"), T("`1010...` pour régler les horloges", "`1010...` to set the clocks", "`1010...` لضبط الساعات")],
          [T("MAC destination", "Destination MAC", "MAC الوجهة"), T("6 octets", "6 bytes", "6 بايتات"), T("la carte qui reçoit", "the card that receives", "البطاقة المستقبِلة")],
          [T("MAC source", "Source MAC", "MAC المصدر"), T("6 octets", "6 bytes", "6 بايتات"), T("la carte qui envoie", "the card that sends", "البطاقة المرسِلة")]], widths=[0.26, 0.2, 0.48]),
    comp(T("Les champs de la trame (2/2)", "The frame fields (2/2)", "حقول الإطار (2/2)"), [T("Champ", "Field", "الحقل"), T("Taille", "Size", "الحجم"), T("Rôle", "Role", "الدور")],
         [[T("Type", "Type", "النوع"), T("2 octets", "2 bytes", "2 بايت"), T("`0x0800` = IPv4, `0x0806` = ARP", "`0x0800` = IPv4, `0x0806` = ARP", "`0x0800` يعني IPv4 و `0x0806` يعني ARP")],
          [T("Données", "Data", "المعطيات"), T("46 à 1500 octets", "46 to 1500 bytes", "من 46 إلى 1500 بايت"), T("le paquet de la couche réseau", "the network layer packet", "حزمة طبقة الشبكة")],
          [T("FCS", "FCS", "FCS"), T("4 octets", "4 bytes", "4 بايتات"), T("un CRC de 32 bits contre les erreurs", "a 32-bit CRC against errors", "`CRC` من 32 بت ضد الأخطاء")]], widths=[0.26, 0.2, 0.48]),
    code(T("L'en-tête Ethernet en C", "The Ethernet header in C", "ترويسة إيثرنت بلغة C"),
         [T("`%02X` écrit un octet en deux chiffres hexadécimaux.", "`%02X` writes a byte as two hexadecimal digits.", "`%02X` يكتب البايت برقمين ست عشريين.")],
         MAC, MAC_OUT, badge="C"),
    comp(T("Les débits Ethernet", "Ethernet speeds", "سرعات إيثرنت"), [T("Norme", "Standard", "المعيار"), T("Débit", "Speed", "السرعة"), T("Nom courant", "Usual name", "الاسم الشائع")],
         [[T("802.3u (100BASE-TX)", "802.3u (100BASE-TX)", "802.3u (100BASE-TX)"), T("100 Mbit/s, paire torsadée", "100 Mbit/s, twisted pair", "`100 Mbit/s`، زوج مجدول"), T("Fast Ethernet", "Fast Ethernet", "Fast Ethernet")],
          [T("802.3ab (1000BASE-T)", "802.3ab (1000BASE-T)", "802.3ab (1000BASE-T)"), T("1 Gbit/s, paire torsadée", "1 Gbit/s, twisted pair", "`1 Gbit/s`، زوج مجدول"), T("Gigabit Ethernet", "Gigabit Ethernet", "Gigabit Ethernet")],
          [T("802.3ae", "802.3ae", "802.3ae"), T("10 Gbit/s, fibre optique", "10 Gbit/s, optical fibre", "`10 Gbit/s`، ألياف بصرية"), T("10 Gigabit Ethernet", "10 Gigabit Ethernet", "10 Gigabit Ethernet")]]),
    text(T("Ethernet : ×10 à chaque génération", "Ethernet: ×10 each generation", "إيثرنت: ×10 في كل جيل"),
         [T("Le débit est multiplié par 10 à chaque nouvelle norme.", "The speed is multiplied by 10 with each new standard.", "تتضاعف السرعة 10 مرات مع كل معيار جديد.")],
         pic=bars([("802.3i", 10, "10 Mbit/s"), ("802.3u", 100, "100 Mbit/s"), ("802.3ab", 1000, "1 Gbit/s"), ("802.3ae", 10000, "10 Gbit/s")],
                  log=True, unit=T("Mbit/s", "Mbit/s", "Mbit/s"), height=30)),

    # ---------------------------------------------- 4. Erreurs
    intro(T("Détecter les erreurs", "Detecting errors", "كشف الأخطاء"),
          [(T("Erreur", "Error", "الخطأ"), T("le bruit inverse un bit : un 0 devient 1", "noise flips a bit: a 0 becomes 1", "الضجيج يقلب بتًّا: 0 يصبح 1")),
           (T("Bits de contrôle", "Check bits", "بتات التحقق"), T("des bits calculés à partir des données", "bits computed from the data", "بتات تُحسب من المعطيات"))],
          T("l'émetteur ajoute un calcul ; le récepteur le refait et compare.", "the sender adds a computation; the receiver redoes it and compares.", "المرسل يضيف حسابًا؛ والمستقبل يعيده ويقارن.")),
    mindmap(T("Trois méthodes", "Three methods", "ثلاث طرق"), T("Détecter\nune erreur", "Detect\nan error", "كشف\nخطأ"),
            [(T("1 bit ajouté", "1 bit added", "بت واحد مضاف"), T("**parité** : simple, rate 2 erreurs", "**parity**: simple, misses 2 errors", "**التكافؤ**: بسيط، يفوته خطآن"), "prune"),
             (T("16 bits ajoutés", "16 bits added", "16 بتًّا مضافة"), T("**somme de contrôle** : IP, TCP, UDP", "**checksum**: IP, TCP, UDP", "**مجموع التحقق**: IP، TCP، UDP"), "soleil"),
             (T("32 bits ajoutés", "32 bits added", "32 بتًّا مضافة"), T("**CRC** : Ethernet, Wi-Fi ; très fiable", "**CRC**: Ethernet, Wi-Fi; very reliable", "**CRC**: إيثرنت، Wi-Fi؛ موثوق جدًّا"), "corail")],
            layout="ptree"),
    code(T("Le bit de parité", "The parity bit", "بت التكافؤ"),
         [T("Envoyé : 1. Un bit faux : 0, erreur vue. Deux bits faux : 1, erreur **ratée** !", "Sent: 1. One wrong bit: 0, error seen. Two wrong bits: 1, error **missed**!", "المرسل: 1. بت خاطئ: 0، الخطأ مكشوف. بتان خاطئان: 1، الخطأ **فات**!")],
         PAR, "1\n0\n1", badge="C"),
    run(T("La somme de contrôle d'Internet", "The Internet checksum", "مجموع التحقق في الإنترنت"), CS, CS_STEPS,
        intro=T("On additionne des mots de 16 bits, on replie la retenue, on inverse.", "Add 16-bit words, fold the carry, invert.", "نجمع كلمات من 16 بت، نطوي الاحتفاظ، ثم نعكس."), badge="C"),
    text(T("Le CRC", "The CRC", "الـ CRC"),
         [T("On ajoute `r` zéros, puis on divise par le générateur G avec des **XOR**.", "Add `r` zeros, then divide by the generator G with **XOR**.", "نضيف `r` أصفار، ثم نقسم على المولّد G بعمليات **XOR**."),
          T("Le **reste** remplace les zéros : c'est le CRC.", "The **remainder** replaces the zeros: this is the CRC.", "**الباقي** يحلّ محل الأصفار: هذا هو CRC."),
          T("À l'arrivée, on redivise : reste `0000` = pas d'erreur.", "On arrival, divide again: remainder `0000` = no error.", "عند الوصول نقسم من جديد: الباقي `0000` يعني لا خطأ.")],
         pic=chain([T("`1101011011`", "`1101011011`", "`1101011011`"), T("+ `0000`", "+ `0000`", "+ `0000`"), T("XOR `10011`", "XOR `10011`", "XOR `10011`"), T("reste `1110`", "remainder `1110`", "الباقي `1110`")],
                   ["prune", "rose", "soleil", "menthe"])),
    code(T("La division du CRC en C", "The CRC division in C", "قسمة CRC بلغة C"),
         [T("Sous chaque 1 de tête, on fait un XOR avec `10011`.", "Under each leading 1, we XOR with `10011`.", "تحت كل 1 في الرأس نطبّق XOR مع `10011`.")],
         CRC, "CRC : 1110", badge="C"),
    comp(T("Comparer les méthodes", "Comparing the methods", "مقارنة الطرق"), [T("Méthode", "Method", "الطريقة"), T("Détecte", "Detects", "تكشف"), T("Utilisée par", "Used by", "يستعملها")],
         [[T("Parité (1 bit)", "Parity (1 bit)", "التكافؤ (بت واحد)"), T("un nombre impair d'erreurs", "an odd number of errors", "عددًا فرديًّا من الأخطاء"), T("mémoires, liaisons série", "memories, serial links", "الذواكر، الروابط التسلسلية")],
          [T("Somme (16 bits)", "Checksum (16 bits)", "المجموع (16 بت)"), T("la plupart des erreurs simples", "most simple errors", "معظم الأخطاء البسيطة"), T("IP, TCP, UDP", "IP, TCP, UDP", "IP، TCP، UDP")],
          [T("CRC-32 (32 bits)", "CRC-32 (32 bits)", "CRC-32 (32 بت)"), T("toutes les rafales de moins de 33 bits", "all bursts shorter than 33 bits", "كل الرشقات الأقصر من 33 بت"), T("Ethernet, Wi-Fi, fichiers ZIP", "Ethernet, Wi-Fi, ZIP files", "إيثرنت، Wi-Fi، ملفات ZIP")]]),

    # ---------------------------------------------- 5. Accès multiple
    intro(T("L'accès multiple", "Multiple access", "الوصول المتعدد"),
          [(T("Support partagé", "Shared medium", "الوسط المشترك"), T("tout le monde parle sur le même canal : le Wi-Fi", "everyone talks on the same channel: Wi-Fi", "الجميع يتكلم على نفس القناة: Wi-Fi")),
           (T("Collision", "Collision", "التصادم"), T("deux signaux mélangés, donc perdus", "two signals mixed, so lost", "إشارتان مختلطتان، إذن ضائعتان"))],
          T("il faut une règle pour prendre la parole.", "we need a rule to take turns speaking.", "نحتاج قاعدة لأخذ الكلمة.")),
    mindmap(T("Les méthodes d'accès", "Access methods", "طرق الوصول"), T("Accès multiple", "Multiple access", "الوصول المتعدد"),
            [(T("ALOHA", "ALOHA", "ALOHA"), T("on parle quand on veut", "talk whenever you want", "نتكلم متى شئنا"), "corail"),
             (T("CSMA", "CSMA", "CSMA"), T("on écoute avant de parler", "listen before talking", "نستمع قبل الكلام"), "soleil"),
             (T("CSMA/CD", "CSMA/CD", "CSMA/CD"), T("on **détecte** la collision : Ethernet", "**detect** the collision: Ethernet", "**نكشف** التصادم: إيثرنت"), "prune"),
             (T("CSMA/CA", "CSMA/CA", "CSMA/CA"), T("on **évite** la collision : Wi-Fi", "**avoid** the collision: Wi-Fi", "**نتجنب** التصادم: Wi-Fi"), "menthe")],
            layout="tree"),
    comp(T("ALOHA et CSMA", "ALOHA and CSMA", "ALOHA و CSMA"), [T("Méthode", "Method", "الطريقة"), T("Principe", "Principle", "المبدأ"), T("Efficacité max", "Max efficiency", "الفعالية القصوى")],
         [[T("ALOHA pur", "Pure ALOHA", "ALOHA الخالص"), T("on envoie dès qu'on veut ; pas d'ACK = on réessaie", "send whenever; no ACK = try again", "نرسل متى شئنا؛ لا ACK = نعيد المحاولة"), T("18 %", "18%", "`18%`")],
          [T("ALOHA discrétisé", "Slotted ALOHA", "ALOHA المقسّم"), T("on envoie au début d'un créneau", "send at the start of a time slot", "نرسل في بداية فترة زمنية"), T("37 %", "37%", "`37%`")],
          [T("CSMA", "CSMA", "CSMA"), T("on **écoute** : on envoie si c'est libre", "**listen**: send if it is free", "**نستمع**: نرسل إذا كان حرًّا"), T("meilleure", "better", "أفضل")]]),
    text(T("CSMA/CD pas à pas", "CSMA/CD step by step", "CSMA/CD خطوة بخطوة"),
         [T("Collision : on arrête, on attend un temps **au hasard**, on recommence.", "Collision: stop, wait a **random** time, try again.", "تصادم: نتوقف، ننتظر وقتًا **عشوائيًّا**، ثم نعيد."),
          T("Après chaque collision, l'intervalle d'attente **double**.", "After each collision, the waiting range **doubles**.", "بعد كل تصادم **يتضاعف** مجال الانتظار.")],
         pic=chain([T("Écouter", "Listen", "الاستماع"), T("Libre ? Envoyer", "Free? Send", "حر؟ أرسل"), T("Écouter en envoyant", "Listen while sending", "الاستماع أثناء الإرسال"), T("Collision : attendre", "Collision: wait", "تصادم: انتظر")],
                   ["prune", "menthe", "soleil", "corail"])),
    steps(T("Le Wi-Fi de la cité U", "The cité U Wi-Fi", "Wi-Fi الإقامة الجامعية"),
          [("corail", T("Le problème", "The problem", "المشكلة"), T("une carte Wi-Fi n'écoute pas pendant qu'elle émet", "a Wi-Fi card cannot listen while sending", "بطاقة Wi-Fi لا تستمع وهي ترسل")),
           ("menthe", T("La solution", "The fix", "الحل"), T("elle **évite** la collision : CSMA/CA", "it **avoids** the collision: CSMA/CA", "**تتجنب** التصادم: CSMA/CA")),
           ("soleil", T("Le soir", "In the evening", "مساءً"), T("200 étudiants connectés : plus d'attente", "200 students online: more waiting", "200 طالب متصل: انتظار أطول"))]),
    cards(T("Et avec un switch ?", "And with a switch?", "وماذا عن المبدّل؟"),
          [("prune", "\\faNetworkWired", T("Full duplex", "Full duplex", "مزدوج كامل"), T("chaque PC a son propre câble", "each PC has its own cable", "لكل حاسوب كابله الخاص")),
           ("menthe", "\\faCheckCircle", T("Plus de collisions", "No more collisions", "لا تصادمات"), T("CSMA/CD ne sert presque plus", "CSMA/CD is hardly needed", "CSMA/CD لم يعد يُستعمل تقريبًا"))]),

    # ---------------------------------------------- 6. Commutation de circuit
    intro(T("La commutation de circuit", "Circuit switching", "تبديل الدارات"),
          [(T("Commutateur", "Switch", "المبدّل"), T("une machine qui relie un câble d'entrée à un câble de sortie", "a machine that links an input cable to an output cable", "جهاز يربط كابل دخول بكابل خروج")),
           (T("Circuit", "Circuit", "الدارة"), T("un chemin complet **réservé** avant de parler", "a full path **reserved** before talking", "مسار كامل **محجوز** قبل الكلام"))],
          T("le chemin reste réservé, même pendant les silences.", "the path stays reserved, even during silences.", "يبقى المسار محجوزًا حتى أثناء الصمت.")),
    comp(T("Circuit ou paquets ? (1/2)", "Circuit or packets? (1/2)", "دارة أم حزم؟ (1/2)"), [T("Critère", "Criterion", "المعيار"), T("Circuit", "Circuit", "الدارة"), T("Paquets", "Packets", "الحزم")],
         [[T("Avant de parler", "Before talking", "قبل الكلام"), T("établir le circuit", "set up the circuit", "إنشاء الدارة"), T("rien : on envoie tout de suite", "nothing: send at once", "لا شيء: نرسل فورًا")],
          [T("Ressources", "Resources", "الموارد"), T("réservées, même en silence", "reserved, even in silence", "محجوزة حتى في الصمت"), T("partagées entre tous", "shared by everyone", "مشتركة بين الجميع")],
          [T("Débit", "Rate", "السرعة"), T("garanti et constant", "guaranteed and constant", "مضمونة وثابتة"), T("variable selon la charge", "varies with the load", "متغيرة حسب الحمل")]]),
    comp(T("Circuit ou paquets ? (2/2)", "Circuit or packets? (2/2)", "دارة أم حزم؟ (2/2)"), [T("Critère", "Criterion", "المعيار"), T("Circuit", "Circuit", "الدارة"), T("Paquets", "Packets", "الحزم")],
         [[T("Délai", "Delay", "التأخير"), T("faible et fixe", "low and fixed", "ضعيف وثابت"), T("variable : files d'attente", "varies: queues", "متغير: طوابير انتظار")],
          [T("Panne d'un lien", "A link fails", "عطل رابط"), T("la communication est coupée", "the call is cut", "ينقطع الاتصال"), T("les paquets passent ailleurs", "packets go another way", "تمر الحزم من طريق آخر")],
          [T("Exemple", "Example", "مثال"), T("téléphone fixe, appel 2G", "landline, 2G call", "الهاتف الثابت، مكالمة 2G"), T("Internet, 4G, WhatsApp", "Internet, 4G, WhatsApp", "الإنترنت، 4G، WhatsApp")]]),
    cards(T("Appel classique ou appel WhatsApp ?", "Classic call or WhatsApp call?", "مكالمة عادية أم مكالمة WhatsApp؟"),
          [("prune", "\\faPhone", T("Appel fixe", "Landline call", "مكالمة الهاتف الثابت"), T("Algérie Télécom réserve un circuit : la ligne est à toi", "Algérie Télécom reserves a circuit: the line is yours", "اتصالات الجزائر تحجز دارة: الخط لك")),
           ("menthe", "\\faMobile*", T("Appel WhatsApp", "WhatsApp call", "مكالمة WhatsApp"), T("ta voix en paquets qui partagent Internet", "your voice in packets sharing the Internet", "صوتك في حزم تتقاسم الإنترنت")),
           ("soleil", "\\faBalanceScale", T("Le bilan", "The trade-off", "الحصيلة"), T("moins cher, mais qualité variable si le réseau est chargé", "cheaper, but quality varies when the network is busy", "أرخص، لكن الجودة تتغير عند الازدحام"))]),

    # ---------------------------------------------- Quiz
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Combien d'octets fait une adresse MAC ? Que désigne `FF:FF:FF:FF:FF:FF` ?", "How many bytes in a MAC address? What is `FF:FF:FF:FF:FF:FF`?", "كم بايتًا في عنوان MAC؟ وماذا يعني `FF:FF:FF:FF:FF:FF`؟")],
         T("6 octets (48 bits). C'est la **diffusion** : toutes les cartes.", "6 bytes (48 bits). It is **broadcast**: all the cards.", "6 بايتات (48 بت). إنه **البث العام**: كل البطاقات.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Quel bit de parité paire ajouter à `1011001` ?", "Which even parity bit should be added to `1011001`?", "ما بت التكافؤ الزوجي الذي نضيفه إلى `1011001`؟")],
         T("Quatre 1 : c'est déjà pair, le bit vaut **0**.", "Four 1s: already even, the bit is **0**.", "أربع واحدات: العدد زوجي، البت هو **0**.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("CRC de `1011` avec le générateur `101` ?", "CRC of `1011` with the generator `101`?", "ما CRC لـ `1011` مع المولّد `101`؟")],
         T("`101100` divisé par `101` : reste `01`. Trame : `101101`.", "`101100` divided by `101`: remainder `01`. Frame: `101101`.", "`101100` مقسومًا على `101`: الباقي `01`. الإطار: `101101`.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Pourquoi le Wi-Fi utilise-t-il CSMA/CA et non CSMA/CD ?", "Why does Wi-Fi use CSMA/CA and not CSMA/CD?", "لماذا يستعمل Wi-Fi طريقة CSMA/CA وليس CSMA/CD؟")],
         T("Il ne peut pas écouter en émettant : il **évite** la collision.", "It cannot listen while sending: it **avoids** the collision.", "لا يستطيع الاستماع أثناء الإرسال: إذن **يتجنب** التصادم.")),
]
