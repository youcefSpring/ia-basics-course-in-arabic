#include <stdio.h>
#include <string.h>

/* CRC : division binaire par XOR. Le reste est ajouté à la fin de la trame. */
void division(const char *bits, const char *gen, char *reste)
{
    int n = strlen(bits), g = strlen(gen);
    char t[64];
    strcpy(t, bits);
    for (int i = 0; i <= n - g; i++)
        if (t[i] == '1')                       /* on soustrait (XOR) le générateur */
            for (int j = 0; j < g; j++)
                t[i + j] = (t[i + j] == gen[j]) ? '0' : '1';
    strcpy(reste, t + n - (g - 1));            /* les g-1 derniers bits */
}

int main(void)
{
    const char *donnees = "1101011011", *gen = "10011";  /* G(x) = x^4 + x + 1 */
    char tmp[64], reste[16], trame[64];

    strcpy(tmp, donnees);
    strcat(tmp, "0000");                        /* ajouter g-1 = 4 zéros */
    division(tmp, gen, reste);
    printf("Donnees         : %s\n", donnees);
    printf("Reste (CRC)     : %s\n", reste);

    strcpy(trame, donnees);
    strcat(trame, reste);                       /* trame envoyée */
    printf("Trame envoyee   : %s\n", trame);

    division(trame, gen, reste);
    printf("Reste a l'arrivee : %s (0000 = trame correcte)\n", reste);

    trame[3] = (trame[3] == '1') ? '0' : '1';   /* le bruit inverse un bit */
    division(trame, gen, reste);
    printf("Avec un bit faux  : %s -> erreur detectee\n", reste);
    return 0;
}
