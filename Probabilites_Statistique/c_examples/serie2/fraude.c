#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 12

int comparer(const void *a, const void *b)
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
double ecart_type(const double x[], int n)      /* König-Huygens */
{
    double somme_carres = 0, moy = moyenne(x, n);
    for (int i = 0; i < n; i++) somme_carres += x[i] * x[i];
    return sqrt(somme_carres / n - moy * moy);
}
double mediane(double x[], int n)               /* trie puis lit le milieu */
{
    qsort(x, n, sizeof(double), comparer);
    if (n % 2 == 1) return x[n / 2];
    return (x[n / 2 - 1] + x[n / 2]) / 2;
}
int main(void)
{
    double montants[N] = {2500, 3200, 1800, 4100, 2900, 3500,
                          2200, 27000, 3100, 2700, 3900, 2600};
    double moy = moyenne(montants, N), sigma = ecart_type(montants, N);
    double seuil = moy + 2 * sigma;
    printf("moyenne=%.2f sigma=%.2f seuil=%.2f\n", moy, sigma, seuil);
    for (int i = 0; i < N; i++)
        if (montants[i] > seuil)
            printf("commande %d suspecte : %.0f DA\n", i + 1, montants[i]);
    printf("mediane=%.0f\n", mediane(montants, N));   /* trie le tableau */
    printf("moyenne sans la plus grande=%.2f\n", moyenne(montants, N - 1));
    return 0;
}
