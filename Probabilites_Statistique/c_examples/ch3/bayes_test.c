#include <stdio.h>
#include <stdlib.h>

#define NB_PERSONNES 1000000
#define ALEA ((double)rand() / ((double)RAND_MAX + 1))  /* dans [0, 1[ */

int main(void)
{
    int nb_positifs = 0, nb_malades_positifs = 0;

    srand(42);
    for (int i = 0; i < NB_PERSONNES; i++) {
        int malade = ALEA < 0.01;                  /* P(M) = 0,01 */
        int positif = malade ? ALEA < 0.90         /* P(+|M) = 0,90 */
                             : ALEA < 0.05;        /* P(+|non M) = 0,05 */
        if (positif) {
            nb_positifs++;
            if (malade)
                nb_malades_positifs++;
        }
    }
    printf("positifs           : %d\n", nb_positifs);
    printf("malades et positifs: %d\n", nb_malades_positifs);
    printf("P(M | +) simulee   : %.4f\n", (double)nb_malades_positifs / nb_positifs);
    printf("P(M | +) Bayes     : %.4f\n", 0.009 / 0.0585);
    return 0;
}
