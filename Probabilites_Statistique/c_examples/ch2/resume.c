#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 10

int comparer(const void *a, const void *b)          /* demandée par qsort */
{
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}
double moyenne(const double x[], int n)
{
    double somme = 0;
    for (int i = 0; i < n; i++) somme += x[i];
    return somme / n;
}
double mediane(const double tri[], int n)           /* série triée */
{
    if (n % 2 == 1) return tri[n / 2];               /* rang (n+1)/2 */
    return (tri[n / 2 - 1] + tri[n / 2]) / 2;        /* rangs n/2 et n/2+1 */
}
double quartile(const double tri[], int n, int quart)  /* quart = 1 ou 3 */
{
    return tri[(n * quart + 3) / 4 - 1];             /* rang ceil(n*quart/4) */
}
double variance(const double x[], int n)            /* König-Huygens */
{
    double somme_carres = 0, moy = moyenne(x, n);
    for (int i = 0; i < n; i++) somme_carres += x[i] * x[i];
    return somme_carres / n - moy * moy;
}
int main(void)
{
    double notes[N] = {12, 8, 15, 10, 6, 13, 11, 16, 9, 12};
    double somme_inv = 0, somme_log = 0, somme_carres = 0, eam = 0;
    qsort(notes, N, sizeof(double), comparer);       /* tri croissant */
    double moy = moyenne(notes, N), sigma = sqrt(variance(notes, N));
    for (int i = 0; i < N; i++) {
        somme_inv += 1.0 / notes[i];
        somme_log += log(notes[i]);       /* produit = exp(somme des log) */
        somme_carres += notes[i] * notes[i];
        eam += fabs(notes[i] - moy) / N;
    }
    printf("min=%.0f max=%.0f etendue=%.0f\n",
           notes[0], notes[N - 1], notes[N - 1] - notes[0]);
    printf("Me=%.1f Q1=%.0f Q3=%.0f\n", mediane(notes, N),
           quartile(notes, N, 1), quartile(notes, N, 3));
    printf("H=%.2f G=%.2f moyenne=%.2f Q=%.2f\n", N / somme_inv,
           exp(somme_log / N), moy, sqrt(somme_carres / N));
    printf("variance=%.2f sigma=%.2f EAM=%.2f CV=%.1f%%\n",
           sigma * sigma, sigma, eam, 100 * sigma / moy);
    return 0;
}
