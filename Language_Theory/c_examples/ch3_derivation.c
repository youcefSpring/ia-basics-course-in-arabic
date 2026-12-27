#include <stdio.h>                             // printf

void lettres(char lettre, int fois) {          // écrit la même lettre plusieurs fois
    for (int i = 0; i < fois; i++)             // répète
        printf("%c", lettre);                  // une lettre
}                                              // fin de lettres

int main(void) {                               // début du programme
    int n = 3;                                 // on veut aaabbb
    printf("S\n");                             // on part de l'axiome
    for (int etape = 1; etape <= n; etape++) { // applique n fois S -> aSb
        printf("=> ");                         // une étape de dérivation
        lettres('a', etape);                   // les a déjà écrits
        printf("S");                           // S reste au milieu
        lettres('b', etape);                   // les b déjà écrits
        printf("\n");                          // ligne suivante
    }                                          // fin des étapes
    printf("=> ");                             // dernière étape : S -> mot vide
    lettres('a', n);                           // tous les a
    lettres('b', n);                           // tous les b
    printf("\n");                              // fin de la ligne
    return 0;                                  // fin normale
}                                              // fin du programme
