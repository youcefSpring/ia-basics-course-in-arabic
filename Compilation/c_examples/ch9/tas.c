#include <stdio.h>
#include <stdlib.h>

int *creer_tableau(int taille) {
    int *tableau = malloc(taille * sizeof(int));   /* survit a la fonction */
    if (tableau == NULL) exit(1);
    for (int i = 0; i < taille; i++) tableau[i] = i * i;
    return tableau;
}

int main(void) {
    int *carres = creer_tableau(5);
    for (int i = 0; i < 5; i++) printf("%d ", carres[i]);
    printf("\n");
    free(carres);       /* on rend la memoire */
    return 0;
}
