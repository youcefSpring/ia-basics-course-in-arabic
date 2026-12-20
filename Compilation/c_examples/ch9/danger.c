#include <stdio.h>

int *mauvais(void) {
    int valeur_locale = 42;
    return &valeur_locale;   /* disparait a la fin de l'appel ! */
}

int main(void) {
    int *pointeur = mauvais();
    printf("%p\n", (void *)pointeur);
    return 0;
}
