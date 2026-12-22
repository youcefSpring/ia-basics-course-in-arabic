#include <stdio.h>
#include <stdint.h>

/* Somme de contrôle d'Internet : on additionne des mots de 16 bits,
   on replie les retenues, puis on inverse tous les bits. */
uint16_t somme_controle(const uint16_t *mots, int n)
{
    uint32_t somme = 0;
    for (int i = 0; i < n; i++)
        somme += mots[i];
    while (somme >> 16)                         /* replier la retenue */
        somme = (somme & 0xFFFF) + (somme >> 16);
    return (uint16_t)~somme;                    /* complément à 1 */
}

int main(void)
{
    uint16_t donnees[3] = {0x4500, 0x0030, 0xF4E1};
    uint16_t c = somme_controle(donnees, 3);
    printf("Somme de controle envoyee : 0x%04X\n", c);

    uint16_t recu[4] = {0x4500, 0x0030, 0xF4E1, c};   /* données + somme */
    printf("Verification a l'arrivee  : 0x%04X (0 = pas d'erreur)\n",
           somme_controle(recu, 4));

    recu[1] = 0x0031;                                 /* un bit change */
    printf("Avec une erreur           : 0x%04X\n", somme_controle(recu, 4));
    return 0;
}
