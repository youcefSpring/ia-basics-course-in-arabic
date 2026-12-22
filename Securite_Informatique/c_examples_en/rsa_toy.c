#include <stdio.h>

/* "Toy" RSA with small numbers (never in real life!). */
long power_mod(long base, long exp, long mod)
{
    long r = 1;
    base %= mod;
    while (exp > 0) {
        if (exp % 2 == 1) r = (r * base) % mod;   /* bit is 1: multiply */
        base = (base * base) % mod;               /* square */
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
    long m = 9;                  /* the message (a number < n) */
    long c = power_mod(m, e, n);
    long m2 = power_mod(c, d, n);
    printf("n = %ld, phi = %ld, e = %ld, d = %ld\n", n, phi, e, d);
    printf("Message m = %ld\n", m);
    printf("Cipher c = m^e mod n = %ld\n", c);
    printf("Decrypted c^d mod n = %ld\n", m2);
    return 0;
}
