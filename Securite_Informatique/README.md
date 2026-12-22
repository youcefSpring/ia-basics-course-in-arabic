# Sécurité informatique

Cours A4 en français (28 pages) + diapositives (185 pages avec les animations), style Linux Mint.

Enseignant : Dr. Benabderrezak Youcef

## Fichiers

- `Courses/fr/securite_informatique.pdf` : le cours (2 chapitres, tableaux comparatifs, schémas, cartes mentales, résumé et quiz corrigé à la fin de chaque chapitre, sommaire cliquable)
- `Slides/slides_fr.pdf` : les diapositives (prérequis, diapos « Avant la carte » puis cartes mentales animées, tableaux, quiz)
- `c_examples/` : César, Vigenère, scytale et RSA « jouet » en C (compilés et exécutés avec `gcc -Wall -Wextra`)
- `logos/` : logos officiels (Wikimedia Commons)

| Ch. | Thème |
|:--:|---|
| I | Introduction à la sécurité : concepts, objectifs, menaces, attaques, défenses |
| II | Cryptographie : classique, symétrique (DES, AES), asymétrique (RSA), hachage, signature, certificats, PKI |

## Recompiler (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T`.
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Securite_Informatique`
4. Lancez : `./build.sh`
5. Vous devez voir deux lignes `Writing ... .pdf` (le cours puis les diapositives).

Pour modifier une diapositive : éditez `Slides/content_ch1.py` ou `content_ch2.py`, puis relancez `./build.sh`.
