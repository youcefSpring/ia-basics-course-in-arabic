#include <stdio.h>
#include <ctype.h>

/* Décale chaque lettre majuscule de k places (k peut être négatif). */
void cesar(char *texte, int k)
{
    for (int i = 0; texte[i] != '\0'; i++)
        if (isupper((unsigned char)texte[i]))
            texte[i] = 'A' + (texte[i] - 'A' + k % 26 + 26) % 26;
}

int main(void)
{
    char msg[] = "RENDEZ VOUS AU CLUB";
    int k = 7;
    printf("Clair     : %s\n", msg);
    cesar(msg, k);
    printf("Chiffre   : %s\n", msg);
    cesar(msg, -k);
    printf("Dechiffre : %s\n", msg);
    return 0;
}
