#include <stdio.h>

int compter(void) {
    static int nb_appels = 0;   /* zone statique : survit entre les appels */
    int compteur_local = 0;     /* pile : recree a chaque appel */
    nb_appels++; compteur_local++;
    printf("nb_appels = %d, compteur_local = %d\n", nb_appels, compteur_local);
    return nb_appels;
}

int main(void) {
    compter(); compter(); compter();
    return 0;
}
