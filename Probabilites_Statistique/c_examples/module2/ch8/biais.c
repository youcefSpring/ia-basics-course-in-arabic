#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 5        // taille d'un échantillon
#define M 200000   // nombre d'échantillons

double uniforme(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }
double normale(double mu, double s)
{
    return mu + s * sqrt(-2 * log(uniforme())) * cos(2 * acos(-1) * uniforme());
}

int main(void)
{
    double a = 0, b = 0;   // sommes des deux estimations
    srand(1);
    for (int k = 0; k < M; k++) {
        double x[N], m = 0, som = 0;
        for (int i = 0; i < N; i++) { x[i] = normale(48, 6); m += x[i] / N; }
        for (int i = 0; i < N; i++) som += (x[i] - m) * (x[i] - m);
        a += som / N;         // on divise par n
        b += som / (N - 1);   // on divise par n - 1
    }
    printf("n     : %.2f\n", a / M);
    printf("n - 1 : %.2f\n", b / M);
    return 0;
}
