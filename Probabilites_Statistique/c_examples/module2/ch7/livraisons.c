#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N  100000
#define PI 3.14159265358979

double uniforme(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

double normale(double mu, double s)   // Box-Muller
{
    double z = sqrt(-2 * log(uniforme())) * cos(2 * PI * uniforme());
    return mu + s * z;   // on déplace, on étire
}

int main(void)
{
    int classe[10] = {0};   // 10 classes de 4 h, de 28 à 68
    double som = 0, som2 = 0;
    srand(1);
    for (int i = 0; i < N; i++) {
        double x = normale(48, 6);
        som += x;        // somme
        som2 += x * x;   // somme des carrés
        if (x >= 28 && x < 68) classe[(int)((x - 28) / 4)]++;
    }
    double m = som / N;
    printf("m = %.2f   s = %.2f\n", m, sqrt(som2 / N - m * m));
    for (int c = 0; c < 10; c++) {   // une étoile = 1000 livraisons
        printf("[%2d,%2d[ ", 28 + 4 * c, 32 + 4 * c);
        for (int k = 0; k < classe[c] / 1000; k++) printf("*");
        printf("\n");
    }
    return 0;
}
