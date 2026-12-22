#include <stdio.h>
#include <string.h>

/* Scytale (transposition): write the message in rows of L letters,
   then read it column by column. The letters do not change,
   only their order changes. */
int main(void)
{
    const char *plain = "RENDEZVOUSACINQHEURES";   /* 21 letters */
    int L = 3;                                      /* the stick diameter */
    int n = strlen(plain), rows = (n + L - 1) / L;
    char cipher[64];
    int k = 0;
    for (int col = 0; col < L; col++)
        for (int row = 0; row < rows; row++)
            if (row * L + col < n)
                cipher[k++] = plain[row * L + col];
    cipher[k] = '\0';
    printf("Plain  : %s\n", plain);
    printf("Cipher : %s\n", cipher);
    return 0;
}
