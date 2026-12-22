#include <stdio.h>
#include <stdint.h>

/* Transformer "a.b.c.d" en un seul nombre de 32 bits. */
uint32_t ip_vers_nombre(int a, int b, int c, int d)
{
    return ((uint32_t)a << 24) | (b << 16) | (c << 8) | d;
}

/* Afficher un nombre de 32 bits sous la forme a.b.c.d */
void afficher(const char *nom, uint32_t x)
{
    printf("%-10s: %u.%u.%u.%u\n", nom,
           (x >> 24) & 255, (x >> 16) & 255, (x >> 8) & 255, x & 255);
}

int main(void)
{
    int a, b, c, d, prefixe;
    sscanf("192.168.10.77/26", "%d.%d.%d.%d/%d", &a, &b, &c, &d, &prefixe);

    uint32_t ip       = ip_vers_nombre(a, b, c, d);
    uint32_t masque   = 0xFFFFFFFF << (32 - prefixe);  /* 26 bits a 1 */
    uint32_t reseau   = ip & masque;                   /* ET logique  */
    uint32_t diffusion = reseau | ~masque;             /* OU avec l'inverse */

    afficher("Adresse", ip);
    afficher("Masque", masque);
    afficher("Reseau", reseau);
    afficher("Diffusion", diffusion);
    printf("Machines  : %u\n", (1u << (32 - prefixe)) - 2);
    return 0;
}
