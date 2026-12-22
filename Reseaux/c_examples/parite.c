#include <stdio.h>

/* Bit de parité paire : on ajoute un bit pour que le nombre de 1 soit pair. */
int bit_parite(unsigned char octet)
{
    int nb_uns = 0;
    for (int i = 0; i < 8; i++)
        nb_uns += (octet >> i) & 1;        /* compter les bits à 1 */
    return nb_uns % 2;                     /* 1 si le nombre de 1 est impair */
}

int main(void)
{
    unsigned char envoye = 'C';            /* 'C' = 67 = 01000011 */
    int p = bit_parite(envoye);
    printf("Envoye : 'C' = 0x%02X, bit de parite = %d\n", envoye, p);

    unsigned char recu = envoye ^ 0x08;    /* le bruit inverse un bit */
    if (bit_parite(recu) != p)
        printf("Recu   : 0x%02X -> parite fausse : ERREUR detectee\n", recu);

    unsigned char recu2 = envoye ^ 0x0C;   /* deux bits inversés */
    if (bit_parite(recu2) == p)
        printf("Recu   : 0x%02X -> parite juste, mais 2 bits sont faux !\n", recu2);
    return 0;
}
