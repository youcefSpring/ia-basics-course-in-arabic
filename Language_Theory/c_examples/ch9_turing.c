#include <stdio.h>                             // printf

int main(void) {                               // début du programme
    char ruban[] = "__1011__";                 // le ruban, _ = case blanche
    int tete = 2;                              // la tête est sur le premier 1
    int etat = 0;                              // état initial q0
    while (etat != 2) {                        // 2 = état final qf
        char lu = ruban[tete];                 // lit la case sous la tête
        printf("q%d  %s  case %d\n", etat, ruban, tete);  // montre la configuration
        if (etat == 0) {                       // q0 : aller à la fin du nombre
            if (lu == '_') {                   // on a dépassé le nombre
                etat = 1;                      // passe dans q1
                tete--;                        // revient à gauche
            } else {                           // un chiffre
                tete++;                        // continue à droite
            }                                  // fin de q0
        } else if (lu == '1') {                // q1 : 1 + 1 = 10
            ruban[tete] = '0';                 // écrit 0
            tete--;                            // la retenue va à gauche
        } else {                               // q1 : on lit 0 ou un blanc
            ruban[tete] = '1';                 // pose la retenue
            etat = 2;                          // c'est fini
        }                                      // fin de q1
    }                                          // fin du calcul
    printf("qf  %s\n", ruban);                 // affiche le résultat
    return 0;                                  // fin normale
}                                              // fin du programme
