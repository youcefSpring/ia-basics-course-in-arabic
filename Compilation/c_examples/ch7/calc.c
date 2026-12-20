#include <stdio.h>
#include <ctype.h>
#include <stdlib.h>

const char *curseur;  /* curseur sur le caractere courant */

int expression(void);  /* declaration en avance (recursivite) */

/* F -> ( E ) | nb     ;   F.val = E.val  ou  nb.valeur */
int facteur(void) {
    if (*curseur == '(') {
        curseur++;  /* consommer '(' */
        int valeur = expression();
        if (*curseur != ')') { printf("erreur : ')' attendue\n"); exit(1); }
        curseur++;  /* consommer ')' */
        return valeur;
    }
    if (isdigit(*curseur)) {
        int valeur = 0;
        while (isdigit(*curseur)) {
            valeur = valeur * 10 + (*curseur - '0');
            curseur++;
        }
        return valeur;  /* attribut synthetise du nombre */
    }
    printf("erreur : caractere '%c' inattendu\n", *curseur);
    exit(1);
}

/* T -> F { * F }      ;   T.val = produit des F.val */
int terme(void) {
    int valeur = facteur();
    while (*curseur == '*') { curseur++; valeur = valeur * facteur(); }
    return valeur;
}

/* E -> T { + T }      ;   E.val = somme des T.val */
int expression(void) {
    int valeur = terme();
    while (*curseur == '+') { curseur++; valeur = valeur + terme(); }
    return valeur;
}

int main(void) {
    const char *exemples[] = { "2+3*4", "(2+3)*4", "7", "10*(1+2)*3" };
    for (int i = 0; i < 4; i++) {
        curseur = exemples[i];
        printf("%-12s = %d\n", exemples[i], expression());
    }
    return 0;
}
