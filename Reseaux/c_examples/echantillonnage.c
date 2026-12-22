#include <stdio.h>
#include <math.h>

/* Numériser un signal : échantillonner, quantifier sur 3 bits, coder. */
int main(void)
{
    const double PI = 3.14159265358979;
    double f = 1.0;        /* fréquence du signal : 1 Hz */
    double fe = 8.0;       /* fréquence d'échantillonnage : 8 Hz (>= 2 f) */
    int niveaux = 8;       /* 3 bits -> 2^3 = 8 niveaux */

    printf(" n   t(s)   valeur  niveau  code\n");
    for (int n = 0; n < 8; n++) {
        double t = n / fe;                       /* instant de la mesure */
        double v = sin(2 * PI * f * t);          /* valeur entre -1 et +1 */
        int q = (int)lround((v + 1) / 2 * (niveaux - 1)); /* niveau 0..7 */
        printf("%2d  %5.3f  %6.3f    %d     %d%d%d\n", n, t, v, q,
               (q >> 2) & 1, (q >> 1) & 1, q & 1);
    }
    return 0;
}
