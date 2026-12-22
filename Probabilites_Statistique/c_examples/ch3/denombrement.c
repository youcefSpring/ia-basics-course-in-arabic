#include <stdio.h>

/* n! calculé avec une boucle (exact jusqu'à 20!) */
unsigned long long factorielle(int n)
{
    unsigned long long resultat = 1;
    for (int i = 2; i <= n; i++)
        resultat = resultat * i;
    return resultat;
}

/* A(n,k) = n x (n-1) x ... x (n-k+1) : k facteurs seulement */
unsigned long long arrangement(int n, int k)
{
    unsigned long long resultat = 1;
    for (int i = 0; i < k; i++)
        resultat = resultat * (n - i);
    return resultat;
}

/* C(n,k) itératif : chaque division tombe juste */
unsigned long long combinaison(int n, int k)
{
    if (k > n - k)
        k = n - k;                 /* C(n,k) = C(n,n-k) */
    unsigned long long resultat = 1;
    for (int i = 1; i <= k; i++)
        resultat = resultat * (n - k + i) / i;
    return resultat;
}

int main(void)
{
    printf("20!     = %llu\n", factorielle(20));
    printf("21!     = %llu  (faux : depassement)\n", factorielle(21));
    printf("A(10,3) = %llu\n", arrangement(10, 3));
    printf("C(10,3) = %llu\n", combinaison(10, 3));
    printf("C(49,6) = %llu\n", combinaison(49, 6));
    printf("C(60,30)= %llu\n", combinaison(60, 30));
    return 0;
}
