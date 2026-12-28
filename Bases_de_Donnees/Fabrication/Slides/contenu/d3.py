TITLE = "⟦SQL : installer, créer, remplir¦SQL: install, create, fill¦SQL: التثبيت والإنشاء والملء⟧"
BADGE = "⟦Chapitre 2, partie 2¦Chapter 2, part 2¦الفصل 2، الجزء 2⟧"
SUB = "Windows, macOS, Linux"
GOALS = [T("⟦installer MySQL sur ton système ;¦install MySQL on your system;¦أن تثبّت MySQL على نظامك؛⟧"),
         T("⟦créer, changer et détruire une table ;¦create, change and destroy a table;¦أن تنشئ جدولًا وتغيّره وتحذفه؛⟧"),
         T("⟦ajouter, corriger et effacer des lignes.¦add, correct and delete rows.¦أن تضيف أسطرًا وتصحّحها وتمسحها.⟧")]
SLIDES = [
    BD("⟦Du papier à l'ordinateur¦From paper to the computer¦من الورق إلى الحاسوب⟧",
       "⟦Mon schéma est beau, mais **sur papier**.¦My schema is nice, but **on paper**.¦مخطّطي جميل لكنّه **على الورق**.⟧",
       G(P(-22, "soleil", "triste"), lambda L: sheet(16, 5), R("⟦Et maintenant ?¦And now?¦والآن؟⟧", -20, 36)),
       "⟦**SQL** : la langue de la base de données.¦**SQL**: the language of the database.¦**SQL**: لغة قاعدة البيانات.⟧",
       G(P(-22, "soleil"), TERM(16, "CREATE TABLE", "client (...)"), S("⟦La base m'obéit !¦The database obeys me!¦القاعدة تطيعني!⟧", -20, 42)),
       "⟦SQL dit **ce qu'on veut**, pas comment le faire.¦SQL says **what we want**, not how to do it.¦لغة SQL تقول **ماذا نريد** لا كيف نفعله.⟧"),
    MAP("⟦Trois familles de commandes¦Three families of commands¦ثلاث عائلات من الأوامر⟧", "SQL",
        ("⟦Définir (LDD)¦Define (DDL)¦التعريف (DDL)⟧", "`CREATE` `ALTER` `DROP`\n⟦la forme de la table¦the shape of the table¦شكل الجدول⟧", "prune"),
        ("⟦Manipuler (LMD)¦Manipulate (DML)¦المعالجة (DML)⟧", "`INSERT` `UPDATE` `DELETE`\n⟦les lignes¦the rows¦الأسطر⟧", "rose"),
        ("⟦Interroger¦Query¦الاستعلام⟧", "`SELECT`\n⟦les questions (chapitre 3)¦the questions (chapter 3)¦الأسئلة (الفصل 3)⟧", "menthe"),
        layout="tree", note="⟦relation = table, attribut = colonne (column), tuple = ligne (row).¦relation = table, attribute = column, tuple = row.¦العلاقة = جدول، الخاصّية = عمود، و tuple = سطر.⟧"),
    PART(1, "⟦Installer MySQL¦Install MySQL¦تثبيت MySQL⟧", "⟦Choisis ton système, puis tout est pareil¦Choose your system, then everything is the same¦اختر نظامك، ثم كلّ شيء متشابه⟧"),
    STEPS("⟦Quatre étapes, partout¦Four steps, everywhere¦أربع خطوات في كلّ مكان⟧",
          ("prune", "⟦Installer¦Install¦التثبيت⟧", "⟦le serveur MySQL¦the MySQL server¦خادم MySQL⟧"),
          ("rose", "⟦Ouvrir¦Open¦الفتح⟧", "⟦le client `mysql`¦the client `mysql`¦برنامج `mysql`⟧"),
          ("menthe", "⟦Charger¦Load¦التحميل⟧", "⟦le fichier de la boutique¦the file of the shop¦ملفّ المتجر⟧"),
          ("soleil", "⟦Tester¦Test¦الاختبار⟧", "⟦une première question¦a first question¦سؤال أوّل⟧"),
          note="⟦on prend la version 8.4 LTS (longue durée).¦we take version 8.4 LTS (long-term support).¦نأخذ النسخة 8.4 LTS (دعم طويل المدّة).⟧"),
    STEPS("[[windows]] Windows 10 / 11",
          ("prune", "⟦Télécharger¦Download¦التنزيل⟧", "dev.mysql.com\n⟦version 8.4,\nfichier .msi¦version 8.4,\n.msi file¦النسخة 8.4\nملفّ msi⟧"),
          ("rose", "⟦Installer¦Install¦التثبيت⟧", "⟦double-clic, puis accepter¦double-click, then accept¦نقرتان ثم موافقة⟧"),
          ("soleil", "⟦Réglages¦Settings¦الإعدادات⟧", "⟦la fenêtre MySQL Configurator : garder les choix¦the MySQL Configurator window: keep the choices¦نافذة MySQL Configurator: نحتفظ بالاختيارات⟧"),
          ("menthe", "⟦Mot de passe¦Password¦كلمة السرّ⟧", "⟦celui de root : note-le¦the one of root: write it down¦كلمة سرّ root: اكتبها عندك⟧"),
          ("prune", "Execute\nFinish", "⟦le serveur démarre¦the server starts¦الخادم يبدأ العمل⟧"),
          note="⟦s'il manque Visual C++ 2019 : l'installer depuis le site de Microsoft.¦if Visual C++ 2019 is missing: install it from the Microsoft website.¦إذا نقص Visual C++ 2019: ثبّته من موقع Microsoft.⟧"),
    SH("⟦Windows : ouvrir le client¦Windows: open the client¦Windows: فتح البرنامج⟧",
       "# ⟦-u : utilisateur ; -p : demander le mot de passe¦-u: user; -p: ask for the password⟧",
       '& "C:\\Program Files\\MySQL\\MySQL Server 8.4\\bin\\mysql.exe" -u root -p', badge="PowerShell",
       ligne="⟦Menu Démarrer, tape PowerShell, puis colle cette ligne.¦Start menu, type PowerShell, then paste this line.¦قائمة ابدأ، اكتب PowerShell ثم الصق هذا السطر.⟧"),
    STEPS("⟦macOS : l'installeur¦macOS: the installer¦macOS: برنامج التثبيت⟧",
          ("prune", "⟦Télécharger¦Download¦التنزيل⟧", "⟦le .dmg : ARM (M1 et plus) ou x86 (Intel)¦the .dmg: ARM (M1 or newer) or x86 (Intel)¦ملفّ dmg: نوع ARM لأجهزة M1 أو أحدث، أو x86 لأجهزة Intel⟧"),
          ("rose", "⟦Installer¦Install¦التثبيت⟧", "⟦ouvrir le .pkg, continuer¦open the .pkg, continue¦افتح ملفّ pkg ثم تابع⟧"),
          ("soleil", "⟦Mot de passe¦Password¦كلمة السرّ⟧", "⟦celui de root : note-le¦the one of root: write it down¦كلمة سرّ root: اكتبها عندك⟧"),
          ("menthe", "Terminal", "⟦Cmd + Espace, tape Terminal¦Cmd + Space, type Terminal¦اضغط Cmd + Space واكتب Terminal⟧"),
          note="⟦laisse cochée la case qui démarre MySQL.¦keep the box that starts MySQL ticked.¦اترك الخانة التي تشغّل MySQL محدّدة.⟧"),
    SH("⟦macOS : ouvrir le client¦macOS: open the client¦macOS: فتح البرنامج⟧",
       "# ⟦après le .dmg¦after the .dmg⟧", "/usr/local/mysql/bin/mysql -u root -p", "",
       "# ⟦ou bien avec Homebrew : installer, démarrer, ouvrir¦or with Homebrew: install, start, open⟧",
       "brew install mysql@8.4", "brew services start mysql@8.4", "$(brew --prefix)/opt/mysql@8.4/bin/mysql -u root",
       ligne="⟦Avec Homebrew, root n'a pas de mot de passe au début.¦With Homebrew, root has no password at first.¦مع Homebrew لا توجد كلمة سرّ لـ root في البداية.⟧"),
    SH("⟦Linux (Ubuntu, Mint) : tout au terminal¦Linux (Ubuntu, Mint): all in the terminal¦Linux (Ubuntu, Mint): كلّ شيء في الطرفية⟧",
       "sudo apt update                # ⟦rafraîchit la liste¦refreshes the list⟧",
       "sudo apt install mysql-server  # ⟦serveur et client¦server and client⟧",
       "sudo systemctl status mysql    # ⟦doit dire : active¦must say: active⟧",
       "sudo mysql                     # ⟦ouvre le client¦opens the client⟧",
       ligne="⟦Ctrl + Alt + T ouvre le terminal. Tape une ligne à la fois.¦Ctrl + Alt + T opens the terminal. Type one line at a time.¦الأزرار Ctrl + Alt + T تفتح الطرفية. اكتب سطرًا بعد سطر.⟧"),
    TAB("⟦Charger la boutique¦Loading the shop¦تحميل المتجر⟧", ["⟦Système¦System¦النظام⟧", "⟦À taper après¦To type after¦نكتب بعد⟧ `mysql>`"],
        ["Windows", "`source C:/Users/Amine/Downloads/boutique.sql`"], ["macOS", "`source /Users/amine/Downloads/boutique.sql`"], ["Linux", "`source /home/amine/⟦Téléchargements¦Downloads⟧/boutique.sql`"],
        widths=[.18, .78], ligne="⟦Mets le vrai chemin de ton fichier. Sous Windows aussi, on écrit des /¦Put the real path of your file. On Windows too, we write /¦ضع المسار الحقيقي لملفّك. في Windows نستعمل العلامة /⟧"),
    REQ("⟦La première question¦The first question¦السؤال الأوّل⟧", "SELECT nom, ville   -- ⟦quelles colonnes ?¦which columns?⟧\nFROM client;        -- ⟦dans quelle table ?¦in which table?⟧",
        ret="⟦cinq lignes : tout est prêt. Une commande finit par un point-virgule.¦five rows: all is ready. A command ends with a semicolon.¦خمسة أسطر: كلّ شيء جاهز. الأمر ينتهي بفاصلة منقوطة.⟧"),
    TAB("⟦Si ça ne marche pas¦If it does not work¦إذا لم ينجح الأمر⟧", ["⟦Je vois¦I see¦أرى⟧", "⟦Je fais¦I do¦أفعل⟧"],
        ["`->`", "⟦le ; manque : je le tape, puis Entrée¦the ; is missing: I type it, then Enter¦الفاصلة المنقوطة ناقصة: أكتبها ثم Enter⟧"],
        ["`Access denied`", "⟦mauvais mot de passe ; sous Linux : `sudo mysql`¦wrong password; on Linux: `sudo mysql`¦كلمة سرّ خاطئة؛ في Linux: `sudo mysql`⟧"],
        ["`Can't connect`", "⟦le serveur dort : je le démarre¦the server is asleep: I start it¦الخادم متوقّف: أشغّله⟧"],
        ["`Failed to open file`", "⟦le chemin du fichier est faux¦the path of the file is wrong¦مسار الملفّ خاطئ⟧"], widths=[.36, .6]),

    PART(2, "⟦La forme : CREATE, ALTER, DROP¦The shape: CREATE, ALTER, DROP¦الشكل: CREATE وALTER وDROP⟧", "⟦Créer, changer, détruire une table¦Create, change, destroy a table¦إنشاء جدول وتغييره وحذفه⟧"),
    PONT("⟦Du `struct` à la table¦From `struct` to table¦من `struct` إلى الجدول⟧" .replace("`", ""), ["struct fournisseur {", "  int  num;", "  char nom[41];", "};"] if LANG == "fr" else ["struct supplier {", "  int  id;", "  char name[41];", "};"],
         [r"\text{\LTRv{\ttfamily CREATE TABLE}}", r"\text{\LTRv{\ttfamily ⟦nom¦name¦name⟧ VARCHAR(40)}}"],
         "⟦en C : type puis nom ; en SQL : nom puis type, puis les règles.¦in C: type then name; in SQL: name then type, then the rules.¦في C: النوع ثم الاسم؛ وفي SQL: الاسم ثم النوع ثم القواعد.⟧", droite="⟦En SQL¦In SQL¦بلغة SQL⟧"),
    TAB("⟦Les types¦The types¦الأنواع⟧", ["⟦Type¦Type¦النوع⟧", "⟦Pour¦For¦من أجل⟧", "⟦En C¦In C¦في C⟧"],
        ["`INT`", "⟦un entier : 4500¦an integer: 4500¦عدد صحيح: 4500⟧", "`int`"], ["`DECIMAL(8,2)`", "⟦un nombre exact, 2 chiffres après la virgule¦an exact number, 2 digits after the point¦عدد دقيق برقمين بعد الفاصلة⟧", "⟦rien (`float` arrondit)¦nothing (`float` rounds)¦لا مقابل (`float` يقرّب)⟧"],
        ["`VARCHAR(30)`", "⟦un texte de 30 lettres au plus¦a text of at most 30 letters¦نصّ من 30 حرفًا على الأكثر⟧", "`char[31]`"], ["`DATE`", "`'2027-01-05'`", "⟦un `struct` à faire¦a `struct` to write¦نكتب `struct`⟧"]),
    REQ("⟦Créer une table¦Creating a table¦إنشاء جدول⟧", '''CREATE TABLE fournisseur (
  num_fournisseur INT PRIMARY KEY,
  nom VARCHAR(40) NOT NULL,
  email VARCHAR(60) UNIQUE,
  delai INT DEFAULT 3 CHECK (delai > 0)
);''', (2, "⟦La **clé primaire** : unique, jamais vide.¦The **primary key**: unique, never empty.¦**المفتاح الأساسي**: وحيد وليس فارغًا أبدًا.⟧"), (3, "⟦`NOT NULL` : le nom est **obligatoire**.¦`NOT NULL`: the name is **required**.¦`NOT NULL`: الاسم **إجباري**.⟧"),
        (4, "⟦`UNIQUE` : deux fournisseurs n'ont pas le même e-mail.¦`UNIQUE`: two suppliers cannot have the same e-mail.¦`UNIQUE`: لا يوجد مورّدان بنفس البريد.⟧"), (5, "⟦`DEFAULT` : 3 jours si on ne dit rien. `CHECK` : toujours positif.¦`DEFAULT`: 3 days if we say nothing. `CHECK`: always positive.¦`DEFAULT`: ثلاثة أيّام إذا لم نقل شيئًا. `CHECK`: دائمًا موجب.⟧")),
    REQ("⟦Voir la forme : DESCRIBE¦See the shape: DESCRIBE¦رؤية الشكل: DESCRIBE⟧", "DESCRIBE fournisseur;   -- ⟦colonnes, types, règles¦columns, types, rules⟧", avec=True, ret="`PRI` ⟦: clé primaire ;¦: primary key;¦: مفتاح أساسي؛⟧ `UNI` ⟦: unique.¦: unique.¦: وحيد.⟧"),
    REQ("⟦La clé étrangère¦The foreign key¦المفتاح الخارجي⟧", '''CREATE TABLE livre (
  num_fournisseur INT,
  num_produit INT,
  PRIMARY KEY (num_fournisseur, num_produit),
  FOREIGN KEY (num_fournisseur)
    REFERENCES fournisseur(num_fournisseur),
  FOREIGN KEY (num_produit)
    REFERENCES produit(num_produit)
);''', (4, "⟦Clé **composée** : le couple fournisseur et produit est unique.¦**Composite** key: the pair supplier and product is unique.¦مفتاح **مركّب**: الزوج مورّد ومنتج وحيد.⟧"),
        (5, "⟦`FOREIGN KEY` : cette colonne montre une autre table.¦`FOREIGN KEY`: this column points to another table.¦`FOREIGN KEY`: هذا العمود يشير إلى جدول آخر.⟧"), (6, "⟦`REFERENCES` : quelle table, quelle colonne. Elle doit déjà exister.¦`REFERENCES`: which table, which column. It must already exist.¦`REFERENCES`: أيّ جدول وأيّ عمود. يجب أن يكون موجودًا.⟧"), avec=True),
    STEPS("⟦L'ordre compte¦The order matters¦الترتيب مهمّ⟧", ("prune", "`client`", "⟦montrée : d'abord¦pointed to: first¦يُشار إليه: أوّلًا⟧"), ("rose", "`commande`", "⟦montre le client¦points to the customer¦يشير إلى الزبون⟧"), ("menthe", "`ligne`", "⟦montre la commande et le produit¦points to the order and the product¦يشير إلى الطلبية والمنتج⟧"),
          note="⟦pour créer : les tables montrées d'abord ; pour détruire : l'inverse.¦to create: pointed tables first; to destroy: the opposite.¦للإنشاء: الجداول المشار إليها أوّلًا؛ وللحذف العكس.⟧"),
    REQ("⟦Changer la forme : ALTER¦Changing the shape: ALTER¦تغيير الشكل: ALTER⟧", '''-- ⟦ajoute une colonne (NULL partout)¦adds a column (NULL everywhere)⟧
ALTER TABLE client ADD COLUMN email VARCHAR(60);
-- ⟦change son nom¦changes its name⟧
ALTER TABLE client RENAME COLUMN email TO adresse;
-- ⟦enlève la colonne et ses données¦removes the column and its data⟧
ALTER TABLE client DROP COLUMN adresse;''', ret="⟦`ADD`, `MODIFY`, `RENAME`, `DROP` : quatre verbes pour une colonne.¦`ADD`, `MODIFY`, `RENAME`, `DROP`: four verbs for a column.¦`ADD` و`MODIFY` و`RENAME` و`DROP`: أربعة أفعال للعمود.⟧"),
    REQ("⟦Détruire : DROP... refusé !¦Destroying: DROP... refused!¦الحذف: DROP... مرفوض!⟧", "DROP TABLE client;   -- ⟦des commandes montrent cette table¦orders point to this table⟧", erreur=True, ret="⟦la contrainte référentielle protège : personne ne doit montrer la table.¦the referential constraint protects: nobody may point to the table.¦القيد المرجعي يحمي: يجب ألّا يشير أحد إلى الجدول.⟧"),
    TOI(1, "⟦Écris la colonne `prix` : un entier, obligatoire, plus grand que 0.¦Write the column `prix`: an integer, required, greater than 0.¦اكتب العمود `prix`: عدد صحيح، إجباري، أكبر من 0.⟧", "`prix INT NOT NULL CHECK (prix > 0)`"),

    PART(3, "⟦Les lignes : INSERT, UPDATE, DELETE¦The rows: INSERT, UPDATE, DELETE¦الأسطر: INSERT وUPDATE وDELETE⟧", "⟦Ajouter, corriger, effacer¦Add, correct, delete¦الإضافة والتصحيح والمسح⟧"),
    REQ("⟦Ajouter : INSERT¦Adding: INSERT¦الإضافة: INSERT⟧", '''INSERT INTO client (num_client, nom, ville)
VALUES (6, 'Sami', 'Béjaïa');
INSERT INTO client (num_client, nom)
VALUES (7, 'Nabil'), (8, 'Walid');''', (1, "⟦La table, puis les colonnes que je donne.¦The table, then the columns I give.¦الجدول ثم الأعمدة التي أعطيها.⟧"), (2, "⟦Les valeurs, dans le même ordre. Un texte est entre ' '.¦The values, in the same order. A text is between ' '.¦القيم بنفس الترتيب. النصّ بين علامتي ' '.⟧"), (4, "⟦Deux lignes d'un coup. La ville n'est pas donnée : elle vaut `NULL`.¦Two rows at once. The city is not given: it is `NULL`.¦سطران معًا. المدينة غير معطاة: قيمتها `NULL`.⟧")),
    REQ("⟦Entité : numéro déjà pris¦Entity: number already used¦الكيان: رقم مستعمل⟧", "INSERT INTO client\nVALUES (1, 'Rachid', 'Oran');   -- ⟦1 existe déjà¦1 already exists⟧", erreur=True, ret="⟦contrainte d'**entité** : la clé primaire est unique.¦**entity** constraint: the primary key is unique.¦قيد **الكيان**: المفتاح الأساسي وحيد.⟧"),
    REQ("⟦Référentielle : client inconnu¦Referential: unknown customer¦المرجعية: زبون مجهول⟧", "INSERT INTO commande\nVALUES (106, '2027-01-15', 99);   -- ⟦99 n'existe pas¦99 does not exist⟧", erreur=True, ret="⟦contrainte **référentielle** : pas de commande sans vrai client.¦**referential** constraint: no order without a real customer.¦القيد **المرجعي**: لا طلبية دون زبون حقيقي.⟧"),
    REQ("⟦Domaine : prix impossible¦Domain: impossible price¦المجال: سعر مستحيل⟧", "INSERT INTO produit\nVALUES (16, 'Tapis', 'Informatique', -50, 5);  -- ⟦prix négatif¦negative price⟧", erreur=True, ret="⟦contrainte de **domaine** : le `CHECK` refuse. Un fichier acceptait !¦**domain** constraint: the `CHECK` refuses. A file accepted it!¦قيد **المجال**: `CHECK` يرفض. الملفّ كان يقبل!⟧"),
    REQ("⟦Corriger : UPDATE¦Correcting: UPDATE¦التصحيح: UPDATE⟧", '''UPDATE client
SET ville = 'Oran'
WHERE num_client = 1;''', (1, "⟦Dans quelle table ?¦In which table?¦في أيّ جدول؟⟧"), (2, "⟦Quelle nouvelle valeur ?¦Which new value?¦ما القيمة الجديدة؟⟧"), (3, "⟦Pour quelles lignes ? Seulement Amine.¦For which rows? Only Amine.¦لأيّ أسطر؟ أمين فقط.⟧"), ret="⟦Une seule case a changé. Avec le fichier, il fallait changer 3 lignes.¦Only one box changed. With the file, we had to change 3 rows.¦تغيّرت خانة واحدة. مع الملفّ كان يجب تغيير 3 أسطر.⟧"),
    TABS("⟦Un calcul dans UPDATE¦A computation in UPDATE¦حساب داخل UPDATE⟧",
         ("| SELECT num_produit, libelle, prix FROM produit WHERE num_produit<14 |", "`UPDATE produit SET prix = prix - 300 WHERE categorie = 'Audio';`"),
         ("| SELECT num_produit, libelle, prix FROM produit WHERE num_produit<14 | l=1,2\n= ⇒\n| SELECT num_produit, libelle, IF(categorie='Audio',prix-300,prix) AS prix FROM produit WHERE num_produit<14 | l=1,2", "⟦L'ancien prix moins 300, seulement pour l'audio : 4500 − 300 = 4200.¦The old price minus 300, only for audio: 4500 − 300 = 4200.¦السعر القديم ناقص 300، للصوت فقط: 4500 − 300 = 4200.⟧")),
    REQ("⟦Effacer : DELETE¦Deleting: DELETE¦المسح: DELETE⟧", '''DELETE FROM produit
WHERE num_produit = 15;''', (1, "⟦J'efface des lignes, pas la table.¦I delete rows, not the table.¦أمسح أسطرًا لا الجدول.⟧"), (2, "⟦Quelles lignes ? La batterie, jamais commandée.¦Which rows? The powerbank, never ordered.¦أيّ أسطر؟ البطّارية التي لم تُطلب أبدًا.⟧"), ret="⟦C'est permis : aucune ligne de commande ne montre le produit 15.¦It is allowed: no order line points to product 15.¦مسموح: لا يوجد سطر طلبية يشير إلى المنتج 15.⟧"),
    BD("⟦L'erreur la plus chère¦The most expensive mistake¦أغلى خطأ⟧",
       "⟦J'ai oublié le **`WHERE`**.¦I forgot the **`WHERE`**.¦نسيت **`WHERE`**.⟧".replace("**", ""),
       G(P(-22, "rose", "triste"), TERM(16, "DELETE FROM", "client;"), R("⟦Tout est effacé !¦Everything is gone!¦مُسح كلّ شيء!⟧", -20, 38)),
       "⟦J'écris d'abord un **SELECT**.¦First I write a **SELECT**.¦أكتب **SELECT** أوّلًا.⟧",
       G(P(-22, "rose"), TERM(16, "SELECT * ...", "WHERE num_client=8"), S("⟦Je regarde, puis j'efface.¦I look, then I delete.¦أنظر ثم أمسح.⟧", -20, 42)),
       "⟦sans `WHERE`, `UPDATE` et `DELETE` touchent toutes les lignes.¦without `WHERE`, `UPDATE` and `DELETE` touch all the rows.¦دون `WHERE` يمسّ `UPDATE` و`DELETE` كلّ الأسطر.⟧"),
    TAB("⟦DROP ou DELETE ?¦DROP or DELETE?¦DROP أم DELETE؟⟧", ["", "`DROP TABLE`", "`DELETE FROM`"], ["⟦Efface¦Removes¦يمسح⟧", "⟦la table entière¦the whole table¦الجدول كلّه⟧", "⟦des lignes¦rows¦أسطرًا⟧"],
        ["⟦Après¦After¦بعد ذلك⟧", "⟦la table n'existe plus¦the table no longer exists¦الجدول غير موجود⟧", "⟦la table reste, même vide¦the table stays, even empty¦الجدول يبقى حتّى لو كان فارغًا⟧"],
        ["⟦Condition¦Condition¦الشرط⟧", "⟦aucune¦none¦لا يوجد⟧", "`WHERE`"]),
    TOI(2, "⟦Omar (client 5) habite maintenant à Oran. Écris la commande.¦Omar (customer 5) now lives in Oran. Write the command.¦عمر (الزبون 5) يسكن الآن في وهران. اكتب الأمر.⟧", "`UPDATE client SET ville = 'Oran' WHERE num_client = 5;`"),
]
