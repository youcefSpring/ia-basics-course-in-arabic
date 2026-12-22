#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 12

int compare(const void *a, const void *b)
{
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}
double mean(const double x[], int n)
{
    double sum = 0;
    for (int i = 0; i < n; i++) sum += x[i];
    return sum / n;
}
double std_dev(const double x[], int n)         /* Konig-Huygens */
{
    double sum_squares = 0, avg = mean(x, n);
    for (int i = 0; i < n; i++) sum_squares += x[i] * x[i];
    return sqrt(sum_squares / n - avg * avg);
}
double median(double x[], int n)                /* sort, then read the middle */
{
    qsort(x, n, sizeof(double), compare);
    if (n % 2 == 1) return x[n / 2];
    return (x[n / 2 - 1] + x[n / 2]) / 2;
}
int main(void)
{
    double amounts[N] = {2500, 3200, 1800, 4100, 2900, 3500,
                         2200, 27000, 3100, 2700, 3900, 2600};
    double avg = mean(amounts, N), sigma = std_dev(amounts, N);
    double threshold = avg + 2 * sigma;
    printf("mean=%.2f sigma=%.2f threshold=%.2f\n", avg, sigma, threshold);
    for (int i = 0; i < N; i++)
        if (amounts[i] > threshold)
            printf("order %d suspicious: %.0f DA\n", i + 1, amounts[i]);
    printf("median=%.0f\n", median(amounts, N));   /* sorts the array */
    printf("mean without the largest=%.2f\n", mean(amounts, N - 1));
    return 0;
}
