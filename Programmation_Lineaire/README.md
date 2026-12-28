# Programmation linéaire

Cours pour débutants, en français, anglais et arabe : modélisation, géométrie, simplexe, dualité.
Tous les exemples et exercices parlent d'une boutique en ligne (e-commerce).

| Dossier | Contenu |
|---|---|
| `Courses/*.pdf` | le livre, 4 chapitres : un PDF par langue |
| `Slides/fr/`, `Slides/en/`, `Slides/ar/` | 4 diaporamas par langue, un par chapitre |
| `Series/fr/`, `Series/en/`, `Series/ar/` | 4 séries corrigées, un examen type corrigé, et `series_<langue>.pdf` (tout ensemble) |
| `python/boutique.py` | l'exemple du cours résolu avec scipy (`python_en/` : commentaires en anglais, pour les versions en et ar) |

## Modifier

- Livre et séries : `sources/<langue>/` (ne pas modifier `Courses/<langue>/chapitres` ni `Series/<langue>`, ils sont produits).
- Diapositives : `Slides/content_ch1.py` à `content_ch4.py` (français), `Slides/contenu/en/` et `Slides/contenu/ar/`.
- Phrases écrites par le programme (étapes du simplexe, figures, BD) : `tr(français, anglais, arabe)` dans `outils/` et dans `Slides/kit.py`, `Slides/anime.py`.
- Un nouveau problème : l'ajouter dans `outils/problemes.py`, puis écrire `@TOUT nom@` dans un texte.
  Tous les tableaux et tous les calculs s'écrivent seuls.

## Construire

```bash
./build.sh            # livre, séries et examen, 3 langues (./build.sh ar : une seule langue)
Slides/build.sh       # tous les diaporamas (Slides/build.sh ar 3 : arabe, chapitre 3)
JOBS=2 Slides/build.sh   # petit PC : 2 compilations à la fois
```

Il faut `tectonic`, `poppler-utils`, et Python avec `scipy` et `sympy`.
Chaque construction vérifie d'abord tous les problèmes avec scipy (`outils/verifie.py`).
