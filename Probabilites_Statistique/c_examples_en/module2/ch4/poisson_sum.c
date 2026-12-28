#include <stdio.h>
#include <math.h>
#include <complex.h>

// sum of the e^{itk} P(X=k), for a Poisson distribution
double complex phi(double t, double lambda)
{
    double p = exp(-lambda);   // P(X=0)
    double complex s = p;      // term k = 0
    for (int k = 1; k < 60; k++) {
        p = p * lambda / k;         // P(X=k) = P(X=k-1) * lambda / k
        s += cexp(I * t * k) * p;   // I add e^{itk} P(X=k)
    }
    return s;
}

int main(void)
{
    double complex a = phi(1, 2) * phi(1, 3);   // product of the two
    double complex b = phi(1, 5);               // Poisson with parameter 5
    printf("phi2 * phi3 = %.5f %+.5f i\n", creal(a), cimag(a));
    printf("phi5        = %.5f %+.5f i\n", creal(b), cimag(b));
    return 0;
}
