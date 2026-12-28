#include <stdio.h>
#include <math.h>

// aire à gauche de z sous la cloche
double Phi(double z) { return 0.5 * (1 + erf(z / sqrt(2))); }

int main(void)
{
    double mu = 48, s = 6;   // moyenne et écart type (heures)
    printf("P(X <= 54)       = %.4f\n", Phi((54 - mu) / s));
    printf("P(X > 60)        = %.4f\n", 1 - Phi((60 - mu) / s));
    printf("P(42 <= X <= 54) = %.4f\n", Phi((54 - mu) / s) - Phi((42 - mu) / s));
    return 0;
}
