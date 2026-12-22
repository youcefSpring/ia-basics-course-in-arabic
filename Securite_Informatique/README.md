# Sécurité informatique

Cours A4 + séries de TP corrigées + diapositives, en français, anglais et arabe, style Linux Mint.

| | Français | Anglais | Arabe |
|---|---|---|---|
| Cours | 28 p. | 27 p. | 26 p. |
| Séries de TP | 25 p. | 23 p. | 26 p. |
| Diapositives | 185 p. | 185 p. | 185 p. |

Enseignant : Dr. Benabderrezak Youcef

## Fichiers

- `Courses/fr|en|ar/securite_informatique.pdf` : le cours (2 chapitres, tableaux comparatifs, schémas, cartes mentales, résumé et quiz corrigé à la fin de chaque chapitre, sommaire cliquable)
- `TP/fr|en|ar/series_tp.pdf` : 5 TP (hygiène Linux, défense du poste, crypto classique en C, OpenSSL, certificats et PKI) ; chaque étape : à faire, commandes, résultat réel, solution, devoir à la maison
- `Slides/slides_fr|en|ar.pdf` : les diapositives (prérequis, diapos « Avant la carte » puis cartes mentales animées, tableaux, quiz)
- `c_examples/` (fr), `c_examples_en/` (en, ar), `TP/code/` : programmes C (compilés et exécutés avec `gcc -Wall -Wextra`)
- `logos/` : logos officiels (Wikimedia Commons)

| Ch. | Thème |
|:--:|---|
| I | Introduction à la sécurité : concepts, objectifs, menaces, attaques, défenses |
| II | Cryptographie : classique, symétrique (DES, AES), asymétrique (RSA), hachage, signature, certificats, PKI |

## Recompiler (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T`.
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Securite_Informatique`
4. Lancez : `./build.sh` (les 3 langues) ou `./build.sh ar` (une seule langue).
5. Vous devez voir des lignes `Writing ... .pdf` : cours, TP, puis diapositives. L'arabe prend quelques minutes.

Pour modifier une diapositive : éditez `Slides/content_ch1.py` ou `content_ch2.py`, puis relancez `./build.sh`.
