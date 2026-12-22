#include <stdio.h>
#include <string.h>

/* sens = +1 pour chiffrer, -1 pour déchiffrer. Les espaces ne bougent pas. */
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
    char msg[] = "LE SERVEUR DU CLUB";
    const char *cle = "CLUB";
    printf("Clair     : %s\n", msg);
    vigenere(msg, cle, +1);
    printf("Chiffre   : %s\n", msg);
    vigenere(msg, cle, -1);
    printf("Dechiffre : %s\n", msg);
    return 0;
}
