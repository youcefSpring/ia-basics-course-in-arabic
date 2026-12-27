# Lambda-calcul

Cours en un seul PDF A4, en français : définitions simples, règles, et exercices corrigés.

Enseignant : Dr. Benabderrezak Youcef

## PDF

`Courses/fr/lambda_calcul.pdf` (25 pages)

| Ch. | Thème |
|:--:|---|
| 1 | Les termes : variables, abstraction, application, conventions, arbre, variables libres et liées, α-équivalence, substitution |
| 2 | Les réductions : β-réduction, forme normale, Ω, stratégies normale et applicative, Church-Rosser, η-réduction |
| 3 | Programmer : booléens, couples, entiers de Church, SUCC / PLUS / MULT / ISZERO / PRED, combinateur Y, S K I, types simples |
| 4 | 14 exercices corrigés pas à pas |

## Recompiler le PDF (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T` (Ubuntu).
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Lambda_Calcul`
4. Lancez : `./build.sh`
5. Vous devez voir la ligne `Writing lambda_calcul.pdf`.

## Vérification des réductions

Les résultats du cours (booléens, entiers, `FACT 3 = 6`, exercices) ont été vérifiés avec un petit réducteur en stratégie normale :

```
cd ~/Desktop/Courses/ENSB/Lambda_Calcul/verification
python3 checks.py
```

## Diapositives

`Slides/Lambda-calcul - diapositives.pdf` : un seul PDF, en français, pour un débutant complet. Chaque réduction avance d'un pas par clic.

| Partie | Thème |
|:--:|---|
| Introduction | À quoi sert le lambda-calcul, comment lire les couleurs |
| 1 | Les termes, les parenthèses, l'arbre, variables libres et liées, α, substitution |
| 2 | β-réduction, forme normale, Ω, stratégies, Church-Rosser, η |
| 3 | Booléens, couples, entiers, récursion avec Y, S K I, types simples |
| 4 | Les 14 exercices du cours, corrigés étape par étape |

`Slides/Lambda-calcul - règles, exemples et examen.pdf` : la version courte (87 diapos), pour débuter. 11 petites leçons : le C connu, la même chose en lambda, la règle, un exemple, un mini-exercice. Puis un examen type sur 20 points et son corrigé. Texte : `Slides/content_court.py`. Fabriquer : `./build.sh court`.

Fabriquer le PDF (pas à pas) :

1. Installez tectonic une seule fois (voir plus haut).
2. Ouvrez un terminal : `Ctrl` + `Alt` + `T`.
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/Lambda_Calcul/Slides`
4. Lancez : `./build.sh` (quelques minutes). Pour un essai rapide du chapitre 2 : `./build.sh 2` (fichier `essai.pdf`).
5. Vous devez voir une ligne qui commence par `OK`.

Changer un texte : ouvrez `Slides/content_ch0.py` à `content_ch4.py` (un fichier par partie), modifiez, puis relancez `./build.sh`.

Vérification : `build.sh` lance d'abord `verifie.py`. Chaque pas est contrôlé deux fois, avec le réducteur du cours. Un pas faux arrête la fabrication et affiche l'erreur.
