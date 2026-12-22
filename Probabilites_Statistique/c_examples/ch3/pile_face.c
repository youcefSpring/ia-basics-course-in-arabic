#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int paliers[] = {10, 20, 50, 100, 200, 500, 1000, 2000,
                     5000, 10000, 20000, 50000, 100000};
    int nb_paliers = 13, p = 0;
    int nb_piles = 0;

    srand(42);                          /* graine fixe : résultats reproductibles */
    printf("     n  piles  frequence\n");
    for (int lancer = 1; lancer <= 100000; lancer++) {
        if (rand() % 2 == 0)            /* 0 = pile, 1 = face */
            nb_piles++;
        if (p < nb_paliers && lancer == paliers[p]) {
            printf("%6d  %5d  %.4f\n", lancer, nb_piles,
                   (double)nb_piles / lancer);
            p++;
        }
    }
    return 0;
}
