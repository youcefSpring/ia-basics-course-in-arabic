# Algorithmique et programmation en Python — L1

Cours complet en **trois langues** (العربية · Français · English), de l'introduction
à l'algorithmique jusqu'aux fonctions en Python. Écrit en LaTeX, même famille de
design que le cours `IA_L2_Arabic_Primaire`, avec une palette douce
(prune · rose poudré · lavande).

École Normale Supérieure de Bouzaréah — Annexe de Boumerdès
Enseignant : Dr. Benabderrezak Youcef

## Chapitres

| # | Français | العربية | English | Fichier |
|:-:|---|---|---|---|
| 1 | Introduction à l'algorithmique | مدخل إلى الخوارزميات | Introduction to algorithms | `ch1_introduction` |
| 2 | Variables, types et opérations | المتغيرات والأنواع والعمليات | Variables, types and operations | `ch2_variables` |
| 3 | Structures conditionnelles | البنى الشرطية | Conditional statements | `ch3_conditions` |
| 4 | Les boucles | الحلقات (التكرار) | Loops | `ch4_boucles` |
| 5 | Tableaux, listes et chaînes | الجداول والقوائم والسلاسل النصية | Arrays, lists and strings | `ch5_listes` |
| 6 | Les fonctions | الدوال | Functions | `ch6_fonctions` |

Chaque chapitre contient : objectifs, définitions, exemples, organigrammes,
pseudo-code, code Python avec son exécution, exercices corrigés, quiz et résumé.

## Organisation

```
Algo-L1/
├── build.sh            script qui compile tout
├── fonts/              polices arabes (Amiri, AlBattar)
└── Courses/
    ├── style.tex       design commun (couleurs, boîtes, code, couverture)
    ├── ar/             chapitres en arabe   (.tex + .pdf)
    ├── fr/             chapitres en français (.tex + .pdf)
    └── en/             chapitres en anglais  (.tex + .pdf)
```

## Compiler les PDF (pas à pas)

Les PDF sont déjà dans `Courses/ar`, `Courses/fr` et `Courses/en`.
Il faut recompiler seulement si vous modifiez un fichier `.tex`.

1. **Installer tectonic** (une seule fois). Ouvrez un terminal
   (`Ctrl + Alt + T` sous Ubuntu) et tapez :
   ```
   sudo snap install tectonic
   ```
   Entrez votre mot de passe quand il est demandé.
2. **Aller dans le dossier du cours** :
   ```
   cd ~/Desktop/Courses/ENSB/Algo-L1
   ```
3. **Compiler** :
   - tout le cours : `./build.sh`
   - une seule langue : `./build.sh fr` (ou `ar`, `en`)
   - un seul chapitre : `./build.sh fr ch3`
4. La première compilation télécharge des paquets LaTeX : elle prend quelques
   minutes et demande une connexion Internet. Les suivantes sont rapides.
5. Les PDF apparaissent à côté des fichiers `.tex`.

## Changer les couleurs

Toutes les couleurs sont au début de `Courses/style.tex`
(section « Palette ») : modifiez `prune`, `rose`, `lavande`… et recompilez.

## Diapositives (Slides/)

Un seul PDF par langue, avec les 6 chapitres : `Slides/slides_ar.pdf`,
`Slides/slides_fr.pdf`, `Slides/slides_en.pdf`. Chaque diapo a 3 lignes au
maximum, avec des explications simples, et l'exécution du code est montrée
pas à pas (ligne en cours, mémoire, écran).

Pour modifier le texte :

1. Ouvrez le fichier du chapitre, par exemple `Slides/content_ch3.py`.
   Chaque phrase y est écrite en trois langues : `T("français", "english", "عربي")`.
2. Dans un terminal :
   ```
   cd ~/Desktop/Courses/ENSB/Algo-L1-Python/Slides
   ./build.sh          # les 3 langues
   ./build.sh fr       # une seule langue
   ```
3. Le script signale toute ligne trop longue (« ATTENTION ») : raccourcissez-la.

À la fin de chaque chapitre : 3 exercices corrigés (énoncé → analyse →
solution pas à pas → exécution animée) et 3 devoirs, sur le thème de la
boutique en ligne **Ni9ab Store**. Ils sont dans `Slides/exos_ch1.py` …
`Slides/exos_ch6.py`. Pour vérifier un chapitre sans compiler :
`python3 gen.py --check --only 3`.

Les couleurs et la mise en page sont dans `Slides/slides_style.tex`.

Texte à dire (speech, en anglais) : un fichier par chapitre, `Slides/speech_en_ch1.txt` … `speech_en_ch6.txt`.
Chaque bloc `[Slide N]` porte le même numéro que la diapo dans `slides_en.pdf` (16 à 22 minutes par chapitre).
