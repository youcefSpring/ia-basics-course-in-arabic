#include <stdio.h>

int compteur_global = 5;

void modifier(int copie, int *adresse) {
    copie = copie + 1;
    *adresse = *adresse + 1;
    compteur_global = compteur_global + 1;
}

int main(void) {
    int valeur = 1, cible = 1;
    modifier(valeur, &cible);
    modifier(valeur, &cible);
    printf("valeur=%d cible=%d compteur_global=%d\n", valeur, cible, compteur_global);
    return 0;
}
