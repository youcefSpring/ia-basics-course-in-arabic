#include <stdio.h>
#include <stdlib.h>

#define NB_PEOPLE 1000000
#define RANDOM ((double)rand() / ((double)RAND_MAX + 1))  /* in [0, 1) */

int main(void)
{
    int nb_positive = 0, nb_sick_positive = 0;

    srand(42);
    for (int i = 0; i < NB_PEOPLE; i++) {
        int sick = RANDOM < 0.01;                  /* P(D) = 0.01 */
        int positive = sick ? RANDOM < 0.90        /* P(+|D) = 0.90 */
                            : RANDOM < 0.05;       /* P(+|not D) = 0.05 */
        if (positive) {
            nb_positive++;
            if (sick)
                nb_sick_positive++;
        }
    }
    printf("positive           : %d\n", nb_positive);
    printf("sick and positive  : %d\n", nb_sick_positive);
    printf("P(D | +) simulated : %.4f\n", (double)nb_sick_positive / nb_positive);
    printf("P(D | +) Bayes     : %.4f\n", 0.009 / 0.0585);
    return 0;
}
