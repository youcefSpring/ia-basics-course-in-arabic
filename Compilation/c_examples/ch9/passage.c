#include <stdio.h>

void par_valeur(int copie)       { copie = 99; }
void par_adresse(int *adresse)   { *adresse = 99; }

int main(void) {
    int nombre1 = 1, nombre2 = 1;
    par_valeur(nombre1);
    par_adresse(&nombre2);
    printf("nombre1 = %d, nombre2 = %d\n", nombre1, nombre2);
    return 0;
}
