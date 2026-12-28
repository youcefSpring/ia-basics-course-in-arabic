#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 200000   // number of simulated weeks

double uniform(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

int main(void)
{
    int shortages = 0;
    srand(1);
    for (int i = 0; i < N; i++) {
        double t = 0;     // time, in days
        int sales = -1;   // the last customer comes too late
        while (t <= 7) {
            t += -log(1 - uniform()) / 3;   // exponential wait, 3 per day
            sales++;
        }
        if (sales > 25) shortages++;   // more requests than headsets
    }
    double p = (double)shortages / N;
    printf("p = %.4f  +/- %.4f\n", p, 1.96 * sqrt(p * (1 - p) / N));
    return 0;
}
