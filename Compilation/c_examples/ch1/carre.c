#include <stdio.h>
#define NOMBRE 5

int carre(int valeur) {
    return valeur * valeur;
}

int main(void) {
    int resultat = carre(NOMBRE);
    printf("%d\n", resultat);
    return 0;
}
