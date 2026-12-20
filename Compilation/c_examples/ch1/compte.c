#include <stdio.h>
#include <ctype.h>

int main(void) {
    const char *texte = "somme = a1 + 250;";
    int nb_lettres = 0, nb_chiffres = 0, nb_autres = 0;
    for (int position = 0; texte[position] != '\0'; position++) {
        char caractere = texte[position];
        if (isalpha(caractere))       nb_lettres++;
        else if (isdigit(caractere))  nb_chiffres++;
        else if (caractere != ' ')    nb_autres++;
    }
    printf("%d lettres, %d chiffres, %d autres\n", nb_lettres, nb_chiffres, nb_autres);
    return 0;
}
