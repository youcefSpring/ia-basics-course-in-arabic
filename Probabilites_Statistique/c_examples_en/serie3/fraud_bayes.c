#include <stdio.h>
#define N 20

int count(const int a[], int n)              /* number of 1s */
{
    int nb = 0;
    for (int i = 0; i < n; i++) nb += a[i];
    return nb;
}
int count_both(const int a[], const int b[], int n)
{
    int nb = 0;
    for (int i = 0; i < n; i++)
        if (a[i] && b[i]) nb++;
    return nb;
}
double prob_given(const int a[], const int b[], int n)     /* P(A|B) */
{
    return (double)count_both(a, b, n) / count(b, n);
}
unsigned long long combination(int n, int k)
{
    if (k > n - k) k = n - k;
    unsigned long long r = 1;
    for (int i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return r;
}
int main(void)
{
    int fraud[N] = {0,0,0,1,0,0,0,0,0,0, 0,1,0,0,0,0,1,0,0,0};
    int alert[N] = {0,0,0,1,0,0,0,1,0,0, 0,1,0,0,1,0,0,0,1,0};
    double pf = (double)count(fraud, N) / N;
    double pa = (double)count(alert, N) / N;
    double pa_f = prob_given(alert, fraud, N);
    double pf_a = prob_given(fraud, alert, N);
    printf("P(F)=%.4f  P(A)=%.4f\n", pf, pa);
    printf("P(A|F)=%.4f  P(F|A)=%.4f\n", pa_f, pf_a);
    printf("Bayes: P(F)P(A|F)/P(A)=%.4f\n", pf * pa_f / pa);
    unsigned long long all = combination(N, 3);
    unsigned long long clean = combination(N - count(fraud, N), 3);
    printf("audits=%llu  without fraud=%llu\n", all, clean);
    printf("P(at least one fraud)=%.4f\n", 1 - (double)clean / all);
    return 0;
}
