# Programmation orientée objet en Java

Diapositives en **trois langues** (العربية · Français · English), même design
que `Algo-L1-Python` (palette douce, explications simples, 3 lignes au maximum
par diapo, exécution du code pas à pas avec la mémoire et l'écran).

École Normale Supérieure de Bouzaréah — Annexe de Boumerdès
Enseignant : Dr. Benabderrezak Youcef

## Les PDF

Un seul PDF par langue, avec les 6 chapitres :
`Slides/slides_ar.pdf`, `Slides/slides_fr.pdf`, `Slides/slides_en.pdf`.

| # | Français | العربية | English |
|:-:|---|---|---|
| 1 | Introduction à la programmation objet | مدخل إلى البرمجة الكائنية التوجه | Introduction to OOP |
| 2 | Classes et objets | الأصناف والكائنات | Classes and objects |
| 3 | Constructeurs et encapsulation | المُنشِئات والتغليف | Constructors and encapsulation |
| 4 | Relations entre objets | العلاقات بين الكائنات | Relationships between objects |
| 5 | L'héritage | الوراثة | Inheritance |
| 6 | Polymorphisme et la classe Object | تعدد الأشكال والصنف Object | Polymorphism and the Object class |

À la fin de chaque chapitre : 3 exercices corrigés (énoncé → analyse →
solution pas à pas → exécution animée) et 3 devoirs, sur le thème de la
boutique en ligne **Ni9ab Store**.

Dans les animations, chaque objet a un numéro : la variable montre une flèche
(`p1 → #1`) et les attributs s'écrivent `#1.name`, `#1.price`.

## Modifier et recompiler (pas à pas)

1. **Installer tectonic** (une seule fois). Ouvrez un terminal
   (`Ctrl + Alt + T` sous Ubuntu) et tapez :
   ```
   sudo snap install tectonic
   ```
2. **Modifier le texte** : ouvrez le fichier du chapitre, par exemple
   `Slides/content_ch3.py` (le cours) ou `Slides/exos_ch3.py` (exercices et
   devoirs). Chaque phrase est écrite en trois langues :
   `T("français", "english", "عربي")`.
3. **Recompiler** :
   ```
   cd ~/Desktop/Courses/ENSB/OOP_JAVA/Slides
   ./build.sh          # les 3 langues
   ./build.sh fr       # une seule langue
   ```
4. Le script signale toute ligne trop longue (« ATTENTION ») : raccourcissez-la.
   Pour vérifier un chapitre sans compiler : `python3 gen.py --check --only 3`.

Les couleurs et la mise en page sont dans `Slides/slides_style.tex`.

## POO 2

Le module suivant (interfaces, exceptions, fichiers, Swing et JavaFX) est dans [`POO2/`](POO2/README.md).
