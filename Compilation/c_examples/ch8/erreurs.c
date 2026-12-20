#include <stdio.h>

int carre(int x) { return x * x; }

int main(void) {
    int   nombre = 5;
    char *texte = "abc";
    int   tableau[3];

    int somme = nombre + texte;   /* int + char* : resultat char* */
    int resultat = carre("dix");  /* argument du mauvais type */
    tableau = 4;                  /* on n'affecte pas un tableau */
    nombre();                     /* nombre n'est pas une fonction */
    printf("%d %d\n", somme, resultat);
    return 0;
}
