# POO 2 en Java

Exemples : boutique en ligne (e-commerce), analyse de ses ventes (data science) et assistant qui répond aux clients (agent IA).
Le code est en Java 21 moderne : `record`, `sealed`, `switch` avec flèches, `Files`, streams. Le « cerveau » des agents est simulé : pas besoin d'Internet ni de compte.

Tout existe en français, anglais et arabe. L'anglais et l'arabe utilisent les mêmes programmes, en anglais.

| Quoi | Où |
|---|---|
| Livres du cours (chapitres 0 à 4, exercices corrigés) | `Courses/` : *Cours POO 2 en Java*, *OOP 2 in Java Course*, *درس البرمجة كائنية التوجه 2 بلغة جافا* |
| Diapositives, un PDF par chapitre | `Slides/fr/`, `Slides/en/`, `Slides/ar/` |
| TP 0 à 5 et projet, version étudiant | `TP/fr/`, `TP/en/`, `TP/ar/` |
| Les mêmes avec corrigé, version enseignant | `TP/<langue>/corriges/` |
| Tous les programmes Java | `java/` (français), `java_en/` (anglais) |

## Reconstruire

```bash
./build.sh                    # vérifie les programmes, puis livres + TP dans les 3 langues
./build.sh livre ar           # un seul livre (fr, en ou ar)
./build.sh tp en              # les TP d'une langue
Slides/build.sh fr en ar      # tous les diaporamas
Slides/build.sh ar --only 2   # un seul diaporama
python3 -B outils/java.py --tout   # recompile et relance TOUS les programmes
```

## Modifier

- Textes du livre : `sources/<langue>/` ; des TP : `TP/sources/<langue>/`. Règles et vocabulaire : `sources/GLOSSAIRE.md`.
- Diapos : `Slides/content_ch*.py` (français) et `Slides/textes/*.txt` (traductions). `python3 -B Slides/gen.py --manque` liste les phrases à traduire.
- Programmes : modifier seulement `java/`. `java_en/` est réécrit tout seul avec les dictionnaires de `outils/anglais.json` ; un mot sans traduction est signalé.
- `python3 -B outils/verifie_trad.py` compare chaque traduction au français (programmes, encadrés, tableaux).
- Le code, les sorties et les photos de fenêtres viennent des vrais programmes. Ne pas les recopier à la main.
- Java est dans `~/.local/share/java-poo2` : JDK 21, JavaFX 21, `flatlaf` (look moderne de Swing) et `monocle` (JavaFX sans écran, pour les photos).
