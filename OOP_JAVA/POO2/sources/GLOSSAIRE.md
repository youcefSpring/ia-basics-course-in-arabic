# Traduction : règles et vocabulaire

Le français est la référence. L'anglais et l'arabe utilisent les mêmes programmes anglais (`java_en/`, écrits par `outils/anglais.py`).

- Balises `@J ... @`, `@OUT ... @`, `@IMG ... @`, `@P ... @`, `\capturein{...}` et `\bd{...}` : **identiques** au français (le générateur prend tout seul le programme anglais).
- Dans le texte, `\cc{...}` cite les noms **anglais** : regarder le programme dans `java_en/` et sa sortie dans `sorties_en/`. Table complète : `outils/anglais.json` (`ids`, `textes`).
- Les nombres viennent de la vraie sortie anglaise : une taille en octets, un nombre de lettres ou un ordre alphabétique peut différer du français.
- Anglais : phrases courtes, niveau A1-A2, guillemets “ ”, pas d'espace avant : ; ! ?
- Arabe : phrases courtes et simples, un peu de harakat (شدّة، مُنشِئ), tout mot latin dans `\ltr{...}` (ou `\cc{...}` pour du code), formules dans `\ltr{$...$}`, « ، ؛ ؟ », guillemets « », 1^er emploi d'un terme : arabe puis `\ltr{(English)}`.
- Personnes : hommes ou neutre ; boutique en ligne, data science, agents IA.

| Français | English | العربية |
|---|---|---|
| classe / objet | class / object | صنف / كائن |
| attribut / méthode | attribute / method | صفة / طريقة |
| constructeur | constructor | مُنشِئ |
| classe mère / fille | parent / child class | الصنف الأب / الصنف الابن |
| hériter, héritage | inherit, inheritance | يرث، الوراثة |
| polymorphisme | polymorphism | تعدّد الأشكال |
| redéfinir, remplacer une méthode | replace a method | يعوّض طريقة |
| classe abstraite, méthode abstraite | abstract class / method | صنف مجرّد، طريقة مجرّدة |
| interface, contrat, signer | interface, contract, sign | واجهة، عقد، يوقّع |
| classe interne, anonyme | inner, anonymous class | صنف داخلي، صنف مجهول |
| lambda | lambda | تعبير لامدا |
| paquet, importer | package, import | حزمة (حُزَم)، يستورد |
| exception, lancer, attraper | exception, throw, catch | استثناء، يرمي، يلتقط |
| contrôlée / non contrôlée | checked / unchecked | مُراقَب / غير مُراقَب |
| filet | net | شبكة أمان |
| fichier, dossier, chemin | file, folder, path | ملفّ، مجلّد، مسار |
| flux, octet, caractère | stream, byte, character | تدفّق، بايت، حرف |
| lire, écrire, ouvrir, fermer | read, write, open, close | يقرأ، يكتب، يفتح، يغلق |
| fenêtre, bouton, étiquette, champ | window, button, label, field | نافذة، زرّ، ملصق، خانة |
| disposition | layout | تخطيط |
| événement, écouteur, source | event, listener, source | حدث، مستمع، مصدر |
| scène (JavaFX) | scene | مشهد |
| agent IA, cerveau, outil, mémoire | AI agent, brain, tool, memory | وكيل ذكي، عقل، أداة، ذاكرة |
| boutique, client, panier, stock, commande | shop, customer, cart, stock, order | متجر، زبون، سلّة، مخزون، طلب |
| vente, avis, livraison, remise | sale, review, delivery, discount | بيع (مبيعات)، رأي (آراء)، توصيل، تخفيض |
| prévision, moyenne, écart type | forecast, average, standard deviation | توقّع، معدّل، انحراف معياري |
| terminal, compiler, exécuter | terminal, translate, run | طرفية، يترجم، يشغّل |
| la sortie, afficher, rendre | output, show, return | الناتج، يعرض، تُرجع |
| pas à pas, étape | step by step, step | خطوة بخطوة، خطوة |
| exercice, corrigé, TP | exercise, solution, lab | تمرين، حلّ، عمل تطبيقي |
