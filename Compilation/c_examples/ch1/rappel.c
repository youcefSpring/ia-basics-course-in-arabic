#include <stdio.h>
#include <ctype.h>

int main(void) {
    char texte[] = "x1 = 42;";
    int position = 0;
    while (texte[position] != '\0') {
        char caractere = texte[position];
        if (isdigit(caractere))       printf("'%c' : chiffre\n", caractere);
        else if (isalpha(caractere))  printf("'%c' : lettre\n", caractere);
        else if (caractere == ' ')    printf("' ' : espace\n");
        else                          printf("'%c' : symbole\n", caractere);
        position++;
    }
    return 0;
}
