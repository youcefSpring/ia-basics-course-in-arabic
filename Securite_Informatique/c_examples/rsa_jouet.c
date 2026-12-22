#include <stdio.h>

/* RSA « jouet » avec de petits nombres (jamais dans la vraie vie !). */
long puissance_mod(long base, long exp, long mod)
{
    long r = 1;
    base %= mod;
    while (exp > 0) {
        if (exp % 2 == 1) r = (r * base) % mod;   /* bit à 1 : on multiplie */
        base = (base * base) % mod;               /* on élève au carré */
        exp /= 2;
    }
    return r;
}

int main(void)
{
    long p = 5, q = 11;
    long n = p * q;              /* 55 */
    long phi = (p - 1) * (q - 1);/* 40 */
    long e = 3, d = 27;          /* 3 x 27 = 81 = 2 x 40 + 1 */
    long m = 9;                  /* le message (un nombre < n) */
    long c = puissance_mod(m, e, n);
    long m2 = puissance_mod(c, d, n);
    printf("n = %ld, phi = %ld, e = %ld, d = %ld\n", n, phi, e, d);
    printf("Message m = %ld\n", m);
    printf("Chiffre c = m^e mod n = %ld\n", c);
    printf("Dechiffre c^d mod n = %ld\n", m2);
    return 0;
}
