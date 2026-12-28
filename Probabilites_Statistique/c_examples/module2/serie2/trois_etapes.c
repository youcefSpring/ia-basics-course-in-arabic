#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 1000000   // nombre de commandes simulées

double uniforme(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

int main(void)
{
    int k = 0;   // commandes de plus de 20 minutes
    srand(1);
    for (int i = 0; i < N; i++) {
        double t = 10 * uniforme() + 10 * uniforme() + 10 * uniforme();
        if (t > 20) k++;
    }
    double p = (double)k / N;
    printf("p = %.4f  +/- %.4f\n", p, 1.96 * sqrt(p * (1 - p) / N));
    return 0;
}
