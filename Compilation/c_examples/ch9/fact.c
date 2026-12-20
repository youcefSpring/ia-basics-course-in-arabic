#include <stdio.h>

int fact(int nombre) {
    int resultat;
    printf("debut fact(%d), nombre est a l'adresse %p\n", nombre, (void *)&nombre);
    if (nombre <= 1) resultat = 1;
    else             resultat = nombre * fact(nombre - 1);
    printf("fin   fact(%d) = %d\n", nombre, resultat);
    return resultat;
}

int main(void) {
    printf("resultat : %d\n", fact(3));
    return 0;
}
