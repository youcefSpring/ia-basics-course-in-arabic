"""Chapitre 1 : Introduction à la sécurité (fr, en, ar)."""
from gen import T, text, code, comp, quiz, chain, logos, mindmap, intro
from vie import vie
from stories import story, fiches, terminal, sheet, person, spy, say, think, pc, phone, usb, fa, img, icon, tag, _txt

NUM = 1
TITLE = T("Introduction à la sécurité", "Introduction to security", "مدخل إلى الأمن")
SUB = T("Concepts, objectifs, menaces, attaques et défenses", "Concepts, goals, threats, attacks and defences", "المفاهيم، الأهداف، التهديدات، الهجمات والحماية")

# noms de logiciels propres à ce chapitre (couleurs dans brands_ch1.tex)
BRAND_EXTRA = {"ClamAV": "clamav", "Wireshark": "wireshark", "OpenVPN": "openvpn",
               "WireGuard": "wireguard", "KeePassXC": "keepassxc"}

WORD = [T("Mot", "Word", "الكلمة"), T("Ça veut dire...", "It means...", "معناها...")]

SLIDES = [
    # ---------------------------------------------- prérequis illustrés
    fiches(T("Prérequis : les mots à connaître (1/2)", "Before you start: words to know (1/2)", "المتطلبات: كلمات يجب معرفتها (1/2)"), [
        (T("**Donnée**\nune information gardée\npar un ordinateur", "**Data**\ninformation kept\nby a computer", "**المعطيات**\nمعلومات\nيحفظها الحاسوب"),
         lambda L: person(-12, "soleil", "barbe", arms=("bas", "avant")) + sheet(2, 11, 9, 12, "prune") + icon(14, 12, "faImage", "soleil", "\\Huge")
         + say(0, 30.5, 36, 10, T("Mes notes,\nmes photos !", "My marks,\nmy photos!", "نقاطي\nوصوري!"), (-10.5, 20.8), L)),
        (T("**Réseau**\ndes appareils reliés :\nle Wi-Fi de la cité U", "**Network**\ndevices linked together:\nthe Wi-Fi of the cité U", "**الشبكة**\nأجهزة مرتبطة:\nWi-Fi الإقامة الجامعية"),
         lambda L: phone(-15, 11, img(-15, 11, "whatsapp", 6), 10, 17) + icon(-4, 14, "faWifi", "soleil", "\\Huge") + pc(11, img(11, 13.6, "chromium", 7), 17)
         + tag(0, 30, T("Internet", "Internet", "الإنترنت"), L, "soleil")),
        (T("**Serveur**\nallumé jour et nuit,\nil rend un service", "**Server**\non day and night,\nit gives a service", "**الخادم**\nيعمل ليلًا ونهارًا\nويقدّم خدمة"),
         lambda L: person(-12, "menthe", "barbe", arms=("bas", "avant")) + icon(8, 13, "faServer", "prune", "\\fontsize{38}{38}\\selectfont") + tag(8, 3.5, T("PROGRES", "PROGRES", "PROGRES"), L, "rose")
         + say(0, 30.5, 36, 10, T("PROGRES répond\nmême à minuit !", "PROGRES answers\neven at midnight!", "PROGRES يجيب\nحتى في الليل!"), (-10.5, 20.8), L))],
        decor=["bureau", "classe", "labo"]),
    fiches(T("Prérequis : les mots à connaître (2/2)", "Before you start: words to know (2/2)", "المتطلبات: كلمات يجب معرفتها (2/2)"), [
        (T("**Compte**\nton identité : un nom\net un mot de passe", "**Account**\nyour identity: a name\nand a password", "**الحساب**\nهويتك: اسم\nوكلمة سر"),
         lambda L: person(-10, "soleil", "barbe", arms=("bas", "avant")) + phone(9, 11, img(9, 15.5, "instagram", 6) + _txt(9, 10.2, T("amine", "amine", "أمين"), L, "\\tiny") + fa(9, 5.8, "faLock"), 12, 20)
         + say(0, 30.5, 36, 8, T("C'est mon compte.", "This is my account.", "هذا حسابي."), (-8.5, 20.8), L)),
        (T("**Adresse IP**\nle « numéro de téléphone »\nd'un appareil", "**IP address**\nthe “phone number”\nof a device", "**عنوان IP**\n«رقم الهاتف»\nلجهاز على الشبكة"),
         lambda L: person(-13, "prune", "barbe", arms=("bas", "avant")) + terminal(7, ["$ hostname -I", "192.168.1.10"], 24)
         + say(0, 30.5, 36, 10, T("Voilà le numéro\nde mon PC.", "Here is the number\nof my PC.", "هذا رقم\nحاسوبي."), (-11.5, 20.8), L)),
        (T("**Système informatique**\nmachines + logiciels\n+ données", "**Computer system**\nmachines + software\n+ data", "**النظام المعلوماتي**\nأجهزة + برامج\n+ معطيات"),
         lambda L: pc(-9, img(-9, 13.6, "mint", 7), 17) + img(6, 15, "firefox", 8) + _txt(0, 24, T("PC + logiciel + données", "PC + software + data", "حاسوب + برنامج + معطيات"), L, "\\scriptsize\\bfseries", "prune") + sheet(16, 11, 8, 11, "prune")
         )], decor=["rue", "labo", "bureau"]),
    fiches(T("Prérequis : le terminal Linux (1/2)", "Before you start: the Linux terminal (1/2)", "المتطلبات: طرفية Linux (1/2)"), [
        (T("`ls`  `cd tp1`\nvoir les fichiers ;\nentrer dans le dossier tp1", "`ls`  `cd tp1`\nsee the files;\ngo into the folder tp1", "`ls`  `cd tp1`\nعرض الملفات؛\nالدخول إلى المجلد `tp1`"),
         lambda L: person(-15, "soleil", "barbe", arms=("bas", "avant")) + terminal(6, ["$ ls", "note.txt  tp1", "$ cd tp1"]) + img(6, 4, "tux", 6)
         + say(0, 30.5, 36, 8, T("Où est mon TP ?", "Where is my lab?", "أين عملي؟"), (-13.5, 20.8), L)),
        (T("`echo \"Salam\"`\nécrire le mot Salam\nà l'écran", "`echo \"Salam\"`\nwrite the word Salam\non the screen", "`echo \"Salam\"`\nكتابة كلمة Salam\nعلى الشاشة"),
         lambda L: person(-15, "rose", "barbe", arms=("bas", "avant")) + terminal(6, ['$ echo "Salam"', "Salam"]) + img(6, 4, "tux", 6)
         + say(0, 30.5, 36, 8, T("Le PC me répond !", "The PC answers me!", "الحاسوب يجيبني!"), (-13.5, 20.8), L)),
        (T("`cat note.txt`\nlire le contenu\nd'un fichier", "`cat note.txt`\nread the content\nof a file", "`cat note.txt`\nقراءة محتوى\nملف"),
         lambda L: person(-15, "menthe", "barbe", arms=("bas", "avant")) + terminal(6, ["$ cat note.txt", "TP : lundi 8h" if L == "fr" else "Lab: Monday 8am"]) + img(6, 4, "tux", 6)
         + think(0, 30.5, 36, 8, T("Ah oui, lundi !", "Oh yes, Monday!", "نعم، يوم الاثنين!"), (-13.5, 20.8), L))], decor="labo"),
    fiches(T("Prérequis : le terminal Linux (2/2)", "Before you start: the Linux terminal (2/2)", "المتطلبات: طرفية Linux (2/2)"), [
        (T("`echo \"Salam\" > a.txt`\n`>` range le résultat\ndans un fichier", "`echo \"Salam\" > a.txt`\n`>` puts the result\nin a file", "`echo \"Salam\" > a.txt`\nالرمز `>` يضع\nالنتيجة في ملف"),
         lambda L: terminal(-6, ['$ echo "Salam" > a.txt']) + "\\draw[sahm] (8.5,14) -- (12.2,14);" + sheet(17, 13, 7, 10, "prune") + _txt(17, 5.5, T("`a.txt`", "`a.txt`", "`a.txt`"), L, "\\tiny")
         + tag(0, 30, T("vers un fichier", "to a file", "إلى ملف"), L, "rose")),
        (T("`cat a.txt | wc -l`\n`|` donne le résultat à\nla commande suivante", "`cat a.txt | wc -l`\n`|` gives the result\nto the next command", "`cat a.txt | wc -l`\nالرمز `|` يعطي\nالنتيجة للأمر الموالي"),
         lambda L: person(-15, "soleil", "barbe", arms=("bas", "avant")) + terminal(6, ["$ cat a.txt | wc -l", "1"]) + img(6, 4, "tux", 6)
         + say(0, 30.5, 36, 8, T("Une seule ligne.", "Only one line.", "سطر واحد فقط."), (-13.5, 20.8), L)),
        (T("`sudo commande`\nlancer en administrateur :\navec prudence", "`sudo command`\nrun as administrator:\nwith care", "`sudo command`\nالتشغيل بصلاحيات\nالمدير: بحذر"),
         lambda L: person(-15, "rose", "barbe", "neutre", arms=("bas", "avant")) + terminal(6, ["$ sudo apt update"]) + fa(6, 13, "faLock") + img(6, 4, "tux", 6)
         + think(0, 30.5, 36, 10, T("Suis-je sûr de\ncette commande ?", "Am I sure of\nthis command?", "هل أنا متأكد\nمن هذا الأمر؟"), (-13.5, 20.8), L))], decor="labo"),

    # ---------------------------------------------- 1. Définitions
    fiches(T("Exprès ou par accident ?", "On purpose or by accident?", "عن قصد أم صدفة؟"), [
        (T("**Malveillant**\nqui veut faire du mal, exprès", "**Malicious**\nwants to do harm, on purpose", "**خبيث**\nيريد الأذى، عن قصد"),
         lambda L: spy(-13) + pc(9, icon(9, 13.7, "faBug", size="\\Huge"), 18)
         + say(0, 30.5, 44, 8, T("J'envoie mon virus !", "I send my virus!", "أرسل فيروسي!"), (-11.5, 20.8), L)),
        (T("**Accidentel**\nqui arrive sans que personne le veuille", "**Accidental**\nhappens without anyone wanting it", "**عَرَضي**\nيحدث دون أن يريده أحد"),
         lambda L: person(-13, "soleil", "barbe", "triste", arms=("bas", "avant")) + pc(9, icon(9, 13.7, "faPlug", "gris", "\\Huge"), 18) + icon(24, 17, "faBolt", "soleil", "\\Huge")
         + say(0, 30.5, 44, 8, T("Coupure de courant !", "Power cut!", "انقطعت الكهرباء!"), (-11.5, 20.8), L))],
        note=T("deux sortes de problèmes : l'attaque (exprès) et la panne (accident).", "two kinds of problems: attack (on purpose) and failure (accident).", "نوعان من المشاكل: الهجوم (عن قصد) والعطل (صدفة)."), decor=["rue", "labo"]),
    fiches(T("Sécurité ou sûreté de fonctionnement ?", "Security or dependability?", "الأمن أم موثوقية التشغيل؟"), [
        (T("**Sécurité** : contre les attaques volontaires\nExemple : un pirate vole ton compte WhatsApp\n**Solutions** : mot de passe, chiffrement, pare-feu", "**Security**: against deliberate attacks\nExample: a hacker steals your WhatsApp\n**Solutions**: password, encryption, firewall", "**الأمن**: ضد الهجمات المقصودة\nمثال: قرصان يسرق حساب WhatsApp\n**الحلول**: كلمة سر، تشفير، جدار ناري"),
         lambda L: person(-23, "prune", "barbe", "triste", arms=("bas", "avant")) + phone(0, 11, img(0, 14, "whatsapp", 7) + fa(0, 6.4, "faLockOpen"), 12, 20) + spy(22)
         + say(12, 30.5, 34, 8, T("Ce compte est à moi !", "This account is mine!", "هذا الحساب لي!"), (20.5, 20.8), L)),
        (T("**Sûreté** : contre les pannes et les erreurs\nExemple : le disque du PC du PFE lâche\n**Solutions** : sauvegarde, onduleur, 2e disque", "**Dependability**: against failures and errors\nExample: the disk of the PFE laptop dies\n**Solutions**: backup, UPS, spare hardware", "**الموثوقية**: ضد الأعطال والأخطاء\nمثال: قرص حاسوب مشروع التخرج يتعطل\n**الحلول**: نسخ احتياطي، مموّج، عتاد مزدوج"),
         lambda L: person(-20, "soleil", "barbe", "neutre", arms=("bas", "avant")) + pc(2, icon(2, 13.7, "faHdd", "corail", "\\Huge"), 18) + usb(22, 9) + fa(22, 17, "faCloud")
         + say(-6, 30.5, 48, 8, T("Disque mort, mais j'ai une copie.", "Dead disk, but I have a copy.", "تعطل القرص، لكن عندي نسخة."), (-18.5, 20.8), L))],
        decor=["rue", "labo"]),
    fiches(T("Dans la vie : le PC en panne", "In daily life: the broken PC", "في الحياة اليومية: حاسوب معطل"), [
        (T("**Panne**\nle système s'arrête sans le vouloir", "**Failure**\nthe system stops without wanting to", "**العطل**\nالنظام يتوقف دون إرادة"),
         lambda L: person(-13, "rose", "barbe", "triste", arms=("bas", "avant")) + pc(9, icon(9, 13.7, "faTimesCircle", "corail", "\\Huge"), 18)
         + say(0, 30.5, 44, 8, T("Il ne démarre plus !", "It does not start any more!", "لم يعد يشتغل!"), (-11.5, 20.8), L)),
        (T("**Réparer**\nremettre le système en marche", "**Repair**\nmake the system work again", "**الإصلاح**\nإعادة تشغيل النظام"),
         lambda L: person(-13, "menthe", "barbe", arms=("bas", "avant")) + fa(-2.5, 14, "faWrench") + pc(11, img(11, 13.6, "mint", 7), 18) + icon(26, 15, "faCheckCircle", "menthe", "\\Huge")
         + say(0, 30.5, 44, 8, T("Voilà, il marche !", "There, it works!", "ها هو يعمل!"), (-11.5, 20.8), L))],
        note=T("un système sûr marche longtemps, reste prêt et se répare vite.", "a dependable system works long, stays ready and is quick to repair.", "النظام الموثوق يعمل طويلًا، يبقى جاهزًا ويُصلَح بسرعة."), decor="labo"),
    mindmap(T("La sûreté de fonctionnement", "Dependability", "موثوقية التشغيل"), T("Sûreté de\nfonctionnement", "Dependability", "موثوقية\nالتشغيل"),
            [(T("Fiabilité", "Reliability", "الوثوقية"), T("un frigo qui marche\n10 ans", "a fridge that works\nfor 10 years", "ثلاجة تعمل\n10 سنوات"), "prune"),
             (T("Disponibilité", "Availability", "التوفر"), T("le distributeur a\ntoujours des billets", "the cash machine\nalways has money", "الموزع الآلي فيه\nمال دائمًا"), "soleil"),
             (T("Maintenabilité", "Maintainability", "قابلية الصيانة"), T("un vélo facile\nà réparer", "a bike that is\neasy to repair", "دراجة سهلة\nالإصلاح"), "rose")],
            layout="tree"),
    story(T("Le PFE de Yacine", "Yacine's final project", "مشروع تخرج ياسين"),
          [(T("Sa **seule** clé USB se casse :\nproblème de **sûreté**.", "His **only** USB key breaks:\n**dependability** problem.", "مفتاحه USB **الوحيد** ينكسر:\nمشكلة **موثوقية**."),
            lambda L: person(-9, "soleil", "barbe", "triste", arms=("bas", "avant")) + usb(9, 10) + icon(9, 16.5, "faBolt")
            + think(0, 30.5, 36, 10, T("Tout mon PFE\nétait dessus !", "My whole project\nwas on it!", "كل مشروعي\nكان فيه!"), (-7.5, 20.8), L)),
           (T("Virus attrapé au cybercafé :\nproblème de **sécurité**.", "Virus caught at the cybercafé:\n**security** problem.", "فيروس من مقهى الإنترنت:\nمشكلة **أمن**."),
            lambda L: person(-12, "soleil", "barbe", "neutre", arms=("bas", "avant")) + pc(6, icon(6, 13.7, "faBug", size="\\Huge"), 16)
            + say(0, 30.5, 36, 10, T("Mes fichiers ont\nchangé de nom !", "My files have\nnew names!", "ملفاتي\nتغيّرت أسماؤها!"), (-10.5, 20.8), L)),
           (T("La solution pour les deux :\n**sauvegardes** + antivirus.", "The solution for both:\n**backups** + antivirus.", "الحل للاثنين:\n**نسخ احتياطية** + مضاد فيروسات."),
            lambda L: person(-12, "soleil", "barbe", arms=("bas", "haut")) + fa(4, 17, "faCloud") + usb(4, 8) + icon(14.5, 12.5, "faShield*", "menthe", "\\Huge")
            + say(0, 30.5, 36, 8, T("J'ai trois copies !", "I have three copies!", "عندي ثلاث نسخ!"), (-10.5, 20.8), L))],
          note=T("la panne est un accident, le virus est une attaque.", "a failure is an accident, a virus is an attack.", "العطل حادث، والفيروس هجوم."), decor="labo"),

    # ---------------------------------------------- 2. Concepts
    vie("concepts"),
    mindmap(T("Six mots clés (Wi-Fi de la cité U)", "Six key words (Wi-Fi of the cité U)", "ست كلمات مفتاحية (Wi-Fi الإقامة)"), T("Les\nconcepts", "The\nconcepts", "المفاهيم"),
            [(T("Actif", "Asset", "الأصل"), T("ton compte PROGRES", "your PROGRES account", "حسابك في PROGRES"), "prune"),
             (T("Vulnérabilité", "Vulnerability", "الثغرة"), T("Wi-Fi sans mot de passe", "Wi-Fi with no password", "Wi-Fi بدون كلمة سر"), "soleil"),
             (T("Menace", "Threat", "التهديد"), T("un voisin qui écoute", "a neighbour who listens", "جار يتنصت على الشبكة"), "corail"),
             (T("Attaque", "Attack", "الهجوم"), T("il lit ce que tu envoies", "he reads what you send", "يقرأ ما ترسله"), "corail"),
             (T("Contre-mesure", "Countermeasure", "الإجراء المضاد"), T("HTTPS ou un VPN", "HTTPS or a VPN", "HTTPS أو VPN"), "menthe"),
             (T("Risque", "Risk", "الخطر"), T("élevé : réseau public", "high: public network", "مرتفع: شبكة عامة"), "rose")],
            note=T("la contre-mesure ferme la faiblesse et fait baisser le risque.", "the countermeasure closes the weakness and lowers the risk.", "الإجراء المضاد يغلق الثغرة ويخفض الخطر.")),
    text(T("Le risque", "The risk", "الخطر"),
         [T("**Risque** = menace (le voleur) × vulnérabilité (la porte ouverte) × impact.", "**Risk** = threat (the thief) × vulnerability (the open door) × impact (the loss).", "**الخطر** = التهديد (السارق) × الثغرة (الباب المفتوح) × الأثر (الخسارة)."),
          T("Tu fermes la porte à clé : le risque devient petit.", "You lock the door: the risk becomes small.", "تغلق الباب بالمفتاح: يصبح الخطر صغيرًا."),
          T("Le risque zéro n'existe pas : une serrure peut casser.", "Zero risk does not exist: a lock can break.", "الخطر الصفري غير موجود: القفل قد ينكسر.")],
         pic=chain([T("Menace", "Threat", "التهديد"), T("trouve un point faible", "finds a weak point", "يجد نقطة ضعف"), T("prend une chose importante", "takes an important thing", "يأخذ شيئًا مهمًّا")], ["corail", "soleil", "prune"])),

    # ---------------------------------------------- 3. Objectifs
    vie("objectifs"),
    mindmap(T("Les objectifs (exemple : BaridiMob)", "The goals (example: BaridiMob)", "الأهداف (مثال: BaridiMob)"), T("Objectifs", "Goals", "الأهداف"),
            [(T("Confidentialité", "Confidentiality", "السرية"), T("ton solde reste secret", "your balance stays secret", "رصيدك يبقى سرًّا"), "prune"),
             (T("Intégrité", "Integrity", "السلامة"), T("1 000 DA ne devient pas\n100 000 DA", "1,000 DA does not become\n100,000 DA", "1000 دج لا تصبح\n100000 دج"), "soleil"),
             (T("Disponibilité", "Availability", "التوفر"), T("l'appli marche\nla nuit de l'Aïd", "the app works\non the night of Eid", "التطبيق يعمل\nليلة العيد"), "menthe"),
             (T("Authentification", "Authentication", "المصادقة"), T("le code reçu par SMS", "the code received by SMS", "الرمز المستلَم عبر SMS"), "rose"),
             (T("Non-répudiation", "Non-repudiation", "عدم الإنكار"), T("le virement est signé :\non ne peut pas le nier", "the transfer is signed:\nno one can deny it", "التحويل موقَّع:\nلا يمكن إنكاره"), "corail")],
            note=T("Confidentialité + Intégrité + Disponibilité = le triangle CID (CIA).", "Confidentiality + Integrity + Availability = the CIA triad.", "السرية + السلامة + التوفر = مثلث CIA.")),
    code(T("Vérifier l'intégrité d'un fichier", "Check the integrity of a file", "التحقق من سلامة ملف"),
         [T("Un seul chiffre change dans le fichier : tout le code change.", "One digit changes in the file: the whole code changes.", "يتغير رقم واحد في الملف: يتغير الرمز كله.")],
         'echo "Rapport PFE v1" > rapport.txt\nsha256sum rapport.txt\necho "Rapport PFE v2" > rapport.txt\nsha256sum rapport.txt',
         "22dae6a20c4a...498762c\nc00b2cabff70...4c476",
         badge="Terminal"),

    # ---------------------------------------------- 4. Menaces
    text(T("Qu'est-ce qu'une attaque ?", "What is an attack?", "ما هو الهجوم؟"),
         [T("Une **attaque**, c'est faire du mal **exprès**. Exemple : un téléphone volé dans le bus.", "An **attack** is doing harm **on purpose**. Example: stealing a phone on the bus.", "**الهجوم** هو الإضرار **عن قصد**. مثال: سرقة هاتف في الحافلة."),
          T("Il veut lire tes messages, les changer, ou bloquer ton compte.", "He wants to read your messages, change them, or block your account.", "يريد قراءة رسائلك أو تغييرها أو تعطيل حسابك."),
          T("Celui qui attaque s'appelle l'**attaquant**, ou le « pirate ».", "The one who attacks is called the **attacker**, or “hacker”.", "من يهاجم يسمى **المهاجم** أو «القرصان».")]),
    vie("malwares"),
    mindmap(T("Les logiciels malveillants", "Malicious software", "البرمجيات الخبيثة"), T("Malwares", "Malware", "البرمجيات\nالخبيثة"),
            [(T("Virus", "Virus", "الفيروس"), T("se colle à\nun fichier", "sticks to\na file", "يلتصق\nبملف"), "corail"),
             (T("Ver", "Worm", "الدودة"), T("se copie tout seul\npar le réseau", "copies itself\nover the network", "تنسخ نفسها\nعبر الشبكة"), "rose"),
             (T("Cheval de Troie", "Trojan horse", "حصان طروادة"), T("se cache dans un\nlogiciel « utile »", "hides inside a\n“useful” program", "يختبئ في\nبرنامج «مفيد»"), "soleil"),
             (T("Logiciel espion", "Spyware", "برنامج التجسس"), T("observe et vole\ntes données", "watches and\nsteals your data", "يراقب بصمت،\nويرسل معطياتك"), "prune")],
            layout="tree"),
    comp(T("Virus, ver ou cheval de Troie ?", "Virus, worm or Trojan horse?", "فيروس، دودة أم حصان طروادة؟"),
         [T("Critère", "Criterion", "المعيار"), T("Virus", "Virus", "الفيروس"), T("Ver", "Worm", "الدودة"), T("Cheval de Troie", "Trojan horse", "حصان طروادة")],
         [[T("Se cache dans un fichier ?", "Hides in a file?", "يختبئ في ملف؟"), T("oui", "yes", "نعم"), T("non", "no", "لا"), T("non", "no", "لا")],
          [T("Se copie seul ?", "Copies itself?", "ينسخ نفسه؟"), T("si tu l'ouvres", "if you open it", "إذا فتحته"), T("oui, par le réseau", "yes, over the network", "نعم، عبر الشبكة"), T("non", "no", "لا")],
          [T("Exemple", "Example", "مثال"), T("un .exe infecté sur une clé", "an infected .exe on a key", "ملف `.exe` مصاب على مفتاح"), T("saute de PC en PC", "jumps from PC to PC", "يقفز من حاسوب لآخر"), T("un jeu « gratuit » piraté", "a pirated “free” game", "لعبة «مجانية» مقرصنة")]], widths=[0.19, 0.22, 0.22, 0.23]),
    story(T("Le rançongiciel", "Ransomware", "برنامج الفدية"),
          [(T("Karim installe un jeu piraté :\nle fichier est **piégé**.", "Karim installs a pirated game:\nthe file is a **trap**.", "كريم يثبّت لعبة مقرصنة:\nالملف **مفخخ**."),
            lambda L: person(-12, "rose", "barbe", arms=("bas", "avant")) + pc(6, icon(6, 15.4, "faGamepad", "prune") + tag(6, 11.6, T("GRATUIT", "FREE", "مجاني"), L, "menthe"), 16)
            + say(0, 30.5, 36, 8, T("Super, c'est gratuit !", "Great, it's free!", "رائع، إنها مجانية!"), (-10.5, 20.8), L)),
           (T("Ses fichiers sont **chiffrés**.\nLe pirate veut de l'argent.", "His files are **encrypted**.\nThe hacker wants money.", "ملفاته **مشفّرة**.\nالقرصان يريد المال."),
            lambda L: person(-12, "rose", "barbe", "triste", arms=("bas", "avant")) + pc(6, fa(2, 13.7, "faLock") + tag(9.4, 13.7, T("PAYE !", "PAY!", "ادفع!"), L, "corail"), 16)
            + think(0, 30.5, 36, 10, T("Mes photos !\nMes cours !", "My photos!\nMy courses!", "صوري!\nدروسي!"), (-10.5, 20.8), L)),
           (T("Il ne paie pas : il remet\nsa **sauvegarde**.", "He does not pay: he puts\nhis **backup** back.", "لا يدفع: يسترجع\n**نسخته الاحتياطية**."),
            lambda L: person(-14, "rose", "barbe", arms=("bas", "haut")) + usb(-1, 6) + "\\draw[sahm] (1,8.5) .. controls (1.5,12) .. (3.6,13);" + pc(11, icon(11, 13.7, "faCheckCircle", "menthe", "\\Huge"), 13)
            + say(0, 30.5, 36, 10, T("J'avais une copie\nhors du PC !", "I had a copy\noutside the PC!", "عندي نسخة\nخارج الحاسوب!"), (-12.5, 20.8), L))],
          note=T("une sauvegarde récente, hors du PC, évite de payer.", "a recent backup, outside the PC, avoids paying.", "نسخة احتياطية حديثة خارج الحاسوب تغنيك عن الدفع.")),
    vie("qui"),
    mindmap(T("Qui attaque ?", "Who attacks?", "من يهاجم؟"), T("Les\nattaquants", "The\nattackers", "المهاجمون"),
            [(T("Les curieux", "The curious", "الفضوليون"), T("testent des outils\ntrouvés sur Internet", "test tools\nfound on the Internet", "يجرّبون أدوات\nمن الإنترنت"), "soleil"),
             (T("Les cybercriminels", "Cybercriminals", "المجرمون الإلكترونيون"), T("veulent de l'argent", "want money", "يريدون المال"), "corail"),
             (T("Les hacktivistes", "Hacktivists", "النشطاء القراصنة"), T("défendent une cause", "defend a cause", "يدافعون عن قضية"), "rose"),
             (T("Les États", "States", "الدول"), T("espionner, casser", "spy, break", "التجسس والتخريب"), "prune"),
             (T("Les internes", "Insiders", "الداخليون"), T("un employé fâché\nou distrait", "an angry or\ncareless employee", "موظف غاضب\nأو غافل"), "menthe")]),
    text(T("Qui peut être visé ?", "Who can be targeted?", "من يمكن استهدافه؟"),
         [T("**Tout le monde**. Le voleur choisit la porte la plus facile.", "**Everyone**. The thief picks the easiest door.", "**الجميع**. السارق يختار الباب الأسهل."),
          T("Toi : ton compte Instagram, ta carte Edahabia, tes photos.", "You: your Instagram account, your Edahabia card, your photos.", "أنت: حسابك في Instagram، بطاقتك الذهبية، صورك."),
          T("La banque, l'université, l'hôpital : ils ont les données de tous.", "The bank, the university, the hospital: they keep many people's data.", "البنك والجامعة والمستشفى: يحفظون معطيات أناس كثيرين.")]),
    vie("etapes"),
    text(T("Les 5 étapes d'une attaque", "The 5 steps of an attack", "المراحل الخمس للهجوم"),
         [T("Arrête le voleur à la fenêtre, pas dans le salon : le plus **tôt** possible.", "Stop the thief at the window, not in the living room: as **early** as possible.", "أوقف السارق عند النافذة، لا في الصالون: في **أبكر** وقت.")],
         pic=chain([T("Repérer", "Recon", "الاستطلاع"), T("Balayer", "Scan", "المسح"), T("Entrer", "Get in", "الدخول"), T("Rester", "Stay", "البقاء"), T("Effacer les traces", "Erase traces", "محو الآثار")],
                   ["prune", "soleil", "rose", "corail", "prune"])),
    comp(T("Chaque étape a sa défense", "Each step has its defence", "لكل مرحلة حمايتها"),
         [T("Étape", "Step", "المرحلة"), T("L'attaquant...", "The attacker...", "المهاجم..."), T("La défense", "The defence", "الحماية")],
         [[T("Balayer", "Scan", "المسح"), T("essaie toutes les portes", "tries all the doors", "يجرّب كل الأبواب"), T("fermer les portes inutiles (pare-feu)", "close useless doors (firewall)", "إغلاق الأبواب غير اللازمة (جدار ناري)")],
          [T("Entrer", "Get in", "الدخول"), T("devine un mot de passe facile", "guesses an easy password", "يخمّن كلمة سر سهلة"), T("un mot de passe long, des mises à jour", "a long password, updates", "كلمة سر طويلة، تحديثات")],
          [T("Rester", "Stay", "البقاء"), T("cache une clé pour revenir (porte dérobée)", "hides a key to come back (backdoor)", "يخفي مفتاحًا للعودة (باب خلفي)"), T("un antivirus, une caméra (IDS)", "an antivirus, a camera (IDS)", "مضاد فيروسات، كاميرا (IDS)")]], widths=[0.22, 0.345, 0.345]),
    vie("classer"),
    comp(T("Attaque passive ou active ?", "Passive or active attack?", "هجوم سلبي أم نشط؟"),
         [T("Critère", "Criterion", "المعيار"), T("Passive", "Passive", "سلبي"), T("Active", "Active", "نشط")],
         [[T("L'attaquant...", "The attacker...", "المهاجم..."), T("écoute derrière la porte", "listens behind the door", "يستمع خلف الباب"), T("casse la porte", "breaks the door", "يكسر الباب")],
          [T("Facile à voir ?", "Easy to see?", "سهل الملاحظة؟"), T("non, il ne fait pas de bruit", "no, he makes no noise", "لا، لا يُحدث ضجيجًا"), T("oui, souvent", "yes, often", "نعم، غالبًا")],
          [T("Défense", "Defence", "الحماية"), T("parler en code (chiffrer)", "speak in code (encrypt)", "التكلم بالرموز (التشفير)"), T("voir vite, réagir vite", "see fast, react fast", "نرى بسرعة ونرد بسرعة")]], widths=[0.22, 0.345, 0.345]),
    mindmap(T("Ali envoie un message à Bilal", "Ali sends a message to Bilal", "علي يرسل رسالة إلى بلال"), T("Le message\nd'Ali", "Ali's\nmessage", "رسالة\nعلي"),
            [(T("Interruption", "Interruption", "القطع"), T("perdu : disponibilité", "lost: availability", "تضيع: التوفر"), "corail"),
             (T("Interception", "Interception", "الاعتراض"), T("lu : confidentialité", "read: confidentiality", "تُقرأ: السرية"), "soleil"),
             (T("Modification", "Modification", "التعديل"), T("changé : intégrité", "changed: integrity", "تُغيَّر: السلامة"), "rose"),
             (T("Fabrication", "Fabrication", "التزوير"), T("faux : authenticité", "fake: authenticity", "مزيفة: الأصالة"), "prune")],
            layout="ptree"),
    vie("types"),
    mindmap(T("Les types d'attaques", "The types of attacks", "أنواع الهجمات"), T("Types d'attaques", "Types of attacks", "أنواع الهجمات"),
            [(T("Réseau", "Network", "الشبكة"), T("écouter, mentir,\nbloquer", "listen, lie,\nblock", "التنصت، الكذب،\nالتعطيل"), "prune"),
             (T("Système", "System", "النظام"), T("prendre le contrôle\ndu PC", "take control\nof the PC", "السيطرة على\nالحاسوب"), "soleil"),
             (T("Mots de passe", "Passwords", "كلمات السر"), T("deviner ou voler", "guess or steal", "التخمين أو السرقة"), "corail"),
             (T("Site web", "Website", "موقع الويب"), T("écrire un ordre\ndans un formulaire", "write an order\nin a form", "كتابة أمر\nفي استمارة"), "rose"),
             (T("Applications", "Applications", "التطبيقات"), T("une fausse appli", "a fake app", "تطبيق مزيف"), "menthe")],
            layout="tree"),
    comp(T("Attaques et défenses", "Attacks and defences", "الهجمات والحماية"),
         [T("Type", "Type", "النوع"), T("Exemple", "Example", "مثال"), T("Défense", "Defence", "الحماية")],
         [[T("Réseau", "Network", "الشبكة"), T("il t'écoute sur le Wi-Fi du café", "he listens on the café Wi-Fi", "يتنصت على Wi-Fi المقهى"), T("HTTPS, VPN", "HTTPS, VPN", "HTTPS، VPN")],
          [T("Mots de passe", "Passwords", "كلمات السر"), T("il essaie 123456, azerty, ton prénom", "he tries 123456, azerty, your name", "يجرّب 123456 و azerty واسمك"), T("long, unique, 2FA", "long, unique, 2FA", "طويلة، فريدة، 2FA")],
          [T("Site web", "Website", "موقع الويب"), T("il écrit un ordre à la place du nom (injection SQL)", "he writes an order, not a name (SQL injection)", "يكتب أمرًا مكان الاسم (حقن SQL)"), T("le site vérifie ce qu'on écrit", "the site checks what people type", "الموقع يتحقق مما نكتبه")]], widths=[0.22, 0.345, 0.345]),
    story(T("Le SMS « Vous avez gagné »", "The “You have won” SMS", "رسالة «لقد ربحت»"),
          [(T("Amine reçoit un SMS\n**trop beau** pour être vrai.", "Amine gets an SMS\n**too good** to be true.", "أمين يستلم رسالة\n**أجمل من الحقيقة**."),
            lambda L: person(-9, "soleil", "barbe", arms=("bas", "avant")) + phone(9, 11, _txt(9, 13, T("**Bravo !**\n50 000 DA", "**You won!**\n50,000 DA", "**مبروك!**\n50000 دج"), L, "\\tiny") + _txt(9, 7, T("Clique ici", "Click here", "اضغط هنا"), L, "\\tiny", "soleil"), 12, 20)
            + think(0, 30.5, 36, 8, T("J'ai gagné ?!", "Did I win?!", "هل ربحت؟!"), (-7.5, 20.8), L)),
           (T("Il ouvre une **fausse page** :\nc'est l'**hameçonnage**.", "The link opens a **fake page**:\nthis is **phishing**.", "الرابط يفتح **صفحة مزيفة**:\nهذا **تصيّد احتيالي**."),
            lambda L: phone(-9, 11, _txt(-9, 14, T("Mot de\npasse ?", "Pass-\nword?", "كلمة\nالسر؟"), L, "\\tiny") + tag(-9, 7, T("Envoyer", "Send", "إرسال"), L, "corail"), 12, 20) + spy(9)
            + say(0, 30.5, 36, 10, T("Écris ton mot\nde passe, vite !", "Type your\npassword, quick!", "اكتب كلمة سرك،\nبسرعة!"), (7.5, 20.8), L)),
           (T("Il ne clique pas : il ouvre\nl'**appli officielle**.", "He does not click: he opens\nthe **official app**.", "لا يضغط: يفتح\n**التطبيق الرسمي**."),
            lambda L: person(-9, "soleil", "barbe", arms=("bas", "avant")) + phone(9, 11, _txt(9, 15, T("BaridiMob", "BaridiMob", "BaridiMob"), L, "\\tiny\\bfseries") + icon(9, 9.5, "faCheckCircle", "menthe", "\\LARGE"), 12, 20)
            + say(0, 30.5, 36, 10, T("Aucun gain ici :\nc'était un piège !", "No prize here:\nit was a trap!", "لا ربح هنا:\nكان فخًّا!"), (-7.5, 20.8), L))],
          note=T("un cadeau + un lien + « vite » = un piège.", "a gift + a link + “quick” = a trap.", "هدية + رابط + «بسرعة» = فخ."), decor="rue"),
    story(T("Le code WhatsApp à 6 chiffres", "The 6-digit WhatsApp code", "رمز WhatsApp من 6 أرقام"),
          [(T("Un « ami » demande un code.\nSon compte est déjà **volé**.", "A “friend” asks for a code.\nHis account is already **stolen**.", "«صديق» يطلب رمزًا.\nحسابه **مسروق** من قبل."),
            lambda L: person(-9, "prune", "barbe", "neutre", arms=("bas", "avant")) + phone(9, 11, img(9, 14, "whatsapp", 6) + _txt(9, 7, T("Le code ?", "The code?", "الرمز؟"), L, "\\tiny"), 12, 20)
            + say(0, 30.5, 38, 10, T("Salut ! Envoie-moi\nle code reçu par SMS.", "Hi! Send me the\ncode you got by SMS.", "سلام! أرسل لي الرمز\nالذي وصلك بـ SMS."), (9, 21.5), L)),
           (T("Ce code ouvre **ton** compte\nsur le téléphone du voleur.", "This code opens **your** account\non the thief's phone.", "هذا الرمز يفتح **حسابك**\nفي هاتف السارق."),
            lambda L: phone(-9, 11, img(-9, 14, "whatsapp", 6) + fa(-9, 6.4, "faLockOpen"), 12, 20) + spy(9)
            + think(0, 30.5, 36, 10, T("Avec le code,\nle compte est à moi !", "With the code,\nthe account is mine!", "بالرمز،\nالحساب لي!"), (7.5, 20.8), L)),
           (T("Bilal refuse et active la\n**vérification en deux étapes**.", "Bilal says no and turns on\n**two-step verification**.", "بلال يرفض ويفعّل\n**التحقق بخطوتين**."),
            lambda L: person(-9, "prune", "barbe", arms=("bas", "haut")) + phone(9, 11, img(9, 14, "whatsapp", 6) + fa(9, 6.4, "faLock"), 12, 20)
            + say(0, 30.5, 36, 10, T("Mon code ?\nJamais, à personne !", "My code?\nNever, to anyone!", "رمزي؟\nأبدًا، لأي أحد!"), (-7.5, 20.8), L))],
          note=T("un code reçu par SMS est une clé : on ne la donne pas.", "a code received by SMS is a key: never give it away.", "الرمز المستلَم عبر SMS مفتاح: لا تعطه لأحد.")),
    comp(T("Les pièges dans tes applis", "The traps in your apps", "الفخاخ في تطبيقاتك"),
         [T("Appli", "App", "التطبيق"), T("Le piège", "The trap", "الفخ"), T("Ta défense", "Your defence", "حمايتك")],
         [[T("Instagram, TikTok", "Instagram, TikTok", "Instagram، TikTok"), T("« Ton compte sera fermé, clique ici »", "“Your account will be closed, click here”", "«سيُغلق حسابك، اضغط هنا»"), T("vérifier dans l'appli, jamais par le lien", "check inside the app, never by the link", "تحقق داخل التطبيق، لا عبر الرابط")],
          [T("Discord", "Discord", "Discord"), T("« Nitro gratuit » envoyé par un ami piraté", "“Free Nitro” sent by a hacked friend", "«Nitro مجاني» من صديق مخترَق"), T("ne pas cliquer, prévenir l'ami", "do not click, warn the friend", "لا تضغط، أخبر صديقك")],
          [T("ChatGPT", "ChatGPT", "ChatGPT"), T("coller un mot de passe ou un document secret", "pasting a password or a secret document", "لصق كلمة سر أو وثيقة سرية"), T("ne rien écrire de secret", "write nothing secret", "لا تكتب أي شيء سري")]], widths=[0.22, 0.345, 0.345]),
    comp(T("L'IA aide aussi les attaquants", "AI also helps attackers", "الذكاء الاصطناعي يساعد المهاجمين أيضًا"),
         [T("Outil", "Tool", "الأداة"), T("Le piège", "The trap", "الفخ"), T("Ta défense", "Your defence", "حمايتك")],
         [[T("Texte", "Text", "النص"), T("un faux e-mail sans aucune faute", "a fake e-mail with no mistakes", "بريد مزيف بدون أي خطأ"), T("vérifier l'adresse, pas le style", "check the address, not the style", "تحقق من العنوان، لا من الأسلوب")],
          [T("Voix", "Voice", "الصوت"), T("la voix imitée de ton frère : « envoie de l'argent »", "your brother's voice, copied: “send money”", "صوت أخيك مقلَّدًا: «أرسل المال»"), T("raccrocher et le rappeler toi-même", "hang up and call him back yourself", "أغلق الخط واتصل به بنفسك")],
          [T("Vidéo", "Video", "الفيديو"), T("une célébrité « offre » de l'argent", "a famous man “gives” money away", "شخص مشهور «يوزّع» المال"), T("chercher l'information sur le site officiel", "look for the news on the official site", "ابحث عن الخبر في الموقع الرسمي")]], widths=[0.22, 0.345, 0.345]),
    code(T("Un mot de passe solide", "A strong password", "كلمة سر قوية"),
         [T("amine2004 passe le test, mais un ami peut le deviner. Utilise KeePassXC.", "amine2004 passes the test, but a friend can guess it. Use KeePassXC.", "amine2004 تنجح في الاختبار، لكن صديقًا يمكنه تخمينها. استعمل KeePassXC.")],
         "for p in \\\n  azerty123 \\\n  amine2004 \\\n  'K7#pvL!q29_Zm'\ndo\n  echo \"$p\" |\n  cracklib-check\ndone",
         "azerty123: it is based on a dictionary word\namine2004: OK\nK7#pvL!q29_Zm: OK",
         badge="Terminal"),
    comp(T("La double authentification (2FA)", "Two-factor authentication (2FA)", "المصادقة الثنائية (2FA)"),
         [T("Critère", "Criterion", "المعيار"), T("Code par SMS", "SMS code", "رمز عبر SMS"), T("Appli de codes", "Code app", "تطبيق الرموز"), T("Clé d'accès", "Passkey", "مفتاح المرور")],
         [[T("Tu fais quoi ?", "What do you do?", "ماذا تفعل؟"), T("tu tapes le code reçu", "type the code you got", "تكتب الرمز المستلَم"), T("tu tapes le code affiché", "type the code shown", "تكتب الرمز المعروض"), T("empreinte ou visage", "finger or face", "بصمة أو وجه")],
          [T("Contre une fausse page ?", "Against a fake page?", "ضد صفحة مزيفة؟"), T("non, on peut te le demander", "no, they can ask you for it", "لا، يمكن أن يُطلب منك"), T("non, pareil", "no, the same", "لا، نفس الشيء"), T("**oui**, elle ne marche pas ailleurs", "**yes**, it does not work elsewhere", "**نعم**، لا يعمل في موقع آخر")],
          [T("Niveau", "Level", "المستوى"), T("bien", "good", "جيد"), T("mieux", "better", "أحسن"), T("le plus sûr", "the safest", "الأكثر أمانًا")]], widths=[0.19, 0.22, 0.22, 0.23]),
    vie("portes"),
    mindmap(T("Les moyens de lancer une attaque", "The means of launching an attack", "وسائل شن الهجوم"), T("Les portes\nd'entrée", "The ways\nin", "أبواب\nالدخول"),
            [(T("Ingénierie sociale", "Social engineering", "الهندسة الاجتماعية"), T("faux SMS, faux appel", "fake SMS, fake call", "رسالة مزيفة، مكالمة مزيفة"), "corail"),
             (T("Pièce jointe", "Attachment", "المرفق"), T("un fichier piégé\ndans un e-mail", "a trapped file\nin an e-mail", "ملف مفخخ\nفي بريد إلكتروني"), "rose"),
             (T("Clé USB", "USB key", "مفتاح USB"), T("passe de PC en PC\nau cybercafé", "goes from PC to PC\nat the cybercafé", "ينتقل من حاسوب لآخر\nفي مقهى الإنترنت"), "soleil"),
             (T("Wi-Fi public", "Public Wi-Fi", "Wi-Fi عمومي"), T("réseau ouvert ou\nfaux point d'accès", "open network or\nfake access point", "شبكة مفتوحة أو\nنقطة وصول مزيفة"), "prune"),
             (T("Applis non officielles", "Unofficial apps", "تطبيقات غير رسمية"), T("une APK hors\ndu store", "an APK from outside\nthe store", "ملف APK من خارج\nالمتجر"), "menthe")],
            note=T("personne de sérieux ne te demande ton mot de passe par SMS.", "no serious person asks for your password by SMS.", "لا أحد جادّ يطلب كلمة سرك عبر SMS.")),

    # ---------------------------------------------- 5. Défense
    vie("defense"),
    mindmap(T("À chaque menace sa défense", "Each threat has its defence", "لكل تهديد حمايته"), T("Une menace", "A threat", "تهديد"),
            [(T("Malware", "Malware", "برمجية خبيثة"), T("**antivirus** : il le bloque", "**antivirus**: blocks it", "**مضاد الفيروسات**"), "corail"),
             (T("Connexion inconnue", "Unknown connection", "اتصال مجهول"), T("**pare-feu** : il filtre", "**firewall**: it filters", "**الجدار الناري**: يصفّي"), "soleil"),
             (T("Écoute du Wi-Fi", "Wi-Fi eavesdropping", "التنصت على Wi-Fi"), T("**VPN** : tunnel chiffré", "**VPN**: encrypted tunnel", "**VPN**: نفق مشفّر"), "prune"),
             (T("Intrusion", "Intrusion", "التسلل"), T("**IDS / IPS** : il alerte", "**IDS / IPS**: it alerts", "**IDS / IPS**: ينبّه"), "rose")],
            layout="ptree"),
    text(T("L'antivirus", "The antivirus", "مضاد الفيروسات"),
         [T("Il a une liste de photos de voleurs : ce sont les **signatures**.", "It has a list of photos of thieves: these are the **signatures**.", "لديه قائمة صور للسارقين: هذه هي **البصمات**."),
          T("Il regarde aussi si un programme fait des choses bizarres.", "It also looks for programs that do strange things.", "ينتبه أيضًا إلى البرامج التي تفعل أشياء غريبة."),
          T("Sous Linux : [[clamav]] ClamAV, avec `clamscan -r dossier`.", "On Linux: [[clamav]] ClamAV, with `clamscan -r folder`.", "في Linux: [[clamav]] ClamAV، بالأمر `clamscan -r folder`.")]),
    text(T("Le pare-feu", "The firewall", "الجدار الناري"),
         [T("C'est le gardien de la résidence : il a une liste, les **règles**.", "It is the guard of the residence: he has a list, the **rules**.", "هو حارس الإقامة: لديه قائمة، هي **القواعد**."),
          T("Pour l'allumer sous Linux Mint : `sudo ufw enable`.", "To turn it on in Linux Mint: `sudo ufw enable`.", "لتشغيله في Linux Mint: `sudo ufw enable`."),
          T("Pour voir sa liste : `sudo ufw status verbose`.", "To see its list: `sudo ufw status verbose`.", "لرؤية قائمته: `sudo ufw status verbose`.")]),
    story(T("L'espion du Wi-Fi", "The Wi-Fi spy", "جاسوس Wi-Fi"),
          [(T("Wi-Fi ouvert, site en `http` :\nl'espion **lit tout**.", "Open Wi-Fi, `http` site:\nthe spy **reads everything**.", "Wi-Fi مفتوح وموقع `http`:\nالجاسوس **يقرأ كل شيء**."),
            lambda L: person(-13, "menthe", "barbe", arms=("bas", "avant")) + phone(-1.6, 11, w=5, h=9) + icon(3.6, 17, "faWifi", "soleil", "\\large") + spy(13)
            + say(0, 30.5, 36, 10, T("Je vois son\nmot de passe !", "I can see his\npassword!", "أرى\nكلمة سره!"), (11.5, 20.8), L)),
           (T("Samir active un **VPN** :\nun **tunnel chiffré**.", "Samir turns on a **VPN**:\nan **encrypted tunnel**.", "سمير يفعّل **VPN**:\n**نفق مشفّر**."),
            lambda L: person(-9, "menthe", "barbe", arms=("bas", "avant")) + phone(9, 11, _txt(9, 15.5, T("VPN", "VPN", "VPN"), L, "\\scriptsize\\bfseries", "menthe") + fa(9, 9.5, "faLock"), 12, 20)
            + say(0, 30.5, 36, 8, T("J'active mon VPN.", "I turn on my VPN.", "أفعّل VPN."), (-7.5, 20.8), L)),
           (T("L'espion ne voit plus\nque du **charabia**.", "The spy now sees\nonly **gibberish**.", "الجاسوس لا يرى إلا\n**كلامًا غير مفهوم**."),
            lambda L: phone(-9, 11, _txt(-9, 11, T("`x7Kq9`\n`Pz2vT`\n`Lm8wR`", "`x7Kq9`\n`Pz2vT`\n`Lm8wR`", "`x7Kq9`\n`Pz2vT`\n`Lm8wR`"), L, "\\tiny", "corail"), 12, 20) + spy(9, "triste")
            + think(0, 30.5, 36, 8, T("C'est quoi, ça ?", "What is this?", "ما هذا؟"), (7.5, 20.8), L))],
          note=T("sur un Wi-Fi ouvert : HTTPS ou un VPN.", "on an open Wi-Fi: HTTPS or a VPN.", "على Wi-Fi مفتوح: HTTPS أو VPN."), decor="classe"),
    text(T("Le VPN", "The VPN", "الشبكة الخاصة الافتراضية VPN"),
         [T("Comme une voiture aux vitres noires : on ne voit pas dedans.", "Like a car with dark windows: people see it pass, not what is inside.", "مثل سيارة بزجاج أسود: نراها تمر ولا نرى ما بداخلها."),
          T("Sur le Wi-Fi de la cité U, l'espion ne comprend rien.", "On the student residence Wi-Fi, the spy understands nothing.", "في Wi-Fi الإقامة، الجاسوس لا يفهم شيئًا.")],
         pic=logos([("openvpn", "OpenVPN"), ("wireguard", "WireGuard")])),
    comp(T("IDS ou IPS ?", "IDS or IPS?", "IDS أم IPS؟"),
         [T("Critère", "Criterion", "المعيار"), T("IDS (détection)", "IDS (detection)", "IDS (الكشف)"), T("IPS (prévention)", "IPS (prevention)", "IPS (المنع)")],
         [[T("Il fait quoi ?", "What does it do?", "ماذا يفعل؟"), T("observe et alerte", "watches and alerts", "يراقب وينبّه"), T("observe, alerte et bloque", "watches, alerts and blocks", "يراقب، ينبّه ويمنع")],
          [T("Comparaison", "Comparison", "تشبيه"), T("une caméra de surveillance", "a security camera", "كاميرا مراقبة"), T("un vigile à la porte", "a guard at the door", "حارس عند الباب")],
          [T("Outils libres", "Free tools", "أدوات حرة"), T("Snort, Suricata", "Snort, Suricata", "Snort، Suricata"), T("Snort, Suricata (mode IPS)", "Snort, Suricata (IPS mode)", "Snort، Suricata (وضع IPS)")]], widths=[0.22, 0.345, 0.345]),
    text(T("Les bonnes habitudes", "Good habits", "العادات الجيدة"),
         [T("**Mettre à jour** : c'est réparer la serrure cassée.", "**Update**: it is like repairing a broken lock.", "**التحديث**: مثل إصلاح القفل المكسور."),
          T("**Copier** tes fichiers ailleurs, et mettre **deux serrures** (2FA).", "**Copy** your files somewhere else, and use **two locks** (2FA).", "**انسخ** ملفاتك في مكان آخر، وضع **قفلين** (2FA)."),
          T("**Se méfier** : un inconnu t'offre un iPhone ? C'est un piège.", "**Be careful**: a stranger gives you an iPhone? It is a trap.", "**الحذر**: مجهول يهديك iPhone؟ إنه فخ.")]),

    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Des milliers de fausses demandes bloquent PROGRES le jour des inscriptions.", "Thousands of fake requests block PROGRES on registration day.", "آلاف الطلبات المزيفة تعطّل PROGRES يوم التسجيلات."),
          T("Quel objectif de sécurité est touché ?", "Which security goal is hit?", "أي هدف أمني مُصاب؟")],
         T("La **disponibilité** : c'est un déni de service (DoS).", "**Availability**: this is a denial of service (DoS).", "**التوفر**: هذا حجب للخدمة (DoS).")),
    quiz(T("Testez-vous", "Test yourself", "اختبر نفسك"),
         [T("Un Wi-Fi sans mot de passe : menace ou vulnérabilité ?", "A Wi-Fi without a password: threat or vulnerability?", "Wi-Fi بدون كلمة سر: تهديد أم ثغرة؟"),
          T("Et un IDS peut-il bloquer une attaque tout seul ?", "And can an IDS block an attack on its own?", "وهل يستطيع IDS أن يمنع هجومًا وحده؟")],
         T("Une **vulnérabilité**. Non : l'IDS alerte, c'est l'**IPS** qui bloque.", "A **vulnerability**. No: the IDS alerts, the **IPS** blocks.", "**ثغرة**. لا: IDS ينبّه، و**IPS** هو الذي يمنع.")),
]
