#include <stdio.h>

#define NB_ROWS 8

int main(void)
{
    unsigned long long row[NB_ROWS] = {0};

    for (int n = 0; n < NB_ROWS; n++) {
        row[n] = 1;             /* C(n,n) = 1 */
        /* Pascal, from right to left */
        for (int k = n - 1; k > 0; k--)
            row[k] = row[k] + row[k - 1];
        printf("n=%d : ", n);
        for (int k = 0; k <= n; k++)
            printf("%llu ", row[k]);
        printf("\n");
    }
    return 0;
}
