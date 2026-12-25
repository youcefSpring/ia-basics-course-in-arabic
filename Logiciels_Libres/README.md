# Logiciels libres

Cours A4 en trois langues (34 p. en fr/en, 35 p. en ar) + diapositives dans les trois langues (130 diapos chacune), même style que les autres modules.
Langue très simple (niveau A0) pour des étudiants algériens sans formation en informatique.
Couleurs inspirées d'Ubuntu (orange, aubergine), Linux Mint (vert) et Arch Linux (bleu).

Enseignant : Dr. Benabderrezak Youcef

## Fichiers

- `Courses/fr|en|ar/logiciels_libres.pdf` : le cours (6 chapitres ; chaque chapitre commence sur une nouvelle page avec un tableau « Prérequis : les mots à connaître » ; tableaux comparatifs ; sommaire cliquable)
- `Slides/slides_fr|en|ar.pdf` : les diapositives (prérequis, 1 à 3 diapos par titre, 2 à 3 points par diapo, un quiz par chapitre, sommaire cliquable)
- `Slides/stories.py` : les histoires en bande dessinée ; `Slides/stories_course.py` les écrit pour le cours dans `Courses/<langue>/histoires/` (`\histoire{clé}`)
- `art/` : les images réalistes des histoires (personnages, objets, décors), peintes par `Slides/art.py` ; refaites seulement si un dessin change (il faut alors `pip install playwright`)
- `logos/youcef_*.svg|png` : logo « Dr Benabderrezak Youcef » (couleur, blanc, noir), dessiné par `Slides/logo.py`, aussi imprimé sur les vêtements des personnages
- `logos/` : logos officiels des logiciels (PNG tirés des SVG de Wikimedia Commons)
- `c_examples/` (fr) et `c_examples_en/` (en, ar) : les programmes C du cours (compilés et exécutés avec `gcc -Wall`)

Chaque nom de logiciel est écrit dans la couleur officielle de sa marque (`\sw{clé}{Nom}` dans le cours).

| Ch. | Thème |
|:--:|---|
| 1 | Fondements : histoire, free software / open source, Stallman et GNU, impact |
| 2 | Droit d'auteur et licences : GPL, LGPL, BSD, MIT, Apache, compatibilité |
| 3 | GNU/Linux : distributions, installation, commandes et paquets |
| 4 | LibreOffice : Writer, Calc, Impress, formats ouverts, migration, arabe |
| 5 | GIMP, Inkscape, IDE, Git et GitHub (compte, push, pull, branch, merge), navigateurs, CMS, bases de données |
| 6 | Communautés, modèles économiques, politiques en Algérie |

## Recompiler (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T`.
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Logiciels_Libres`
4. Lancez : `./build.sh` (les 3 langues) ou `./build.sh ar` (une seule langue).
5. Vous devez voir des lignes `Writing ... .pdf` : les cours, puis les diapositives. Les diapositives arabes prennent quelques minutes.

Pour modifier une diapositive : éditez `Slides/content_chN.py`, puis relancez `./build.sh`.
