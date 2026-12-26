"""Le fil pédagogique de chaque module (gen.py place ces diapositives autour des sujets) :
rappel -> mots du jour -> sujets, avec une pause au milieu -> ensemble -> erreurs -> quiz -> résumé -> bilan -> devoir.
Chaque module : dict(rappel, mots, pause=(après le sujet n°, question, réponse), ensemble, erreurs, resume).
Tuples : (français, anglais, arabe) ; une chaîne seule = même texte latin partout."""
from gen import T, quiz, comp, text, logos
from kit import TAB, MAP, STEPS

RAPPEL = T("On se souvient ?", "Do you remember?", "هل تتذكّر؟")
PAUSE = T("Pause : as-tu compris ?", "Pause: is it clear?", "وقفة: هل فهمت؟")
MOTS = ("Les trois mots du jour", "The three words of the day", "كلمات اليوم الثلاث")
H_MOTS = (("Mot", "Word", "الكلمة"), ("C'est", "It is", "معناها"), ("Comme", "Like", "مثل"))
ENS = ("Ensemble : ", "Together: ", "معًا: ")
H_ENS = (("Tu fais", "You do", "تفعل"), ("Tu vois", "You see", "ترى"), ("Pourquoi", "Why", "لماذا"))
ERR = ("Les erreurs du débutant", "Beginner mistakes", "أخطاء المبتدئ")
H_ERR = (("Erreur", "Mistake", "الخطأ"), ("Ce qui arrive", "What happens", "ماذا يحدث"), ("Le bon geste", "The right way", "الصواب"))
RES = ("Le module en une carte", "The module on one map", "الوحدة في خريطة")
BILAN = T("Bilan : où en es-tu ?", "Check: where are you?", "تقييم: أين وصلت؟")
COUL = ["prune", "menthe", "soleil", "corail"]

# Module 1 : pas de rappel, on explique comment se passe une leçon
LECON = STEPS(("Comment se passe une leçon ?", "How does a lesson go?", "كيف يسير الدرس؟"),
    ("prune", ("L'histoire", "The story", "القصة"), ("un problème,\npuis sa solution", "a problem,\nthen its solution", "مشكلة\nثم حلها")),
    ("menthe", ("L'idée", "The idea", "الفكرة"), ("un dessin,\npeu de mots", "a drawing,\nfew words", "رسم\nوكلمات قليلة")),
    ("soleil", ("Ensemble", "Together", "معًا"), ("on fait,\non regarde", "we do it,\nwe look", "نعمل\nونلاحظ")),
    ("corail", ("Seul", "Alone", "وحدك"), ("quiz, bilan\net devoir", "quiz, check\nand homework", "أسئلة وتقييم\nوواجب")),
    note=("se tromper est normal : on apprend en essayant.", "mistakes are normal: we learn by trying.", "الخطأ عادي: نتعلم بالتجربة."))

M = {
1: dict(
  mots=[(("Relier", "To link", "الربط"), ("mettre un chemin entre deux PC", "make a way between two PCs", "وضع طريق بين جهازين"), ("un pont", "a bridge", "جسر")),
        (("Adresse", "Address", "العنوان"), ("le numéro d'un appareil", "the number of a device", "رقم الجهاز"), ("le numéro d'une maison", "a house number", "رقم البيت")),
        (("Panne", "Fault", "العطل"), ("quelque chose ne marche plus", "something stops working", "شيء توقّف عن العمل"), ("une route coupée", "a closed road", "طريق مقطوع"))],
  pause=(2, ("Quel appareil te fait sortir vers Internet : le switch ou le routeur ?", "Which device takes you out to the Internet: the switch or the router?", "أي جهاز يخرجك إلى الإنترنت: المبدّل أم الموجّه؟"),
            ("Le **routeur** : c'est la porte. Le switch est le couloir.", "The **router**: it is the gate. The switch is the corridor.", "**الموجّه**: هو الباب. المبدّل هو الرواق.")),
  ensemble=(("un test très simple", "a very simple test", "اختبار بسيط جدًّا"),
        (("`ping 1.1.1.1`", "`ping 1.1.1.1`", "`ping 1.1.1.1`"), ("des réponses", "answers", "أجوبة"), ("le chemin est bon", "the way is good", "الطريق سليم")),
        (("couper le Wi-Fi et le câble, refaire", "turn off Wi-Fi and cable, again", "افصل الواي فاي والكابل ثم أعد"), ("une erreur", "an error", "خطأ"), ("il n'y a plus de chemin", "there is no way now", "لم يعد هناك طريق")),
        (("rebrancher, refaire", "connect again, repeat", "أعد الوصل ثم كرّر"), ("des réponses", "answers", "أجوبة"), ("bravo, tu as réparé !", "well done, you fixed it!", "أحسنت، لقد أصلحته!"))),
  erreurs=[(("dire « Internet » pour tout", "say “Internet” for all", "قول «الإنترنت» لكل شيء"), ("on cherche au mauvais endroit", "you look in the wrong place", "تبحث في المكان الخطأ"), ("PC, switch, routeur, Internet", "PC, switch, router, Internet", "حاسوب، مبدّل، موجّه، إنترنت")),
           (("lire sans pratiquer", "read, never practise", "القراءة دون تطبيق"), ("on oublie vite", "you forget fast", "تنسى بسرعة"), ("un petit essai par jour", "one small try a day", "تجربة صغيرة كل يوم")),
           (("avoir peur de casser", "be afraid to break it", "الخوف من الخطأ"), ("on n'essaie jamais", "you never try", "لا تجرّب أبدًا"), ("essayer dans le simulateur", "try in the simulator", "جرّب في برنامج المحاكاة"))],
  resume=[(("Le réseau", "The network", "الشبكة"), ("des appareils\nreliés", "devices\nlinked together", "أجهزة\nمرتبطة")), (("Les appareils", "The devices", "الأجهزة"), ("switch, routeur,\nborne Wi-Fi", "switch, router,\naccess point", "مبدّل، موجّه،\nنقطة واي فاي")),
          (("Le test", "The test", "الاختبار"), ("ping :\ntu es là ?", "ping: are\nyou there?", "ping:\nهل أنت هنا؟")), (("Le métier", "The job", "المهنة"), ("lire, chercher,\nréparer, écrire", "read, search,\nfix, write", "اقرأ، ابحث،\nأصلح، اكتب"))]),
2: dict(
  rappel=(("Une panne arrive. Quels sont les quatre temps du ticket ?", "A fault comes. What are the four steps of a ticket?", "حدث عطل. ما هي خطوات التذكرة الأربع؟"),
          ("**Lire**, **chercher**, **réparer**, **écrire**.", "**Read**, **search**, **fix**, **write**.", "**اقرأ** ثم **ابحث** ثم **أصلح** ثم **اكتب**.")),
  mots=[(("Port", "Port", "المنفذ"), ("la prise du switch", "the socket of the switch", "مقبس في المبدّل"), ("une prise au mur", "a wall socket", "مقبس في الجدار")),
        (("Masque", "Mask", "القناع"), ("il coupe l'adresse en deux", "it cuts the address in two", "يقسم العنوان إلى جزأين"), ("rue | maison", "street | house", "الشارع | البيت")),
        (("Passerelle", "Gateway", "البوابة"), ("l'adresse du routeur", "the address of the router", "عنوان الموجّه"), ("la porte de la maison", "the door of the house", "باب البيت"))],
  pause=(3, ("Un réseau `/26` : combien de machines au maximum ?", "A `/26` network: how many hosts at most?", "شبكة `/26`: كم جهازًا على الأكثر؟"),
            ("64 adresses, moins 2 : **62 machines**.", "64 addresses, minus 2: **62 hosts**.", "64 عنوانًا ناقص 2: **62 جهازًا**.")),
  ensemble=(("tester ton PC", "test your PC", "نختبر حاسوبك"),
        (("`ipconfig` ou `ip addr`", "`ipconfig` or `ip addr`", "`ipconfig` أو `ip addr`"), ("ton adresse et ton masque", "your address and mask", "عنوانك وقناعك"), ("le PC a une maison", "the PC has a house", "للجهاز بيت")),
        (("`ping` vers la passerelle", "`ping` to the gateway", "`ping` نحو البوابة"), ("une réponse", "an answer", "جواب"), ("la porte existe", "the door is there", "الباب موجود")),
        (("`ping 1.1.1.1`", "`ping 1.1.1.1`", "`ping 1.1.1.1`"), ("une réponse", "an answer", "جواب"), ("la sortie marche", "the way out works", "الخروج يعمل"))),
  erreurs=[(("la même adresse deux fois", "the same address twice", "نفس العنوان مرتين"), ("les deux PC perdent le réseau", "both PCs lose the network", "الجهازان يفقدان الشبكة"), ("noter chaque adresse", "write down each address", "دوّن كل عنوان")),
           (("oublier `no shutdown`", "forget `no shutdown`", "نسيان `no shutdown`"), ("le port du routeur dort", "the router port sleeps", "منفذ الموجّه نائم"), ("lire `show ip int brief`", "read `show ip int brief`", "اقرأ `show ip int brief`")),
           (("donner la première adresse", "use the first address", "استعمال العنوان الأول"), ("adresse refusée", "address refused", "العنوان مرفوض"), ("commencer à la suivante", "start at the next one", "ابدأ بالذي بعده"))],
  resume=[(("Le câble", "The cable", "الكابل"), ("lumière verte\nd'abord", "green light\nfirst", "الضوء الأخضر\nأولًا")), (("IPv4", "IPv4", "IPv4"), ("la rue +\nla maison", "the street +\nthe house", "الشارع +\nالبيت")),
          (("Le sous-réseau", "The subnet", "الشبكة الفرعية"), ("un morceau\ndu réseau", "a piece of\nthe network", "جزء من\nالشبكة")), (("IPv6", "IPv6", "IPv6"), ("128 bits,\ntrès long", "128 bits,\nvery long", "128 بت\nطويل جدًّا"))]),
3: dict(
  rappel=(("`192.168.10.77/26` : dans quel réseau habite ce PC ?", "`192.168.10.77/26`: in which network does this PC live?", "`192.168.10.77/26`: في أي شبكة يسكن هذا الجهاز؟"),
          ("Blocs de 64. Il habite `192.168.10.64`.", "Blocks of 64. It lives in `192.168.10.64`.", "كتل من 64. يسكن في `192.168.10.64`.")),
  mots=[(("Adresse MAC", "MAC address", "عنوان MAC"), ("le nom de la carte réseau", "the name of the network card", "اسم بطاقة الشبكة"), ("la plaque d'une voiture", "a car number plate", "لوحة ترقيم السيارة")),
        ("VLAN", ("un réseau séparé des autres", "a network kept apart", "شبكة منفصلة"), ("une salle fermée", "a closed room", "قاعة مغلقة")),
        ("Trunk", ("un câble, plusieurs VLAN", "one cable, many VLANs", "كابل واحد لعدة VLAN"), ("un bus pour tous", "one bus for all", "حافلة للجميع"))],
  pause=(3, ("Un PC et un autre switch : quel port en `access`, quel port en `trunk` ?", "A PC and another switch: which port is `access`, which is `trunk`?", "حاسوب ومبدّل آخر: أيّ منفذ `access` وأيّ منفذ `trunk`؟"),
            ("Le PC : `access`. L'autre switch : `trunk`.", "The PC: `access`. The other switch: `trunk`.", "الحاسوب: `access`. المبدّل الآخر: `trunk`.")),
  ensemble=(("le mur du VLAN", "the VLAN wall", "جدار VLAN"),
        (("PC1 et PC2 dans le VLAN 10, `ping`", "PC1 and PC2 in VLAN 10, `ping`", "PC1 و PC2 في VLAN 10 ثم `ping`"), ("une réponse", "an answer", "جواب"), ("la même salle", "the same room", "نفس القاعة")),
        (("PC2 dans le VLAN 20, `ping`", "PC2 in VLAN 20, `ping`", "PC2 في VLAN 20 ثم `ping`"), ("aucune réponse", "no answer", "لا جواب"), ("un mur entre les deux", "a wall between them", "جدار بينهما")),
        (("PC2 revient dans le VLAN 10", "PC2 goes back to VLAN 10", "PC2 يرجع إلى VLAN 10"), ("une réponse", "an answer", "جواب"), ("le mur a disparu", "the wall is gone", "زال الجدار"))),
  erreurs=[(("`allowed vlan 20` sans `add`", "`allowed vlan 20` without `add`", "`allowed vlan 20` دون `add`"), ("les autres VLAN sont coupés", "the other VLANs are cut", "تنقطع باقي شبكات VLAN"), ("toujours écrire `add`", "always type `add`", "اكتب `add` دائمًا")),
           (("éteindre STP", "turn STP off", "إيقاف STP"), ("une boucle, tout s'arrête", "a loop, all stops", "حلقة، كل شيء يتوقّف"), ("laisser STP allumé", "leave STP on", "اترك STP مشغّلًا")),
           (("oublier de créer le VLAN", "forget to create the VLAN", "نسيان إنشاء VLAN"), ("les étages ne se parlent pas", "the floors cannot talk", "الطوابق لا تتكلم"), ("lire `show vlan brief`", "read `show vlan brief`", "اقرأ `show vlan brief`"))],
  resume=[("VLAN", ("un mur dans\nle switch", "a wall in\nthe switch", "جدار داخل\nالمبدّل")), ("Trunk", ("un câble,\ndes étiquettes", "one cable,\nlabels", "كابل واحد\nوبطاقات")),
          ("STP", ("il bloque\nla boucle", "it blocks\nthe loop", "يمنع\nالحلقة")), ("EtherChannel", ("deux câbles\ncomme un", "two cables\nas one", "كابلان\nمثل واحد"))]),
4: dict(
  rappel=(("Deux VLAN sur le même switch. Le `ping` passe-t-il entre eux ?", "Two VLANs on the same switch. Does `ping` pass between them?", "شبكتا VLAN على نفس المبدّل. هل يمرّ `ping` بينهما؟"),
          ("**Non** : il y a un mur. Aujourd'hui, on ouvre une porte.", "**No**: there is a wall. Today, we open a door.", "**لا**: بينهما جدار. اليوم نفتح بابًا.")),
  mots=[(("Router", "To route", "التوجيه"), ("envoyer vers un autre réseau", "send to another network", "الإرسال إلى شبكة أخرى"), ("changer de ville", "go to another town", "الانتقال إلى مدينة أخرى")),
        (("Route", "Route", "الطريق"), ("une ligne : réseau, sortie", "a line: network, exit", "سطر: شبكة ومخرج"), ("un panneau", "a road sign", "لافتة طريق")),
        (("Voisin", "Neighbour", "الجار"), ("un routeur qui parle OSPF", "a router that speaks OSPF", "موجّه يتكلم OSPF"), ("un ami au téléphone", "a friend on the phone", "صديق في الهاتف"))],
  pause=(3, ("`ip route … 200` : quand cette route travaille-t-elle ?", "`ip route … 200`: when does this route work?", "`ip route … 200`: متى يعمل هذا الطريق؟"),
            ("Seulement quand la route principale **tombe**.", "Only when the main route **goes down**.", "فقط عندما **يسقط** الطريق الرئيسي.")),
  ensemble=(("ouvrir la porte entre deux VLAN", "open the door between two VLANs", "نفتح الباب بين شبكتين"),
        (("`ping` du VLAN 10 au VLAN 20", "`ping` from VLAN 10 to VLAN 20", "`ping` من VLAN 10 إلى VLAN 20"), ("aucune réponse", "no answer", "لا جواب"), ("le switch ne route pas", "the switch does not route", "المبدّل لا يوجّه")),
        (("taper `ip routing`, refaire le `ping`", "type `ip routing`, `ping` again", "اكتب `ip routing` ثم أعد `ping`"), ("une réponse", "an answer", "جواب"), ("la porte est ouverte", "the door is open", "الباب مفتوح")),
        (("`show ip route`", "`show ip route`", "`show ip route`"), ("deux lignes `C`", "two `C` lines", "سطران `C`"), ("il voit les deux réseaux", "it sees both networks", "يرى الشبكتين"))),
  erreurs=[(("oublier la route du retour", "forget the way back", "نسيان طريق الرجوع"), ("le message part, rien ne revient", "it leaves, nothing comes back", "تذهب الرسالة ولا جواب"), ("une route de chaque côté", "one route on each side", "طريق في كل جهة")),
           (("PC avec une mauvaise passerelle", "PC with a wrong gateway", "بوابة خاطئة في الحاسوب"), ("il parle seulement chez lui", "it only talks at home", "يتكلم داخل شبكته فقط"), ("passerelle = adresse de la SVI", "gateway = the SVI address", "البوابة = عنوان SVI")),
           (("zones OSPF différentes", "different OSPF areas", "مناطق OSPF مختلفة"), ("pas de voisin", "no neighbour", "لا يوجد جار"), ("la même zone des deux côtés", "the same area on both sides", "نفس المنطقة في الجهتين"))],
  resume=[("SVI", ("une porte\npar VLAN", "one door\nper VLAN", "باب لكل\nVLAN")), (("Route statique", "Static route", "الطريق الثابت"), ("écrite\nà la main", "typed\nby hand", "نكتبه\nباليد")),
          ("OSPF", ("les routeurs\nse parlent", "the routers\ntalk", "الموجّهات\nتتكلم")), ("HSRP, VRRP", ("une porte\nde secours", "a spare\ndoor", "باب\nاحتياطي"))]),
5: dict(
  rappel=(("Le routeur a une route `/24` et une route `/26`. Laquelle gagne ?", "The router has a `/24` route and a `/26` route. Which one wins?", "عند الموجّه طريق `/24` وطريق `/26`. أيّهما يفوز؟"),
          ("La plus **précise** : `/26`, si l'adresse est dedans.", "The most **precise**: `/26`, if the address is in it.", "**الأدق**: `/26`، إذا كان العنوان داخله.")),
  mots=[(("Serveur", "Server", "الخادم"), ("un PC qui aide les autres", "a PC that helps the others", "جهاز يخدم الأجهزة"), ("le serveur du café", "the waiter in a café", "نادل المقهى")),
        (("Bail", "Lease", "مدة الكراء"), ("une adresse prêtée", "an address on loan", "عنوان لمدة محددة"), ("louer une chambre", "renting a room", "كراء غرفة")),
        (("Adresse publique", "Public address", "العنوان العام"), ("l'adresse vue sur Internet", "the address the Internet sees", "العنوان الذي يراه الإنترنت"), ("l'adresse de l'immeuble", "the address of the building", "عنوان العمارة"))],
  pause=(3, ("Quelle ligne DNS donne une adresse IPv6 ?", "Which DNS record gives an IPv6 address?", "أي سطر DNS يعطي عنوان IPv6؟"),
            ("La ligne `AAAA`. La ligne `A` donne une adresse IPv4.", "`AAAA`. The `A` record gives an IPv4 address.", "السطر `AAAA`. أما `A` فيعطي عنوان IPv4.")),
  ensemble=(("voir DHCP travailler", "watch DHCP work", "نرى DHCP يعمل"),
        (("mettre le PC en DHCP", "set the PC to DHCP", "اختر DHCP في الحاسوب"), ("une adresse arrive seule", "an address comes alone", "يأتي العنوان وحده"), ("le serveur a répondu", "the server answered", "الخادم أجاب")),
        (("`show ip dhcp binding`", "`show ip dhcp binding`", "`show ip dhcp binding`"), ("la ligne de ton PC", "the line of your PC", "سطر حاسوبك"), ("le serveur note tout", "the server writes it all", "الخادم يدوّن كل شيء")),
        (("débrancher le serveur, redemander", "unplug the server, ask again", "افصل الخادم واطلب من جديد"), ("`169.254.x.x`", "`169.254.x.x`", "`169.254.x.x`"), ("personne n'a répondu", "nobody answered", "لا أحد أجاب"))),
  erreurs=[(("ne pas réserver les serveurs", "do not reserve server addresses", "عدم حجز عناوين الخوادم"), ("deux machines, une adresse", "two devices, one address", "جهازان بعنوان واحد"), ("`excluded-address`", "`excluded-address`", "`excluded-address`")),
           (("oublier le relais DHCP", "forget the DHCP relay", "نسيان مرحّل DHCP"), ("le VLAN n'a pas d'adresses", "the VLAN gets no addresses", "لا عناوين في VLAN"), ("`ip helper-address`", "`ip helper-address`", "`ip helper-address`")),
           (("inverser `inside` et `outside`", "swap `inside` and `outside`", "قلب `inside` و `outside`"), ("pas d'Internet", "no Internet", "لا إنترنت"), ("dessiner avant de taper", "draw before you type", "ارسم قبل أن تكتب"))],
  resume=[("DHCP", ("il donne\nl'adresse", "it gives\nthe address", "يعطي\nالعنوان")), ("DNS", ("un nom ->\nun numéro", "a name ->\na number", "من اسم\nإلى رقم")),
          ("NAT", ("une adresse\npour tous", "one address\nfor all", "عنوان واحد\nللجميع")), ("NTP", ("la même\nheure", "the same\ntime", "نفس\nالساعة"))]),
6: dict(
  rappel=(("Un PC a l'adresse `169.254.10.5`. Quel service n'a pas répondu ?", "A PC has the address `169.254.10.5`. Which service did not answer?", "جهاز عنوانه `169.254.10.5`. أي خدمة لم تجب؟"),
          ("**DHCP**. Le PC a choisi une adresse tout seul.", "**DHCP**. The PC chose an address on its own.", "**DHCP**. الجهاز اختار عنوانًا وحده.")),
  mots=[(("Borne", "Access point", "نقطة الواي فاي"), ("l'appareil qui donne le Wi-Fi", "the device that gives Wi-Fi", "جهاز يعطي الواي فاي"), ("une lampe", "a lamp", "مصباح")),
        (("Bande", "Band", "التردد"), ("la famille d'ondes", "the family of waves", "نوع الموجات"), ("une route", "a road", "طريق")),
        (("Canal", "Channel", "القناة"), ("une partie de la bande", "a part of the band", "جزء من التردد"), ("une voie de la route", "a lane of the road", "مسار في الطريق"))],
  pause=(2, ("Une caméra est loin, derrière deux murs. 2,4 GHz ou 5 GHz ?", "A camera is far away, behind two walls. 2.4 GHz or 5 GHz?", "كاميرا بعيدة خلف جدارين. 2.4 GHz أم 5 GHz؟"),
            ("**2,4 GHz** : plus lent, mais il va plus loin.", "**2.4 GHz**: slower, but it goes farther.", "**2.4 GHz**: أبطأ، لكنه يصل أبعد.")),
  ensemble=(("mesurer ton Wi-Fi", "measure your Wi-Fi", "نقيس الواي فاي"),
        (("près de la borne : `nmcli dev wifi`", "near the access point: `nmcli dev wifi`", "قرب النقطة: `nmcli dev wifi`"), ("un signal fort", "a strong signal", "إشارة قوية"), ("la lampe est proche", "the lamp is close", "المصباح قريب")),
        (("derrière deux murs, encore", "behind two walls, again", "خلف جدارين، مرة أخرى"), ("un signal plus faible", "a weaker signal", "إشارة أضعف"), ("les murs mangent l'onde", "walls eat the wave", "الجدران تُضعف الموجة")),
        (("comparer 2,4 et 5 GHz", "compare 2.4 and 5 GHz", "قارن 2.4 GHz و 5 GHz"), ("2,4 GHz reste plus fort", "2.4 GHz stays stronger", "2.4 GHz يبقى أقوى"), ("il traverse mieux", "it passes walls better", "يعبر الجدران أحسن"))),
  erreurs=[(("puissance au maximum partout", "full power everywhere", "أقصى قوة في كل مكان"), ("les bornes se gênent", "access points disturb each other", "النقاط تزعج بعضها"), ("moins fort, mieux placé", "less power, better place", "قوة أقل ومكان أحسن")),
           (("un mot de passe très court", "a very short password", "كلمة سر قصيرة جدًّا"), ("le voisin entre", "the neighbour gets in", "الجار يدخل"), ("une longue phrase, WPA3", "a long sentence, WPA3", "جملة طويلة و WPA3")),
           (("réinstaller Windows d'abord", "reinstall Windows first", "إعادة تثبيت Windows أولًا"), ("deux heures perdues", "two hours lost", "ساعتان ضائعتان"), ("monter l'escalier", "climb the stairs", "اصعد الدرج خطوة خطوة"))],
  resume=[(("La bande", "The band", "التردد"), ("2,4 loin,\n5 rapide", "2.4 far,\n5 fast", "2.4 بعيد\nو 5 سريع")), (("Le canal", "The channel", "القناة"), "1, 6, 11"),
          (("La sécurité", "Security", "الأمن"), ("WPA3, jamais\nouvert", "WPA3, never\nopen", "WPA3\nوليس مفتوحًا")), (("Le dépannage", "Troubleshooting", "الإصلاح"), ("une marche\nà la fois", "one step\nat a time", "درجة\nدرجة"))]),
7: dict(
  rappel=(("Trois bornes côte à côte en 2,4 GHz. Quels canaux ?", "Three access points side by side in 2.4 GHz. Which channels?", "ثلاث نقاط متجاورة في 2.4 GHz. أي قنوات؟"),
          ("**1, 6 et 11** : ils ne se touchent pas.", "**1, 6 and 11**: they do not touch.", "**1 و 6 و 11**: لا تتداخل.")),
  mots=[(("Chiffrer", "To encrypt", "التشفير"), ("écrire en code secret", "write in secret code", "الكتابة برمز سري"), ("une lettre dans un coffre", "a letter in a safe", "رسالة في صندوق مغلق")),
        ("ACL", ("une liste : oui ou non", "a list: yes or no", "قائمة: نعم أو لا"), ("la liste du gardien", "the guard's list", "قائمة الحارس")),
        (("Tunnel", "Tunnel", "النفق"), ("un chemin caché", "a hidden way", "طريق مخفي"), ("un tunnel sous la montagne", "a tunnel under a mountain", "نفق تحت الجبل"))],
  pause=(3, ("Le paquet correspond à la ligne 1 et à la ligne 3. Laquelle compte ?", "The packet matches line 1 and line 3. Which one counts?", "الحزمة توافق السطر 1 والسطر 3. أيّهما يُحسب؟"),
            ("La **ligne 1**. Le routeur s'arrête à la première.", "**Line 1**. The router stops at the first match.", "**السطر 1**. الموجّه يتوقّف عند أول سطر.")),
  ensemble=(("tester une ACL", "test an ACL", "نختبر قائمة ACL"),
        (("avant : ouvrir le serveur des notes", "before: open the marks server", "قبل: افتح خادم النقاط"), ("il s'ouvre", "it opens", "ينفتح"), ("aucun gardien", "no guard", "لا يوجد حارس")),
        (("poser l'ACL, essayer encore", "apply the ACL, try again", "ضع القائمة وحاول من جديد"), ("bloqué", "blocked", "ممنوع"), ("la ligne `deny`", "the `deny` line", "بسبب السطر `deny`")),
        (("ouvrir un autre site", "open another website", "افتح موقعًا آخر"), ("il s'ouvre", "it opens", "ينفتح"), ("la ligne `permit`", "the `permit` line", "بفضل السطر `permit`"))),
  erreurs=[(("oublier `permit` à la fin", "forget `permit` at the end", "نسيان `permit` في النهاية"), ("tout est bloqué", "everything is blocked", "كل شيء ممنوع"), ("tester un accès permis", "test one allowed access", "اختبر دخولًا مسموحًا")),
           (("DHCP snooping sans `trust`", "DHCP snooping without `trust`", "DHCP snooping دون `trust`"), ("personne n'a d'adresse", "nobody gets an address", "لا أحد يأخذ عنوانًا"), ("`trust` vers le vrai serveur", "`trust` to the real server", "`trust` نحو الخادم الحقيقي")),
           (("un seul compte pour tous", "one account for all", "حساب واحد للجميع"), ("qui a fait quoi ?", "who did what?", "من فعل ماذا؟"), ("un compte par personne", "one account per person", "حساب لكل شخص"))],
  resume=[(("Entrer", "Log in", "الدخول"), ("SSH et AAA,\njamais Telnet", "SSH and AAA,\nnever Telnet", "SSH و AAA\nوليس Telnet")), (("Filtrer", "Filter", "التصفية"), ("ACL, de haut\nen bas", "ACL, top\nto bottom", "ACL من فوق\nإلى تحت")),
          (("Le switch", "The switch", "المبدّل"), ("cinq\nserrures", "five\nlocks", "خمسة\nأقفال")), ("VPN", ("un tunnel\nsecret", "a secret\ntunnel", "نفق\nسري"))]),
8: dict(
  rappel=(("Telnet ou SSH pour entrer dans un serveur ? Pourquoi ?", "Telnet or SSH to log in to a server? Why?", "Telnet أم SSH للدخول إلى خادم؟ ولماذا؟"),
          ("**SSH** : le mot de passe est chiffré.", "**SSH**: the password is encrypted.", "**SSH**: كلمة السر مشفّرة.")),
  mots=[(("Service", "Service", "الخدمة"), ("un programme toujours allumé", "a program always on", "برنامج يعمل دائمًا"), ("un magasin ouvert 24 h", "a shop open 24 hours", "محل مفتوح 24 ساعة")),
        (("Compte", "Account", "الحساب"), ("un nom et un mot de passe", "a name and a password", "اسم وكلمة سر"), ("ta carte d'étudiant", "your student card", "بطاقة الطالب")),
        (("Machine virtuelle", "Virtual machine", "آلة افتراضية"), ("un PC dans un PC", "a PC inside a PC", "حاسوب داخل حاسوب"), ("un appartement", "a flat in a building", "شقة في عمارة"))],
  pause=(2, ("`systemctl status nginx` dit `failed`. Que lis-tu ensuite ?", "`systemctl status nginx` says `failed`. What do you read next?", "الأمر `systemctl status nginx` يقول `failed`. ماذا تقرأ بعده؟"),
            ("Le journal : `journalctl -u nginx`. La cause est écrite là.", "The log: `journalctl -u nginx`. The cause is there.", "السجل: `journalctl -u nginx`. السبب مكتوب هناك.")),
  ensemble=(("casser et réparer un site", "break and fix a website", "نوقف موقعًا ثم نصلحه"),
        (("`systemctl stop nginx`", "`systemctl stop nginx`", "`systemctl stop nginx`"), ("la page ne s'ouvre plus", "the page does not open", "الصفحة لا تنفتح"), ("le service dort", "the service sleeps", "الخدمة نائمة")),
        (("`systemctl status nginx`", "`systemctl status nginx`", "`systemctl status nginx`"), ("`inactive (dead)`", "`inactive (dead)`", "`inactive (dead)`"), ("Linux dit la vérité", "Linux tells the truth", "Linux يقول الحقيقة")),
        (("`systemctl start nginx`", "`systemctl start nginx`", "`systemctl start nginx`"), ("la page revient", "the page comes back", "ترجع الصفحة"), ("le service travaille", "the service works", "الخدمة تعمل"))),
  erreurs=[(("relancer sans lire le journal", "restart, never read the log", "إعادة التشغيل دون قراءة السجل"), ("la panne revient demain", "the fault is back tomorrow", "يعود العطل غدًا"), ("lire, puis relancer", "read, then restart", "اقرأ ثم أعد التشغيل")),
           (("tout le monde est admin", "everyone is an admin", "الجميع مسيّرون"), ("un clic casse tout", "one click breaks it all", "نقرة تفسد كل شيء"), ("donner peu de droits", "give few rights", "أعط صلاحيات قليلة")),
           (("copie sur le même disque", "backup on the same disk", "نسخة على نفس القرص"), ("disque mort, tout est perdu", "dead disk, all is lost", "يموت القرص فيضيع كل شيء"), ("une copie ailleurs", "one copy elsewhere", "نسخة في مكان آخر"))],
  resume=[("Linux", ("statut, journal,\nrelance", "status, log,\nrestart", "الحالة، السجل،\nالتشغيل")), ("Active Directory", ("un carnet\npour tous", "one book\nfor all", "دفتر واحد\nللجميع")),
          (("VM, conteneur", "VM, container", "آلة أو حاوية"), ("appartement\nou chambre", "flat\nor room", "شقة\nأو غرفة")), (("Sauvegarde", "Backup", "النسخ الاحتياطي"), "3-2-1")]),
9: dict(
  rappel=(("La règle 3-2-1 : que veut dire le « 1 » ?", "The 3-2-1 rule: what does “1” mean?", "قاعدة 3-2-1: ماذا يعني الرقم 1؟"),
          ("**Une** copie dans un autre lieu.", "**One** copy in another place.", "نسخة **واحدة** في مكان آخر.")),
  mots=[(("Symptôme", "Symptom", "العَرَض"), ("ce que l'utilisateur voit", "what the user sees", "ما يراه المستخدم"), ("la fièvre", "a fever", "الحمّى")),
        (("Cause", "Cause", "السبب"), ("la vraie raison de la panne", "the real reason of the fault", "سبب العطل الحقيقي"), ("le virus", "the virus", "الفيروس")),
        (("Journal", "Log", "السجل"), ("les notes de la machine", "the notes of the machine", "ملاحظات الجهاز"), ("un cahier de bord", "a ship's diary", "دفتر يومي"))],
  pause=(2, ("`ping` dit « Destination unreachable ». Où regardes-tu ?", "`ping` says “Destination unreachable”. Where do you look?", "الأمر `ping` يقول `Destination unreachable`. أين تنظر؟"),
            ("La **passerelle** et la **table de routage** : pas de route.", "The **gateway** and the **routing table**: no route.", "**البوابة** و**جدول التوجيه**: لا يوجد طريق.")),
  ensemble=(("trouver un câble débranché", "find an unplugged cable", "نجد كابلًا مفصولًا"),
        (("débrancher PC1, faire un `ping`", "unplug PC1, run `ping`", "افصل PC1 ثم نفّذ `ping`"), ("aucune réponse", "no answer", "لا جواب"), ("c'est le symptôme", "this is the symptom", "هذا هو العَرَض")),
        (("`show interfaces status`", "`show interfaces status`", "`show interfaces status`"), ("`notconnect`", "`notconnect`", "`notconnect`"), ("c'est la cause", "this is the cause", "هذا هو السبب")),
        (("rebrancher, refaire le `ping`", "plug in, `ping` again", "أعد الوصل ثم `ping`"), ("une réponse", "an answer", "جواب"), ("on vérifie, puis on note", "we check, then we write", "نتحقق ثم ندوّن"))),
  erreurs=[(("changer trois choses à la fois", "change three things at once", "تغيير ثلاثة أشياء معًا"), ("on ne sait pas ce qui a aidé", "you do not know what helped", "لا تعرف ما الذي نفع"), ("un seul changement", "one change only", "تغيير واحد فقط")),
           (("oublier de sauvegarder", "forget to save", "نسيان الحفظ"), ("tout est perdu au redémarrage", "all is lost at restart", "يضيع كل شيء عند إعادة التشغيل"), ("`copy run start`", "`copy run start`", "`copy run start`")),
           (("ne rien écrire", "write nothing", "عدم التدوين"), ("on cherche encore demain", "you search again tomorrow", "تبحث من جديد غدًا"), ("remplir le ticket", "fill in the ticket", "املأ التذكرة"))],
  resume=[(("Demander", "Ask", "اسأل"), ("qui, quand,\nquoi", "who, when,\nwhat", "من، متى،\nماذا")), (("Tester", "Test", "اختبر"), ("ping, puis\ntraceroute", "ping, then\ntraceroute", "ping ثم\ntraceroute")),
          (("Surveiller", "Monitor", "راقب"), "syslog, SNMP"), (("Écrire", "Write", "دوّن"), ("ticket, plan,\ncopie", "ticket, map,\nbackup", "تذكرة، مخطط،\nنسخة"))]),
10: dict(
  rappel=(("Tout l'étage perd Internet. PC, switch ou site web : que regardes-tu ?", "The whole floor loses Internet. PC, switch or website: what do you check?", "كل الطابق بلا إنترنت. حاسوب أم مبدّل أم موقع: ماذا تفحص؟"),
          ("Le **switch** de l'étage : c'est ce qu'ils ont en commun.", "The **switch** of the floor: it is what they share.", "**مبدّل** الطابق: هو المشترك بينهم.")),
  mots=[(("Script", "Script", "البرنامج"), ("une liste d'ordres", "a list of orders", "قائمة أوامر"), ("une recette de cuisine", "a cooking recipe", "وصفة طبخ")),
        (("Boucle", "Loop", "التكرار"), ("refaire pour chaque élément", "repeat for each item", "إعادة لكل عنصر"), ("servir chaque table", "serve each table", "خدمة كل طاولة")),
        (("Cloud", "Cloud", "السحابة"), ("des serveurs loués", "rented servers", "خوادم للكراء"), ("louer une voiture", "renting a car", "كراء سيارة"))],
  pause=(2, ("Faut-il installer Ansible sur chaque switch ?", "Must you install Ansible on each switch?", "هل نثبّت Ansible على كل مبدّل؟"),
            ("**Non**. Il est sur un seul PC et parle en SSH.", "**No**. It is on one PC and it uses SSH.", "**لا**. هو على حاسوب واحد ويستعمل SSH.")),
  ensemble=(("ton script des VLAN", "your VLAN script", "برنامج VLAN"),
        (("lancer le script", "run the script", "شغّل البرنامج"), ("trois VLAN", "three VLANs", "ثلاث شبكات VLAN"), ("trois lignes dans la liste", "three lines in the list", "ثلاثة أسطر في القائمة")),
        (("ajouter `40: \"CAMERAS\"`", "add `40: \"CAMERAS\"`", "أضف `40: \"CAMERAS\"`"), ("un VLAN de plus", "one more VLAN", "شبكة أخرى"), ("la boucle fait le reste", "the loop does the rest", "التكرار يكمل الباقي")),
        (("coller dans un switch de labo", "paste it in a lab switch", "ألصقه في مبدّل المخبر"), ("`show vlan brief` : quatre noms", "`show vlan brief`: four names", "`show vlan brief`: أربعة أسماء"), ("on vérifie toujours", "always check", "نتحقق دائمًا"))),
  erreurs=[(("lancer sur 200 switchs d'un coup", "run on 200 switches at once", "التشغيل على 200 مبدّل مرة واحدة"), ("une erreur, 200 pannes", "one mistake, 200 faults", "خطأ واحد، 200 عطل"), ("un switch de test d'abord", "one test switch first", "مبدّل اختبار أولًا")),
           (("mot de passe dans le script", "password in the script", "كلمة السر في البرنامج"), ("tout le monde le lit", "everyone can read it", "الجميع يقرؤها"), ("le demander au lancement", "ask for it at start", "اطلبها عند التشغيل")),
           (("copier l'IA sans lire", "copy AI without reading", "نسخ الجواب دون قراءة"), ("une commande dangereuse", "a dangerous command", "أمر خطير"), ("lire, tester, décider", "read, test, decide", "اقرأ، اختبر، قرّر"))],
  resume=[("Python", ("il répète\npour toi", "it repeats\nfor you", "يكرّر\nمكانك")), ("Ansible", ("un ordre,\ncent machines", "one order,\n100 devices", "أمر واحد\nلمئة جهاز")),
          ("Cloud", ("louer,\npuis rendre", "rent, then\ngive back", "نكري\nثم نعيد")), (("IA", "AI", "الذكاء الاصطناعي"), ("elle propose,\ntu décides", "it suggests,\nyou decide", "يقترح\nوأنت تقرّر"))]),
11: dict(
  rappel=(("Quels secrets enlèves-tu avant de parler à une IA ?", "Which secrets do you remove before you ask an AI?", "أي أسرار تحذف قبل أن تسأل الذكاء الاصطناعي؟"),
          ("**Mots de passe**, clés, adresses publiques, noms de personnes.", "**Passwords**, keys, public addresses, names of people.", "**كلمات السر** والمفاتيح والعناوين العامة وأسماء الناس.")),
  mots=[(("CV", "CV", "السيرة الذاتية"), ("une page sur toi", "one page about you", "صفحة عنك"), ("la vitrine d'un magasin", "a shop window", "واجهة محل")),
        (("Entretien", "Interview", "المقابلة"), ("parler avec l'employeur", "a talk with the employer", "حديث مع المشغّل"), ("un premier rendez-vous", "a first meeting", "لقاء أول")),
        (("Preuve", "Proof", "الدليل"), ("un travail qu'on peut voir", "work people can see", "عمل يمكن رؤيته"), ("une photo du plat", "a photo of the dish", "صورة الطبق"))],
  pause=(3, ("Un ami écrit « motivé » dans son CV. Que lui dis-tu ?", "A friend writes “motivated” in his CV. What do you tell him?", "صديق كتب «متحمّس» في سيرته. ماذا تقول له؟"),
            ("Écris une **preuve** : un labo, un projet, une date.", "Write a **proof**: a lab, a project, a date.", "اكتب **دليلًا**: مخبر أو مشروع أو تاريخ.")),
  ensemble=(("jouer l'entretien", "play the interview", "نمثّل المقابلة"),
        (("présenter ton projet en une minute", "show your project in one minute", "قدّم مشروعك في دقيقة"), ("ton ami comprend, ou non", "your friend gets it, or not", "صديقك يفهم أو لا"), ("le recruteur a peu de temps", "the recruiter has little time", "وقت المشغّل قليل")),
        (("répondre à trois questions", "answer three questions", "أجب عن ثلاثة أسئلة"), ("un mot que tu ne sais pas", "a word you do not know", "كلمة لا تعرفها"), ("c'est ta prochaine leçon", "it is your next lesson", "هي درسك القادم")),
        (("changer de rôle", "swap roles", "تبادلا الأدوار"), ("les questions du recruteur", "the recruiter's questions", "أسئلة المشغّل"), ("on a moins peur", "you are less afraid", "ينقص الخوف"))),
  erreurs=[(("mentir dans le CV", "lie in the CV", "الكذب في السيرة"), ("une question suffit à le voir", "one question shows it", "سؤال واحد يكشفه"), ("écrire ce que tu as fait", "write what you did", "اكتب ما فعلته")),
           (("dire « je sais tout »", "say “I know everything”", "قول «أعرف كل شيء»"), ("on ne te croit pas", "nobody believes you", "لا أحد يصدّقك"), ("« je vais chercher »", "“I will look it up”", "«سأبحث عنه»")),
           (("cacher une panne", "hide a fault", "إخفاء عطل"), ("la panne grandit", "the fault grows", "العطل يكبر"), ("le dire tout de suite", "say it at once", "قلها فورًا"))],
  resume=[(("Le projet", "The project", "المشروع"), ("dessin, fichiers,\ntests", "drawing, files,\ntests", "رسم، ملفات،\nاختبارات")), (("Le CV", "The CV", "السيرة الذاتية"), ("une page,\ndes preuves", "one page,\nproofs", "صفحة\nوأدلة")),
          (("L'entretien", "The interview", "المقابلة"), ("la vérité,\ncalmement", "the truth,\ncalmly", "الحقيقة\nبهدوء")), (("Le début", "The start", "البداية"), ("écouter,\nnoter, demander", "listen,\nnote, ask", "اسمع، دوّن،\nاسأل"))]),
}


# Les outils du module, avec leur logo officiel : (fichier de ../logos, nom)
OUTILS = {1: [("cisco", "Cisco"), ("windows", "Windows"), ("tux", "Linux"), ("wireshark", "Wireshark")],
          2: [("cisco", "Packet Tracer"), ("windows", "Windows"), ("tux", "Linux"), ("python", "Python")],
          6: [("windows", "Windows"), ("tux", "Linux"), ("apple", "macOS")],
          7: [("cisco", "Cisco"), ("wireguard", "WireGuard")],
          8: [("tux", "Linux"), ("nginx", "nginx"), ("microsoft", "Active Directory"), ("virtualbox", "VirtualBox"), ("docker", "Docker")],
          9: [("wireshark", "Wireshark"), ("zabbix", "Zabbix"), ("grafana", "Grafana")],
          10: [("python", "Python"), ("ansible", "Ansible"), ("git", "Git"), ("aws", "AWS"), ("azure", "Azure")]}


def outils(n):
    return text(T("Les outils du module", "The tools of this module", "أدوات هذه الوحدة"),
                [T("Retiens leur logo : tu vas les revoir au travail.", "Remember their logos: you will see them at work.", "تذكّر شعاراتها: ستراها في العمل.")], pic=logos(OUTILS[n]))


def bilan(goals):
    """Auto-évaluation faite à partir des objectifs du module (cases à cocher)."""
    vide = T("\uf0aa", "\uf0aa", "\uf0aa")
    net = lambda g: T(*(str(g[l]).rstrip(" ;.؛") for l in ("fr", "en", "ar")))
    return comp(BILAN, [T("Je sais…", "I can…", "أستطيع…"), T("oui", "yes", "نعم"), T("presque", "almost", "تقريبًا"), T("pas encore", "not yet", "ليس بعد")],
                [[net(g), vide, vide, vide] for g in goals], widths=[0.56, 0.11, 0.13, 0.15],
                lines=[T("« Pas encore » ? Relis l'histoire du sujet, puis refais l'exercice.", "“Not yet”? Read the story again, then redo the exercise.", "«ليس بعد»؟ أعد قراءة القصة ثم أعد التمرين.")])


def parcours(n, goals, slides):
    """Entoure les sujets du module avec le fil pédagogique."""
    m, out, sujets = M[n], [], 0
    avant = [LECON] if n == 1 else [quiz(RAPPEL, [T(*m["rappel"][0])], T(*m["rappel"][1]))]
    avant.append(TAB(MOTS, H_MOTS, *m["mots"], widths=[0.24, 0.38, 0.32]))
    if n in OUTILS:
        avant.append(outils(n))
    fin = [i for i, s in enumerate(slides) if s["k"] == "quiz"][0]          # les questions, puis le devoir
    apres, q, r = m["pause"]
    for s in slides[:fin]:
        if s.get("pb"):
            sujets += 1
            if sujets == apres + 1:
                out.append(quiz(PAUSE, [T(*q)], T(*r)))
        out.append(s)
    t, *rangs = m["ensemble"]
    out.append(TAB(tuple(a + b for a, b in zip(ENS, t)), H_ENS, *rangs, widths=[0.36, 0.29, 0.29]))
    out.append(TAB(ERR, H_ERR, *m["erreurs"], widths=[0.33, 0.31, 0.30]))
    carte = MAP(RES, ("À retenir", "Remember", "تذكّر"), *[(h, d, c) for (h, d), c in zip(m["resume"], COUL)])
    return avant + out + slides[fin:-1] + [carte, bilan(goals), slides[-1]]
