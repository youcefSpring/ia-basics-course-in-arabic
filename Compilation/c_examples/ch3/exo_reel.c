#include <stdio.h>
#include <ctype.h>

/* Recherche du plus long prefixe nombre dans s : chiffre+ ('.' chiffre+)?
   Renvoie la longueur du lexeme reconnu (0 si aucun). */
int plus_long_nombre(const char *texte) {
    int position = 0, dernier_accepte = 0, etat = 0;
    while (texte[position] != '\0') {
        char caractere = texte[position];
        if      (etat == 0 && isdigit(caractere)) etat = 1;
        else if (etat == 1 && isdigit(caractere)) etat = 1;
        else if (etat == 1 && caractere == '.')   etat = 2;
        else if (etat == 2 && isdigit(caractere)) etat = 3;
        else if (etat == 3 && isdigit(caractere)) etat = 3;
        else break;                          /* plus de transition */
        position++;
        if (etat == 1 || etat == 3) dernier_accepte = position;
    }
    return dernier_accepte;
}

int main(void) {
    const char *essais[] = { "3.14+taux", "12.;", "007)", "prix1" };
    for (int num_essai = 0; num_essai < 4; num_essai++)
        printf("%-10s -> lexeme de longueur %d\n", essais[num_essai],
               plus_long_nombre(essais[num_essai]));
    return 0;
}
