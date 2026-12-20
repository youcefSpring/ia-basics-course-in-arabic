# Architecture des ordinateurs

Cours complet en un seul PDF A4 par langue (français, arabe, anglais), avec 5 séries d'exercices corrigées dans les trois langues.

Enseignant : Dr. Benabderrezak Youcef

## PDF

| Langue | Cours | Séries corrigées |
|---|---|---|
| Français | `Courses/fr/architecture_des_ordinateurs.pdf` (48 p.) | `Series/fr/serie1.pdf` … `serie5.pdf` |
| Arabe | `Courses/ar/architecture_des_ordinateurs.pdf` (48 p.) | `Series/ar/serie1.pdf` … `serie5.pdf` |
| Anglais | `Courses/en/architecture_des_ordinateurs.pdf` (47 p.) | `Series/en/serie1.pdf` … `serie5.pdf` |

Une série par chapitre : rappel de cours, 8 à 9 exercices, corrigé détaillé de chaque exercice.

Toutes les séries d'une langue réunies en un seul PDF : `Series/fr/series_fr.pdf` (36 p.), `Series/ar/series_ar.pdf` (36 p.), `Series/en/series_en.pdf` (35 p.). `./build.sh` les refait automatiquement.

## Contenu

| Ch. | Thème | Fichier source |
|:--:|---|---|
| 1 | Organisation générale de l'unité centrale | `Courses/fr/chapitres/ch1_organisation.tex` |
| 2 | Architecture interne des processeurs | `Courses/fr/chapitres/ch2_processeur.tex` |
| 3 | Étude de cas : Intel 8086 | `Courses/fr/chapitres/ch3_8086.tex` |
| 4 | Étude de cas : processeurs 32 et 64 bits | `Courses/fr/chapitres/ch4_32_64_bits.tex` |
| 5 | Architectures des processeurs récents | `Courses/fr/chapitres/ch5_processeurs_recents.tex` |

## Structure

- `Courses/style.tex` : style commun (repris du cours de Compilation, avec la boîte `asm`).
- `Courses/<langue>/architecture_des_ordinateurs.tex` : document principal (couverture, sommaire, chapitres dans `chapitres/`).
- `Series/serie_style.tex` et `Series/<langue>/serieN.tex` : séries d'exercices.
- `asm_examples/` : exemples testés en français (cours `chN`, séries `serieN`).
- `asm_examples_en/` : les mêmes en anglais (utilisés par les versions arabe et anglaise).
- `fonts/` : polices arabes (Amiri, AlBattar).

## Recompiler le PDF (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T` (Ubuntu).
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Architecture_des_ordinateurs`
4. Lancez :
   - tout (cours + séries, 3 langues) : `./build.sh`
   - une langue : `./build.sh ar`
   - seulement les séries d'une langue : `./build.sh fr series`
5. Vous devez voir des lignes `Writing ....pdf`.

| Ce que vous voyez | Que faire |
|---|---|
| `Permission denied` | lancez `chmod +x build.sh` puis recommencez |
| `tectonic: command not found` | refaites l'étape 2 |

## Tester un exemple

Codes machine 8086 :
```
cd ~/Desktop/Courses/ENSB/Architecture_des_ordinateurs/asm_examples/ch3
as --32 encodage.s -o encodage.o
objdump -d -M intel,i8086 encodage.o
```

Programme x86-64 :
```
cd ~/Desktop/Courses/ENSB/Architecture_des_ordinateurs/asm_examples/ch4
gcc -Wall main_somme.c somme.s -o somme
./somme
```
Vous devez voir `somme = 5000000007`.
