# Réseaux

Cours A4, séries de TP corrigées et diapositives, en **français**, **anglais** et **arabe**.
Les concepts sont expliqués avec de petits programmes en **C** (compilés et exécutés : les sorties montrées sont réelles).

## Contenu

- `Courses/fr|en|ar/reseaux.pdf` : le cours (6 chapitres)
  1. Introduction aux réseaux
  2. Couche physique
  3. Couche liaison de données
  4. Couche réseau
  5. Couche transport
  6. Couche application
- `TP/fr|en|ar/series_tp.pdf` : 4 TP détaillés, avec pour chaque étape :
  - ce qu'il faut faire ;
  - les commandes ;
  - le résultat réel ;
  - la solution ;
  - un devoir à la maison.

  Les 4 TP :
  1. Configuration de base
  2. Sockets en C
  3. Routage
  4. Analyseur de protocole
- `Slides/slides_fr|en|ar.pdf` : 239 diapositives (499 pages avec les animations) : cartes mentales, étapes fléchées, cartes à icônes, graphiques, animations Manchester, somme de contrôle, masque IP, poignée de main TCP
- Programmes C :
  - `c_examples/` (fr) et `c_examples_en/` (en, ar) : ceux du cours ;
  - `TP/code/` et `TP/code/en/` : ceux des TP.

Les adresses IP et MAC de la machine sont remplacées par des exemples (192.168.1.10/24, 08:00:27:3a:5b:7c).

## Recompiler les PDF (pas à pas)

1. Ouvrez un terminal (`Ctrl + Alt + T`).
2. Installez les outils, une seule fois :
   - `sudo snap install tectonic`
   - `sudo apt install python3 gcc`
3. Allez dans le dossier du module : `cd ~/Desktop/Courses/ENSB/Reseaux`
4. Lancez la compilation :
   - `./build.sh` : les 3 langues ;
   - `./build.sh fr` : une seule langue.
5. Des lignes `Writing ... .pdf` s'affichent : d'abord le cours, puis les TP, puis les diapos. L'arabe prend plusieurs minutes.

## Compiler un programme C

```
cd c_examples
gcc -Wall -Wextra crc.c -o crc -lm
./crc
```
