#include <stdio.h>
#include <math.h>
#include <complex.h>

// somme des e^{itk} P(X=k), pour une loi de Poisson
double complex phi(double t, double lambda)
{
    double p = exp(-lambda);   // P(X=0)
    double complex s = p;      // terme k = 0
    for (int k = 1; k < 60; k++) {
        p = p * lambda / k;         // P(X=k) = P(X=k-1) * lambda / k
        s += cexp(I * t * k) * p;   // j'ajoute e^{itk} P(X=k)
    }
    return s;
}

int main(void)
{
    double complex a = phi(1, 2) * phi(1, 3);   // produit des deux
    double complex b = phi(1, 5);               // Poisson de paramètre 5
    printf("phi2 * phi3 = %.5f %+.5f i\n", creal(a), cimag(a));
    printf("phi5        = %.5f %+.5f i\n", creal(b), cimag(b));
    return 0;
}
