#include <stdio.h>
#include <ctype.h>

/* Chiffre de César : chaque lettre avance de k places dans l'alphabet. */
void cesar(char *texte, int k)
{
    for (int i = 0; texte[i] != '\0'; i++) {
        char c = texte[i];
        if (isupper((unsigned char)c))
            texte[i] = 'A' + (c - 'A' + k + 26) % 26;
    }
}

int main(void)
{
    char message[] = "SALAM AMINE";
    printf("Clair    : %s\n", message);
    cesar(message, 3);                  /* chiffrer : +3 */
    printf("Chiffre  : %s\n", message);
    cesar(message, -3);                 /* dechiffrer : -3 */
    printf("Dechiffre: %s\n", message);
    return 0;
}
