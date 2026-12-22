#include <stdio.h>
#include <string.h>

/* Chiffrer : écrire en lignes de L lettres, lire par colonnes. */
void chiffrer(const char *clair, int L, char *out)
{
    int n = strlen(clair), lignes = (n + L - 1) / L, k = 0;
    for (int col = 0; col < L; col++)
        for (int lig = 0; lig < lignes; lig++)
            if (lig * L + col < n)
                out[k++] = clair[lig * L + col];
    out[k] = '\0';
}

/* Déchiffrer : remettre chaque lettre à sa place dans la grille. */
void dechiffrer(const char *chiffre, int L, char *out)
{
    int n = strlen(chiffre), lignes = (n + L - 1) / L, k = 0;
    for (int col = 0; col < L; col++)
        for (int lig = 0; lig < lignes; lig++)
            if (lig * L + col < n)
                out[lig * L + col] = chiffre[k++];
    out[n] = '\0';
}

int main(void)
{
    const char *clair = "EXAMENDEMAINAHUITHEURES";
    char c[64], d[64];
    int L = 4;
    chiffrer(clair, L, c);
    dechiffrer(c, L, d);
    printf("Clair     : %s\n", clair);
    printf("Chiffre   : %s\n", c);
    printf("Dechiffre : %s\n", d);
    return 0;
}
