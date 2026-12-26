# Sécurité informatique

Cours A4 + séries de TP corrigées + diapositives, en français, anglais et arabe, style Linux Mint.

| | Français | Anglais | Arabe |
|---|---|---|---|
| Cours | 39 p. | 39 p. | 39 p. |
| Séries de TP | 35 p. | 35 p. | 36 p. |
| Diapositives | 328 p. | 328 p. | 328 p. |

Enseignant : Dr. Benabderrezak Youcef

## Fichiers

- `Courses/fr|en|ar/securite_informatique.pdf` : le cours (2 chapitres, tableaux comparatifs, schémas, cartes mentales, résumé et quiz corrigé à la fin de chaque chapitre, sommaire cliquable)
- `TP/fr|en|ar/series_tp.pdf` : TP 0 (mise à niveau : bases du C) puis 5 TP (hygiène Linux, défense du poste, crypto classique en C, OpenSSL, certificats et PKI) ; chaque étape : à faire, commandes, résultat réel, solution, devoir à la maison
- `Slides/slides_fr|en|ar.pdf` : les diapositives (prérequis, scènes « Dans la vie » puis cartes mentales animées, tableaux, quiz)
- `c_examples/` (fr), `c_examples_en/` (en, ar), `TP/code/` : programmes C (compilés et exécutés avec `gcc -Wall -Wextra`)
- `c_examples/bases/`, `c_examples_en/bases/` : 7 petits programmes pour apprendre les bases du C (TP 0, chapitre II)
- `Slides/vie.py` : les scènes « Dans la vie » (exemples de tous les jours en Algérie), reprises dans le cours
- `Slides/stories.py`, `art.py`, `logo.py` : les histoires en bandes dessinées (images dans `art/`) ; `stories_course.py` les copie dans le cours
- `logos/` : logos officiels (Wikimedia Commons)

| Ch. | Thème |
|:--:|---|
| I | Introduction à la sécurité : concepts, objectifs, menaces, attaques, défenses |
| II | Cryptographie : classique, symétrique (DES, AES), asymétrique (RSA), hachage, signature, certificats, PKI |

**Prérequis donnés dans le cours :** mots à connaître, terminal Linux, un peu de maths, bases du C.

## Recompiler (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T`.
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Securite_Informatique`
4. Lancez : `./build.sh` (les 3 langues) ou `./build.sh ar` (une seule langue).
5. Vous devez voir des lignes `Writing ... .pdf` : cours, TP, puis diapositives. L'arabe prend quelques minutes.

Pour modifier une diapositive : éditez `Slides/content_ch1.py` ou `content_ch2.py`, puis relancez `./build.sh`.
