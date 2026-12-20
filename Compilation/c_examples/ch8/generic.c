#include <stdio.h>

/* Le meme symbole + : trois operations machine differentes */
int main(void) {
    int    somme_int = 2 + 3;          /* addition entiere */
    double somme_double = 2.5 + 0.25;  /* addition flottante */
    int    tableau[5] = {10, 20, 30, 40, 50};
    int   *pointeur = tableau + 3;  /* pointeur + entier : adresse */
    printf("%d %.2f %d\n", somme_int, somme_double, *pointeur);
    return 0;
}
