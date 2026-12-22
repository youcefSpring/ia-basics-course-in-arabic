#include <stdio.h>
#include <string.h>

/* Scytale (transposition) : on écrit le message en lignes de L lettres,
   puis on le lit colonne par colonne. Les lettres ne changent pas,
   seul leur ordre change. */
int main(void)
{
    const char *clair = "RENDEZVOUSACINQHEURES";   /* 21 lettres */
    int L = 3;                                      /* le diamètre du bâton */
    int n = strlen(clair), lignes = (n + L - 1) / L;
    char chiffre[64];
    int k = 0;
    for (int col = 0; col < L; col++)
        for (int lig = 0; lig < lignes; lig++)
            if (lig * L + col < n)
                chiffre[k++] = clair[lig * L + col];
    chiffre[k] = '\0';
    printf("Clair   : %s\n", clair);
    printf("Chiffre : %s\n", chiffre);
    return 0;
}
