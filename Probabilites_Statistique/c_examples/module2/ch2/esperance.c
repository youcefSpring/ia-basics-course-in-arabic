#include <stdio.h>
#include <math.h>

int main(void)
{
    double x[] = {1, 2, 3, 5};           // les valeurs (jours)
    double p[] = {0.4, 0.3, 0.2, 0.1};   // leurs probabilités
    double e = 0, e2 = 0;                // E(X) et E(X^2)

    for (int i = 0; i < 4; i++) {
        e  += x[i] * p[i];          // somme des x p
        e2 += x[i] * x[i] * p[i];   // somme des x^2 p
    }
    double v = e2 - e * e;   // variance
    printf("E = %.2f  V = %.2f  s = %.2f\n", e, v, sqrt(v));
    return 0;
}
