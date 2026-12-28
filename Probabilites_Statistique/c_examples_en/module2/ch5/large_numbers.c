#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int purchases = 0;   // number of purchases
    srand(1);            // fixed seed: same result every time
    for (int n = 1; n <= 1000000; n++) {
        double u = rand() / (RAND_MAX + 1.0);   // random number in [0,1[
        if (u < 0.2) purchases++;               // true with probability 0.2
        if (n == 10 || n == 100 || n == 10000 || n == 1000000)
            printf("n = %7d   f = %.4f\n", n, (double)purchases / n);
    }
    return 0;
}
