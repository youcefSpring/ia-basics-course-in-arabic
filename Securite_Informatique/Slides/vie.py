"""Scènes de la vie de tous les jours en Algérie : chaque mot technique commence par un exemple simple.
Utilisées par les diapos (vie("clé")) et par le cours PDF (\\histoire{vie-clé}, voir stories_course.py).
Langue A1 : phrases courtes, mots courants."""
from gen import T, LANGS
from stories import fiches, person, spy, say, think, phone, sheet, icon, img, tag, key, fa, usb, car, _txt

A, HT = ("bas", "avant"), ("bas", "haut")
AR_ = ("avant", "bas")  # l'autre côté
XL = "\\fontsize{30}{30}\\selectfont"


def P(x=-12, c="soleil", f="joie", a=A, hc=None):
    return lambda L: person(x, c, "barbe", f, arms=a, **({"hc": hc} if hc else {}))


def I(x, y, n, c="prune", s="\\Huge"):
    return lambda L: icon(x, y, n, c, s)


def S(f, e, a, x=-10.5, h=8, w=36, m=say):
    """Bulle ; x : la bouche."""
    return lambda L: m(0, 30.5, w, h, T(f, e, a), (x, 20.8), L)


def E(x, y, f, e, a, c="prune"):
    return lambda L: tag(x, y, T(f, e, a), L, c)


def G(*fs):
    return lambda L: "".join(f(L) for f in fs)


M = lambda x=9, y=11, c="prune": I(x, y, "faHome", c, XL)
spion = lambda x=-12: (lambda L: spy(x))
im = lambda x, y, n, h=8: (lambda L: img(x, y, n, h, 2 * h))
tel = lambda x, *f: (lambda L: phone(x, 11, "".join(g(L) for g in f), 12, 20))
mot = lambda x, y, s, c="prune": (lambda L: "".join(f"\\node[draw={c}, fill={c}!12, minimum size=5.4mm, inner sep=0pt, font=\\ttfamily\\bfseries\\small] at ({x + (-1 if L == 'ar' else 1) * 6 * (i - (len(s) - 1) / 2)},{y}) {{\\LTRv{{{ch}}}}};" for i, ch in enumerate(s)))

VIE = {
    "concepts": (T("la maison de Karim", "Karim's house", "بيت كريم"), "rue", T("Karim ferme à clé : c'est la **contre-mesure**. Le **risque** baisse.", "Karim locks the door: it is the **countermeasure**. The **risk** goes down.", "كريم يغلق بالمفتاح: هذا هو **الإجراء المضاد**. **الخطر** ينقص."), [
        (T("**Actif**\nl'argent de la maison", "**Asset**\nthe money at home", "**الأصل**\nمال البيت"), G(P(), M(8), I(8, 22, "faMoneyBillWave", "menthe", "\\Large"), S("Mon argent !", "My money!", "مالي!"))),
        (T("**Vulnérabilité**\nla porte est ouverte", "**Vulnerability**\nthe door is open", "**الثغرة**\nالباب مفتوح"), G(P(f="triste"), I(9, 11, "faDoorOpen", "soleil", XL), S("Zut, j'ai oublié !", "Oh no, I forgot!", "آه، نسيت!"))),
        (T("**Menace**\nun voleur passe", "**Threat**\na thief walks by", "**التهديد**\nسارق يمرّ"), G(spion(), M(9), S("La porte est\nouverte...", "The door\nis open...", "الباب\nمفتوح...", h=10, m=think)))]),
    "objectifs": (T("ton argent à la poste", "your money at the post office", "مالك في البريد"), ["bureau", "labo", "rue"], T("secret, exact, prêt : ce sont les trois premiers buts.", "secret, correct, ready: these are the first three goals.", "سري، صحيح، جاهز: هذه هي الأهداف الثلاثة الأولى."), [
        (T("**Confidentialité**\ntoi seul vois ton argent", "**Confidentiality**\nonly you see your money", "**السرية**\nأنت فقط ترى رصيدك"), G(P(a=A), tel(9, im(9, 14.5, "baridimob", 7), lambda L: fa(9, 7, "faLock")), S("Ne regarde pas !", "Do not look!", "لا تنظر!"))),
        (T("**Intégrité**\n1 000 reste 1 000", "**Integrity**\n1,000 stays 1,000", "**السلامة**\n1000 تبقى 1000"), G(P(c="menthe"), lambda L: sheet(9, 11, 11, 14, "prune"), E(9, 21.5, "1000 DA", "1000 DA", "1000 دج", "menthe"), S("Le compte est bon.", "The amount is right.", "الحساب صحيح."))),
        (T("**Disponibilité**\nça marche, même à l'Aïd", "**Availability**\nit works, even on Eid", "**التوفر**\nتعمل حتى يوم العيد"), G(P(c="rose"), im(8, 11, "dahabia", 9), I(8, 20.5, "faCheckCircle", "menthe", "\\Large"), S("Ça marche !", "It works!", "إنه يعمل!")))]),
    "malwares": (T("le jeu gratuit", "the free game", "اللعبة المجانية"), ["rue", "labo"], T("un virus passe d'un PC à un autre, comme la grippe entre deux amis.", "a virus goes from PC to PC, like the flu between two friends.", "الفيروس ينتقل من حاسوب إلى آخر، مثل الزكام بين صديقين."), [
        (T("**Malware**\nun programme méchant, caché dans un cadeau", "**Malware**\na bad program, hidden in a gift", "**برمجية خبيثة**\nبرنامج مؤذٍ، مخبأ في هدية"), G(P(-15), tel(3, I(3, 11, "faBug", "corail")), spion(18), S("Un jeu gratuit !", "A free game!", "لعبة مجانية!", -13.5, w=44))),
        (T("**Hôte**\nle fichier sain où le virus se cache", "**Host**\nthe good file where the virus hides", "**المضيف**\nالملف السليم الذي يختبئ فيه الفيروس"), G(P(-15, f="triste"), lambda L: usb(1, 8), P(17, "menthe", a=AR_), S("Prête-moi ta clé USB.", "Lend me your USB stick.", "أعرني مفتاح USB.", 15.5, w=44)))]),
    "qui": (T("qui entre dans l'immeuble ?", "who enters the building?", "من يدخل إلى العمارة؟"), "rue", T("l'attaque vient de dehors ou de dedans.", "the attack comes from outside or from inside.", "الهجوم يأتي من الخارج أو من الداخل."), [
        (T("**Dehors**\nun inconnu cherche à entrer", "**Outside**\na stranger tries to get in", "**من الخارج**\nغريب يحاول الدخول"), G(spion(-13), M(9), S("Je veux entrer.", "I want to get in.", "أريد الدخول.", -11.5, w=44))),
        (T("**Dedans : l'interne**\nil a déjà la clé", "**Inside: the insider**\nhe already has the key", "**من الداخل**\nلديه المفتاح من قبل"), G(P(-13, "gris", "neutre"), lambda L: key(3, 13), M(15), S("Moi, j'ai la clé.", "I have the key.", "أنا عندي المفتاح.", -11.5, w=44)))]),
    "etapes": (T("le voleur et l'immeuble", "the thief and the building", "السارق والعمارة"), "rue", T("la clé copiée, pour revenir, s'appelle la **porte dérobée**.", "the copied key, to come back, is called the **backdoor**.", "المفتاح المنسوخ، للعودة لاحقًا، اسمه **الباب الخلفي**."), [
        (T("**1. Il regarde**\nqui est en vacances ?", "**1. He watches**\nwho is on holiday?", "**1. يراقب**\nمن في عطلة؟"), G(spion(), M(9), S("Personne ici...", "Nobody here...", "لا أحد هنا...", m=think))),
        (T("**2. Il cherche**\nune fenêtre ouverte", "**2. He looks for**\nan open window", "**2. يبحث**\nعن نافذة مفتوحة"), G(spion(), I(9, 11, "faDoorOpen", "soleil", XL), S("Voilà !", "There!", "وجدتها!"))),
        (T("**3. Il entre**\net copie la clé", "**3. He gets in**\nand copies the key", "**3. يدخل**\nوينسخ المفتاح"), G(spion(), lambda L: key(8, 13), S("Je reviens demain.", "I will come back.", "سأعود غدًا.")))]),
    "classer": (T("le voisin curieux", "the curious neighbour", "الجار الفضولي"), "bureau", T("écouter ne fait pas de bruit ; casser se voit.", "listening is silent; breaking is easy to see.", "التنصت صامت؛ أما الكسر فيُرى."), [
        (T("**Attaque passive**\nil écoute, il ne touche à rien", "**Passive attack**\nhe listens, he touches nothing", "**هجوم سلبي**\nيستمع ولا يلمس شيئًا"), G(spion(-13), I(8, 11, "faDoorClosed", "prune", XL), S("J'écoute...", "I am listening...", "أستمع...", -11.5, w=44, m=think))),
        (T("**Attaque active**\nil casse, il change, il bloque", "**Active attack**\nhe breaks, changes, blocks", "**هجوم نشط**\nيكسر، يغيّر، يعطّل"), G(spion(-13), I(8, 11, "faDoorOpen", "corail", XL), I(19, 16, "faBolt", "corail", "\\Huge"), S("Je casse tout !", "I break it all!", "أكسر كل شيء!", -11.5, w=44)))]),
    "types": (T("au guichet de l'APC", "at the town hall desk", "أمام شباك البلدية"), "bureau", T("un serveur est comme un guichet : trop de monde, et il se bloque.", "a server is like a desk: too many people, and it stops.", "الخادم مثل الشباك: ازدحام كبير فيتوقف."), [
        (T("**Déni de service (DoS)**\ntrop de fausses demandes : ça bloque", "**Denial of service (DoS)**\ntoo many fake requests: it stops", "**حجب الخدمة (DoS)**\nطلبات مزيفة كثيرة: تتوقف الخدمة"), G(P(-23, "menthe", "triste", ("bas", "bas")), P(-11, "rose", "triste", ("bas", "bas")), P(1, "soleil", "triste", ("bas", "bas")), I(18, 12, "faServer", "corail", XL), S("On attend depuis 8h !", "Waiting since 8am!", "ننتظر منذ الثامنة!", 1, w=44))),
        (T("**Injection SQL**\nil écrit un ordre à la place du nom", "**SQL injection**\nhe writes an order, not a name", "**حقن SQL**\nيكتب أمرًا مكان الاسم"), G(spion(-13), lambda L: sheet(9, 11, 12, 14, "prune"), E(9, 21.5, "Nom : EFFACE TOUT", "Name: DELETE ALL", "الاسم: احذف الكل", "corail"), S("Je remplis la feuille...", "I fill in the form...", "أملأ الاستمارة...", -11.5, w=44)))]),
    "portes": (T("« Allô, c'est la poste »", "“Hello, post office here”", "«ألو، معك البريد»"), ["bureau", "rue"], T("la poste ne demande jamais ton code.", "the post office never asks for your code.", "البريد لا يطلب رمزك أبدًا."), [
        (T("**Ingénierie sociale**\nil ment pour avoir ton code", "**Social engineering**\nhe lies to get your code", "**الهندسة الاجتماعية**\nيكذب ليأخذ رمزك"), G(P(-15, f="neutre"), I(0, 13, "faPhone", "menthe"), spion(15), S("Donne-moi le code !", "Give me the code!", "أعطني الرمز!", 13.5, w=44))),
        (T("**APK**\nune appli hors du store, sans étiquette", "**APK**\nan app outside the store: like food with no label", "**APK**\nتطبيق خارج المتجر: مثل طعام بلا ملصق"), G(P(-15, "menthe", "neutre"), tel(4, im(4, 14, "android", 7), lambda L: _txt(4, 7, T("`.apk`", "`.apk`", "`.apk`"), L, "\\tiny")), I(18, 13, "faQuestion", "corail"), S("Qui a fait ça ?", "Who made this?", "من صنع هذا؟", -13.5, w=44, m=think)))]),
    "defense": (T("une maison bien fermée", "a well locked house", "بيت محمي جيدًا"), ["rue", "bureau", "rue"], T("plusieurs protections ensemble = **défense en profondeur**.", "several protections together = **defence in depth**.", "عدة حمايات معًا = **الحماية المتعددة الطبقات**."), [
        (T("**Une serrure**\nle mot de passe", "**A lock**\nthe password", "**قفل**\nكلمة السر"), G(P(), lambda L: fa(9, 12, "faLock"), S("Je ferme.", "I lock it.", "أغلق الباب."))),
        (T("**Une caméra**\nelle voit tout : l'IDS", "**A camera**\nit sees all: the IDS", "**كاميرا**\nترى كل شيء: IDS"), G(P(c="menthe"), I(9, 13, "faVideo", "prune", XL), S("Qui est là ?", "Who is there?", "من هناك؟"))),
        (T("**Un gardien**\nil bloque : le pare-feu", "**A guard**\nhe blocks: the firewall", "**حارس**\nيمنع: الجدار الناري"), G(P(c="gris", f="neutre", a=HT), spion(12), S("Ta carte ?", "Your card?", "أين بطاقتك؟")))]),
    "cryptologie": (T("la langue secrète", "the secret language", "اللغة السرية"), "classe", T("**cryptologie** = la science du secret.", "**cryptology** = the science of secrets.", "**علم التعمية** = علم الأسرار."), [
        (T("**Cryptographie**\ndeux amis cachent leur message", "**Cryptography**\ntwo friends hide their message", "**التشفير**\nصديقان يخفيان رسالتهما"), G(P(-14), P(14, "menthe", a=AR_), I(0, 12, "faLock", "prune"), S("VDODP !", "VDODP!", "`VDODP`!", -12.5, w=30))),
        (T("**Cryptanalyse**\nun curieux devine, sans la clé", "**Cryptanalysis**\na curious man guesses, with no key", "**تحليل الشفرة**\nفضولي يخمّن، بدون المفتاح"), G(spion(-13), I(9, 12, "faSearch", "corail", XL), S("V = S ? Peut-être...", "V = S? Maybe...", "هل V هي S؟ ربما...", -11.5, w=44, m=think)))]),
    "papier": (T("un petit papier en classe", "a small note in class", "ورقة صغيرة في القسم"), "classe", T("le papier illisible s'appelle le **cryptogramme**.", "the unreadable note is called the **ciphertext**.", "الورقة غير المفهومة اسمها **النص المشفّر**."), [
        (T("**Ali écrit en secret**\nA écrit, B lit, E espionne", "**Ali writes in secret**\nA writes, B reads, E spies", "**علي يكتب بسرية**\nA يكتب، B يقرأ، E يتجسس"), G(P(-13), lambda L: sheet(5, 11, 9, 12, "prune"), mot(8, 23, "VDODP"), S("Fais passer à Bilal.", "Pass it to Bilal.", "أوصلها إلى بلال.", -11.5, w=44, h=7))),
        (T("**Le voisin lit le papier**\nil ne comprend rien", "**The neighbour reads it**\nhe understands nothing", "**الجار يقرأ الورقة**\nلا يفهم شيئًا"), G(spion(-13), lambda L: sheet(5, 11, 9, 12, "prune"), I(17, 12, "faQuestion", "corail"), S("C'est quoi, ça ?", "What is this?", "ما هذا؟", -11.5, w=44, m=think)))]),
    "familles": (T("les élèves et les chaises", "the pupils and the chairs", "التلاميذ والكراسي"), "classe", T("remplacer, ou changer de place : il n'y a que deux idées.", "replace, or change places: there are only two ideas.", "استبدال أو تغيير المكان: فكرتان فقط."), [
        (T("**Substitution**\non remplace : un autre élève arrive", "**Substitution**\nwe replace: another pupil comes", "**الاستبدال**\nنبدّل: يأتي تلميذ آخر"), G(mot(0, 26, "SALAM"), I(0, 18.5, "faArrowDown", "gris", "\\Large"), mot(0, 11, "VDODP", "corail"))),
        (T("**Transposition**\nles mêmes élèves changent de chaise", "**Transposition**\nthe same pupils change chairs", "**التبديل**\nنفس التلاميذ يغيّرون الكراسي"), G(mot(0, 26, "SALAM"), I(0, 18.5, "faRandom", "gris", "\\Large"), mot(0, 11, "MALAS", "menthe")))]),
    "scytale": (T("la bande sur le bâton", "the strip on the stick", "الشريط على العصا"), "bureau", T("la clé, c'est la grosseur du bâton.", "the key is how thick the stick is.", "المفتاح هو سُمك العصا."), [
        (T("**On enroule une bande**\net on écrit dessus", "**We roll a strip**\nand write on it", "**نلفّ شريطًا**\nونكتب عليه"), G(P(-14), I(8, 13, "faScroll", "soleil", XL), S("RENDEZ-VOUS", "RENDEZ-VOUS", "`RENDEZVOUS`", -12.5, w=36))),
        (T("**On déroule**\nles lettres sont mélangées", "**We unroll it**\nthe letters are mixed", "**نفتح الشريط**\nالحروف مختلطة"), G(spion(-14), mot(8, 12, "RDVSI", "corail"), S("Je n'ai pas le bâton.", "I do not have the stick.", "ليست عندي العصا.", -12.5, w=44)))]),
    "symetrique": (T("la chambre de la cité U", "the student room", "غرفة الإقامة الجامعية"), "bureau", T("une seule clé pour deux : simple, mais il faut bien la donner.", "one key for two: simple, but you must hand it over safely.", "مفتاح واحد لاثنين: سهل، لكن يجب تسليمه بأمان."), [
        (T("**Clé secrète**\nla même clé ferme et ouvre", "**Secret key**\nthe same key locks and opens", "**المفتاح السري**\nنفس المفتاح يغلق ويفتح"), G(P(-14), lambda L: key(0, 13), P(14, "menthe", a=AR_), S("On a la même clé.", "We have the same key.", "عندنا نفس المفتاح.", -12.5, w=44))),
        (T("**Le problème**\nle voleur copie la clé : il ouvre aussi", "**The problem**\nthe thief copies the key: he opens too", "**المشكلة**\nالسارق ينسخ المفتاح: يفتح هو أيضًا"), G(spion(-14), lambda L: key(1, 13), I(15, 11, "faDoorOpen", "corail", XL), S("Moi aussi !", "Me too!", "وأنا أيضًا!", -12.5, w=44)))]),
    "asymetrique": (T("la boîte aux lettres", "the letter box", "صندوق البريد"), "rue", T("tout le monde peut mettre une lettre ; toi seul peux la lire.", "everyone can post a letter; only you can read it.", "الجميع يضع رسالة؛ أنت وحدك تقرؤها."), [
        (T("**Clé publique**\nla fente : tout le monde met une lettre", "**Public key**\nthe slot: everyone can post a letter", "**المفتاح العام**\nالفتحة: الجميع يضع رسالة"), G(P(-14), I(1, 14, "faEnvelope", "soleil"), I(15, 11, "faInbox", "prune", XL), S("Une lettre pour Bilal.", "A letter for Bilal.", "رسالة إلى بلال.", -12.5, w=44))),
        (T("**Clé privée**\nla petite clé : Bilal seul ouvre", "**Private key**\nthe small key: only Bilal opens", "**المفتاح الخاص**\nالمفتاح الصغير: بلال وحده يفتح"), G(P(-14, "menthe"), lambda L: key(1, 13), I(15, 11, "faEnvelopeOpen", "prune", XL), S("Je lis ma lettre.", "I read my letter.", "أقرأ رسالتي.", -12.5, w=44)))]),
    "besoin": (T("envoyer un gros colis", "sending a big parcel", "إرسال طرد كبير"), "rue", T("**HTTPS** (le cadenas du navigateur) fait les deux.", "**HTTPS** (the browser padlock) does both.", "**HTTPS** (قفل المتصفح) يستعمل الاثنين."), [
        (T("**D'abord RSA**\nil porte la petite clé, bien fermée", "**First RSA**\nit carries the small key, well locked", "**أولًا RSA**\nينقل المفتاح الصغير بأمان"), G(P(-14), lambda L: key(3, 13), lambda L: fa(15, 12, "faLock"), S("La clé d'abord.", "The key first.", "المفتاح أولًا.", -12.5, w=44))),
        (T("**Puis AES**\nil porte tout le reste, très vite", "**Then AES**\nit carries all the rest, very fast", "**ثم AES**\nينقل الباقي بسرعة كبيرة"), G(lambda L: car(0, False), E(0, 27, "tes messages, tes photos", "your messages, your photos", "رسائلك وصورك", "menthe")))]),
    "hachage": (T("le doigt au passeport", "the finger for the passport", "البصمة في جواز السفر"), "bureau", T("un fichier a aussi une **empreinte** : petite et unique.", "a file also has a **hash**: small and unique.", "للملف أيضًا **بصمة**: صغيرة وفريدة."), [
        (T("**Empreinte**\npetite, mais elle dit qui tu es", "**Fingerprint (hash)**\nsmall, but it says who you are", "**البصمة**\nصغيرة، لكنها تقول من أنت"), G(P(-14), I(8, 13, "faFingerprint", "prune", XL), S("Mon doigt, à la daïra.", "My finger, at the office.", "إصبعي، في الدائرة.", -12.5, w=44))),
        (T("**Collision**\ndeux personnes, la même empreinte : danger", "**Collision**\ntwo people, the same print: danger", "**التصادم**\nشخصان بنفس البصمة: خطر"), G(P(-15, f="neutre"), I(0, 13, "faFingerprint", "corail", XL), P(15, "rose", "neutre", AR_), S("C'est moi !", "It is me!", "هذا أنا!", -13.5, w=30)))]),
    "signature": (T("le cachet de l'APC", "the town hall stamp", "ختم البلدية"), "bureau", T("le cachet dit qui signe. Il protège aussi le papier.", "the stamp says who signs. It also protects the paper.", "الختم يقول من وقّع، ويحمي الورقة."), [
        (T("**Signer**\nl'agent met son cachet, avec **sa** clé privée", "**Sign**\nthe clerk stamps it, with **his** private key", "**التوقيع**\nالموظف يضع ختمه بمفتاحه **الخاص**"), G(P(-14, "gris"), lambda L: sheet(4, 11, 11, 14, "prune"), I(16, 13, "faStamp", "corail"), S("Voilà, c'est signé.", "Here, it is signed.", "تفضل، تم التوقيع.", -12.5, w=44))),
        (T("**Non-répudiation**\nil ne peut pas dire « ce n'est pas moi »", "**Non-repudiation**\nhe cannot say “it was not me”", "**عدم الإنكار**\nلا يستطيع أن يقول «لست أنا»"), G(P(-15, f="neutre"), lambda L: sheet(0, 11, 9, 12, "prune"), P(15, "gris", "triste", AR_), S("C'est votre cachet !", "It is your stamp!", "هذا ختمك!", -13.5, w=44)))]),
    "certificat": (T("la carte d'identité", "the identity card", "بطاقة التعريف"), "bureau", T("un site aussi a une carte d'identité : c'est le **certificat**.", "a website has an identity card too: the **certificate**.", "للموقع أيضًا بطاقة تعريف: إنها **الشهادة**."), [
        (T("**Certificat**\nune carte donnée par l'État : on la croit", "**Certificate**\na card given by the State: we trust it", "**الشهادة**\nبطاقة من الدولة: نثق بها"), G(P(-14), I(8, 13, "faIdCard", "menthe", XL), S("Voici ma carte.", "Here is my card.", "هذه بطاقتي.", -12.5, w=44))),
        (T("**Autosigné**\nune carte faite à la maison : qui la croit ?", "**Self-signed**\na home-made card: who trusts it?", "**موقّعة ذاتيًّا**\nبطاقة صُنعت في البيت: من يصدقها؟"), G(spion(-14), I(8, 13, "faIdCard", "corail", XL), I(21, 16, "faQuestion", "corail"), S("Je l'ai faite moi-même.", "I made it myself.", "صنعتها بنفسي.", -12.5, w=44)))]),
    "pki": (T("qui donne la carte ?", "who gives the card?", "من يعطي البطاقة؟"), "bureau", T("la daïra, les agents, les règles : ensemble, c'est la **PKI**.", "the office, the clerks, the rules: together, it is the **PKI**.", "الدائرة والموظفون والقواعد: معًا هي **PKI**."), [
        (T("**Autorité (AC)**\ncomme la daïra : elle vérifie, puis elle signe", "**Authority (CA)**\nlike the office: it checks, then it signs", "**سلطة التصديق (CA)**\nمثل الدائرة: تتحقق ثم توقّع"), G(P(-14), I(1, 12, "faIdCard", "menthe"), P(15, "gris", a=AR_), S("Je vérifie, je signe.", "I check, I sign.", "أتحقق ثم أوقّع.", 13.5, w=44))),
        (T("**Révocation**\ncarte perdue ? on l'annule", "**Revocation**\nlost card? it is cancelled", "**الإلغاء**\nضاعت البطاقة؟ نلغيها"), G(P(-14, f="triste"), I(8, 13, "faIdCard", "gris", XL), I(19, 18, "faTimesCircle", "corail"), S("J'ai perdu ma carte !", "I lost my card!", "أضعت بطاقتي!", -12.5, w=44)))]),
}


def vie(k):
    titre, decor, note, cases = VIE[k]
    pre = T("Dans la vie : ", "In daily life: ", "في الحياة اليومية: ")
    return fiches({L: pre[L] + titre[L] for L in LANGS}, cases, note=note, decor=decor)
