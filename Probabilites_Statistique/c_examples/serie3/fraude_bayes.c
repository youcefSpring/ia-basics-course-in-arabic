#include <stdio.h>
#define N 20

int compter(const int a[], int n)            /* nombre de 1 */
{
    int nb = 0;
    for (int i = 0; i < n; i++) nb += a[i];
    return nb;
}
int compter_et(const int a[], const int b[], int n)
{
    int nb = 0;
    for (int i = 0; i < n; i++)
        if (a[i] && b[i]) nb++;
    return nb;
}
double proba_sachant(const int a[], const int b[], int n)  /* P(A|B) */
{
    return (double)compter_et(a, b, n) / compter(b, n);
}
unsigned long long combinaison(int n, int k)
{
    if (k > n - k) k = n - k;
    unsigned long long r = 1;
    for (int i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return r;
}
int main(void)
{
    int fraude[N] = {0,0,0,1,0,0,0,0,0,0, 0,1,0,0,0,0,1,0,0,0};
    int alerte[N] = {0,0,0,1,0,0,0,1,0,0, 0,1,0,0,1,0,0,0,1,0};
    double pf = (double)compter(fraude, N) / N;
    double pa = (double)compter(alerte, N) / N;
    double pa_f = proba_sachant(alerte, fraude, N);
    double pf_a = proba_sachant(fraude, alerte, N);
    printf("P(F)=%.4f  P(A)=%.4f\n", pf, pa);
    printf("P(A|F)=%.4f  P(F|A)=%.4f\n", pa_f, pf_a);
    printf("Bayes : P(F)P(A|F)/P(A)=%.4f\n", pf * pa_f / pa);
    unsigned long long tous = combinaison(N, 3);
    unsigned long long sans = combinaison(N - compter(fraude, N), 3);
    printf("audits=%llu  sans fraude=%llu\n", tous, sans);
    printf("P(au moins une fraude)=%.4f\n", 1 - (double)sans / tous);
    return 0;
}
