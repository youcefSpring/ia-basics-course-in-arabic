#include <stdio.h>                            // donne printf

int main(void) {                              // début du programme
    char mot[] = "abba";                      // le mot à lire, lettre par lettre
    int nombre_a = 0;                         // combien de 'a' déjà vus
    for (int i = 0; mot[i] != '\0'; i++) {    // avance jusqu'à la fin du mot
        printf("case %d : %c\n", i, mot[i]);  // montre la lettre lue
        if (mot[i] == 'a') nombre_a++;        // un 'a' de plus
    }                                         // fin de la boucle
    printf("nombre de a : %d\n", nombre_a);   // affiche le total
    return 0;                                 // fin normale
}                                             // fin du programme
