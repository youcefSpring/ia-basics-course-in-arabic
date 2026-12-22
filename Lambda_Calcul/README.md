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
