#include <stdio.h>

#define NB_LIGNES 8

int main(void)
{
    unsigned long long ligne[NB_LIGNES] = {0};

    for (int n = 0; n < NB_LIGNES; n++) {
        ligne[n] = 1;           /* C(n,n) = 1 */
        /* Pascal, de droite à gauche */
        for (int k = n - 1; k > 0; k--)
            ligne[k] = ligne[k] + ligne[k - 1];
        printf("n=%d : ", n);
        for (int k = 0; k <= n; k++)
            printf("%llu ", ligne[k]);
        printf("\n");
    }
    return 0;
}
