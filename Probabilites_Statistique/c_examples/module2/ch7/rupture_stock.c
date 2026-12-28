#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 200000   // nombre de semaines simulées

double uniforme(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

int main(void)
{
    int ruptures = 0;
    srand(1);
    for (int i = 0; i < N; i++) {
        double t = 0;      // temps, en jours
        int ventes = -1;   // le dernier client arrive trop tard
        while (t <= 7) {
            t += -log(1 - uniforme()) / 3;   // attente exponentielle, 3 par jour
            ventes++;
        }
        if (ventes > 25) ruptures++;   // plus de demandes que de casques
    }
    double p = (double)ruptures / N;
    printf("p = %.4f  +/- %.4f\n", p, 1.96 * sqrt(p * (1 - p) / N));
    return 0;
}
