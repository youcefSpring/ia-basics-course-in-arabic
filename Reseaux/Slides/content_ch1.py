"""Chapitre 1 : Introduction aux réseaux (fr, en, ar)."""
from gen import T, text, code, run, comp, quiz, chain, mindmap, intro, logos, md, tx, steps, cards, bars

NUM = 1
TITLE = T("Introduction aux réseaux", "Introduction to networks", "مدخل إلى الشبكات")
SUB = T("Usages, caractéristiques, topologies, modèles OSI et TCP/IP, équipements",
        "Uses, characteristics, topologies, OSI and TCP/IP models, devices",
        "الاستخدامات، الخصائص، الطوبولوجيات، نموذجا OSI و TCP/IP، التجهيزات")

BRAND_EXTRA = {}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]


# ---------------------------------------------------------------- dessins
def topo_pic(L):
    """Les 5 topologies en miniature (l'ordre suit le sens de lecture)."""
    names = [T("Bus", "Bus", "الخط"), T("Étoile", "Star", "النجمة"), T("Anneau", "Ring", "الحلقة"),
             T("Maillée", "Mesh", "الشبكية"), T("Arbre", "Tree", "الشجرة")]
    pc = "\\fill[prune] (%s) circle (1.6);"
    sw = "\\fill[rose, rounded corners=0.8pt] (%s) ++(-2.4,-1.6) rectangle ++(4.8,3.2);"
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for p in range(5):
        i = p
        x = (4 - p) * 29 if L == "ar" else p * 29     # en arabe, la première forme est à droite
        s.append(f"\\begin{{scope}}[shift={{({x},0)}}, visible on=<{p + 1}->]")
        s.append("\\draw[prune!20, fill=white, rounded corners=2mm] (-12,-13) rectangle (12,13);")
        if i == 0:
            s.append("\\draw[gris, very thick] (-9,0) -- (9,0);")
            for xx in (-7, 0, 7):
                s.append(f"\\draw[gris] ({xx},0) -- ({xx},5); " + pc % f"{xx},5")
                s.append(f"\\draw[gris] ({xx+3.5},0) -- ({xx+3.5},-5); " + pc % f"{xx+3.5},-5" if xx < 7 else "")
        elif i == 1:
            for a in range(0, 360, 72):
                s.append(f"\\draw[gris] (0,0) -- ({a+90}:8); " + pc % f"{a+90}:8")
            s.append(sw % "0,0")
        elif i == 2:
            s.append("\\draw[gris, thick] (0,0) circle (7);")
            for a in range(0, 360, 60):
                s.append(pc % f"{a+90}:7")
        elif i == 3:
            pts = [f"{a+90}:8" for a in range(0, 360, 72)]
            for a in range(5):
                for b in range(a + 1, 5):
                    s.append(f"\\draw[gris] ({pts[a]}) -- ({pts[b]});")
            for q in pts:
                s.append(pc % q)
        else:
            s.append(sw % "0,7")
            for xx in (-6, 6):
                s.append(f"\\draw[gris] (0,7) -- ({xx},0); " + sw % f"{xx},0")
                for dx in (-3.5, 3.5):
                    s.append(f"\\draw[gris] ({xx},0) -- ({xx+dx},-7); " + pc % f"{xx+dx},-7")
        s.append(f"\\node[font=\\small\\bfseries, text=prune] at (0,-17) {{\\RTLt{{{md(tx(names[i], L), L)}}}}};")
        s.append("\\end{scope}")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


# ---------------------------------------------------------------- code
ENC_DEF = {"fr": "struct segment {           /* couche 4 */\n    int port_src, port_dst;\n    char donnees[32];\n};\nstruct paquet {            /* couche 3 */\n    char ip_src[16], ip_dst[16];\n    struct segment seg;\n};\nstruct trame {             /* couche 2 */\n    char mac_dst[18];\n    struct paquet pqt;\n    int crc;\n};"}
ENC_DEF["en"] = ENC_DEF["ar"] = (ENC_DEF["fr"].replace("donnees", "data").replace("paquet", "packet")
                                 .replace("trame", "frame").replace("pqt", "pkt").replace("couche", "layer"))
ENC_RUN = {"fr": 'struct trame t;\nstrcpy(t.pqt.seg.donnees, "GET /notes");\nt.pqt.seg.port_dst = 80;\nstrcpy(t.pqt.ip_dst, "193.194.83.10");\nprintf("Taille : %zu octets\\n", sizeof t);'}
ENC_RUN["en"] = ENC_RUN["ar"] = ('struct frame t;\nstrcpy(t.pkt.seg.data, "GET /notes");\nt.pkt.seg.port_dst = 80;\n'
                                 'strcpy(t.pkt.ip_dst, "193.194.83.10");\nprintf("Size: %zu bytes\\n", sizeof t);')
SIZE_OUT = {"fr": "Taille : 96 octets", "en": "Size: 96 bytes", "ar": "Size: 96 bytes"}
DATA = {"fr": "donnees", "en": "data", "ar": "data"}

SLIDES = [
    # ---------------------------------------------- Prérequis
    comp(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), WORD,
         [[T("Réseau", "Network", "الشبكة"), T("des appareils reliés pour échanger des données", "devices linked to exchange data", "أجهزة مرتبطة لتتبادل المعطيات")],
          [T("Bit, octet", "Bit, byte", "البت، البايت"), T("un 0 ou un 1 ; un octet = 8 bits (A = `01000001`)", "a 0 or a 1; a byte = 8 bits (A = `01000001`)", "0 أو 1؛ البايت = 8 بتات، مثلًا A هو `01000001`")],
          [T("Protocole", "Protocol", "البروتوكول"), T("les règles que deux machines suivent pour se parler", "the rules two machines follow to talk", "القواعد التي يتبعها جهازان للتخاطب")]],
         widths=[0.25, 0.69]),
    comp(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), WORD,
         [[T("Adresse", "Address", "العنوان"), T("un numéro qui désigne une machine : `192.168.1.10`", "a number that names a machine: `192.168.1.10`", "رقم يعيّن جهازًا: `192.168.1.10`")],
          [T("Client", "Client", "الزبون"), T("le programme qui demande : ton navigateur", "the program that asks: your browser", "البرنامج الذي يطلب: متصفحك")],
          [T("Serveur", "Server", "الخادم"), T("le programme qui répond : le site PROGRES", "the program that answers: the PROGRES site", "البرنامج الذي يجيب: موقع PROGRES")]],
         widths=[0.25, 0.69]),

    # ---------------------------------------------- 1. Usages
    intro(T("Les usages des réseaux", "What networks are for", "استخدامات الشبكات"),
          [(T("Nœud", "Node", "العقدة"), T("chaque appareil relié au réseau", "each device linked to the network", "كل جهاز متصل بالشبكة")),
           (T("Support", "Medium", "الوسط"), T("ce qui relie : câble ou ondes radio", "what links them: cable or radio waves", "ما يربط بينها: كابل أو موجات راديو"))],
          T("des machines reliées sont bien plus utiles qu'une machine seule.", "linked machines are much more useful than one machine alone.", "الأجهزة المترابطة أنفع بكثير من جهاز وحيد.")),
    mindmap(T("Les usages des réseaux", "What networks are for", "استخدامات الشبكات"), T("Un\nréseau", "A\nnetwork", "الشبكة"),
            [(T("Communiquer", "Communicate", "التواصل"), T("e-mail, messagerie, appels vidéo", "e-mail, messaging, video calls", "البريد، المراسلة، مكالمات الفيديو"), "prune"),
             (T("Partager", "Share", "المشاركة"), T("fichiers, imprimante, Internet", "files, printer, Internet", "الملفات، الطابعة، الإنترنت"), "rose"),
             (T("Accéder à distance", "Remote access", "الوصول عن بعد"), T("PROGRES, Moodle, BaridiMob", "PROGRES, Moodle, BaridiMob", "PROGRES، Moodle، BaridiMob"), "menthe"),
             (T("Calculer ensemble", "Compute together", "الحساب المشترك"), T("serveurs et cloud", "servers and cloud", "الخوادم والسحابة"), "soleil"),
             (T("Apprendre", "Learn", "التعلّم"), T("vidéos et cours en ligne", "videos and online courses", "الفيديوهات والدروس عبر الإنترنت"), "corail")],
            layout="radial", note=T("un réseau sert à **échanger des données**.", "a network is for **exchanging data**.", "الشبكة تُستعمل **لتبادل المعطيات**.")),
    steps(T("Une journée d'Amina", "A day in Amina's life", "يوم من حياة أمينة"),
          [("prune", T("Matin", "Morning", "صباحًا"), T("ses notes sur **PROGRES**, Wi-Fi de la cité U", "her marks on **PROGRES**, cité U Wi-Fi", "نقاطها على **PROGRES** عبر Wi-Fi الإقامة")),
           ("rose", T("Midi", "Noon", "ظهرًا"), T("une facture payée avec **BaridiMob**, 4G Mobilis", "a bill paid with **BaridiMob**, Mobilis 4G", "فاتورة تُدفع بـ **BaridiMob** عبر 4G موبيليس")),
           ("soleil", T("Soir", "Evening", "مساءً"), T("son rapport de TP envoyé par e-mail", "her lab report sent by e-mail", "تقرير التطبيقات يُرسل بالبريد"))],
          note=T("Trois réseaux, une seule idée : échanger.", "Three networks, one idea: exchanging.", "ثلاث شبكات وفكرة واحدة: التبادل.")),

    # ---------------------------------------------- 2. Caractéristiques
    intro(T("Les caractéristiques physiques", "Physical characteristics", "الخصائص الفيزيائية"),
          [(T("Débit", "Throughput", "سرعة النقل"), T("le nombre de bits envoyés par seconde (bit/s)", "the number of bits sent per second (bit/s)", "عدد البتات المرسلة في الثانية `bit/s`")),
           (T("Latence", "Latency", "زمن الاستجابة"), T("le temps du trajet d'un bit (ms)", "the travel time of a bit (ms)", "زمن رحلة البت بالميلي ثانية `ms`"))],
          T("quelques grandeurs simples suffisent pour comparer deux réseaux.", "a few simple measures are enough to compare two networks.", "بعض المقادير البسيطة تكفي لمقارنة شبكتين.")),
    cards(T("Quatre grandeurs", "Four measures", "أربعة مقادير"),
          [("prune", "\\faTachometer*", T("Débit", "Throughput", "سرعة النقل"), T("bits par seconde ; fibre : 100 Mbit/s", "bits per second; fibre: 100 Mbit/s", "بتات في الثانية؛ الألياف: `100 Mbit/s`")),
           ("rose", "\\faClock", T("Latence", "Latency", "زمن الاستجابة"), T("temps du trajet ; 47 ms vers l'étranger", "travel time; 47 ms to a server abroad", "زمن الرحلة؛ `47 ms` نحو الخارج")),
           ("menthe", "\\faWifi", T("Portée", "Range", "المدى"), T("distance couverte ; Wi-Fi : environ 30 m", "distance covered; Wi-Fi: about 30 m", "المسافة المغطاة؛ Wi-Fi: حوالي `30 m`"))],
          note=T("Et le **taux d'erreur** : plus élevé en radio que sur une fibre.", "And the **error rate**: higher over radio than over fibre.", "و**نسبة الأخطاء**: أعلى في الراديو منها في الألياف.")),
    text(T("Combien de temps pour envoyer ?", "How long to send?", "كم يستغرق الإرسال؟"),
         [T("Temps = taille en **bits** / débit. Attention : 1 octet = 8 bits !", "Time = size in **bits** / throughput. Careful: 1 byte = 8 bits!", "الزمن = الحجم **بالبت** ÷ السرعة. انتبه: البايت = 8 بتات!"),
          T("Rapport PDF de 5 Mo = 40 Mbit. À 10 Mbit/s : `40 / 10 = 4` secondes.", "A 5 MB PDF report = 40 Mbit. At 10 Mbit/s: `40 / 10 = 4` seconds.", "تقرير PDF من `5 MB` = `40 Mbit`. بسرعة `10 Mbit/s`: `40 / 10 = 4` ثوانٍ.")],
         pic=chain([T("5 Mo", "5 MB", "`5 MB`"), T("x 8 = 40 Mbit", "x 8 = 40 Mbit", "`x 8 = 40 Mbit`"), T("/ 10 Mbit/s", "/ 10 Mbit/s", "`/ 10 Mbit/s`"), T("4 secondes", "4 seconds", "4 ثوانٍ")],
                   ["prune", "rose", "soleil", "menthe"])),
    code(T("Mesurer la latence avec ping", "Measure latency with ping", "قياس زمن الاستجابة بـ ping"),
         [T("`ping` envoie un petit paquet et attend la réponse : le temps **aller-retour**.", "`ping` sends a small packet and waits for the answer: the **round trip** time.", "`ping` يرسل حزمة صغيرة وينتظر الرد: زمن **الذهاب والإياب**.")],
         "ping -c 3 8.8.8.8",
         "...: icmp_seq=1 ttl=113 time=47.7 ms\n...: icmp_seq=2 ttl=113 time=47.0 ms\n...: icmp_seq=3 ttl=113 time=47.2 ms",
         badge="Terminal"),
    intro(T("Les tailles de réseaux", "Network sizes", "أحجام الشبكات"),
          [(T("LAN", "LAN", "LAN"), T("réseau local : une salle, un bâtiment", "local network: a room, a building", "شبكة محلية: قاعة أو مبنى")),
           (T("WAN", "WAN", "WAN"), T("réseau étendu : un pays, le monde", "wide network: a country, the world", "شبكة واسعة: بلد أو العالم"))],
          T("on classe les réseaux selon la **distance** couverte.", "we classify networks by the **distance** they cover.", "نصنّف الشبكات حسب **المسافة** التي تغطيها.")),
    mindmap(T("Les tailles de réseaux", "Network sizes", "أحجام الشبكات"), T("Les tailles", "The sizes", "الأحجام"),
            [(T("PAN", "PAN", "PAN"), T("quelques mètres : écouteurs Bluetooth", "a few metres: Bluetooth earphones", "بضعة أمتار: سماعات Bluetooth"), "prune"),
             (T("LAN", "LAN", "LAN"), T("un bâtiment : le labo de l'ENSB", "a building: the ENSB lab", "مبنى: مخبر ENSB"), "rose"),
             (T("MAN", "MAN", "MAN"), T("une ville : la fibre d'une université", "a city: a university's fibre", "مدينة: ألياف جامعة"), "menthe"),
             (T("WAN", "WAN", "WAN"), T("le monde : Internet, la 4G de Djezzy", "the world: Internet, Djezzy 4G", "العالم: الإنترنت، 4G جيزي"), "soleil")],
            layout="tree", note=T("PAN < LAN < MAN < WAN.", "PAN < LAN < MAN < WAN.", "`PAN < LAN < MAN < WAN`")),

    # ---------------------------------------------- 3. Topologies
    intro(T("Les topologies", "Topologies", "الطوبولوجيات"),
          [(T("Topologie", "Topology", "الطوبولوجيا"), T("la **forme** des liaisons entre les nœuds", "the **shape** of the links between nodes", "**شكل** الروابط بين العقد")),
           (T("Switch", "Switch", "المبدّل"), T("la boîte centrale qui relie les PC d'une salle", "the central box that links the PCs of a room", "العلبة المركزية التي تربط حواسيب القاعة"))],
          T("cinq formes de base ; chacune a ses forces et ses faiblesses.", "five basic shapes; each has strengths and weaknesses.", "خمسة أشكال أساسية؛ لكل منها نقاط قوة وضعف.")),
    text(T("Cinq topologies", "Five topologies", "خمس طوبولوجيات"),
         [T("Un rond = un ordinateur. Un carré rose = un switch.", "A dot = a computer. A pink square = a switch.", "الدائرة = حاسوب. المربع الوردي = مبدّل.")],
         pic=topo_pic),
    comp(T("Bus, étoile, anneau", "Bus, star, ring", "الخط، النجمة، الحلقة"), [T("Topologie", "Topology", "الطوبولوجيا"), T("Avantage", "Strength", "الميزة"), T("Inconvénient", "Weakness", "العيب")],
         [[T("Bus", "Bus", "الخط"), T("simple, peu de câble", "simple, little cable", "بسيطة، كابل قليل"), T("câble coupé = tout tombe", "cable cut = everything stops", "انقطاع الكابل = توقف الكل")],
          [T("Étoile", "Star", "النجمة"), T("un PC en panne ne gêne pas les autres", "a broken PC does not disturb the others", "عطل حاسوب لا يزعج الآخرين"), T("centre en panne = plus rien", "centre down = nothing works", "عطل المركز = لا شيء يعمل")],
          [T("Anneau", "Ring", "الحلقة"), T("pas de collisions", "no collisions", "لا تصادمات"), T("un nœud en panne coupe l'anneau", "a broken node cuts the ring", "عطل عقدة يقطع الحلقة")]]),
    comp(T("Maillée et arbre", "Mesh and tree", "الشبكية والشجرة"), [T("Topologie", "Topology", "الطوبولوجيا"), T("Avantage", "Strength", "الميزة"), T("Inconvénient", "Weakness", "العيب")],
         [[T("Maillée", "Mesh", "الشبكية"), T("plusieurs chemins : très fiable", "several paths: very reliable", "عدة مسارات: موثوقة جدًّا"), T("beaucoup de câbles, cher", "many cables, expensive", "كابلات كثيرة، مكلفة")],
          [T("Arbre", "Tree", "الشجرة"), T("facile à agrandir", "easy to extend", "سهلة التوسيع"), T("la racine est un point faible", "the root is a weak point", "الجذر نقطة ضعف")]],
         lines=[T("Maillage complet de `n` machines : `n(n-1)/2` liens. Pour 5 : `5 x 4 / 2 = 10`.", "Full mesh of `n` machines: `n(n-1)/2` links. For 5: `5 x 4 / 2 = 10`.", "ربط كامل لـ `n` أجهزة: `n(n-1)/2` رابطًا. لخمسة: `5 x 4 / 2 = 10`.")]),
    cards(T("Le labo de l'ENSB", "The ENSB lab", "مخبر ENSB"),
          [("prune", "\\faStar", T("Étoile", "Star", "نجمة"), T("les 30 PC du labo vont à un switch", "the 30 lab PCs go to one switch", "حواسيب المخبر الثلاثون متصلة بمبدّل")),
           ("menthe", "\\faSitemap", T("Arbre", "Tree", "شجرة"), T("les switchs des étages vont au switch principal", "floor switches go to the main switch", "مبدّلات الطوابق متصلة بالمبدّل الرئيسي")),
           ("soleil", "\\faProjectDiagram", T("Maillée", "Mesh", "شبكية"), T("Internet : si un lien tombe, on passe ailleurs", "Internet: if a link fails, go another way", "الإنترنت: إذا سقط رابط نمرّ من طريق آخر"))]),

    # ---------------------------------------------- 4. Modèles
    intro(T("Les modèles en couches", "Layered models", "النماذج الطبقية"),
          [(T("Couche", "Layer", "الطبقة"), T("une partie du travail, avec son rôle et ses protocoles", "one part of the work, with its role and protocols", "جزء من العمل، له دوره وبروتوكولاته")),
           (T("OSI", "OSI", "OSI"), T("modèle théorique en 7 couches (1984)", "theoretical model with 7 layers (1984)", "نموذج نظري من 7 طبقات، سنة 1984")),
           (T("TCP/IP", "TCP/IP", "TCP/IP"), T("le modèle qu'Internet utilise vraiment", "the model Internet really uses", "النموذج الذي يستعمله الإنترنت فعلًا"))],
          T("on découpe la communication en couches : chacune fait un seul travail.", "we split communication into layers: each does one job.", "نقسّم الاتصال إلى طبقات: كل طبقة تقوم بعمل واحد.")),
    text(T("L'idée des couches : la lettre", "The idea of layers: the letter", "فكرة الطبقات: الرسالة البريدية"),
         [T("Tu écris la lettre, tu mets l'adresse, le facteur la transporte.", "You write the letter, you add the address, the postman carries it.", "تكتب الرسالة، تضع العنوان، وساعي البريد ينقلها."),
          T("Le facteur ne lit pas ta lettre ; toi, tu ne conduis pas le camion.", "The postman does not read your letter; you do not drive the truck.", "ساعي البريد لا يقرأ رسالتك؛ وأنت لا تقود الشاحنة.")],
         pic=chain([T("Écrire (application)", "Write (application)", "الكتابة: التطبيق"), T("Adresse (réseau)", "Address (network)", "العنوان: الشبكة"), T("Camion (physique)", "Truck (physical)", "الشاحنة: الفيزيائية")],
                   ["corail", "menthe", "prune"])),
    mindmap(T("Le modèle Internet : 5 couches", "The Internet model: 5 layers", "نموذج الإنترنت: 5 طبقات"), T("Modèle Internet", "Internet model", "نموذج الإنترنت"),
            [(T("5. Application", "5. Application", "5. التطبيق"), T("le service : web, e-mail", "the service: web, e-mail", "الخدمة: الويب، البريد"), "corail"),
             (T("4. Transport", "4. Transport", "4. النقل"), T("d'un programme à l'autre", "program to program", "من برنامج إلى برنامج"), "soleil"),
             (T("3. Réseau", "3. Network", "3. الشبكة"), T("d'une machine à l'autre", "machine to machine", "من جهاز إلى جهاز"), "menthe"),
             (T("2. Liaison", "2. Link", "2. الربط"), T("d'un voisin au suivant", "neighbour to neighbour", "من جار إلى جار"), "rose"),
             (T("1. Physique", "1. Physical", "1. الفيزيائية"), T("les bits sur le fil", "bits on the wire", "البتات على السلك"), "prune")],
            layout="tree", note=T("chaque couche parle avec **la même couche** en face.", "each layer talks to **the same layer** on the other side.", "كل طبقة تتحدث مع **نفس الطبقة** في الجهة المقابلة.")),
    comp(T("Les couches hautes", "The upper layers", "الطبقات العليا"), [T("Couche", "Layer", "الطبقة"), T("Unité de données", "Data unit", "وحدة المعطيات"), T("Adresse", "Address", "العنوان")],
         [[T("Application", "Application", "التطبيق"), T("message", "message", "الرسالة"), T("un nom : `progres.mesrs.dz`", "a name: `progres.mesrs.dz`", "اسم: `progres.mesrs.dz`")],
          [T("Transport", "Transport", "النقل"), T("segment", "segment", "المقطع"), T("un port : `80`", "a port: `80`", "منفذ: `80`")],
          [T("Réseau", "Network", "الشبكة"), T("paquet", "packet", "الحزمة"), T("une adresse IP", "an IP address", "عنوان IP")]]),
    comp(T("Les couches basses", "The lower layers", "الطبقات الدنيا"), [T("Couche", "Layer", "الطبقة"), T("Unité de données", "Data unit", "وحدة المعطيات"), T("Adresse", "Address", "العنوان")],
         [[T("Liaison", "Link", "الربط"), T("trame", "frame", "الإطار"), T("une adresse MAC", "a MAC address", "عنوان MAC")],
          [T("Physique", "Physical", "الفيزيائية"), T("bit", "bit", "البت"), T("aucune", "none", "لا يوجد")]],
         lines=[T("Retiens l'ordre : message, segment, paquet, trame, bits.", "Remember the order: message, segment, packet, frame, bits.", "احفظ الترتيب: رسالة، مقطع، حزمة، إطار، بتات.")]),
    intro(T("L'encapsulation", "Encapsulation", "التغليف"),
          [(T("En-tête", "Header", "الترويسة"), T("les informations qu'une couche ajoute devant les données", "the information a layer adds in front of the data", "المعلومات التي تضيفها طبقة أمام المعطيات")),
           (T("Encapsuler", "Encapsulate", "التغليف"), T("mettre dans une enveloppe, couche après couche", "put in an envelope, layer after layer", "الوضع في ظرف، طبقة بعد طبقة"))],
          T("en descendant, chaque couche ajoute son en-tête ; en face, on l'enlève.", "going down, each layer adds its header; on arrival, it is removed.", "عند النزول تضيف كل طبقة ترويستها؛ وفي الجهة المقابلة تُنزع.")),
    text(T("L'encapsulation", "Encapsulation", "التغليف"),
         [T("Le message descend : chaque couche ajoute **son en-tête**.", "The message goes down: each layer adds **its header**.", "الرسالة تنزل: كل طبقة تضيف **ترويستها**."),
          T("À l'arrivée, on enlève les en-têtes : c'est la **décapsulation**.", "On arrival, the headers are removed: this is **decapsulation**.", "عند الوصول تُنزع الترويسات: هذا **فك التغليف**.")],
         pic=chain([T("Message", "Message", "رسالة"), T("+ port = segment", "+ port = segment", "+ منفذ = مقطع"), T("+ IP = paquet", "+ IP = packet", "+ IP = حزمة"), T("+ MAC = trame", "+ MAC = frame", "+ MAC = إطار"), T("bits", "bits", "بتات")],
                   ["corail", "soleil", "menthe", "rose", "prune"])),
    code(T("En C : la trame contient le paquet", "In C: the frame contains the packet", "بلغة C: الإطار يحتوي الحزمة"),
         [],
         ENC_DEF, SIZE_OUT, badge="C"),
    run(T("Remplir une trame, couche par couche", "Filling a frame, layer by layer", "ملء إطار، طبقة بعد طبقة"), ENC_RUN,
        {L: [(1, None, None, T("Une trame vide est créée en mémoire.", "An empty frame is created in memory.", "يُنشأ إطار فارغ في الذاكرة.")),
         (2, {DATA[L]: "GET /notes"}, None, T("Application : le message de l'utilisateur.", "Application: the user's message.", "التطبيق: رسالة المستعمل.")),
         (3, {"port_dst": "80"}, None, T("Transport : le port du service web.", "Transport: the web service port.", "النقل: منفذ خدمة الويب.")),
         (4, {"ip_dst": "193.194.83.10"}, None, T("Réseau : l'adresse IP du serveur.", "Network: the server's IP address.", "الشبكة: عنوان IP للخادم.")),
         (5, None, SIZE_OUT[L], T("Toutes les couches tiennent dans 96 octets.", "All the layers fit in 96 bytes.", "كل الطبقات في 96 بايتًا."))] for L in ("fr", "en", "ar")},
        intro=T("`t.pqt.seg.donnees` : chaque point fait **descendre d'une couche**.", "`t.pkt.seg.data`: each dot goes **one layer down**.", "`t.pkt.seg.data`: كل نقطة **تنزل طبقة**."),
        badge="C"),
    comp(T("OSI ou TCP/IP ?", "OSI or TCP/IP?", "OSI أم TCP/IP؟"), [T("Critère", "Criterion", "المعيار"), T("OSI", "OSI", "OSI"), T("TCP/IP", "TCP/IP", "TCP/IP")],
         [[T("Couches", "Layers", "الطبقات"), T("7", "7", "7"), T("4, ou 5 avec la couche physique", "4, or 5 with the physical layer", "4، أو 5 مع الطبقة الفيزيائية")],
          [T("Origine", "Origin", "الأصل"), T("ISO : pensé sur papier d'abord", "ISO: designed on paper first", "ISO: صُمّم على الورق أولًا"), T("ARPANET : protocoles d'abord", "ARPANET: protocols first", "ARPANET: البروتوكولات أولًا")],
          [T("Usage", "Use", "الاستعمال"), T("sert à **expliquer**", "used to **explain**", "يُستعمل **للشرح**"), T("le modèle **d'Internet**", "the model **of Internet**", "نموذج **الإنترنت**")]]),

    # ---------------------------------------------- 5. Équipements
    intro(T("Les équipements", "Network devices", "التجهيزات"),
          [(T("Équipement", "Device", "التجهيز"), T("une boîte qui relie des câbles ou des réseaux", "a box that links cables or networks", "علبة تربط كابلات أو شبكات")),
           (T("Passerelle", "Gateway", "البوابة"), T("traduit entre deux protocoles différents", "translates between two different protocols", "تترجم بين بروتوكولين مختلفين"))],
          T("plus la couche est haute, plus l'équipement est « intelligent ».", "the higher the layer, the \"smarter\" the device.", "كلما علت الطبقة كان التجهيز «أذكى».")),
    mindmap(T("Quel équipement choisir ?", "Which device to choose?", "أي تجهيز نختار؟"), T("Je veux\nrelier...", "I want\nto link...", "أريد أن\nأربط..."),
            [(T("deux câbles trop longs", "two cables too long", "كابلين طويلين جدًّا"), T("un **répéteur** (couche 1)", "a **repeater** (layer 1)", "**مكرّر** (الطبقة 1)"), "prune"),
             (T("les PC d'une salle", "the PCs of a room", "حواسيب قاعة"), T("un **switch** (couche 2)", "a **switch** (layer 2)", "**مبدّل** (الطبقة 2)"), "rose"),
             (T("mon réseau à Internet", "my network to Internet", "شبكتي بالإنترنت"), T("un **routeur** (couche 3)", "a **router** (layer 3)", "**موجّه** (الطبقة 3)"), "menthe"),
             (T("deux protocoles", "two protocols", "بروتوكولين"), T("une **passerelle** (couches hautes)", "a **gateway** (upper layers)", "**بوابة** (الطبقات العليا)"), "corail")],
            layout="ptree"),
    comp(T("Couches 1 et 2", "Layers 1 and 2", "الطبقتان 1 و 2"), [T("Équipement", "Device", "التجهيز"), T("Ce qu'il fait", "What it does", "عمله"), T("Exemple", "Example", "مثال")],
         [[T("Répéteur, hub (1)", "Repeater, hub (1)", "المكرّر، الموزّع (1)"), T("régénère ou recopie les bits sur **tous** les ports", "regenerates or copies the bits to **all** ports", "يجدّد البتات أو ينسخها إلى **كل** المنافذ"), T("répéteur Wi-Fi du couloir", "the corridor Wi-Fi repeater", "مكرّر Wi-Fi في الرواق")],
          [T("Pont (2)", "Bridge (2)", "الجسر (2)"), T("relie deux segments, filtre par MAC", "links two segments, filters by MAC", "يربط قطعتين ويصفّي حسب MAC"), T("relier deux salles", "linking two rooms", "ربط قاعتين")],
          [T("Switch (2)", "Switch (2)", "المبدّل (2)"), T("envoie la trame **au bon port** seulement", "sends the frame **to the right port** only", "يرسل الإطار **إلى المنفذ الصحيح** فقط"), T("le switch du labo", "the lab switch", "مبدّل المخبر")]]),
    comp(T("Couche 3 et au-dessus", "Layer 3 and above", "الطبقة 3 وما فوقها"), [T("Équipement", "Device", "التجهيز"), T("Ce qu'il fait", "What it does", "عمله"), T("Exemple", "Example", "مثال")],
         [[T("Routeur (3)", "Router (3)", "الموجّه (3)"), T("relie des réseaux, choisit le chemin (IP)", "links networks, chooses the path (IP)", "يربط الشبكات ويختار المسار حسب IP"), T("la box fibre d'Algérie Télécom", "the Algérie Télécom fibre box", "علبة ألياف اتصالات الجزائر")],
          [T("Passerelle (4 à 7)", "Gateway (4 to 7)", "البوابة (4 إلى 7)"), T("traduit entre deux protocoles", "translates between two protocols", "تترجم بين بروتوكولين"), T("passerelle e-mail, VoIP", "e-mail gateway, VoIP", "بوابة البريد، VoIP")]]),
    cards(T("Hub ou switch ?", "Hub or switch?", "الموزّع أم المبدّل؟"),
          [("corail", "\\faBullhorn", T("Hub", "Hub", "الموزّع"), T("envoie tout à tous : beaucoup de collisions", "sends everything to everyone: many collisions", "يرسل كل شيء للجميع: تصادمات كثيرة")),
           ("menthe", "\\faExchange*", T("Switch", "Switch", "المبدّل"), T("apprend quelle MAC est sur quel port", "learns which MAC is on which port", "يتعلّم أي عنوان MAC على أي منفذ")),
           ("prune", "\\faRoute", T("Routeur", "Router", "الموجّه"), T("la « passerelle par défaut » de ta box", "the \"default gateway\" of your box", "«البوابة الافتراضية» في علبتك"))]),

    # ---------------------------------------------- Quiz
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Combien de temps pour envoyer 10 Mo à 20 Mbit/s ?", "How long to send 10 MB at 20 Mbit/s?", "كم يستغرق إرسال `10 MB` بسرعة `20 Mbit/s`؟")],
         T("10 Mo = 80 Mbit, donc `80 / 20 = 4` secondes.", "10 MB = 80 Mbit, so `80 / 20 = 4` seconds.", "`10 MB = 80 Mbit` إذن `80 / 20 = 4` ثوانٍ.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Combien de liens pour mailler complètement 6 machines ?", "How many links to fully mesh 6 machines?", "كم رابطًا لربط 6 أجهزة ربطًا كاملًا؟")],
         T("`6 x 5 / 2 = 15` liens.", "`6 x 5 / 2 = 15` links.", "`6 x 5 / 2 = 15` رابطًا.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Unité de données de la couche réseau ? Et de la couche liaison ?", "Data unit of the network layer? And of the link layer?", "وحدة معطيات طبقة الشبكة؟ وطبقة الربط؟")],
         T("Un **paquet** (réseau) et une **trame** (liaison).", "A **packet** (network) and a **frame** (link).", "**حزمة** للشبكة و**إطار** للربط.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Un équipement lit l'adresse IP pour choisir un chemin. Lequel ?", "A device reads the IP address to choose a path. Which one?", "تجهيز يقرأ عنوان IP ليختار المسار. ما هو؟")],
         T("Un **routeur** (couche 3).", "A **router** (layer 3).", "**الموجّه** (الطبقة 3).")),
]
