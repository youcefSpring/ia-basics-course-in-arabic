#include <stdio.h>                                   // printf

int suivant[3][2] = {                                // la table de transitions
    {1, 0},                                          // q0 : a -> q1, b -> q0
    {1, 2},                                          // q1 : a -> q1, b -> q2
    {1, 0}                                           // q2 : a -> q1, b -> q0
};                                                   // fin de la table
int est_final[3] = {0, 0, 1};                        // seul q2 est final

int accepte(const char *mot) {                       // le même code pour tout AFD
    int etat = 0;                                    // état initial q0
    for (int i = 0; mot[i] != '\0'; i++) {           // lit une lettre à la fois
        int colonne = mot[i] - 'a';                  // 'a' -> 0, 'b' -> 1
        printf("q%d --%c--> ", etat, mot[i]);        // montre le chemin
        etat = suivant[etat][colonne];               // lit la case de la table
    }                                                // fin de la lecture
    printf("q%d  ", etat);                           // le dernier état
    return est_final[etat];                          // final = accepté
}                                                    // fin de accepte

int main(void) {                                     // début du programme
    printf("%s\n", accepte("aab") ? "oui" : "non");  // teste aab
    printf("%s\n", accepte("aba") ? "oui" : "non");  // teste aba
    return 0;                                        // fin normale
}                                                    // fin du programme
