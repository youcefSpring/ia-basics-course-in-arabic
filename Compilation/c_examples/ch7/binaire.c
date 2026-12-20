#include <stdio.h>

/* N -> N b    N.val = 2 * N1.val + b.val
   N -> b      N.val = b.val                */
int valeur_binaire(const char *chiffres) {
    int resultat = 0;
    for (int i = 0; chiffres[i] != '\0'; i++)
        resultat = 2 * resultat + (chiffres[i] - '0');
    return resultat;
}

int main(void) {
    const char *exemples[] = { "101", "1101", "0", "11111111" };
    for (int i = 0; i < 4; i++)
        printf("%-9s -> %d\n", exemples[i], valeur_binaire(exemples[i]));
    return 0;
}
