#include <stdio.h>

/* Codage en ligne : comment envoyer des bits sur un fil.
   + = tension haute, - = tension basse. */
int main(void)
{
    const char *bits = "10110010";
    int niveau = 0;                       /* NRZI : niveau de départ = bas */

    printf("Bits       : ");
    for (int i = 0; bits[i]; i++) printf(" %c ", bits[i]);

    printf("\nNRZ        : ");            /* 1 -> haut, 0 -> bas */
    for (int i = 0; bits[i]; i++) printf(" %c ", bits[i] == '1' ? '+' : '-');

    printf("\nNRZI       : ");            /* 1 -> on change de niveau */
    for (int i = 0; bits[i]; i++) {
        if (bits[i] == '1') niveau = !niveau;
        printf(" %c ", niveau ? '+' : '-');
    }

    printf("\nManchester : ");            /* 0 -> haut puis bas, 1 -> bas puis haut */
    for (int i = 0; bits[i]; i++) printf("%s ", bits[i] == '1' ? "-+" : "+-");
    printf("\n");
    return 0;
}
