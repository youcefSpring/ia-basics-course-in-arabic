# Compilation — Semestre 5 (UEF51)

Cours de compilation pour débutants, en français, au format A4 (LaTeX).
Chaque notion est illustrée par de petits programmes **C** compilés et testés avec `gcc`.

Enseignant : Dr. Benabderrezak Youcef

## Contenu

| Ch. | Thème | Fichier |
|:--:|---|---|
| 1 | Introduction | `Courses/fr/ch1_introduction.pdf` |
| 2 | Compilation (définition, structure) | `Courses/fr/ch2_compilation.pdf` |
| 3 | Analyse lexicale | `Courses/fr/ch3_analyse_lexicale.pdf` |
| 4 | Analyse syntaxique | `Courses/fr/ch4_analyse_syntaxique.pdf` |
| 5 | Analyse descendante (LL(1)) | `Courses/fr/ch5_analyse_descendante.pdf` |
| 6 | Analyse ascendante (LR(0), SLR(1), LR(1), LALR(1)) | `Courses/fr/ch6_analyse_ascendante.pdf` |
| 7 | Traduction dirigée par la syntaxe | `Courses/fr/ch7_traduction_dirigee.pdf` |
| 8 | Contrôle de type | `Courses/fr/ch8_controle_type.pdf` |
| 9 | Environnement d'exécution | `Courses/fr/ch9_environnement_execution.pdf` |
| 10 | Génération de code | `Courses/fr/ch10_generation_code.pdf` |

## Structure

- `Courses/style.tex` : style commun (repris d'Algo-L1, avec les boîtes `ccode` et `grammaire`).
- `Courses/fr/` : sources `.tex` et PDF des chapitres.
- `c_examples/chN/` : tous les programmes C du cours, tels qu'ils apparaissent dans les PDF.
- `fonts/` : polices (Amiri, AlBattar) pour une future version arabe.

## Recompiler les PDF (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T` (Ubuntu).
2. Installez tectonic une seule fois : `sudo snap install tectonic`
   (vérification : `tectonic --version` affiche un numéro de version).
3. Allez dans le dossier du module :
   `cd ~/Desktop/Courses/ENSB/Compilation`
4. Compilez :
   - tout le cours : `./build.sh`
   - un seul chapitre : `./build.sh fr ch3`
5. Vous devez voir `Writing chX_....pdf` : le PDF est dans `Courses/fr/`.

| Ce que vous voyez | Que faire |
|---|---|
| `Permission denied` | lancez `chmod +x build.sh` puis recommencez |
| `tectonic: command not found` | refaites l'étape 2 |
| des lignes `warning: Overfull` | sans gravité, le PDF est quand même produit |

## Tester un exemple C

```
cd ~/Desktop/Courses/ENSB/Compilation/c_examples/ch1
gcc -Wall carre.c -o carre
./carre
```
Vous devez voir `25`.
