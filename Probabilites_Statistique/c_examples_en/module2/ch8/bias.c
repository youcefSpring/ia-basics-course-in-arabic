#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 5        // size of a sample
#define M 200000   // number of samples

double uniform(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }
double normal(double mu, double s)
{
    return mu + s * sqrt(-2 * log(uniform())) * cos(2 * acos(-1) * uniform());
}

int main(void)
{
    double a = 0, b = 0;   // sums of the two estimates
    srand(1);
    for (int k = 0; k < M; k++) {
        double x[N], m = 0, sum = 0;
        for (int i = 0; i < N; i++) { x[i] = normal(48, 6); m += x[i] / N; }
        for (int i = 0; i < N; i++) sum += (x[i] - m) * (x[i] - m);
        a += sum / N;         // divide by n
        b += sum / (N - 1);   // divide by n - 1
    }
    printf("n     : %.2f\n", a / M);
    printf("n - 1 : %.2f\n", b / M);
    return 0;
}
