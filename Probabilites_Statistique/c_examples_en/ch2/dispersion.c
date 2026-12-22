#include <stdio.h>
#include <math.h>

void dispersion(const char name[], const double x[], int n)
{
    double sum = 0, sum_squares = 0, mini = x[0], maxi = x[0];
    for (int i = 0; i < n; i++) {
        sum += x[i];
        sum_squares += x[i] * x[i];
        if (x[i] < mini) mini = x[i];
        if (x[i] > maxi) maxi = x[i];
    }
    double mean = sum / n, var = 0, mad = 0;
    for (int i = 0; i < n; i++) {
        var += (x[i] - mean) * (x[i] - mean);   /* definition */
        mad += fabs(x[i] - mean);
    }
    var /= n;
    mad /= n;
    double var_kh = sum_squares / n - mean * mean;   /* König-Huygens */
    double sigma = sqrt(var);
    printf("%s: mean=%.2f range=%.0f\n", name, mean, maxi - mini);
    printf("  variance=%.2f (Konig-Huygens: %.2f)\n", var, var_kh);
    printf("  sigma=%.2f MAD=%.2f CV=%.1f%%\n", sigma, mad, 100 * sigma / mean);
}

int main(void)
{
    double group_a[8] = {8, 9, 9, 10, 10, 11, 11, 12};
    double group_b[8] = {4, 6, 8, 10, 10, 12, 14, 16};
    dispersion("Group A", group_a, 8);
    dispersion("Group B", group_b, 8);
    return 0;
}
