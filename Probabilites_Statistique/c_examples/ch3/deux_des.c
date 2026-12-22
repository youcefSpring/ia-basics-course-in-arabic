#include <stdio.h>
#include <stdlib.h>

#define NB_LANCERS 36000

int main(void)
{
    int effectif[13] = {0};             /* effectif[s] pour s = 2..12 */

    srand(42);
    for (int i = 0; i < NB_LANCERS; i++) {
        int de1 = rand() % 6 + 1;
        int de2 = rand() % 6 + 1;
        effectif[de1 + de2]++;
    }
    printf("somme  frequence  theorie\n");
    for (int s = 2; s <= 12; s++) {
        int cas_favorables = (s <= 7) ? s - 1 : 13 - s;
        printf("%5d  %9.4f  %7.4f\n", s,
               (double)effectif[s] / NB_LANCERS, cas_favorables / 36.0);
    }
    return 0;
}
