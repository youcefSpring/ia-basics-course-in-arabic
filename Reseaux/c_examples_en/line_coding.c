#include <stdio.h>

/* Line coding: how to send bits on a wire.
   + = high voltage, - = low voltage. */
int main(void)
{
    const char *bits = "10110010";
    int level = 0;                        /* NRZI: start level = low */

    printf("Bits       : ");
    for (int i = 0; bits[i]; i++) printf(" %c ", bits[i]);

    printf("\nNRZ        : ");            /* 1 -> high, 0 -> low */
    for (int i = 0; bits[i]; i++) printf(" %c ", bits[i] == '1' ? '+' : '-');

    printf("\nNRZI       : ");            /* 1 -> the level changes */
    for (int i = 0; bits[i]; i++) {
        if (bits[i] == '1') level = !level;
        printf(" %c ", level ? '+' : '-');
    }

    printf("\nManchester : ");            /* 0 -> high then low, 1 -> low then high */
    for (int i = 0; bits[i]; i++) printf("%s ", bits[i] == '1' ? "-+" : "+-");
    printf("\n");
    return 0;
}
