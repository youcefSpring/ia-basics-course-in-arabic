#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int steps[] = {10, 20, 50, 100, 200, 500, 1000, 2000,
                   5000, 10000, 20000, 50000, 100000};
    int nb_steps = 13, p = 0;
    int nb_heads = 0;

    srand(42);                          /* fixed seed: reproducible results */
    printf("     n  heads  frequency\n");
    for (int toss = 1; toss <= 100000; toss++) {
        if (rand() % 2 == 0)            /* 0 = heads, 1 = tails */
            nb_heads++;
        if (p < nb_steps && toss == steps[p]) {
            printf("%6d  %5d  %.4f\n", toss, nb_heads,
                   (double)nb_heads / toss);
            p++;
        }
    }
    return 0;
}
