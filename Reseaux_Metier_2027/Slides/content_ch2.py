"""Module 2 : câbles et adresses IP (CCNA v2.0 : 1.1, 1.3, 1.4)."""
from kit import *
from gen import esc, md, tx

NUM, SLUG = 2, "cables_adresses"
TITLE = T("Câbles et adresses", "Cables and addresses", "الكوابل والعناوين")
SUB = T("Le bon câble, IPv4, sous-réseaux et IPv6", "The right cable, IPv4, subnets and IPv6", "الكابل المناسب، IPv4، الشبكات الفرعية و IPv6")
GOALS = [T("choisir un câble et lire l'état d'un port ;", "choose a cable and read the state of a port;", "اختيار كابل وقراءة حالة منفذ؛"),
         T("donner une adresse IP et couper un réseau en parties ;", "give an IP address and cut a network into parts;", "إعطاء عنوان IP وتقسيم شبكة إلى أجزاء؛"),
         T("mettre IPv4 et IPv6 sur un routeur.", "put IPv4 and IPv6 on a router.", "وضع IPv4 و IPv6 على موجّه.")]


def ip_pic(L):
    s = ["\\begin{center}\\LTRt{\\begin{tikzpicture}[x=1mm,y=1mm]"]
    for i, o in enumerate(["192", "168", "10", "77"]):
        c = "prune" if i < 3 else "rose"
        s.append(f"\\node[draw={c}, fill={c}!12, thick, rounded corners=2pt, minimum width=26mm, minimum height=11mm, font=\\Large\\ttfamily\\bfseries] at ({i * 30},0) {{{o}}};")
    for x1, x2, c, k, v in ((-13, 73, "prune", 2, T("le réseau : la rue", "the network: the street", "الشبكة: الشارع")), (77, 103, "rose", 3, T("la machine : la maison", "the host: the house", "الجهاز: البيت"))):
        s.append(f"\\draw[{c}, very thick, visible on=<{k}->] ({x1},-9) -- ({x2},-9);")
        s.append(f"\\node[font=\\small\\bfseries, text={c}, visible on=<{k}->] at ({(x1 + x2) / 2},-14) {{\\RTLt{{{md(tx(v, L), L)}}}}};")
    return "\n".join(s) + "\\end{tikzpicture}}\\end{center}"


SLIDES = [
    # ------------------------------------------------ 1. câble
    PB(("Le câble", "The cable", "الكابل"),
       ("Le PC de Bilal n'a pas de réseau.\nLe port du switch est éteint.", "Bilal's PC has no network.\nThe switch port has no light.", "حاسوب بلال بلا شبكة.\nضوء المنفذ مُطفَأ."),
       G(P(-15, "menthe", "triste"), lambda L: pc(9, icon(9, 13.7, "faTimesCircle", "corail", "\\Huge"), 20), SB("Pas de lumière !", "No light!", "لا يوجد ضوء!", x=-13.5)),
       ("Amine change le câble.\nLa lumière devient verte.", "Amine changes the cable.\nThe light turns green.", "أمين يُغَيِّر الكابل.\nالضوء يُصبِح أخضر."),
       G(P(-15), I(2, 13, "faPlug", "menthe", "\\Huge"), lambda L: pc(15, icon(15, 13.7, "faCheckCircle", "menthe", "\\Huge"), 18), SB("Vert : c'est bon.", "Green: it is good.", "أخضر: كل شيء جيّد.", x=-13.5)),
       note=("on regarde toujours le câble en premier.", "always look at the cable first.", "ننظر دائمًا إلى الكابل أوّلًا.")),
    MAP(("Trois câbles à connaître", "Three cables to know", "ثلاثة كوابل يجب معرفتها"), ("Les câbles", "The cables", "الكوابل"),
        (("Cuivre", "Copper", "النُّحاس"), ("PC vers switch\n100 m au maximum", "PC to switch\n100 m at most", "من الحاسوب إلى المبدّل\n100 متر على الأكثر"), "soleil"),
        (("Fibre multimode", "Multimode fibre", "ألياف متعددة النمط"), ("dans un bâtiment\ncentaines de mètres", "inside a building\nhundreds of metres", "داخل البناية\nمئات الأمتار"), "rose"),
        (("Fibre monomode", "Single-mode fibre", "ألياف أحادية النمط"), ("entre deux villes\nplusieurs kilomètres", "between two towns\nmany kilometres", "بين مدينتين\nعدة كيلومترات"), "prune"),
        note=("le cuivre porte de l'électricité, la fibre porte de la lumière.", "copper carries electricity, fibre carries light.", "النُّحاس ينقل الكهرباء، والألياف تنقل الضوء."), layout="tree"),
    IOS(("Lire l'état des ports", "Read the state of the ports", "قراءة حالة المنافذ"), ("Un switch te parle. (Les écrans Cisco de ce cours sont des exemples.)", "A switch talks to you. (Cisco screens in this course are examples.)", "المبدّل يتكلم معك. (شاشات Cisco في هذا الدرس أمثلة.)"),
        "SW1# show interfaces status", "Port     Status      Vlan  Speed\nGi1/0/1  connected   10    a-1000\nGi1/0/2  notconnect  10    auto\nGi1/0/3  err-disabled 10   auto"),
    TAB(("Le mot, la cause, le geste", "The word, the cause, the action", "الكلمة، السبب، العمل"), [("Tu lis", "You read", "تقرأ"), ("Cause", "Cause", "السبب"), ("Tu fais", "You do", "تفعل")],
        ["notconnect", ("câble absent ou PC éteint", "no cable, or PC is off", "لا يوجد كابل أو الحاسوب مطفأ"), ("vérifier, changer le câble", "check, change the cable", "تحقّق ثم غيّر الكابل")],
        ["err-disabled", ("port bloqué par la sécurité", "port blocked by security", "منفذ أغلقه نظام الأمن"), ("trouver pourquoi, puis relancer", "find why, then restart it", "ابحث عن السبب ثم أعد التشغيل")],
        ["CRC, collisions", ("câble abîmé ou duplex différent", "bad cable or duplex mismatch", "كابل تالف أو duplex مختلف"), ("changer le câble, mettre `auto`", "change the cable, set `auto`", "غيّر الكابل وضع `auto`")], widths=[0.22, 0.37, 0.35]),
    # ------------------------------------------------ 2. adresse IP
    PB(("L'adresse IP", "The IP address", "عنوان IP"),
       ("Deux PC ont la même adresse.\nLe message ne sait pas où aller.", "Two PCs have the same address.\nThe message does not know where to go.", "حاسوبان لهما نفس العنوان.\nالرسالة لا تَعرِف أين تذهب."),
       G(P(-22, f="triste"), P(22, "menthe", "triste", AR_), I(0, 13, "faEnvelope", "corail"), SB("C'est ma lettre !", "It is my letter!", "هذه رسالتي!", x=-20)),
       ("Chaque PC a **une seule** adresse.\nComme un numéro de maison.", "Each PC has **one** address.\nLike a house number.", "لكل جهاز عنوان **واحد**.\nمثل رَقْم البيت."),
       G(I(-20, 12, "faHome", "prune"), E(-20, 22, "192.168.10.77"), I(18, 12, "faHome", "menthe"), E(18, 22, "192.168.10.78", c="menthe")),
       note=("deux machines, deux adresses différentes.", "two machines, two different addresses.", "جهازان، عنوانان مختلفان."), decor=["rue", "rue"]),
    text(T("Une adresse = la rue + la maison", "An address = the street + the house", "العنوان = الشارع + البيت"),
         [T("L'adresse IPv4 a 4 nombres. Chaque nombre va de 0 à 255.", "An IPv4 address has 4 numbers. Each number goes from 0 to 255.", "عنوان IPv4 فيه 4 أعداد. كل عدد من 0 إلى 255."),
          T("Le **masque** dit où finit la rue. Ici : `/24`, les 3 premiers nombres.", "The **mask** says where the street ends. Here: `/24`, the first 3 numbers.", "**القناع** يقول أين ينتهي الشارع. هنا `/24` يعني أوّل 3 أعداد.")], pic=ip_pic),
    TAB(("Les adresses privées", "Private addresses", "العناوين الخاصة"), [("Réseau", "Network", "الشبكة"), ("De ... à ...", "From ... to ...", "من ... إلى ..."), ("Où ?", "Where?", "أين؟")],
        ["10.0.0.0/8", "10.0.0.0 - 10.255.255.255", ("grande entreprise", "big company", "شركة كبيرة")],
        ["172.16.0.0/12", "172.16.0.0 - 172.31.255.255", ("université, hôpital", "university, hospital", "جامعة، مستشفى")],
        ["192.168.0.0/16", "192.168.0.0 - 192.168.255.255", ("maison, petit bureau", "home, small office", "بيت، مكتب صغير")], widths=[0.23, 0.43, 0.28],
        lines=[("Elles sont gratuites, mais elles ne sortent pas seules sur Internet.", "They are free, but they cannot go on the Internet alone.", "هي مجانية، لكنها لا تخرج وحدها إلى الإنترنت.")]),
    # ------------------------------------------------ 3. sous-réseaux
    PB(("Couper un réseau", "Cut a network", "تقسيم الشبكة"),
       ("200 PC dans un seul réseau.\nTout le monde entend tout.", "200 PCs in one network.\nEveryone hears everything.", "200 جهاز في شبكة واحدة.\nالكل يسمع الكل."),
       G(P(-24, f="triste"), P(-8, "menthe", "triste"), P(8, "rose", "triste"), P(24, "prune", "triste"), S("Trop de bruit !", "Too much noise!", "ضَجيج كبير!", x=-7, w=44)),
       ("On fait des petits réseaux.\nUn réseau par service.", "We make small networks.\nOne network per department.", "نَصنَع شبكات صغيرة.\nشبكة لكل مصلحة."),
       G(P(-22), I(-2, 12, "faDoorClosed", "prune"), P(18, "menthe", a=AR_), S("Enfin du calme.", "Quiet at last.", "أخيرًا هُدوء.", x=-20.5, w=44)),
       note=("un sous-réseau = une petite partie d'un grand réseau.", "a subnet = a small part of a big network.", "الشبكة الفرعية = جزء صغير من شبكة كبيرة."), decor="classe"),
    TAB(("Trois tailles utiles", "Three useful sizes", "ثلاثة أحجام مفيدة"), [("Masque", "Mask", "القناع"), ("Taille du bloc", "Block size", "حجم الكتلة"), ("Machines", "Hosts", "الأجهزة")],
        ["/24 = 255.255.255.0", "256", "254"], ["/26 = 255.255.255.192", "64", "62"], ["/30 = 255.255.255.252", "4", ("2 (lien entre deux routeurs)", "2 (link between two routers)", "2 (رابط بين موجّهين)")], widths=[0.38, 0.2, 0.36],
        lines=[("On enlève toujours 2 adresses : la première et la dernière.", "We always remove 2 addresses: the first and the last.", "نَحذِف دائمًا عنوانين: الأوّل والأخير.")]),
    STEPS(("Où habite 192.168.10.77/26 ?", "Where does 192.168.10.77/26 live?", "أين يسكن 192.168.10.77/26؟"),
          ("prune", ("Le bloc", "The block", "الكتلة"), ("`/26` : des blocs\nde 64", "`/26`: blocks\nof 64", "`/26`: كُتَل\nمن 64")),
          ("rose", ("Compter", "Count", "العدّ"), ("0, 64, 128, 192", "0, 64, 128, 192", "0, 64, 128, 192")),
          ("soleil", ("Placer", "Place", "المكان"), ("77 est entre\n64 et 128", "77 is between\n64 and 128", "77 بين\n64 و 128")),
          ("menthe", ("Résultat", "Result", "النتيجة"), ("réseau : .64\ndernière : .127", "network: .64\nlast: .127", "الشبكة: 64\nالأخير: 127")),
          note=("les machines vont de .65 à .126.", "the hosts go from .65 to .126.", "الأجهزة من 65 إلى 126.")),
    IOS(("Python vérifie ton calcul", "Python checks your work", "بايثون يتحقق من حسابك"), ("Fais le calcul à la main, puis demande à Python.", "Do the work by hand, then ask Python.", "احسُب بيدك، ثم اسأل بايثون."),
        'import ipaddress\npc = ipaddress.ip_interface("192.168.10.77/26")\nnet = pc.network\nprint(net)\nprint(net.broadcast_address)\nprint(net.num_addresses - 2)', "192.168.10.64/26\n192.168.10.127\n62", badge="Python"),
    # ------------------------------------------------ 4. passerelle
    PB(("La passerelle", "The gateway", "البوابة"),
       ("Le PC parle à ses voisins.\nIl ne peut pas sortir de la rue.", "The PC talks to its neighbours.\nIt cannot leave the street.", "الجهاز يتكلم مع جيرانه.\nلا يستطيع الخروج من الشارع."),
       G(P(-15, f="triste"), I(8, 12, "faDoorClosed", "corail"), SB("Où est la sortie ?", "Where is the exit?", "أين المخرج؟", x=-13.5)),
       ("On lui donne une porte : la **passerelle**.\nC'est l'adresse du routeur.", "We give it a door: the **gateway**.\nIt is the address of the router.", "نُعطيه بابًا: **البوابة**.\nهي عنوان الموجّه."),
       G(P(-15), I(5, 12, "faDoorOpen", "menthe"), I(20, 13, "faGlobe", "soleil"), SB("Je sors par là.", "I go out this way.", "أخرج من هنا.", x=-13.5)),
       note=("sans passerelle, pas d'Internet.", "no gateway, no Internet.", "بلا بوابة، لا إنترنت."), decor="rue"),
    TXT(("Le chemin vers Internet", "The way to the Internet", "الطريق إلى الإنترنت"),
        ("Le PC envoie au switch, le switch au routeur, le routeur à Internet.", "The PC sends to the switch, then the router, then the Internet.", "الجهاز يُرسِل إلى المبدّل، ثم الموجّه، ثم الإنترنت."),
        pic=topo({"pc": (14, -14, "pc", SAME("PC"), "192.168.10.77/26"), "sw": (54, -14, "switch", SAME("SW1"), None, 2), "r": (94, -14, "router", SAME("R1"), "192.168.10.65", 3), "c": (130, -14, "cloud", T("Internet", "Internet", "الإنترنت"), None, 4)},
                 [("pc", "sw", None, 2), ("sw", "r", None, 3), ("r", "c", None, 4)], h=30)),
    IOS(("Donner une adresse au routeur", "Give the router an address", "إعطاء عنوان للموجّه"), ("La commande `no shutdown` allume le port.", "The command `no shutdown` turns the port on.", "الأمر `no shutdown` يُشَغِّل المنفذ."),
        "R1> enable\nR1# configure terminal\nR1(config)# interface g0/0/0\nR1(config-if)# ip address 192.168.10.65 255.255.255.192\nR1(config-if)# no shutdown\nR1(config-if)# end\nR1# show ip interface brief"),
    # ------------------------------------------------ 5. IPv6
    PB(("IPv6", "IPv6", "IPv6"),
       ("Il n'y a plus assez d'adresses IPv4.\nTrop de téléphones et de caméras !", "There are not enough IPv4 addresses.\nToo many phones and cameras!", "عناوين IPv4 لا تكفي.\nهواتف وكاميرات كثيرة!"),
       G(P(-16, f="triste"), lambda L: phone(2, 10, "", 9, 15), I(14, 11, "faVideo", "corail", "\\Huge"), I(25, 11, "faTv", "corail", "\\Huge"), SB("Plus de numéros !", "No more numbers!", "انتهت الأرقام!", x=-14.5)),
       ("**IPv6** : une adresse très longue.\nIl y en a pour tout le monde.", "**IPv6**: a very long address.\nThere is one for everyone.", "**IPv6**: عنوان طويل جدًّا.\nيكفي الجميع."),
       G(P(-16), E(9, 13, "2001:db8:10::77", c="menthe"), SB("Un numéro pour chacun !", "A number for each one!", "رَقْم لكل واحد!", x=-14.5)),
       note=("IPv4 = 32 bits ; IPv6 = 128 bits.", "IPv4 = 32 bits; IPv6 = 128 bits.", "IPv4 = 32 بت، و IPv6 = 128 بت."), decor=["rue", "labo"]),
    TAB(("Trois adresses IPv6", "Three IPv6 addresses", "ثلاثة عناوين IPv6"), [("Début", "Start", "البداية"), ("Nom", "Name", "الاسم"), ("Elle sert à", "It is for", "فائدته")],
        ["2000::/3", ("globale", "global", "عالمي"), ("aller sur Internet", "going on the Internet", "الخروج إلى الإنترنت")],
        ["fe80::/10", ("lien local", "link-local", "محلي للرابط"), ("parler au voisin, toujours présente", "talking to the neighbour, always there", "الكلام مع الجار، موجود دائمًا")],
        ["fd00::/8", ("privée (ULA)", "private (ULA)", "خاص (ULA)"), ("rester dans l'entreprise", "staying inside the company", "البقاء داخل المؤسسة")]),
    STEPS(("EUI-64 : fabriquer la fin de l'adresse", "EUI-64: make the end of the address", "EUI-64: صنع نهاية العنوان"),
          ("prune", ("La MAC", "The MAC", "عنوان MAC"), "`0800.273a.5b7c`"),
          ("rose", ("Ajouter au milieu", "Add in the middle", "أضف في الوسط"), "`0800.27`\n`ff.fe`\n`3a.5b7c`"),
          ("soleil", ("Changer le 7e bit", "Change the 7th bit", "غيّر البت السابع"), ("`08` devient `0a`", "`08` becomes `0a`", "`08` يصبح `0a`")),
          ("menthe", ("Résultat", "Result", "النتيجة"), "`0a00:27ff:`\n`fe3a:5b7c`"),
          note=("un routeur Cisco fait cela ; un PC récent choisit une fin au hasard.", "a Cisco router can do this. A recent PC often picks a random end.", "موجّه Cisco يستطيع فعل هذا. الحاسوب الحديث يختار غالبًا نهاية عشوائية.")),
    IOS(("IPv6 sur le routeur", "IPv6 on the router", "IPv6 على الموجّه"), ("La première ligne allume IPv6. On l'oublie souvent !", "The first line turns IPv6 on. People often forget it!", "السطر الأول يُشَغِّل IPv6. كثيرًا ما ننساه!"),
        "R1(config)# ipv6 unicast-routing\nR1(config)# interface g0/0/0\nR1(config-if)# ipv6 address 2001:db8:10::1/64\nR1(config-if)# no shutdown\nR1(config-if)# end\nR1# show ipv6 interface brief"),
    # ------------------------------------------------ bilan
    Q([("Le PC `10.20.30.200/27` : quel est son réseau ? quelle est la dernière adresse ?", "PC `10.20.30.200/27`: what is its network? What is the last address?", "الجهاز `10.20.30.200/27`: ما هي شبكته؟ وما هو آخر عنوان؟")],
      ("Blocs de 32. Réseau `10.20.30.192`, dernière adresse `10.20.30.223`.", "Blocks of 32. Network `10.20.30.192`, last address `10.20.30.223`.", "كُتَل من 32. الشبكة `10.20.30.192` وآخر عنوان `10.20.30.223`.")),
    Q([("PC : `192.168.1.70/26`. Passerelle : `192.168.1.1`. Pourquoi pas d'Internet ?", "PC: `192.168.1.70/26`. Gateway: `192.168.1.1`. Why no Internet?", "الجهاز `192.168.1.70/26` والبوابة `192.168.1.1`. لماذا لا إنترنت؟")],
      ("La passerelle est dans une autre rue : le PC habite `192.168.1.64/26`.", "The gateway is in another street: the PC lives in `192.168.1.64/26`.", "البوابة في شارع آخر: الجهاز يسكن في `192.168.1.64/26`.")),
    LAB(2, ("un petit bureau", "a small office", "مكتب صغير"),
        ("Packet Tracer : 1 routeur, 1 switch, 2 PC. Réseau `192.168.10.64/26`.", "Packet Tracer: 1 router, 1 switch, 2 PCs. Network `192.168.10.64/26`.", "Packet Tracer: موجّه ومبدّل وحاسوبان. الشبكة `192.168.10.64/26`."),
        ("Donne une adresse, un masque et une passerelle. Teste avec `ping`.", "Give an address, a mask and a gateway. Test with `ping`.", "أعطِ عنوانًا وقناعًا وبوابة. اختبر بالأمر `ping`."),
        ("Mets une mauvaise passerelle. Regarde ce qui marche encore.", "Put a wrong gateway. See what still works.", "ضع بوابة خاطئة. انظُر ماذا يبقى يعمل.")),
]
