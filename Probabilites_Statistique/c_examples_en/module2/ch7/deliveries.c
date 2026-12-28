#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N  100000
#define PI 3.14159265358979

double uniform(void) { return (rand() + 1.0) / (RAND_MAX + 2.0); }

double normal(double mu, double s)   // Box-Muller
{
    double z = sqrt(-2 * log(uniform())) * cos(2 * PI * uniform());
    return mu + s * z;   // shift and stretch
}

int main(void)
{
    int bin[10] = {0};   // 10 classes of 4 h, from 28 to 68
    double sum = 0, sum2 = 0;
    srand(1);
    for (int i = 0; i < N; i++) {
        double x = normal(48, 6);
        sum += x;        // sum
        sum2 += x * x;   // sum of the squares
        if (x >= 28 && x < 68) bin[(int)((x - 28) / 4)]++;
    }
    double m = sum / N;
    printf("m = %.2f   s = %.2f\n", m, sqrt(sum2 / N - m * m));
    for (int c = 0; c < 10; c++) {   // one star = 1000 deliveries
        printf("[%2d,%2d[ ", 28 + 4 * c, 32 + 4 * c);
        for (int k = 0; k < bin[c] / 1000; k++) printf("*");
        printf("\n");
    }
    return 0;
}
