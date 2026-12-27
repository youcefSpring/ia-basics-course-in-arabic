#include <stdio.h>                                      // printf
#include <ctype.h>                                      // isalpha, isdigit, isspace

int main(void) {                                        // début du programme
    const char *texte = "age = age + 12;";              // une ligne de C
    int i = 0;                                          // position de lecture
    while (texte[i] != '\0') {                          // jusqu'à la fin du texte
        if (isspace(texte[i])) {                        // un espace
            i++;                                        // on le saute
        } else if (isalpha(texte[i])) {                 // lettre(lettre|chiffre)*
            printf("nom     : ");                       // c'est un nom
            while (isalnum(texte[i]))                   // tant que lettre ou chiffre
                printf("%c", texte[i++]);               // écrit et avance
            printf("\n");                               // fin du nom
        } else if (isdigit(texte[i])) {                 // chiffre chiffre*
            printf("nombre  : ");                       // c'est un nombre
            while (isdigit(texte[i]))                   // tant que chiffre
                printf("%c", texte[i++]);               // écrit et avance
            printf("\n");                               // fin du nombre
        } else {                                        // tout le reste
            printf("symbole : %c\n", texte[i++]);       // un seul caractère
        }                                               // fin du choix
    }                                                   // fin du texte
    return 0;                                           // fin normale
}                                                       // fin du programme
