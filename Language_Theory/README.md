# Théorie des langages

Cours et diapositives en français, anglais et arabe, pour des étudiants qui connaissent seulement les bases du C.
Il prépare le cours `../Compilation` : mêmes notations, et une boîte « À quoi ça sert en Compilation ? » dans les chapitres.

| Langue | Livre (`Courses/`) | Diapositives |
|---|---|---|
| Français | `Cours Théorie des langages.pdf` | `Slides/fr/` : 9 PDF |
| Anglais | `Theory of Languages Course.pdf` | `Slides/en/` : 9 PDF |
| Arabe | `درس نظرية اللغات.pdf` | `Slides/ar/` : 9 PDF |

| Ch. | Titre | Programme C |
|:--:|---|---|
| 1 | Introduction (installation de gcc, rappels de C et de maths) | `ch1_bonjour.c`, `ch1_lettres.c` |
| 2 | Alphabets, mots, langages | `ch2_mots.c` |
| 3 | Grammaires, arbres, hiérarchie de Chomsky | `ch3_derivation.c` |
| 4 | Automates d'états finis | `ch4_switch.c`, `ch4_table.c`, `ch4_afn.c` |
| 5 | Expressions régulières, Kleene, lemme de l'étoile | `ch5_mots_du_c.c` |
| 6 | Minimisation | `ch6_moore.c` |
| 7 | Langages algébriques | `ch7_descente.c` |
| 8 | Automates à pile | `ch8_parentheses.c` |
| 9 | Machine de Turing | `ch9_turing.c` |

## Fichiers

- `sources/fr/`, `sources/en/`, `sources/ar/` : le texte des chapitres. **C'est ici qu'on modifie le cours.**
- `Slides/content_ch1.py` à `content_ch9.py` : le texte des diapositives, dans les 3 langues. **C'est ici qu'on les modifie.**
- `Courses/<langue>/chapitres/` et `figures/` : fabriqués par `build.sh`, ne pas modifier à la main.
- `Courses/style.tex`, `Slides/slides_style.tex` : couleurs, boîtes, notations.
- `c_examples/` (français) et `c_examples_en/` (anglais et arabe) : programmes C, un commentaire par ligne. Les sorties affichées viennent de leur vraie exécution.
- `outils/exemples.py` : tous les automates, automates à pile et machines de Turing.
- `outils/grammaires.py` : les grammaires, avant et après transformation.
- `outils/verifie.py` : teste chaque exemple sur tous les mots courts.
- `outils/comics.py` : les histoires au début des chapitres.
- `Slides/anime.py` : les animations pas à pas (automate, pile, ruban, dérivation, calcul).

## Compiler

    ./build.sh                       # les 3 livres
    ./build.sh ar                    # un seul livre
    ./essai.sh ar ch3                # un seul chapitre, pour relire
    Slides/build.sh                  # les 27 diaporamas
    Slides/build.sh fr --only 4      # un seul diaporama
    JOBS=2 Slides/build.sh           # 2 à la fois, pour un petit PC

Il faut `python3`, `gcc` et `tectonic`.
