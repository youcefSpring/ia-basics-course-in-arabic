"""Chapitre 5 : Couche transport (fr, en, ar)."""
from gen import T, text, code, run, comp, quiz, chain, mindmap, intro, curve, md, tx, steps, cards, bars

NUM = 5
TITLE = T("La couche transport", "The transport layer", "طبقة النقل")
SUB = T("Ports et sockets, UDP et TCP, qualité de service, contrôle de congestion",
        "Ports and sockets, UDP and TCP, quality of service, congestion control",
        "المنافذ والمقابس، UDP و TCP، جودة الخدمة، التحكم في الازدحام")

BRAND_EXTRA = {}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]


def _t(v, L):
    return "\\RTLt{" + md(tx(v, L), L) + "}"


# ---------------------------------------------------------------- dessins
def hs_pic(L):
    """La poignée de main en trois temps, avec seq et ack (un message par clic)."""
    ar = L == "ar"
    xc, xs = (100, 10) if ar else (10, 100)
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]",
         f"\\node[font=\\small\\bfseries, text=prune] at ({xc},5) {{{_t(T('Client', 'Client', 'الزبون'), L)}}};",
         f"\\node[font=\\small\\bfseries, text=rose] at ({xs},5) {{{_t(T('Serveur', 'Server', 'الخادم'), L)}}};",
         f"\\draw[prune, thick] ({xc},1) -- ({xc},-36); \\draw[rose, thick] ({xs},1) -- ({xs},-36);"]
    msgs = [(xc, xs, 0, "prune", "SYN  seq=300"),
            (xs, xc, -12, "rose", "SYN-ACK  seq=800  ack=301"),
            (xc, xs, -24, "menthe", "ACK  seq=301  ack=801")]
    for k, (a, b, y, col, lab) in enumerate(msgs, 1):
        s.append(f"\\draw[-{{Stealth}}, {col}, very thick, visible on=<{k}->] ({a},{y - 2}) -- node[above, sloped, font=\\scriptsize\\ttfamily\\bfseries] {{{lab}}} ({b},{y - 10});")
    s.append("\\end{tikzpicture}}\\end{center}")
    return "\n".join(s)


# ---------------------------------------------------------------- code
UDP = {"fr": 'int s = socket(AF_INET, SOCK_DGRAM, 0);\nstruct sockaddr_in srv = {0};\nsrv.sin_family = AF_INET;\nsrv.sin_port = htons(5000);\ninet_pton(AF_INET, "127.0.0.1",\n          &srv.sin_addr);\nsendto(s, "salam ensb", 10, 0,\n       (void *)&srv, sizeof srv);\nchar b[100];\nint n = recvfrom(s, b, 99, 0, NULL, NULL);\nprintf("reponse : %.*s\\n", n, b);\nclose(s);'}
UDP["en"] = UDP["ar"] = UDP["fr"].replace("reponse", "reply")
UDP_OUT = {"fr": "reponse : SALAM ENSB", "en": "reply : SALAM ENSB", "ar": "reply : SALAM ENSB"}

HS = {"fr": 'int seq_c = 300, seq_s = 800;\nint ack1 = seq_c + 1;        /* SYN-ACK */\nint ack2 = seq_s + 1;        /* ACK */\nint octets = 200;            /* donnees */\nint ack3 = ack1 + octets;    /* reponse */\nprintf("SYN-ACK : ack = %d\\n", ack1);\nprintf("ACK     : ack = %d\\n", ack2);\nprintf("donnees : ack = %d\\n", ack3);',
      "en": 'int seq_c = 300, seq_s = 800;\nint ack1 = seq_c + 1;        /* SYN-ACK */\nint ack2 = seq_s + 1;        /* ACK */\nint bytes = 200;             /* data */\nint ack3 = ack1 + bytes;     /* reply */\nprintf("SYN-ACK : ack = %d\\n", ack1);\nprintf("ACK     : ack = %d\\n", ack2);\nprintf("data    : ack = %d\\n", ack3);'}
HS["ar"] = HS["en"]
OCT = {"fr": "octets", "en": "bytes", "ar": "bytes"}
LAST = {"fr": "donnees : ack = 501", "en": "data    : ack = 501", "ar": "data    : ack = 501"}


def hs_steps(L):
    return [(1, {"seq_c": "300", "seq_s": "800"}, None, T("Chaque côté choisit son premier numéro de séquence.", "Each side picks its first sequence number.", "كل طرف يختار رقم تسلسله الأول.")),
            (2, {"ack1": "301"}, None, T("Le SYN compte pour 1 : le serveur attend l'octet 301.", "The SYN counts as 1: the server expects byte 301.", "الـ SYN يُحسب 1: الخادم ينتظر البايت 301.")),
            (3, {"ack2": "801"}, None, T("Le client accuse le SYN du serveur : 800 + 1.", "The client acknowledges the server's SYN: 800 + 1.", "الزبون يؤكد استلام SYN الخادم: 800 + 1.")),
            (4, {OCT[L]: "200"}, None, T("Connexion ouverte : le client envoie 200 octets.", "Connection open: the client sends 200 bytes.", "الاتصال مفتوح: الزبون يرسل 200 بايت.")),
            (5, {"ack3": "501"}, None, T("ack = seq reçu + octets reçus = 301 + 200.", "ack = received seq + received bytes = 301 + 200.", "`ack` = التسلسل المستلم + البايتات المستلمة = 301 + 200.")),
            (6, None, "SYN-ACK : ack = 301", T("Le 2e message de la poignée de main.", "The 2nd message of the handshake.", "الرسالة الثانية من المصافحة.")),
            (7, None, "ACK     : ack = 801", T("Le 3e message : la connexion est ouverte.", "The 3rd message: the connection is open.", "الرسالة الثالثة: الاتصال مفتوح.")),
            (8, None, LAST[L], T("Le serveur attend maintenant l'octet 501.", "The server now expects byte 501.", "الخادم ينتظر الآن البايت 501."))]


CG = {"fr": 'int cwnd = 1, seuil = 16;\nfor (int rtt = 1; rtt <= 14; rtt++) {\n    printf("%d ", cwnd);\n    if (rtt == 9) {     /* perte */\n        seuil = cwnd / 2; cwnd = seuil;\n        printf("\\n");\n    } else if (cwnd < seuil) {\n        cwnd *= 2;  /* x 2 */\n        if (cwnd > seuil) cwnd = seuil;\n    } else cwnd += 1;  /* + 1 */\n}\nprintf("\\nseuil = %d\\n", seuil);'}
CG["en"] = CG["ar"] = CG["fr"].replace("seuil", "ssth").replace("perte", "loss")
CG_OUT = {"fr": "1 2 4 8 16 17 18 19 20\n10 11 12 13 14\nseuil = 10"}
CG_OUT["en"] = CG_OUT["ar"] = CG_OUT["fr"].replace("seuil", "ssth")

CWND = [(1, 1), (2, 2), (3, 4), (4, 8), (5, 16), (6, 17), (7, 18), (8, 19), (9, 20), (10, 10), (11, 11), (12, 12), (13, 13), (14, 14)]

SLIDES = [
    # ---------------------------------------------- Prérequis
    comp(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), WORD,
         [[T("Processus", "Process", "العملية"), T("un programme en train de tourner : ton navigateur, WhatsApp", "a running program: your browser, WhatsApp", "برنامج قيد التشغيل: متصفحك، WhatsApp")],
          [T("Segment", "Segment", "المقطع"), T("le paquet de la couche transport", "the transport layer packet", "حزمة طبقة النقل")],
          [T("Fiable", "Reliable", "موثوق"), T("rien ne se perd, rien en double, tout dans l'ordre", "nothing lost, nothing doubled, all in order", "لا شيء يضيع ولا يتكرر، والكل بالترتيب")]],
         widths=[0.25, 0.69]),
    comp(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), WORD,
         [[T("ACK", "ACK", "ACK"), T("l'accusé de réception : les deux coches bleues", "the acknowledgement: the two blue ticks", "إشعار الاستلام: العلامتان الزرقاوان")],
          [T("Débit", "Throughput", "معدل النقل"), T("données par seconde : 20 Mbit/s en 4G", "data per second: 20 Mbit/s on 4G", "معطيات في الثانية: `20 Mbit/s` في 4G")],
          [T("RTT", "RTT", "RTT"), T("le temps d'un aller-retour : 50 ms entre Béjaïa et Alger", "the round-trip time: 50 ms between Béjaïa and Algiers", "زمن الذهاب والإياب: `50 ms` بين بجاية والجزائر")]],
         widths=[0.25, 0.69]),
    intro(T("La couche transport", "The transport layer", "طبقة النقل"),
          [(T("Couche transport", "Transport layer", "طبقة النقل"), T("la couche 4 : de programme à programme, de bout en bout", "layer 4: from program to program, end to end", "الطبقة 4: من برنامج إلى برنامج، من طرف إلى طرف"))],
          T("IP amène le paquet à la machine ; le transport, au bon programme.", "IP finds the machine; transport finds the right program.", "IP يوصل الحزمة إلى الجهاز؛ والنقل يسلّمها للبرنامج الصحيح.")),
    mindmap(T("La couche transport", "The transport layer", "طبقة النقل"), T("Couche\ntransport", "Transport\nlayer", "طبقة\nالنقل"),
            [(T("Ports", "Ports", "المنافذ"), T("l'adresse d'un programme", "the address of a program", "عنوان البرنامج"), "prune"),
             (T("UDP", "UDP", "UDP"), T("rapide et simple", "fast and simple", "سريع وبسيط"), "rose"),
             (T("TCP", "TCP", "TCP"), T("fiable et ordonné", "reliable and ordered", "موثوق ومرتّب"), "soleil"),
             (T("Qualité de service", "Quality of service", "جودة الخدمة"), T("débit, délai, gigue, perte", "throughput, delay, jitter, loss", "المعدل، التأخير، الارتعاش، الضياع"), "menthe"),
             (T("Congestion", "Congestion", "الازدحام"), T("ne pas boucher le réseau", "do not clog the network", "عدم سدّ الشبكة"), "corail")],
            layout="radial"),

    # ---------------------------------------------- 1. Ports
    intro(T("Port et socket", "Port and socket", "المنفذ والمقبس"),
          [(T("Port", "Port", "المنفذ"), T("un numéro de 16 bits, de 0 à 65 535, qui désigne un programme", "a 16-bit number, 0 to 65,535, that names a program", "رقم من 16 بت، من 0 إلى 65535، يعيّن برنامجًا")),
           (T("Socket", "Socket", "المقبس"), T("le couple (adresse IP, port)", "the pair (IP address, port)", "الثنائية: عنوان IP والمنفذ"))],
          T("l'IP est l'immeuble, le port est l'appartement.", "the IP is the building, the port is the flat.", "عنوان IP هو العمارة، والمنفذ هو الشقة.")),
    text(T("L'immeuble et l'appartement", "The building and the flat", "العمارة والشقة"),
         [T("Le serveur web de l'ENSB : immeuble `192.168.10.5`, appartement **443**.", "ENSB's web server: building `192.168.10.5`, flat **443**.", "خادم الويب في ENSB: العمارة `192.168.10.5` والشقة **443**."),
          T("Ton navigateur : immeuble `192.168.1.10`, appartement `50312`, au hasard.", "Your browser: building `192.168.1.10`, flat `50312`, at random.", "متصفحك: العمارة `192.168.1.10` والشقة `50312` عشوائيًّا."),
          T("Deux onglets sur le même site ne se mélangent pas : ports différents.", "Two tabs on the same site do not mix: different ports.", "تبويبان على نفس الموقع لا يختلطان: منفذان مختلفان.")],
         pic=chain([T("Navigateur `:50312`", "Browser `:50312`", "المتصفح `:50312`"), T("TCP", "TCP", "TCP"), T("Serveur `:443`", "Server `:443`", "الخادم `:443`")], ["prune", "gris", "rose"])),
    comp(T("Les trois familles de ports", "The three port families", "عائلات المنافذ الثلاث"), [T("Ports", "Ports", "المنافذ"), T("Nom", "Name", "الاسم"), T("Usage", "Use", "الاستعمال")],
         [[T("0 à 1023", "0 to 1023", "من 0 إلى 1023"), T("bien connus", "well-known", "المعروفة"), T("services standard ; il faut être administrateur", "standard services; admin rights needed", "الخدمات القياسية؛ تتطلب صلاحية المسيّر")],
          [T("1024 à 49 151", "1024 to 49,151", "من 1024 إلى 49151"), T("enregistrés", "registered", "المسجّلة"), T("des applications : MySQL 3306", "applications: MySQL 3306", "التطبيقات: MySQL على 3306")],
          [T("49 152 à 65 535", "49,152 to 65,535", "من 49152 إلى 65535"), T("dynamiques", "dynamic", "الديناميكية"), T("choisis au hasard pour les clients", "picked at random for clients", "تُختار عشوائيًّا للزبائن")]]),
    comp(T("Des ports à connaître", "Ports to know", "منافذ يجب معرفتها"), [T("Port", "Port", "المنفذ"), T("Transport", "Transport", "النقل"), T("Service", "Service", "الخدمة")],
         [[T("22, 25", "22, 25", "22، 25"), T("TCP", "TCP", "TCP"), T("SSH (accès à distance), SMTP (envoi d'e-mail)", "SSH (remote access), SMTP (sending e-mail)", "SSH للوصول عن بعد، SMTP لإرسال البريد")],
          [T("53, 67", "53, 67", "53، 67"), T("UDP", "UDP", "UDP"), T("DNS (les noms), DHCP (les adresses)", "DNS (names), DHCP (addresses)", "DNS للأسماء، DHCP للعناوين")],
          [T("80, 443", "80, 443", "80، 443"), T("TCP", "TCP", "TCP"), T("HTTP (web), HTTPS (web sûr)", "HTTP (web), HTTPS (secure web)", "HTTP للويب، HTTPS للويب الآمن")]],
         lines=[T("Sous Linux, `ss -tln` liste les ports TCP en écoute.", "On Linux, `ss -tln` lists the listening TCP ports.", "في لينكس، `ss -tln` يعرض منافذ TCP المنصتة.")]),

    comp(T("Cinq valeurs pour une connexion", "Five values for a connection", "خمس قيم لكل اتصال"), [T("Valeur", "Value", "القيمة"), T("Exemple", "Example", "مثال")],
         [[T("Protocole", "Protocol", "البروتوكول"), T("TCP ou UDP", "TCP or UDP", "TCP أو UDP")],
          [T("IP et port source", "Source IP and port", "عنوان IP ومنفذ المصدر"), T("`192.168.1.10`, port `50312`", "`192.168.1.10`, port `50312`", "`192.168.1.10` والمنفذ `50312`")],
          [T("IP et port destination", "Destination IP and port", "عنوان IP ومنفذ الوجهة"), T("`192.168.10.5`, port `443`", "`192.168.10.5`, port `443`", "`192.168.10.5` والمنفذ `443`")]],
         widths=[0.34, 0.6]),
    # ---------------------------------------------- 2. UDP
    intro(T("Le protocole UDP", "The UDP protocol", "بروتوكول UDP"),
          [(T("UDP", "UDP", "UDP"), T("des messages indépendants, **sans connexion** et **sans ACK**", "independent messages, **no connection** and **no ACK**", "رسائل مستقلة، **دون اتصال** و**دون ACK**")),
           (T("En-tête", "Header", "الترويسة"), T("8 octets : ports, longueur, somme de contrôle", "8 bytes: ports, length, checksum", "8 بايتات: المنافذ، الطول، مجموع التحقق"))],
          T("si un message se perd, UDP ne le renvoie pas.", "if a message is lost, UDP does not resend it.", "إذا ضاعت رسالة، لا يعيد UDP إرسالها.")),
    comp(T("L'en-tête UDP : 8 octets", "The UDP header: 8 bytes", "ترويسة UDP: 8 بايتات"), [T("Champ", "Field", "الحقل"), T("Taille", "Size", "الحجم"), T("Rôle", "Role", "الدور")],
         [[T("Port source, port destination", "Source port, destination port", "منفذ المصدر، منفذ الوجهة"), T("2 + 2 octets", "2 + 2 bytes", "2 + 2 بايت"), T("le programme qui envoie, celui qui reçoit", "the sending program, the receiving one", "البرنامج المرسل، والبرنامج المستقبل")],
          [T("Longueur", "Length", "الطول"), T("2 octets", "2 bytes", "2 بايت"), T("en-tête + données", "header + data", "الترويسة + المعطيات")],
          [T("Somme de contrôle", "Checksum", "مجموع التحقق"), T("2 octets", "2 bytes", "2 بايت"), T("détecter une erreur (chapitre 3)", "detect an error (chapter 3)", "كشف خطأ، الفصل 3")]],
         widths=[0.34, 0.18, 0.42]),
    mindmap(T("Où trouve-t-on UDP ?", "Where do we find UDP?", "أين نجد UDP؟"), T("UDP", "UDP", "UDP"),
            [(T("DNS", "DNS", "DNS"), T("question courte : perdue, on redemande", "short question: if lost, ask again", "سؤال قصير: إذا ضاع نعيد السؤال"), "prune"),
             (T("Appels et jeux", "Calls and games", "المكالمات والألعاب"), T("une image en retard ne sert plus", "a late image is useless", "صورة متأخرة لا فائدة منها"), "rose"),
             (T("DHCP", "DHCP", "DHCP"), T("le PC n'a pas encore d'adresse", "the PC has no address yet", "الحاسوب ليس له عنوان بعد"), "menthe")],
            layout="tree"),
    text(T("Un serveur UDP en C", "A UDP server in C", "خادم UDP بلغة C"),
         [T("En C, on parle au réseau avec des **sockets**.", "In C, we talk to the network with **sockets**.", "في C نتكلم مع الشبكة عبر **المقابس**."),
          T("Le serveur renvoie chaque message en majuscules.", "The server sends each message back in capitals.", "الخادم يعيد كل رسالة بالحروف الكبيرة."),
          T("`htons` met le port dans l'ordre réseau : sans lui, 5000 devient 34835.", "`htons` puts the port in network order: without it, 5000 becomes 34835.", "`htons` يضع المنفذ بترتيب الشبكة: بدونه يصبح 5000 هو 34835.")],
         pic=chain([T("`socket`", "`socket`", "`socket`"), T("`bind` port 5000", "`bind` port 5000", "`bind` المنفذ 5000"), T("`recvfrom`", "`recvfrom`", "`recvfrom`"), T("`sendto`", "`sendto`", "`sendto`"), T("`close`", "`close`", "`close`")],
                   ["prune", "rose", "soleil", "menthe", "gris"])),
    code(T("Le client UDP", "The UDP client", "زبون UDP"),
         [T("Lancé avec `./udp_serveur &` puis le client, sur `127.0.0.1`.", "Run with `./udp_server &` then the client, on `127.0.0.1`.", "نشغّل `./udp_server &` ثم الزبون، على `127.0.0.1`.")],
         UDP, UDP_OUT, badge="C"),

    # ---------------------------------------------- 3. TCP
    intro(T("Le protocole TCP", "The TCP protocol", "بروتوكول TCP"),
          [(T("Connexion", "Connection", "الاتصال"), T("TCP ouvre une connexion avant d'envoyer", "TCP opens a connection before sending", "TCP يفتح اتصالًا قبل الإرسال")),
           (T("seq, ack", "seq, ack", "seq و ack"), T("le numéro des octets envoyés, et le prochain octet attendu", "the number of the bytes sent, and the next byte expected", "رقم البايتات المرسلة، والبايت التالي المنتظر"))],
          T("TCP numérote, accuse réception et renvoie ce qui est perdu.", "TCP numbers, acknowledges and resends what is lost.", "TCP يرقّم ويؤكد الاستلام ويعيد إرسال الضائع.")),
    comp(T("Les drapeaux TCP", "The TCP flags", "أعلام TCP"), [T("Drapeau", "Flag", "العلم"), T("Sens", "Meaning", "المعنى")],
         [[T("SYN", "SYN", "SYN"), T("« je veux ouvrir une connexion »", "\"I want to open a connection\"", "«أريد فتح اتصال»")],
          [T("ACK", "ACK", "ACK"), T("« j'accuse réception » : le champ ack est valable", "\"I acknowledge\": the ack field is valid", "«أؤكد الاستلام»: حقل ack صالح")],
          [T("FIN, RST", "FIN, RST", "FIN و RST"), T("« j'ai fini », « connexion refusée ou cassée »", "\"I am done\", \"connection refused or broken\"", "«انتهيت»، «اتصال مرفوض أو مقطوع»")]],
         widths=[0.22, 0.72]),
    text(T("La poignée de main en trois temps", "The three-way handshake", "المصافحة الثلاثية"),
         [T("Règle : **ack = seq reçu + octets reçus** ; un SYN ou un FIN compte pour 1.", "Rule: **ack = received seq + received bytes**; a SYN or FIN counts as 1.", "القاعدة: **ack = التسلسل المستلم + البايتات المستلمة**؛ SYN أو FIN يُحسب 1.")],
         pic=hs_pic),
    run(T("Calculer seq et ack", "Computing seq and ack", "حساب seq و ack"), HS,
        {L: hs_steps(L) for L in ("fr", "en", "ar")},
        intro=T("Le client part de seq = 300, le serveur de seq = 800.", "The client starts at seq = 300, the server at seq = 800.", "الزبون يبدأ من `seq = 300` والخادم من `seq = 800`."), badge="C"),
    text(T("La fermeture", "Closing", "الإغلاق"),
         [T("Chaque côté ferme **son** sens d'envoi : cela fait quatre messages.", "Each side closes **its own** sending direction: four messages.", "كل طرف يغلق اتجاه إرساله **هو**: أربع رسائل.")],
         pic=chain([T("FIN client", "client FIN", "FIN الزبون"), T("ACK serveur", "server ACK", "ACK الخادم"), T("FIN serveur", "server FIN", "FIN الخادم"), T("ACK client", "client ACK", "ACK الزبون")],
                   ["prune", "rose", "rose", "prune"])),
    steps(T("La fenêtre glissante de TCP", "TCP's sliding window", "النافذة المنزلقة في TCP"),
          [("corail", T("Trop lent", "Too slow", "بطيء جدًّا"), T("attendre un ACK après chaque segment", "waiting for an ACK after each segment", "انتظار ACK بعد كل مقطع")),
           ("menthe", T("D'avance", "Ahead", "مسبقًا"), T("envoyer plusieurs segments (chapitre 3)", "send several segments (chapter 3)", "إرسال عدة مقاطع (الفصل 3)")),
           ("prune", T("Le champ Fenêtre", "The Window field", "حقل النافذة"), T("combien d'octets le récepteur peut encore prendre", "how many bytes the receiver can still take", "كم بايتًا يستطيع المستقبل أن يأخذ بعد"))]),
    text(T("Un client et un serveur TCP en C", "A TCP client and server in C", "زبون وخادم TCP بلغة C"),
         [T("Socket de type `SOCK_STREAM`. `connect` lance la poignée de main.", "Socket type `SOCK_STREAM`. `connect` starts the handshake.", "مقبس من نوع `SOCK_STREAM`. الدالة `connect` تبدأ المصافحة."),
          T("Le client envoie « matricule 2024123 ».", "The client sends \"matricule 2024123\".", "الزبون يرسل «matricule 2024123»."),
          T("Le serveur répond « Note du module Reseaux : 15/20 ».", "The server replies \"Note du module Reseaux : 15/20\".", "الخادم يجيب «Note du module Reseaux : 15/20».")],
         pic=chain([T("`socket`, `bind`", "`socket`, `bind`", "`socket` ثم `bind`"), T("`listen`", "`listen`", "`listen`"), T("`accept` / `connect`", "`accept` / `connect`", "`accept` و `connect`"), T("`read`, `write`", "`read`, `write`", "`read` و `write`")],
                   ["prune", "soleil", "rose", "menthe"])),
    mindmap(T("TCP ou UDP ?", "TCP or UDP?", "TCP أم UDP؟"), T("Mon application\na besoin...", "My app\nneeds...", "تطبيقي\nيحتاج..."),
            [(T("de tout recevoir dans l'ordre", "to get everything in order", "استلام كل شيء بالترتيب"), T("**TCP** : web, e-mail, fichiers", "**TCP**: web, e-mail, files", "**TCP**: الويب، البريد، الملفات"), "prune"),
             (T("d'aller vite malgré les pertes", "to be fast despite losses", "السرعة رغم الضياع"), T("**UDP** : appel vidéo, jeu, DNS", "**UDP**: video call, game, DNS", "**UDP**: مكالمة فيديو، لعبة، DNS"), "rose")],
            layout="ptree"),
    comp(T("UDP ou TCP ?", "UDP or TCP?", "UDP أم TCP؟"), [T("Point", "Point", "النقطة"), T("UDP", "UDP", "UDP"), T("TCP", "TCP", "TCP")],
         [[T("Connexion, ordre", "Connection, order", "الاتصال، الترتيب"), T("non, pas garanti", "no, not guaranteed", "لا، غير مضمون"), T("oui, garanti", "yes, guaranteed", "نعم، مضمون")],
          [T("En-tête", "Header", "الترويسة"), T("8 octets", "8 bytes", "8 بايتات"), T("20 octets minimum", "20 bytes minimum", "20 بايتًا على الأقل")],
          [T("Socket en C", "Socket in C", "المقبس في C"), T("`SOCK_DGRAM`", "`SOCK_DGRAM`", "`SOCK_DGRAM`"), T("`SOCK_STREAM`", "`SOCK_STREAM`", "`SOCK_STREAM`")]]),

    # ---------------------------------------------- 4. QoS
    intro(T("La qualité de service", "Quality of service", "جودة الخدمة"),
          [(T("QoS", "QoS", "QoS"), T("dire si le réseau convient à une application", "saying whether the network suits an application", "معرفة هل تناسب الشبكة تطبيقًا ما")),
           (T("Gigue", "Jitter", "الارتعاش"), T("la variation du délai d'un paquet à l'autre", "the variation of the delay from packet to packet", "تغيّر التأخير من حزمة إلى أخرى"))],
          T("un appel et un téléchargement n'ont pas les mêmes besoins.", "a call and a download do not have the same needs.", "المكالمة والتنزيل ليس لهما نفس الحاجات.")),
    mindmap(T("Les quatre critères", "The four criteria", "المعايير الأربعة"), T("QoS", "QoS", "QoS"),
            [(T("Débit", "Throughput", "المعدل"), T("données par seconde", "data per second", "معطيات في الثانية"), "prune"),
             (T("Délai", "Delay", "التأخير"), T("temps du trajet", "travel time", "زمن الرحلة"), "soleil"),
             (T("Gigue", "Jitter", "الارتعاش"), T("variation du délai", "delay variation", "تغيّر التأخير"), "rose"),
             (T("Perte", "Loss", "الضياع"), T("paquets jamais arrivés", "packets that never arrive", "حزم لم تصل أبدًا"), "corail")],
            layout="tree"),
    cards(T("Chaque application a ses besoins", "Each application has its needs", "لكل تطبيق حاجاته"),
          [("prune", "\\faPhone", T("Appel WhatsApp", "WhatsApp call", "مكالمة WhatsApp"), T("très sensible au délai et à la gigue ; perte tolérée", "very sensitive to delay and jitter; loss tolerated", "حساس جدًّا للتأخير والارتعاش؛ الضياع مقبول")),
           ("rose", "\\faVideo", T("Cours en visio", "Online class", "درس بالفيديو"), T("débit élevé, délai ; perte tolérée", "high throughput, delay; loss tolerated", "معدل عالٍ وتأخير؛ الضياع مقبول")),
           ("corail", "\\faFilePdf", T("PDF, e-mail", "PDF, e-mail", "ملف PDF، بريد"), T("peu sensible au temps ; perte **interdite**", "not very time-sensitive; loss **forbidden**", "قليل الحساسية للوقت؛ الضياع **ممنوع**"))]),
    text(T("La gigue pendant un appel", "Jitter during a call", "الارتعاش أثناء المكالمة"),
         [T("Ta voix part toutes les 20 ms, mais les trajets varient :", "Your voice leaves every 20 ms, but the trips vary:", "صوتك يُرسل كل `20 ms`، لكن مدة الرحلات تتغير:")],
         pic=bars([(T("Paquet 1", "Packet 1", "الحزمة 1"), 30, "30 ms"), (T("Paquet 2", "Packet 2", "الحزمة 2"), 90, "90 ms"), (T("Paquet 3", "Packet 3", "الحزمة 3"), 40, "40 ms")],
                  unit=T("délai", "delay", "التأخير"), height=26, width=100)),
    cards(T("Contre la gigue", "Fighting jitter", "مواجهة الارتعاش"),
          [("prune", "\\faHourglassHalf", T("Mémoire tampon", "Buffer", "ذاكرة مؤقتة"), T("le téléphone lisse les écarts", "the phone smooths the gaps", "الهاتف ينعّم الفوارق")),
           ("menthe", "\\faArrowUp", T("Priorité", "Priority", "الأولوية"), T("les routeurs font passer la voix avant les fichiers", "routers let voice go before files", "الموجّهات تمرّر الصوت قبل الملفات"))]),

    # ---------------------------------------------- 5. Congestion
    intro(T("Le contrôle de congestion", "Congestion control", "التحكم في الازدحام"),
          [(T("Congestion", "Congestion", "الازدحام"), T("trop de paquets : le routeur déborde et en jette", "too many packets: the router overflows and drops some", "حزم كثيرة: الموجّه يفيض ويرمي بعضها")),
           (T("cwnd", "cwnd", "cwnd"), T("la fenêtre de congestion : segments envoyés sans ACK", "the congestion window: segments sent without ACK", "نافذة الازدحام: مقاطع تُرسل دون ACK"))],
          T("un embouteillage, comme la route de Tichy un soir d'été.", "a traffic jam, like the Tichy road on a summer evening.", "زحمة مرور، مثل طريق تيشي في مساء صيفي.")),
    steps(T("Les trois règles de TCP", "TCP's three rules", "قواعد TCP الثلاث"),
          [("prune", T("Démarrage lent", "Slow start", "البدء البطيء"), T("`cwnd` part de 1 et double à chaque RTT", "`cwnd` starts at 1 and doubles each RTT", "`cwnd` يبدأ من 1 ويتضاعف كل RTT")),
           ("menthe", T("Évitement", "Avoidance", "التجنب"), T("après le seuil : `cwnd + 1` par RTT", "after the threshold: `cwnd + 1` per RTT", "بعد العتبة: `cwnd + 1` كل RTT")),
           ("corail", T("Perte", "Loss", "الضياع"), T("seuil = `cwnd / 2`, `cwnd` repart du seuil", "threshold = `cwnd / 2`, `cwnd` restarts there", "العتبة = `cwnd / 2` ثم يبدأ `cwnd` منها"))],
          note=T("Monter doucement, descendre vite : c'est l'**AIMD**.", "Go up slowly, come down fast: this is **AIMD**.", "صعود بطيء ونزول سريع: هذا هو **AIMD**.")),
    code(T("Simuler cwnd en C", "Simulating cwnd in C", "محاكاة cwnd بلغة C"),
         [T("14 RTT, seuil de départ 16, une perte au 9e RTT.", "14 RTTs, starting threshold 16, a loss at RTT 9.", "14 RTT، العتبة الأولى 16، ضياع عند RTT رقم 9.")],
         CG, CG_OUT, badge="C"),
    text(T("La courbe en dents de scie", "The sawtooth curve", "منحنى أسنان المنشار"),
         [T("×2 jusqu'à 16, puis +1 ; la perte au RTT 9 coupe cwnd en deux.", "×2 up to 16, then +1; the loss at RTT 9 halves cwnd.", "×2 حتى 16، ثم +1؛ الضياع عند RTT 9 يقسم `cwnd` على اثنين.")],
         pic=curve([(T("cwnd", "cwnd", "cwnd"), CWND, "prune")], T("RTT", "RTT", "RTT"), T("segments", "segments", "مقاطع"), 14, 20,
                   xticks=(2, 4, 6, 8, 10, 12, 14), yticks=(5, 10, 15, 20),
                   notes=[(9, 21.5, T("perte", "loss", "ضياع"))])),

    # ---------------------------------------------- Quiz
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("À quoi sert le port ? Donne le port de HTTPS et celui de DNS.", "What is the port for? Give the HTTPS port and the DNS port.", "ما دور المنفذ؟ أعط منفذ HTTPS ومنفذ DNS.")],
         T("Il désigne le **programme** sur la machine. HTTPS : 443 ; DNS : 53.", "It names the **program** on the machine. HTTPS: 443; DNS: 53.", "يعيّن **البرنامج** في الجهاز. HTTPS: 443؛ DNS: 53.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Pourquoi DNS utilise-t-il UDP pour une question simple ?", "Why does DNS use UDP for a simple question?", "لماذا يستعمل DNS بروتوكول UDP لسؤال بسيط؟")],
         T("Un seul message suffit : TCP ajouterait 3 messages. Perdu ? On redemande.", "One message is enough: TCP would add 3 messages. Lost? Ask again.", "رسالة واحدة تكفي: TCP يضيف 3 رسائل. ضاعت؟ نعيد السؤال.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("SYN avec seq = 300, réponse seq = 800. Les ack ?", "SYN with seq = 300, reply seq = 800. The acks?", "SYN مع `seq = 300` والرد `seq = 800`. ما قيم ack؟")],
         T("SYN-ACK : ack = 301. Dernier ACK : ack = 801.", "SYN-ACK: ack = 301. Last ACK: ack = 801.", "`SYN-ACK`: `ack = 301`. آخر ACK: `ack = 801`.")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("cwnd = 24 et une perte arrive. Seuil et cwnd (Reno) ?", "cwnd = 24 and a loss happens. Threshold and cwnd (Reno)?", "`cwnd = 24` ويحدث ضياع. ما العتبة و `cwnd` في Reno؟")],
         T("Seuil = 24 / 2 = 12 ; cwnd = 12, puis +1 par RTT.", "Threshold = 24 / 2 = 12; cwnd = 12, then +1 per RTT.", "العتبة = `24 / 2 = 12`؛ `cwnd = 12` ثم +1 كل RTT.")),
]
