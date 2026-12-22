#include <stdio.h>

#define NB_ELEVES 20
#define VAL_MAX 4   /* plus grand nombre de frères et sœurs */

int main(void)
{
    /* série brute : nombre de frères et sœurs de 20 étudiants */
    int freres[NB_ELEVES] = {2, 1, 0, 3, 1, 2, 4, 1, 3, 2,
                             0, 1, 2, 3, 1, 4, 2, 0, 1, 3};
    int effectif[VAL_MAX + 1] = {0};   /* n_i, tous à 0 au départ */
    int i, cumul = 0;

    /* 1) compter : chaque valeur lue ajoute 1 à sa case */
    for (i = 0; i < NB_ELEVES; i++)
        effectif[freres[i]]++;

    /* 2) afficher n_i, f_i, pourcentage et effectif cumulé */
    printf("x_i  n_i   f_i    %%    N_i\n");
    for (i = 0; i <= VAL_MAX; i++) {
        double frequence = (double)effectif[i] / NB_ELEVES;
        cumul += effectif[i];
        printf("%3d  %3d  %.2f  %3.0f  %3d\n",
               i, effectif[i], frequence, 100 * frequence, cumul);
    }
    printf("Total : %d étudiants\n", cumul);
    return 0;
}
