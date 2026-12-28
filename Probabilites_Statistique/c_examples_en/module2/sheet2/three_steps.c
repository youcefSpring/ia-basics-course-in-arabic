#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 1000000   // number of simulated orders

double uniform(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

int main(void)
{
    int k = 0;   // orders of more than 20 minutes
    srand(1);
    for (int i = 0; i < N; i++) {
        double t = 10 * uniform() + 10 * uniform() + 10 * uniform();
        if (t > 20) k++;
    }
    double p = (double)k / N;
    printf("p = %.4f  +/- %.4f\n", p, 1.96 * sqrt(p * (1 - p) / N));
    return 0;
}
