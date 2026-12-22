#include <stdio.h>
#include <math.h>

void dispersion(const char nom[], const double x[], int n)
{
    double somme = 0, somme_carres = 0, mini = x[0], maxi = x[0];
    for (int i = 0; i < n; i++) {
        somme += x[i];
        somme_carres += x[i] * x[i];
        if (x[i] < mini) mini = x[i];
        if (x[i] > maxi) maxi = x[i];
    }
    double moy = somme / n, var = 0, eam = 0;
    for (int i = 0; i < n; i++) {
        var += (x[i] - moy) * (x[i] - moy);   /* définition */
        eam += fabs(x[i] - moy);
    }
    var /= n;
    eam /= n;
    double var_kh = somme_carres / n - moy * moy;   /* König-Huygens */
    double sigma = sqrt(var);
    printf("%s : moyenne=%.2f etendue=%.0f\n", nom, moy, maxi - mini);
    printf("  variance=%.2f (Konig-Huygens : %.2f)\n", var, var_kh);
    printf("  sigma=%.2f EAM=%.2f CV=%.1f%%\n", sigma, eam, 100 * sigma / moy);
}

int main(void)
{
    double classe_a[8] = {8, 9, 9, 10, 10, 11, 11, 12};
    double classe_b[8] = {4, 6, 8, 10, 10, 12, 14, 16};
    dispersion("Classe A", classe_a, 8);
    dispersion("Classe B", classe_b, 8);
    return 0;
}
