#include <stdio.h>
#include <string.h>

/* Chiffre de Vigenère : le décalage change à chaque lettre (il suit la clé). */
void vigenere(char *texte, const char *cle, int sens)
{
    int n = strlen(cle), j = 0;
    for (int i = 0; texte[i] != '\0'; i++) {
        if (texte[i] < 'A' || texte[i] > 'Z') continue;
        int k = cle[j % n] - 'A';
        texte[i] = 'A' + (texte[i] - 'A' + sens * k + 26) % 26;
        j++;
    }
}

int main(void)
{
    char message[] = "EXAMEN DEMAIN";
    const char *cle = "PFE";
    printf("Clair    : %s\n", message);
    vigenere(message, cle, +1);
    printf("Chiffre  : %s\n", message);
    vigenere(message, cle, -1);
    printf("Dechiffre: %s\n", message);
    return 0;
}
