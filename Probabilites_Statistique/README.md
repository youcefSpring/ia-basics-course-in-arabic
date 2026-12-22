# Probabilités et statistique 1

Cours complet en un seul PDF A4 par langue (français, arabe, anglais), avec 3 séries d'exercices corrigées dans les trois langues.

Les explications s'adressent à des étudiants en informatique qui connaissent les bases du C : une série statistique est un tableau, une somme Σ est une boucle, une expérience aléatoire est simulée avec `rand()`.

Enseignant : Dr. Benabderrezak Youcef

## PDF

| Langue | Cours (50 p.) | Séries corrigées |
|---|---|---|
| Français | `Courses/fr/probabilites_statistique.pdf` | `Series/fr/serie1.pdf` … `serie3.pdf`, toutes : `Series/fr/series_fr.pdf` |
| Arabe | `Courses/ar/probabilites_statistique.pdf` | `Series/ar/serie1.pdf` … `serie3.pdf`, toutes : `Series/ar/series_ar.pdf` |
| Anglais | `Courses/en/probabilites_statistique.pdf` | `Series/en/serie1.pdf` … `serie3.pdf`, toutes : `Series/en/series_en.pdf` |

Une série par chapitre, sur le thème du **commerce en ligne** (commandes, paniers, délais de livraison, notes des clients, codes promo, retours, fraude…) : rappel de cours, questions flash, exercices, corrigé détaillé de chaque exercice avec graphiques, devoir à la maison.

## Contenu

| Ch. | Thème | Fichier source (fr) |
|:--:|---|---|
| 1 | Vocabulaire statistique, tableaux et graphiques (secteurs, tuyaux d'orgue, bandes, bâtons, histogramme, polygone, courbe cumulative) | `Courses/fr/chapitres/ch1_vocabulaire.tex` |
| 2 | Indicateurs numériques : médiane, quartiles, boîte à moustaches, mode, moyennes, étendue, variance, écart type, écart absolu moyen, coefficient de variation | `Courses/fr/chapitres/ch2_indicateurs.tex` |
| 3 | Calcul des probabilités : dénombrement, événements, axiomes, probabilité conditionnelle, indépendance, probabilités totales, Bayes | `Courses/fr/chapitres/ch3_probabilites.tex` |

## Structure

- `Courses/style.tex` : style commun (couverture, boîtes, boîte `formule`, code C, graphiques pgfplots).
- `Courses/<langue>/probabilites_statistique.tex` : document principal ; chapitres dans `chapitres/`.
- `Series/serie_style.tex` et `Series/<langue>/serieN.tex` : séries d'exercices.
- `c_examples/` : programmes C du cours et des séries (version française).
- `c_examples_en/` : les mêmes en anglais (utilisés par les versions arabe et anglaise).
- `fonts/` : polices arabes (Amiri, AlBattar).

## Recompiler les PDF (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T` (Ubuntu).
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Probabilites_Statistique`
4. Lancez :
   - tout (cours + séries, 3 langues) : `./build.sh`
   - une langue : `./build.sh ar`
   - seulement les séries d'une langue : `./build.sh fr series`
5. Vous devez voir des lignes `Writing ....pdf`.

| Ce que vous voyez | Que faire |
|---|---|
| `Permission denied` | lancez `chmod +x build.sh` puis recommencez |
| `tectonic: command not found` | refaites l'étape 2 |

## Tester un programme C

```
cd ~/Desktop/Courses/ENSB/Probabilites_Statistique/c_examples/ch2
gcc -Wall resume.c -o resume -lm
./resume
```

Le `-lm` est nécessaire pour les fonctions de `math.h` (`sqrt`, `pow`, `log`).
Les simulations (chapitre 3) utilisent `srand(42)` : sur un autre système, les nombres peuvent légèrement changer.
