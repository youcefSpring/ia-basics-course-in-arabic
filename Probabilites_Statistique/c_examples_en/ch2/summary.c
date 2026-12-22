#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 10

int compare(const void *a, const void *b)           /* required by qsort */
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
double median(const double sorted[], int n)         /* sorted series */
{
    if (n % 2 == 1) return sorted[n / 2];            /* rank (n+1)/2 */
    return (sorted[n / 2 - 1] + sorted[n / 2]) / 2;  /* ranks n/2 and n/2+1 */
}
double quartile(const double sorted[], int n, int q)  /* q = 1 or 3 */
{
    return sorted[(n * q + 3) / 4 - 1];              /* rank ceil(n*q/4) */
}
double variance(const double x[], int n)            /* König-Huygens */
{
    double sum_squares = 0, m = mean(x, n);
    for (int i = 0; i < n; i++) sum_squares += x[i] * x[i];
    return sum_squares / n - m * m;
}
int main(void)
{
    double grades[N] = {12, 8, 15, 10, 6, 13, 11, 16, 9, 12};
    double sum_inv = 0, sum_log = 0, sum_squares = 0, mad = 0;
    qsort(grades, N, sizeof(double), compare);       /* ascending sort */
    double m = mean(grades, N), sigma = sqrt(variance(grades, N));
    for (int i = 0; i < N; i++) {
        sum_inv += 1.0 / grades[i];
        sum_log += log(grades[i]);        /* product = exp(sum of logs) */
        sum_squares += grades[i] * grades[i];
        mad += fabs(grades[i] - m) / N;
    }
    printf("min=%.0f max=%.0f range=%.0f\n",
           grades[0], grades[N - 1], grades[N - 1] - grades[0]);
    printf("Me=%.1f Q1=%.0f Q3=%.0f\n", median(grades, N),
           quartile(grades, N, 1), quartile(grades, N, 3));
    printf("H=%.2f G=%.2f mean=%.2f Q=%.2f\n", N / sum_inv,
           exp(sum_log / N), m, sqrt(sum_squares / N));
    printf("variance=%.2f sigma=%.2f MAD=%.2f CV=%.1f%%\n",
           sigma * sigma, sigma, mad, 100 * sigma / m);
    return 0;
}
