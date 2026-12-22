#include <stdio.h>
#define NB_COMMANDES 30
#define NB_CLASSES 5
#define AMPLITUDE 2.0   /* classes [0,2[ [2,4[ ... [8,10] (en jours) */

void regrouper(const double duree[], int n, int eff[])
{
    int i, classe;
    for (i = 0; i < NB_CLASSES; i++)
        eff[i] = 0;
    for (i = 0; i < n; i++) {
        classe = (int)(duree[i] / AMPLITUDE);   /* 4.75 / 2 -> 2 */
        if (classe == NB_CLASSES)               /* 10.0 va dans [8,10] */
            classe = NB_CLASSES - 1;
        eff[classe]++;
    }
}

int main(void)
{
    double duree[NB_COMMANDES] = {3.5, 0.5, 3.0, 4.25, 7.5, 5.5, 10.0, 2.5,
        6.0, 4.75, 2.75, 6.5, 9.0, 0.75, 1.25, 3.5, 2.5, 2.25, 3.25, 7.0,
        3.0, 2.0, 5.0, 1.5, 4.5, 1.0, 5.75, 4.0, 1.75, 3.75};
    int eff[NB_CLASSES], i, j, cumul = 0;

    regrouper(duree, NB_COMMANDES, eff);
    printf("classe   n_i  f_i    N_i\n");
    for (i = 0; i < NB_CLASSES; i++) {
        double f = (double)eff[i] / NB_COMMANDES;
        char fin = (i == NB_CLASSES - 1) ? ']' : '[';
        cumul += eff[i];
        printf("[%.0f,%2.0f%c  %3d  %.3f  %3d  ", i * AMPLITUDE,
               (i + 1) * AMPLITUDE, fin, eff[i], f, cumul);
        for (j = 0; j < eff[i]; j++)
            printf("*");
        printf("\n");
    }
    return 0;
}
