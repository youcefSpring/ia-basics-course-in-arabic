#include <stdio.h>

/* n! computed with a loop (exact up to 20!) */
unsigned long long factorial(int n)
{
    unsigned long long result = 1;
    for (int i = 2; i <= n; i++)
        result = result * i;
    return result;
}

/* A(n,k) = n x (n-1) x ... x (n-k+1) : only k factors */
unsigned long long arrangement(int n, int k)
{
    unsigned long long result = 1;
    for (int i = 0; i < k; i++)
        result = result * (n - i);
    return result;
}

/* iterative C(n,k): every division is exact */
unsigned long long combination(int n, int k)
{
    if (k > n - k)
        k = n - k;                 /* C(n,k) = C(n,n-k) */
    unsigned long long result = 1;
    for (int i = 1; i <= k; i++)
        result = result * (n - k + i) / i;
    return result;
}

int main(void)
{
    printf("20!     = %llu\n", factorial(20));
    printf("21!     = %llu  (wrong: overflow)\n", factorial(21));
    printf("A(10,3) = %llu\n", arrangement(10, 3));
    printf("C(10,3) = %llu\n", combination(10, 3));
    printf("C(49,6) = %llu\n", combination(49, 6));
    printf("C(60,30)= %llu\n", combination(60, 30));
    return 0;
}
