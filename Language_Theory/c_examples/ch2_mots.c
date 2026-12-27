#include <stdio.h>                                // printf
#include <string.h>                               // strlen, strcpy, strcat

void miroir(const char *mot, char *resultat) {    // écrit le mot à l'envers
    int longueur = strlen(mot);                   // |mot|
    for (int i = 0; i < longueur; i++)            // pour chaque case
        resultat[i] = mot[longueur - 1 - i];      // prend la lettre symétrique
    resultat[longueur] = '\0';                    // marque la fin du mot
}                                                 // fin de miroir

int compte(const char *mot, char lettre) {        // calcule |mot|_lettre
    int total = 0;                                // rien de compté au départ
    for (int i = 0; mot[i] != '\0'; i++)          // lit tout le mot
        if (mot[i] == lettre) total++;            // une lettre trouvée
    return total;                                 // donne le résultat
}                                                 // fin de compte

int main(void) {                                  // début du programme
    char u[] = "ab", v[] = "baa";                 // deux mots
    char uv[20], envers[20];                      // place pour les résultats
    strcpy(uv, u);                                // uv = u
    strcat(uv, v);                                // uv = u.v (concaténation)
    miroir(uv, envers);                           // envers = miroir de uv
    printf("u.v      = %s\n", uv);                // affiche le mot collé
    printf("longueur = %d\n", (int)strlen(uv));   // affiche |uv|
    printf("nombre a = %d\n", compte(uv, 'a'));   // affiche |uv|_a
    printf("miroir   = %s\n", envers);            // affiche le miroir
    return 0;                                     // fin normale
}                                                 // fin du programme
