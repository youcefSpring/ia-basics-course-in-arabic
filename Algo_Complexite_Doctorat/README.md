# Algorithmique et complexité — concours de doctorat

## Que lire ?

| Fichier ou dossier | Contenu |
|---|---|
| `1 - Cours Algorithmique et complexité.pdf` | Le cours : 10 chapitres, exemples, exercices corrigés, fiche de révision |
| `2 - Examens de doctorat corrigés.pdf` | 17 sujets réels (2012-2026), corrigés pas à pas |
| `Programmes_C/` | Tous les programmes des deux livres (`c_*.c` : le cours ; les autres : les examens) |
| `Programmes_C/tests/` | Les tests automatiques de ces programmes |
| `Sujets_originaux/USTHB/` | Les sujets de l'USTHB, un PDF par épreuve |
| `Sujets_originaux/Autres universités/` | Les autres sujets, un PDF par université |
| `Fabrication/` | Les sources LaTeX. Inutile pour étudier |

Ordre conseillé : un chapitre du cours, puis les sujets indiqués par « Vu au concours ».

## Refaire les PDF

1. Installer les outils (Ubuntu ou Linux Mint). Dans un terminal :
   `sudo apt install gcc python3 poppler-utils`
2. Installer Tectonic, qui fabrique les PDF : suivre https://tectonic-typesetting.github.io
3. Aller dans le dossier : `cd Fabrication`
4. Lancer : `./build.sh`

Le script teste d'abord les programmes C, puis remplace les deux PDF.
Pour essayer un seul chapitre : `./build.sh essai sources/ch4.tex`

| Dans `Fabrication/` | Rôle |
|---|---|
| `sources/` | Les chapitres du cours |
| `examens/` | Les sujets et leurs corrections |
| `Courses/style.tex` | Couleurs, cadres, cartes mentales |
| `figures/` | Statistiques des thèmes (créées par `outils/sujets.py`) |
| `outils/` | Tests, comptage des thèmes, mesures des tris |

## Sources des sujets

- USTHB : https://finfo.usthb.dz/formation/doctorats
- Autres : https://lmd.sahla-dz.com/sujets-concours-doctorat-informatique/
