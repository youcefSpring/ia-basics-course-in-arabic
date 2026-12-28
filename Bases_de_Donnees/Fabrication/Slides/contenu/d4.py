TITLE = "⟦Algèbre et SQL : une table¦Algebra and SQL: one table¦الجبر وSQL: جدول واحد⟧"
BADGE = "⟦Chapitre 3, partie 1¦Chapter 3, part 1¦الفصل 3، الجزء 1⟧"
SUB = "⟦Choisir, trier, compter¦Choose, sort, count¦الاختيار والترتيب والعدّ⟧"
GOALS = [T("⟦choisir des lignes (σ) et des colonnes (π) ;¦choose rows (σ) and columns (π);¦أن تختار أسطرًا وأعمدة؛⟧".replace("(σ)", "§σ§").replace("(π)", "§π§")),
         T("⟦traduire en SELECT, FROM, WHERE, ORDER BY ;¦translate into SELECT, FROM, WHERE, ORDER BY;¦أن تترجم إلى `SELECT` و`FROM` و`WHERE` و`ORDER BY`؛⟧"),
         T("⟦faire des statistiques avec GROUP BY et HAVING.¦make statistics with GROUP BY and HAVING.¦أن تنجز إحصائيات بـ `GROUP BY` و`HAVING`.⟧")]
Pr = "produit | SELECT num_produit, libelle, prix FROM produit | pk=num_produit "
SLIDES = [
    BD("⟦Mille commandes à lire¦A thousand orders to read¦ألف طلبية للقراءة⟧",
       "⟦Je cherche **à la main**.¦I search **by hand**.¦أبحث **يدويًّا**.⟧",
       G(P(-22, "rose", "triste"), TERM(16, "101, 102, 103", "104, 105 ..."), R("⟦Quel produit est cher ?¦Which product is expensive?¦أيّ منتج غالٍ؟⟧", -20, 44)),
       "⟦Je **pose la question** en SQL.¦I **ask the question** in SQL.¦**أطرح السؤال** بلغة SQL.⟧",
       G(P(-22, "rose"), TERM(16, "SELECT nom", "FROM client ..."), S("⟦Réponse immédiate !¦An instant answer!¦الجواب فورًا!⟧", -20, 40)),
       "⟦l'**algèbre** dit comment calculer ; **SQL** dit ce que je veux.¦**algebra** says how to compute; **SQL** says what I want.¦**الجبر** يقول كيف نحسب؛ و**SQL** تقول ماذا نريد.⟧"),
    PONT("⟦Calculer avec des tables¦Computing with tables¦الحساب بالجداول⟧", ["2 + 3 = 5", "(2 + 3) x 4 = 20"], ["§σ[prix > 3000](produit)§", "§π[libelle](σ[prix > 3000](produit))§"],
         "⟦un nombre donne un nombre ; une table donne une table, qu'on réutilise.¦a number gives a number; a table gives a table, which we use again.¦العدد يعطي عددًا؛ والجدول يعطي جدولًا نستعمله من جديد.⟧", droite="⟦Avec des tables¦With tables¦بالجداول⟧"),
    MAP("⟦Les opérations¦The operations¦العمليات⟧", "⟦Algèbre relationnelle¦Relational algebra¦الجبر العلائقي⟧",
        ("⟦Une table¦One table¦جدول واحد⟧", "§σ§ ⟦sélection : des lignes¦selection: rows¦انتقاء: أسطر⟧\n§π§ ⟦projection : des colonnes¦projection: columns¦إسقاط: أعمدة⟧", "prune"),
        ("⟦Même forme¦Same shape¦نفس الشكل⟧", "§∪§ ⟦union¦union¦اتّحاد⟧\n§∩§ ⟦intersection¦intersection¦تقاطع⟧\n§−§ ⟦différence¦difference¦فرق⟧", "rose"),
        ("⟦Deux tables¦Two tables¦جدولان⟧", "§×§ ⟦produit¦product¦جداء⟧\n§⋈§ ⟦jointure¦join¦ربط⟧\n§÷§ ⟦division¦division¦قسمة⟧", "menthe"), layout="tree",
        note="⟦aujourd'hui : la colonne de gauche, puis les statistiques.¦today: the left column, then statistics.¦اليوم: العمود الأوّل ثم الإحصائيات.⟧"),
    PART(1, "⟦La sélection¦Selection¦الانتقاء⟧", "⟦Garder des lignes¦Keep rows¦الاحتفاظ بأسطر⟧"),
    CCODE("⟦Une boucle et un if¦A loop and an if¦حلقة وشرط⟧", '''for (int i = 0; i < n; i++)          // ⟦chaque produit¦each product⟧
    if (produits[i].prix > 3000)     // ⟦la condition¦the condition⟧
        affiche(produits[i]);        // ⟦je garde la ligne¦I keep the row⟧''',
          "⟦Tu sais déjà filtrer un tableau en C.¦You already know how to filter an array in C.¦تعرف من قبل كيف ترشّح مصفوفة في لغة C.⟧"),
    DEF("⟦La sélection¦Selection¦الانتقاء⟧", "⟦On garde les lignes où la condition est vraie.¦We keep the rows where the condition is true.¦نحتفظ بالأسطر التي يكون فيها الشرط صحيحًا.⟧", ["§σ[condition](R)§".replace("condition", "⟦condition¦condition¦condition⟧")],
        "⟦Les colonnes ne changent pas. Le signe se lit « sigma ».¦The columns do not change. The sign is read \"sigma\".¦الأعمدة لا تتغيّر. العلامة تُقرأ «سيغما».⟧"),
    TABS("⟦Ligne par ligne¦Row by row¦سطرًا بسطر⟧",
         (Pr, "⟦Question : quels produits coûtent plus de 3000 DA ?¦Question: which products cost more than 3000 DA?¦السؤال: ما المنتجات التي ثمنها أكثر من 3000 دج؟⟧"),
         (Pr + "l=1,2", "⟦4500 > 3000 : oui. 3200 > 3000 : oui. Je garde.¦4500 > 3000: yes. 3200 > 3000: yes. I keep them.¦4500 > 3000: نعم. 3200 > 3000: نعم. أحتفظ بهما.⟧"),
         (Pr + "l=1,2 r=3,4,5", "⟦2800, 1500, 1800 : non. Je ne garde pas.¦2800, 1500, 1800: no. I do not keep them.¦2800 و1500 و1800: لا. لا أحتفظ بها.⟧"),
         (Pr + "l=1,2,6 b=3,4,5\n= ⇒\n⟦résultat¦result⟧ | SELECT num_produit, libelle, prix FROM produit WHERE prix > 3000 |", "⟦3900 : oui. Le résultat est une nouvelle table de 3 lignes.¦3900: yes. The result is a new table with 3 rows.¦3900: نعم. النتيجة جدول جديد فيه 3 أسطر.⟧")),
    REQ("⟦En SQL : WHERE¦In SQL: WHERE¦بلغة SQL: WHERE⟧", "SELECT *\nFROM produit\nWHERE prix > 3000;", (1, "⟦L'étoile : toutes les colonnes.¦The star: all the columns.¦النجمة: كلّ الأعمدة.⟧"), (2, "⟦Dans la table produit.¦In the table product.¦في جدول المنتجات.⟧"), (3, "⟦La condition de la sélection.¦The condition of the selection.¦شرط الانتقاء.⟧"), algebre="σ[prix > 3000](produit)"),
    TAB("⟦Les conditions¦The conditions¦الشروط⟧", ["⟦En C¦In C¦في C⟧", "⟦En SQL¦In SQL¦بلغة SQL⟧", "⟦Ça veut dire¦It means¦معناها⟧"],
        ["`a == b`", "`a = b`", "⟦égal : un seul signe¦equal: only one sign¦يساوي: علامة واحدة⟧"], ["`a != b`", "`a <> b`", "⟦différent¦different¦يختلف⟧"], ["`&&  ||  !`", "`AND  OR  NOT`", "⟦et, ou, non¦and, or, not¦و، أو، ليس⟧"], ["`a>=2 && a<=5`", "`a BETWEEN 2 AND 5`", "⟦entre, bords compris¦between, ends included¦بين، والحدّان داخلان⟧"]),
    REQ("⟦Une liste, un début de mot¦A list, the start of a word¦قائمة، بداية كلمة⟧", '''SELECT nom, ville
FROM client
-- ⟦dans la liste¦in the list⟧
WHERE ville IN ('Oran', 'Sétif')
-- ⟦ou le nom commence par A¦or the name starts with A⟧
   OR nom LIKE 'A%';''', ret="⟦% veut dire « n'importe quelle suite de lettres ».¦% means \"any letters\".¦العلامة % تعني «أيّ حروف».⟧"),
    TABS("⟦Le piège NULL¦The NULL trap¦فخّ NULL⟧",
         ("client | SELECT * FROM client | pk=num_client l=5", "⟦La ville d'Omar est **inconnue**. Est-elle égale à Alger ? On ne sait pas.¦Omar's city is **unknown**. Is it equal to Algiers? We do not know.¦مدينة عمر **مجهولة**. هل تساوي الجزائر؟ لا نعرف.⟧"),
         ("`` | SELECT nom, ville FROM client WHERE ville = NULL |".replace("``", ""), "`WHERE ville = NULL` ⟦ne donne **rien** : inconnu = inconnu n'est pas vrai.¦gives **nothing**: unknown = unknown is not true.¦لا يعطي **شيئًا**: المجهول لا يساوي المجهول.⟧"),
         ("| SELECT nom, ville FROM client WHERE ville IS NULL |", "⟦La bonne écriture :¦The right way:¦الكتابة الصحيحة:⟧ `WHERE ville IS NULL`")),
    TOI(1, "⟦Écris : les produits en rupture de stock.¦Write: the products that are out of stock.¦اكتب: المنتجات النافدة من المخزون.⟧", "§σ[stock = 0](produit)§ ¶`SELECT * FROM produit WHERE stock = 0;`"),

    PART(2, "⟦La projection¦Projection¦الإسقاط⟧", "⟦Garder des colonnes¦Keep columns¦الاحتفاظ بأعمدة⟧"),
    DEF("⟦La projection¦Projection¦الإسقاط⟧", "⟦On garde des colonnes, et on enlève les doubles.¦We keep columns, and we remove duplicates.¦نحتفظ بأعمدة ونحذف التكرار.⟧", ["§π[A, B](R)§"], "⟦Une relation est un ensemble : pas deux lignes égales. Le signe se lit « pi ».¦A relation is a set: no two equal rows. The sign is read \"pi\".¦العلاقة مجموعة: لا سطرين متساويين. العلامة تُقرأ «باي».⟧"),
    TABS("⟦Les villes des clients¦The cities of the customers¦مدن الزبائن⟧",
         ("client | SELECT * FROM client | c=3", "⟦Je garde seulement la colonne `ville`.¦I keep only the column `ville`.¦أحتفظ بالعمود `ville` فقط.⟧"),
         ("client | SELECT * FROM client | c=3 l=1,3", "⟦Alger est écrit deux fois.¦Algiers is written twice.¦الجزائر مكتوبة مرّتين.⟧"),
         ("client | SELECT * FROM client | c=3 l=1,3\n= ⇒\n§ | SELECT DISTINCT ville FROM client |".replace("§", ""), "⟦Une seule fois dans le résultat : 4 lignes, pas 5.¦Only once in the result: 4 rows, not 5.¦مرّة واحدة في النتيجة: 4 أسطر لا 5.⟧")),
    REQ("⟦En SQL : DISTINCT¦In SQL: DISTINCT¦بلغة SQL: DISTINCT⟧", "SELECT DISTINCT ville   -- ⟦sans double¦no duplicates⟧\nFROM client;", algebre="π[ville](client)", ret="⟦sans `DISTINCT`, SQL garde les doubles : 5 lignes.¦without `DISTINCT`, SQL keeps the duplicates: 5 rows.¦دون `DISTINCT` تحتفظ SQL بالتكرار: 5 أسطر.⟧"),
    REQ("⟦Les deux ensemble¦Both together¦الاثنان معًا⟧", "SELECT libelle, prix\nFROM produit\nWHERE prix > 3000;", (3, "⟦D'abord les lignes : la sélection.¦First the rows: the selection.¦أوّلًا الأسطر: الانتقاء.⟧"), (1, "⟦Ensuite les colonnes : la projection.¦Then the columns: the projection.¦ثم الأعمدة: الإسقاط.⟧"), algebre="π[libelle, prix](σ[prix > 3000](produit))", ret="⟦On lit l'algèbre de l'intérieur vers l'extérieur.¦We read algebra from the inside to the outside.¦نقرأ الجبر من الداخل إلى الخارج.⟧"),
    REQ("⟦Une colonne calculée¦A computed column¦عمود محسوب⟧", "SELECT libelle,\n  prix * 0.9 AS reduction  -- ⟦moins 10 %¦minus 10%⟧\nFROM produit\nWHERE prix > 3000;", ret="⟦`AS` donne un nom à la nouvelle colonne : 4500 × 0.9 = 4050.¦`AS` gives a name to the new column: 4500 × 0.9 = 4050.¦`AS` يعطي اسمًا للعمود الجديد: 4500 × 0.9 = 4050.⟧"),
    REQ("⟦Trier : ORDER BY¦Sorting: ORDER BY¦الترتيب: ORDER BY⟧", "SELECT libelle, prix\nFROM produit\nORDER BY prix DESC\nLIMIT 3;", (3, "⟦`DESC` : du plus grand au plus petit. `ASC` : le contraire.¦`DESC`: from the largest to the smallest. `ASC`: the opposite.¦`DESC`: من الأكبر إلى الأصغر. `ASC`: العكس.⟧"), (4, "⟦Je garde les 3 premières lignes.¦I keep the first 3 rows.¦أحتفظ بأوّل 3 أسطر.⟧"), ret="⟦L'ordre n'existe pas en algèbre : une relation n'est pas rangée.¦There is no order in algebra: a relation is not sorted.¦لا يوجد ترتيب في الجبر: العلاقة غير مرتّبة.⟧"),
    TOI(2, "⟦Écris : le nom des clients qui habitent Alger.¦Write: the names of the customers who live in Algiers.¦اكتب: أسماء الزبائن الذين يسكنون في الجزائر.⟧", "§π[nom](σ[ville = 'Alger'](client))§ ¶`SELECT nom FROM client WHERE ville = 'Alger';`"),

    PART(3, "⟦Les statistiques¦Statistics¦الإحصائيات⟧", "GROUP BY, HAVING"),
    BD("⟦Le patron veut des chiffres¦The boss wants numbers¦المدير يريد أرقامًا⟧",
       "⟦Je compte **avec les doigts**.¦I count **on my fingers**.¦أعدّ **على أصابعي**.⟧",
       G(P(-22, "prune", "triste"), I(16, 11, "faCalculator", "corail"), R("⟦Combien de ventes ?¦How many sales?¦كم عدد المبيعات؟⟧", -20, 40)),
       "⟦Des **fonctions** comptent pour moi.¦**Functions** count for me.¦**دوال** تعدّ بدلًا عنّي.⟧",
       G(P(-22, "prune"), I(16, 11, "faChartBar", "menthe"), S("⟦Une seule ligne !¦Only one line!¦سطر واحد فقط!⟧", -20, 36)),
       "⟦une fonction d'agrégat : beaucoup de lignes, un seul nombre.¦an aggregate function: many rows, only one number.¦دالة التجميع: أسطر كثيرة، عدد واحد.⟧"),
    TAB("⟦Les cinq fonctions¦The five functions¦الدوال الخمس⟧", ["⟦Fonction¦Function¦الدالة⟧", "⟦Elle donne¦It gives¦تعطي⟧", "⟦Pour les prix¦For the prices¦للأسعار⟧"],
        ["`COUNT(*)`", "⟦le nombre de lignes¦the number of rows¦عدد الأسطر⟧", "6"], ["`SUM(prix)`", "⟦la somme¦the sum¦المجموع⟧", "17700"], ["`AVG(prix)`", "⟦la moyenne : somme / nombre¦the average: sum / number¦المتوسّط: المجموع على العدد⟧", "2950"], ["`MIN`, `MAX`", "⟦le plus petit, le plus grand¦the smallest, the largest¦الأصغر والأكبر⟧", "⟦1500 et 4500¦1500 and 4500¦1500 و4500⟧"]),
    REQ("⟦Vérifier avec MySQL¦Checking with MySQL¦التحقّق مع MySQL⟧", "SELECT COUNT(*) AS nb_produits, SUM(prix) AS total,\n  AVG(prix) AS prix_moyen, MAX(prix) AS plus_cher\nFROM produit;   -- ⟦toute la table : un seul paquet¦the whole table: one pack⟧", ret="4500 + 3200 + 2800 + 1500 + 1800 + 3900 = 17700 ⟦; divisé par 6 : 2950.¦; divided by 6: 2950.¦؛ على 6: 2950.⟧"),
    TABS("⟦GROUP BY : faire des paquets¦GROUP BY: making packs¦GROUP BY: تكوين مجموعات⟧",
         ("produit | SELECT libelle, categorie, prix FROM produit |", "⟦Question : combien de produits dans chaque catégorie ?¦Question: how many products in each category?¦السؤال: كم منتجًا في كلّ صنف؟⟧"),
         ("produit | SELECT libelle, categorie, prix FROM produit | l=1,2 m=3,4 r=5,6", "⟦Même catégorie = même paquet : trois paquets, trois couleurs.¦Same category = same pack: three packs, three colours.¦نفس الصنف = نفس المجموعة: ثلاث مجموعات، ثلاثة ألوان.⟧"),
         ("produit | SELECT libelle, categorie, prix FROM produit | l=1,2 m=3,4 r=5,6\n= ⇒\n⟦résultat¦result⟧ | SELECT categorie, COUNT(*) AS nb_produits, AVG(prix) AS prix_moyen FROM produit GROUP BY categorie | l=1 m=2 r=3", "⟦Chaque paquet devient **une seule ligne**. Audio : (4500 + 3200) / 2 = 3850.¦Each pack becomes **only one row**. Audio: (4500 + 3200) / 2 = 3850.¦كلّ مجموعة تصبح **سطرًا واحدًا**. الصوت: مجموع السعرين على 2 يعطي 3850.⟧")),
    REQ("⟦En SQL : GROUP BY¦In SQL: GROUP BY¦بلغة SQL: GROUP BY⟧", "SELECT categorie,\n  COUNT(*) AS nb_produits\nFROM produit\nGROUP BY categorie;", (4, "⟦Un paquet par catégorie.¦One pack per category.¦مجموعة لكلّ صنف.⟧"), (1, "⟦La colonne du paquet.¦The column of the pack.¦عمود المجموعة.⟧"), (2, "⟦La fonction calcule dans chaque paquet.¦The function computes in each pack.¦الدالة تحسب داخل كلّ مجموعة.⟧"), ret="⟦Dans SELECT : la colonne du paquet, ou une fonction. Rien d'autre.¦In SELECT: the column of the pack, or a function. Nothing else.¦في SELECT: عمود المجموعة أو دالة. لا شيء آخر.⟧"),
    REQ("⟦HAVING : choisir des paquets¦HAVING: choosing packs¦HAVING: اختيار المجموعات⟧", "SELECT categorie,\n  AVG(prix) AS prix_moyen\nFROM produit\nGROUP BY categorie\nHAVING AVG(prix) > 2500;", (4, "⟦Trois paquets : 3850, 2150, 2850.¦Three packs: 3850, 2150, 2850.¦ثلاث مجموعات: 3850، 2150، 2850.⟧"), (5, "⟦Je garde les paquets de moyenne plus grande que 2500 : deux.¦I keep the packs with an average above 2500: two.¦أحتفظ بالمجموعات التي متوسّطها أكبر من 2500: اثنتان.⟧")),
    TAB("⟦WHERE ou HAVING ?¦WHERE or HAVING?¦WHERE أم HAVING؟⟧", ["", "`WHERE`", "`HAVING`"], ["⟦Il choisit¦It chooses¦يختار⟧", "⟦des lignes¦rows¦أسطرًا⟧", "⟦des paquets¦packs¦مجموعات⟧"], ["⟦Quand ?¦When?¦متى؟⟧", "⟦avant GROUP BY¦before GROUP BY¦قبل `GROUP BY`⟧", "⟦après GROUP BY¦after GROUP BY¦بعد `GROUP BY`⟧"], ["⟦Exemple¦Example¦مثال⟧", "`prix > 3000`", "`COUNT(*) > 1`"]),
    STEPS("⟦L'ordre de MySQL¦The order of MySQL¦ترتيب MySQL⟧", ("prune", "`FROM`", "⟦la table¦the table¦الجدول⟧\n`WHERE`\n⟦des lignes¦rows¦أسطر⟧"), ("rose", "`GROUP BY`", "⟦des paquets¦packs¦مجموعات⟧\n`HAVING`\n⟦on en garde¦we keep some¦نحتفظ ببعضها⟧"), ("menthe", "`SELECT`", "⟦les colonnes¦the columns¦الأعمدة⟧"), ("soleil", "`ORDER BY`", "⟦l'ordre¦the order¦الترتيب⟧\n`LIMIT`\n⟦les premières¦the first ones¦الأوائل⟧"),
          note="⟦on écrit SELECT en premier, mais MySQL le calcule presque à la fin.¦we write SELECT first, but MySQL computes it almost last.¦نكتب SELECT أوّلًا لكن MySQL تحسبه في النهاية تقريبًا.⟧"),
    TOI(3, "⟦Écris : le nombre de clients par ville.¦Write: the number of customers per city.¦اكتب: عدد الزبائن في كلّ مدينة.⟧", "`SELECT ville, COUNT(*) AS nb_clients FROM client GROUP BY ville;`"),
]
